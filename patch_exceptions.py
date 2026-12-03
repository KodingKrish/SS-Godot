#!/usr/bin/env python3
import re
import subprocess
from pathlib import Path

SDK_ROOT = Path("/home/root1/SpadeScriptGodot/spadescript_sdk")
CORE_CPP = SDK_ROOT / "libspadescript" / "spadescript.cpp"
SCONS_FILE = SDK_ROOT / "godot_extension" / "SConstruct"


def patch_sconstruct():
    text = SCONS_FILE.read_text(encoding="utf-8")
    if "-fexceptions" not in text:
        text = text.replace('CXXFLAGS=["-std=c++17"]', 'CXXFLAGS=["-std=c++17", "-fexceptions"]')
        SCONS_FILE.write_text(text, encoding="utf-8")
        print(f"[patched] {SCONS_FILE} (-fexceptions added)")
    else:
        print(f"[ok] {SCONS_FILE} already has -fexceptions")


def patch_cpp():
    src = CORE_CPP.read_text(encoding="utf-8")

    # 1. Replace std::stod / std::stoll try/catch blocks with strtod / strtoll
    src = re.sub(
        r"try\s*\{\s*return\s+std::stod\(str_val\);\s*\}\s*catch\s*\(\.\.\.\)\s*\{\s*return\s+0\.0;\s*\}",
        (
            "if (str_val.empty()) return 0.0; "
            "char* endp = nullptr; "
            "double v = std::strtod(str_val.c_str(), &endp); "
            "return (endp != str_val.c_str()) ? v : 0.0;"
        ),
        src,
    )
    src = re.sub(
        r"try\s*\{\s*return\s+std::stoll\(str_val\);\s*\}\s*catch\s*\(\.\.\.\)\s*\{\s*return\s+0;\s*\}",
        (
            "if (str_val.empty()) return 0; "
            "char* endp = nullptr; "
            "long long v = std::strtoll(str_val.c_str(), &endp, 10); "
            "return (endp != str_val.c_str()) ? static_cast<int64_t>(v) : 0;"
        ),
        src,
    )

    # 2. Add ExecFlow struct right after SpadeErrorSignal
    if "struct ExecFlow {" not in src:
        src = src.replace(
            "struct SpadeErrorSignal {\n    std::string message;\n};",
            (
                "struct SpadeErrorSignal {\n    std::string message;\n};\n\n"
                "struct ExecFlow {\n"
                "    bool has_error = false;\n"
                "    std::string error_msg;\n"
                "    bool has_return = false;\n"
                "    Value return_val = Value::make_null();\n"
                "    bool has_break = false;\n"
                "};"
            ),
            1,
        )

    # 3. Pass ExecFlow& into eval_fstring, eval_expr, invoke_func, eval_stmt
    src = src.replace("Value eval_fstring(const std::string& tpl) {", "Value eval_fstring(const std::string& tpl, ExecFlow& flow) {")
    src = src.replace("Value eval_expr(const ExprPtr& e) {", "Value eval_expr(const ExprPtr& e, ExecFlow& flow) {")
    src = src.replace(
        "Value invoke_func(const std::shared_ptr<FuncDefStmt>& fn, const std::vector<ExprPtr>& args, ClassInstance* self_inst) {",
        "Value invoke_func(const std::shared_ptr<FuncDefStmt>& fn, const std::vector<ExprPtr>& args, ClassInstance* self_inst, ExecFlow& flow) {",
    )
    src = src.replace("void eval_stmt(const StmtPtr& s) {", "void eval_stmt(const StmtPtr& s, ExecFlow& flow) {")

    # 4. Update internal call sites to pass `flow`
    src = src.replace("eval_fstring(fs->raw_template)", "eval_fstring(fs->raw_template, flow)")
    src = re.sub(r"\beval_expr\(([^(),]+)\)", r"eval_expr(\1, flow)", src)
    src = re.sub(r"\beval_stmt\(([^(),]+)\)", r"eval_stmt(\1, flow)", src)
    src = re.sub(
        r"invoke_func\(([^,]+),\s*([^,]+),\s*([^()]+)\)",
        r"invoke_func(\1, \2, \3, flow)",
        src,
    )

    # 5. Replace throws with flow flags
    src = re.sub(
        r'throw SpadeErrorSignal\{"([^"]+)"\};',
        r'flow.has_error = true; flow.error_msg = "\1"; return Value::make_null();',
        src,
    )
    src = re.sub(
        r'throw SpadeErrorSignal\{"([^"]+)" \+ ([^}]+)\};',
        r'flow.has_error = true; flow.error_msg = "\1" + \2; return Value::make_null();',
        src,
    )
    src = src.replace("throw BreakSignal{};", "flow.has_break = true; return;")
    src = src.replace("throw ReturnSignal{v};", "flow.has_return = true; flow.return_val = v; return;")

    # 6. Replace try/catch blocks in invoke_func, while, attempt/handle, and Engine::execute
    src = re.sub(
        r"try\s*\{\s*if \(fn->body\) \{\s*for \(const auto& s : fn->body->stmts\) \{\s*eval_stmt\(s, flow\);\s*\}\s*\}\s*\}\s*catch \(const ReturnSignal& rs\) \{\s*ret = rs\.val;\s*\}",
        (
            "if (fn->body) {\n"
            "            for (const auto& s : fn->body->stmts) {\n"
            "                eval_stmt(s, flow);\n"
            "                if (flow.has_error) break;\n"
            "                if (flow.has_return) {\n"
            "                    ret = flow.return_val;\n"
            "                    flow.has_return = false;\n"
            "                    break;\n"
            "                }\n"
            "            }\n"
            "        }"
        ),
        src,
    )

    src = re.sub(
        r"while \(eval_expr\(ws->cond, flow\)\.is_truthy\(\) && guard\+\+ < 100000\) \{\s*try \{\s*if \(ws->body\) \{\s*for \(const auto& sub : ws->body->stmts\) eval_stmt\(sub, flow\);\s*\}\s*\} catch \(const BreakSignal&\) \{\s*break;\s*\}\s*\}",
        (
            "while (!flow.has_error && !flow.has_return && eval_expr(ws->cond, flow).is_truthy() && guard++ < 100000) {\n"
            "                if (ws->body) {\n"
            "                    for (const auto& sub : ws->body->stmts) {\n"
            "                        eval_stmt(sub, flow);\n"
            "                        if (flow.has_error || flow.has_return || flow.has_break) break;\n"
            "                    }\n"
            "                }\n"
            "                if (flow.has_break) { flow.has_break = false; break; }\n"
            "            }"
        ),
        src,
    )

    src = re.sub(
        r"try \{\s*if \(tc->attempt_block\) \{\s*for \(const auto& sub : tc->attempt_block->stmts\) eval_stmt\(sub, flow\);\s*\}\s*\} catch \(const SpadeErrorSignal& err\) \{\s*vars\[tc->error_var\] = VarSlot\{Value::make_str\(err\.message\), false, \"private\"\};\s*if \(tc->handle_block\) \{\s*for \(const auto& sub : tc->handle_block->stmts\) eval_stmt\(sub, flow\);\s*\}\s*\}",
        (
            "ExecFlow inner;\n"
            "            if (tc->attempt_block) {\n"
            "                for (const auto& sub : tc->attempt_block->stmts) {\n"
            "                    eval_stmt(sub, inner);\n"
            "                    if (inner.has_error || inner.has_return || inner.has_break) break;\n"
            "                }\n"
            "            }\n"
            "            if (inner.has_error) {\n"
            "                vars[tc->error_var] = VarSlot{Value::make_str(inner.error_msg), false, \"private\"};\n"
            "                if (tc->handle_block) {\n"
            "                    for (const auto& sub : tc->handle_block->stmts) {\n"
            "                        eval_stmt(sub, flow);\n"
            "                        if (flow.has_error || flow.has_return || flow.has_break) break;\n"
            "                    }\n"
            "                }\n"
            "            } else {\n"
            "                flow.has_return = inner.has_return;\n"
            "                flow.return_val = inner.return_val;\n"
            "                flow.has_break = inner.has_break;\n"
            "            }"
        ),
        src,
    )

    src = re.sub(
        r"try \{\s*Lexer lx\(source\);\s*auto toks = lx\.tokenize\(\);\s*Parser ps\(toks\);\s*auto stmts = ps\.parse_program\(\);\s*for \(const auto& s : stmts\) \{\s*impl_->eval_stmt\(s\);\s*\}\s*res\.ok = true;\s*\} catch \(const SpadeErrorSignal& err\) \{\s*res\.ok = false;\s*res\.error = err\.message;\s*\} catch \(const std::exception& ex\) \{\s*res\.ok = false;\s*res\.error = ex\.what\(\);\s*\}",
        (
            "ExecFlow flow;\n"
            "    Lexer lx(source);\n"
            "    auto toks = lx.tokenize();\n"
            "    Parser ps(toks);\n"
            "    auto stmts = ps.parse_program();\n"
            "    for (const auto& s : stmts) {\n"
            "        impl_->eval_stmt(s, flow);\n"
            "        if (flow.has_error || flow.has_return) break;\n"
            "    }\n"
            "    if (flow.has_error) {\n"
            "        res.ok = false;\n"
            "        res.error = flow.error_msg;\n"
            "    } else {\n"
            "        res.ok = true;\n"
            "    }"
        ),
        src,
    )

    # Update trigger_event call to pass a local ExecFlow
    src = src.replace(
        "for (const auto& s : it->second->stmts) {\n        impl_->eval_stmt(s);\n    }",
        "ExecFlow flow;\n    for (const auto& s : it->second->stmts) {\n        impl_->eval_stmt(s, flow);\n        if (flow.has_error || flow.has_return) break;\n    }",
    )

    CORE_CPP.write_text(src, encoding="utf-8")
    print(f"[patched] {CORE_CPP}")


def main():
    patch_sconstruct()
    patch_cpp()
    print("\n=== Rebuilding GDExtension ===")
    subprocess.run(["scons", "-j4"], cwd=SDK_ROOT / "godot_extension", check=False)


if __name__ == "__main__":
    main()
