#!/usr/bin/env python3
"""
Generates libspadescript (C++17) and the SpadeScript Godot GDExtension,
and downloads/installs compiler/build tools and godot-cpp.
"""

import os
import platform
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path.cwd() / "spadescript_sdk"
CORE_DIR = ROOT / "libspadescript"
GD_DIR = ROOT / "godot_extension"
THIRD_PARTY = ROOT / "third_party"


def run_cmd(cmd, cwd=None, check=True):
    print(f"[cmd] {' '.join(str(c) for c in cmd)}")
    return subprocess.run(cmd, cwd=cwd, check=check)


def write_file(path: Path, content: str):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content.lstrip("\n"), encoding="utf-8")
    print(f"[wrote] {path.relative_to(ROOT)}")


def install_cpp_tools():
    system = platform.system().lower()
    print(f"\n=== Checking C++ Compiler & Build Tools ({system}) ===")

    has_compiler = any(shutil.which(tool) for tool in ("g++", "clang++", "cl"))
    has_cmake = shutil.which("cmake") is not None
    has_scons = shutil.which("scons") is not None
    has_git = shutil.which("git") is not None

    if system == "linux":
        missing_pkgs = []
        if not has_compiler:
            missing_pkgs.extend(["build-essential", "g++"])
        if not has_cmake:
            missing_pkgs.append("cmake")
        if not has_scons:
            missing_pkgs.append("scons")
        if not has_git:
            missing_pkgs.append("git")
        if missing_pkgs and shutil.which("apt-get"):
            run_cmd(["sudo", "apt-get", "update"], check=False)
            run_cmd(["sudo", "apt-get", "install", "-y", *missing_pkgs], check=False)

    elif system == "darwin":
        if not has_compiler:
            run_cmd(["xcode-select", "--install"], check=False)
        if shutil.which("brew"):
            brew_pkgs = []
            if not has_cmake:
                brew_pkgs.append("cmake")
            if not has_scons:
                brew_pkgs.append("scons")
            if not has_git:
                brew_pkgs.append("git")
            if brew_pkgs:
                run_cmd(["brew", "install", *brew_pkgs], check=False)

    elif system == "windows":
        if shutil.which("winget"):
            winget_pkgs = []
            if not has_git:
                winget_pkgs.append("Git.Git")
            if not has_cmake:
                winget_pkgs.append("Kitware.CMake")
            if not has_compiler:
                winget_pkgs.append("BrechtSanders.WinLibs.POSIX.UCRT")
            for pkg in winget_pkgs:
                run_cmd(
                    ["winget", "install", "--id", pkg, "-e", "--silent", "--accept-source-agreements", "--accept-package-agreements"],
                    check=False,
                )
        if not has_scons and shutil.which(sys.executable):
            run_cmd([sys.executable, "-m", "pip", "install", "--upgrade", "scons"], check=False)

    # Ensure scons is available via pip if still missing on non-Windows
    if system != "windows" and not shutil.which("scons"):
        run_cmd([sys.executable, "-m", "pip", "install", "--user", "scons"], check=False)


def download_godot_cpp(branch: str = "4.3"):
    print("\n=== Downloading godot-cpp ===")
    THIRD_PARTY.mkdir(parents=True, exist_ok=True)
    godot_cpp_dir = THIRD_PARTY / "godot-cpp"

    if not shutil.which("git"):
        print("[warn] git not found; skipping automatic godot-cpp clone.")
        return

    if not godot_cpp_dir.exists():
        run_cmd(
            ["git", "clone", "--depth", "1", "-b", branch, "https://github.com/godotengine/godot-cpp.git", str(godot_cpp_dir)],
            check=False,
        )
    else:
        print(f"[ok] godot-cpp already exists at {godot_cpp_dir}")


def generate_libspadescript():
    print("\n=== Generating libspadescript ===")

    hpp = r"""#pragma once

#include <cstdint>
#include <map>
#include <memory>
#include <optional>
#include <string>
#include <utility>
#include <vector>

namespace spadescript {

enum class ValueType {
    Null,
    Int,
    Float,
    Str,
    Bool,
    List,
    Dic,
    Raw
};

struct Value {
    ValueType type = ValueType::Null;
    int64_t int_val = 0;
    double float_val = 0.0;
    std::string str_val;
    bool bool_val = false;
    std::vector<Value> list_val;
    std::map<std::string, Value> dic_val;
    std::vector<uint8_t> raw_val;

    static Value make_null() { return Value{}; }
    static Value make_int(int64_t v) { Value x; x.type = ValueType::Int; x.int_val = v; return x; }
    static Value make_float(double v) { Value x; x.type = ValueType::Float; x.float_val = v; return x; }
    static Value make_str(std::string v) { Value x; x.type = ValueType::Str; x.str_val = std::move(v); return x; }
    static Value make_bool(bool v) { Value x; x.type = ValueType::Bool; x.bool_val = v; return x; }
    static Value make_list(std::vector<Value> v = {}) { Value x; x.type = ValueType::List; x.list_val = std::move(v); return x; }
    static Value make_dic(std::map<std::string, Value> v = {}) { Value x; x.type = ValueType::Dic; x.dic_val = std::move(v); return x; }
    static Value make_raw(std::vector<uint8_t> v = {}) { Value x; x.type = ValueType::Raw; x.raw_val = std::move(v); return x; }

    bool is_truthy() const;
    double as_number() const;
    int64_t as_int() const;
    std::string to_string() const;
    Value cast_to(const std::string& type_name) const;
};

struct EvalResult {
    bool ok = true;
    std::string error;
    std::string stdout_log;
    Value last_value = Value::make_null();
};

class Engine {
public:
    Engine();
    ~Engine();

    EvalResult execute(const std::string& source);
    EvalResult execute_file(const std::string& path);

    void set_variable(const std::string& name, const Value& val, bool locked = false, const std::string& scope = "public");
    std::optional<Value> get_variable(const std::string& name) const;
    bool trigger_event(const std::string& event_name);
    std::string drain_output();

private:
    struct Impl;
    std::unique_ptr<Impl> impl_;
};

} // namespace spadescript
"""

    cpp = r"""#include "spadescript.hpp"

#include <algorithm>
#include <cctype>
#include <cmath>
#include <cstdio>
#include <cstdlib>
#include <fstream>
#include <iostream>
#include <random>
#include <sstream>
#include <stdexcept>

namespace spadescript {

namespace {

std::string trim(const std::string& s) {
    size_t a = 0;
    while (a < s.size() && std::isspace(static_cast<unsigned char>(s[a]))) ++a;
    size_t b = s.size();
    while (b > a && std::isspace(static_cast<unsigned char>(s[b - 1]))) --b;
    return s.substr(a, b - a);
}

std::string to_lower(std::string s) {
    for (char& c : s) c = static_cast<char>(std::tolower(static_cast<unsigned char>(c)));
    return s;
}

int hex_val(char c) {
    if (c >= '0' && c <= '9') return c - '0';
    if (c >= 'a' && c <= 'f') return 10 + (c - 'a');
    if (c >= 'A' && c <= 'F') return 10 + (c - 'A');
    return -1;
}

std::string unescape_string(const std::string& raw, bool is_raw_prefix) {
    if (is_raw_prefix) return raw;
    std::string out;
    out.reserve(raw.size());
    for (size_t i = 0; i < raw.size(); ++i) {
        char c = raw[i];
        if (c != '\\' || i + 1 >= raw.size()) {
            out.push_back(c);
            continue;
        }
        char esc = raw[++i];
        switch (esc) {
            case 'n': out.push_back('\n'); break;
            case 't': out.push_back('\t'); break;
            case 'r': out.push_back('\r'); break;
            case '0': out.push_back('\0'); break;
            case '"': out.push_back('"'); break;
            case '\\': out.push_back('\\'); break;
            case 'x': {
                if (i + 2 < raw.size()) {
                    int h1 = hex_val(raw[i + 1]);
                    int h2 = hex_val(raw[i + 2]);
                    if (h1 >= 0 && h2 >= 0) {
                        out.push_back(static_cast<char>((h1 << 4) | h2));
                        i += 2;
                        break;
                    }
                }
                out.push_back('x');
                break;
            }
            default:
                out.push_back(esc);
                break;
        }
    }
    return out;
}

} // namespace

bool Value::is_truthy() const {
    switch (type) {
        case ValueType::Null: return false;
        case ValueType::Bool: return bool_val;
        case ValueType::Int: return int_val != 0;
        case ValueType::Float: return float_val != 0.0;
        case ValueType::Str: return !str_val.empty() && to_lower(str_val) != "false";
        case ValueType::List: return !list_val.empty();
        case ValueType::Dic: return !dic_val.empty();
        case ValueType::Raw: return !raw_val.empty();
    }
    return false;
}

double Value::as_number() const {
    switch (type) {
        case ValueType::Int: return static_cast<double>(int_val);
        case ValueType::Float: return float_val;
        case ValueType::Bool: return bool_val ? 1.0 : 0.0;
        case ValueType::Str: {
            try { return std::stod(str_val); } catch (...) { return 0.0; }
        }
        default: return 0.0;
    }
}

int64_t Value::as_int() const {
    switch (type) {
        case ValueType::Int: return int_val;
        case ValueType::Float: return static_cast<int64_t>(float_val);
        case ValueType::Bool: return bool_val ? 1 : 0;
        case ValueType::Str: {
            try { return std::stoll(str_val); } catch (...) { return 0; }
        }
        default: return 0;
    }
}

std::string Value::to_string() const {
    switch (type) {
        case ValueType::Null: return "null";
        case ValueType::Bool: return bool_val ? "true" : "false";
        case ValueType::Int: return std::to_string(int_val);
        case ValueType::Float: {
            std::ostringstream oss;
            oss << float_val;
            return oss.str();
        }
        case ValueType::Str: return str_val;
        case ValueType::List: {
            std::string s = "[";
            for (size_t i = 0; i < list_val.size(); ++i) {
                if (i > 0) s += ", ";
                s += list_val[i].to_string();
            }
            s += "]";
            return s;
        }
        case ValueType::Dic: {
            std::string s = "{";
            bool first = true;
            for (const auto& [k, v] : dic_val) {
                if (!first) s += ", ";
                first = false;
                s += "\"" + k + "\": " + v.to_string();
            }
            s += "}";
            return s;
        }
        case ValueType::Raw:
            return "<raw:" + std::to_string(raw_val.size()) + "B>";
    }
    return "null";
}

Value Value::cast_to(const std::string& type_name) const {
    std::string t = to_lower(trim(type_name));
    if (t == "str" || t == "string") {
        return Value::make_str(to_string());
    }
    if (t == "int" || t == "integer") {
        return Value::make_int(as_int());
    }
    if (t == "float" || t == "number") {
        return Value::make_float(as_number());
    }
    if (t == "bool" || t == "boolean") {
        return Value::make_bool(is_truthy());
    }
    if (t == "list" || t == "array") {
        if (type == ValueType::List) return *this;
        return Value::make_list({*this});
    }
    if (t == "dic" || t == "dict" || t == "dictionary") {
        if (type == ValueType::Dic) return *this;
        Value d = Value::make_dic();
        d.dic_val["value"] = *this;
        return d;
    }
    if (t == "raw" || t == "bytes") {
        if (type == ValueType::Raw) return *this;
        std::string s = to_string();
        return Value::make_raw(std::vector<uint8_t>(s.begin(), s.end()));
    }
    if (t == "null") {
        return Value::make_null();
    }
    return *this;
}

// --- Tokenizer ---

enum class TokKind {
    Eof,
    Ident,
    Number,
    String,
    FString,
    RString,
    LBracket,   // [
    RBracket,   // ]
    LBrace,     // {
    RBrace,     // }
    LParen,     // (
    RParen,     // )
    LAngle,     // <
    RAngle,     // >
    Comma,      // ,
    Semi,       // ;
    Colon,      // :
    Pipe,       // |
    Dot,        // .
    Plus,       // +
    Minus,      // -
    Star,       // *
    Slash,      // /
    Percent,    // %
    Assign,     // =
    EqEq,       // ==
    BangEq,     // !=
    LtEq,       // <=
    GtEq        // >=
};

struct Token {
    TokKind kind = TokKind::Eof;
    std::string text;
    int line = 1;
};

class Lexer {
public:
    explicit Lexer(const std::string& src) : src_(src) {}

    std::vector<Token> tokenize() {
        std::vector<Token> tokens;
        while (!at_end()) {
            skip_ws_and_comments();
            if (at_end()) break;

            char c = peek();
            if (c == 'f' || c == 'r') {
                if (peek_next() == '"') {
                    char prefix = advance();
                    advance(); // opening "
                    std::string buf;
                    while (!at_end() && peek() != '"') {
                        if (prefix != 'r' && peek() == '\\' && !at_end() && pos_ + 1 < src_.size()) {
                            buf.push_back(advance());
                            buf.push_back(advance());
                        } else {
                            buf.push_back(advance());
                        }
                    }
                    if (!at_end() && peek() == '"') advance();
                    tokens.push_back({prefix == 'f' ? TokKind::FString : TokKind::RString, buf, line_});
                    continue;
                }
            }

            if (c == '"') {
                advance(); // opening "
                std::string buf;
                while (!at_end() && peek() != '"') {
                    if (peek() == '\\' && pos_ + 1 < src_.size()) {
                        buf.push_back(advance());
                        buf.push_back(advance());
                    } else {
                        buf.push_back(advance());
                    }
                }
                if (!at_end() && peek() == '"') advance();
                tokens.push_back({TokKind::String, buf, line_});
                continue;
            }

            if (std::isdigit(static_cast<unsigned char>(c))) {
                std::string num;
                bool has_dot = false;
                while (!at_end() && (std::isdigit(static_cast<unsigned char>(peek())) || (peek() == '.' && !has_dot && std::isdigit(static_cast<unsigned char>(peek_next()))))) {
                    if (peek() == '.') has_dot = true;
                    num.push_back(advance());
                }
                tokens.push_back({TokKind::Number, num, line_});
                continue;
            }

            if (std::isalpha(static_cast<unsigned char>(c)) || c == '_') {
                std::string id;
                while (!at_end() && (std::isalnum(static_cast<unsigned char>(peek())) || peek() == '_')) {
                    id.push_back(advance());
                }
                tokens.push_back({TokKind::Ident, id, line_});
                continue;
            }

            // Two-char operators
            if (c == '=' && peek_next() == '=') { advance(); advance(); tokens.push_back({TokKind::EqEq, "==", line_}); continue; }
            if (c == '!' && peek_next() == '=') { advance(); advance(); tokens.push_back({TokKind::BangEq, "!=", line_}); continue; }
            if (c == '<' && peek_next() == '=') { advance(); advance(); tokens.push_back({TokKind::LtEq, "<=", line_}); continue; }
            if (c == '>' && peek_next() == '=') { advance(); advance(); tokens.push_back({TokKind::GtEq, ">=", line_}); continue; }

            advance();
            switch (c) {
                case '[': tokens.push_back({TokKind::LBracket, "[", line_}); break;
                case ']': tokens.push_back({TokKind::RBracket, "]", line_}); break;
                case '{': tokens.push_back({TokKind::LBrace, "{", line_}); break;
                case '}': tokens.push_back({TokKind::RBrace, "}", line_}); break;
                case '(': tokens.push_back({TokKind::LParen, "(", line_}); break;
                case ')': tokens.push_back({TokKind::RParen, ")", line_}); break;
                case '<': tokens.push_back({TokKind::LAngle, "<", line_}); break;
                case '>': tokens.push_back({TokKind::RAngle, ">", line_}); break;
                case ',': tokens.push_back({TokKind::Comma, ",", line_}); break;
                case ';': tokens.push_back({TokKind::Semi, ";", line_}); break;
                case ':': tokens.push_back({TokKind::Colon, ":", line_}); break;
                case '|': tokens.push_back({TokKind::Pipe, "|", line_}); break;
                case '.': tokens.push_back({TokKind::Dot, ".", line_}); break;
                case '+': tokens.push_back({TokKind::Plus, "+", line_}); break;
                case '-': tokens.push_back({TokKind::Minus, "-", line_}); break;
                case '*': tokens.push_back({TokKind::Star, "*", line_}); break;
                case '/': tokens.push_back({TokKind::Slash, "/", line_}); break;
                case '%': tokens.push_back({TokKind::Percent, "%", line_}); break;
                case '=': tokens.push_back({TokKind::Assign, "=", line_}); break;
                default: break;
            }
        }
        tokens.push_back({TokKind::Eof, "", line_});
        return tokens;
    }

private:
    const std::string& src_;
    size_t pos_ = 0;
    int line_ = 1;

    bool at_end() const { return pos_ >= src_.size(); }
    char peek() const { return at_end() ? '\0' : src_[pos_]; }
    char peek_next() const { return (pos_ + 1 >= src_.size()) ? '\0' : src_[pos_ + 1]; }

    char advance() {
        char c = src_[pos_++];
        if (c == '\n') ++line_;
        return c;
    }

    void skip_ws_and_comments() {
        while (!at_end()) {
            char c = peek();
            if (std::isspace(static_cast<unsigned char>(c))) {
                advance();
            } else if (c == '/' && peek_next() == '/') {
                while (!at_end() && peek() != '\n') advance();
            } else if (c == '/' && peek_next() == '*') {
                advance(); advance();
                while (!at_end()) {
                    if (peek() == '*' && peek_next() == '/') {
                        advance(); advance();
                        break;
                    }
                    advance();
                }
            } else {
                break;
            }
        }
    }
};

// --- AST ---

struct Expr {
    virtual ~Expr() = default;
};
using ExprPtr = std::shared_ptr<Expr>;

struct Stmt {
    virtual ~Stmt() = default;
};
using StmtPtr = std::shared_ptr<Stmt>;

struct LiteralExpr : Expr {
    Value val;
    explicit LiteralExpr(Value v) : val(std::move(v)) {}
};

struct FStringExpr : Expr {
    std::string raw_template;
    explicit FStringExpr(std::string t) : raw_template(std::move(t)) {}
};

struct VarExpr : Expr {
    std::string name;
    explicit VarExpr(std::string n) : name(std::move(n)) {}
};

struct BinaryExpr : Expr {
    std::string op;
    ExprPtr left;
    ExprPtr right;
    BinaryExpr(std::string o, ExprPtr l, ExprPtr r) : op(std::move(o)), left(std::move(l)), right(std::move(r)) {}
};

struct ListExpr : Expr {
    std::vector<ExprPtr> items;
};

struct DicExpr : Expr {
    std::vector<std::pair<std::string, ExprPtr>> entries;
};

struct BracketCallExpr : Expr {
    std::string callee;
    std::vector<ExprPtr> positional_args;
    std::map<std::string, ExprPtr> named_args;
};

struct AngleExpr : Expr {
    std::string tag;
    std::vector<ExprPtr> args;
};

struct MemberAccessExpr : Expr {
    ExprPtr target;
    std::string member;
    bool has_call = false;
    std::vector<ExprPtr> call_pos;
    std::map<std::string, ExprPtr> call_named;
};

struct BlockStmt : Stmt {
    std::vector<StmtPtr> stmts;
};

struct ExprStmt : Stmt {
    ExprPtr expr;
    explicit ExprStmt(ExprPtr e) : expr(std::move(e)) {}
};

struct VarDeclStmt : Stmt {
    bool locked = false;
    std::string scope = "public";
    std::string name;
    std::optional<std::string> explicit_type;
    std::optional<std::string> label;
    ExprPtr init_expr;
};

struct LockStmt : Stmt {
    std::string name;
};

struct IfStmt : Stmt {
    struct Branch {
        ExprPtr cond; // nullptr for else
        std::shared_ptr<BlockStmt> body;
        std::optional<std::string> label;
    };
    std::vector<Branch> branches;
};

struct WhileStmt : Stmt {
    ExprPtr cond;
    std::shared_ptr<BlockStmt> body;
};

struct LoopStmt : Stmt {
    ExprPtr count_expr;
    std::shared_ptr<BlockStmt> body;
};

struct BreakStmt : Stmt {};

struct ReturnStmt : Stmt {
    ExprPtr value_expr;
    std::optional<std::string> cast_type;
};

struct TryCatchStmt : Stmt {
    std::shared_ptr<BlockStmt> attempt_block;
    std::string error_var = "error";
    std::shared_ptr<BlockStmt> handle_block;
};

struct FuncDefStmt : Stmt {
    std::string name;
    std::vector<std::string> params;
    std::optional<std::string> label;
    std::shared_ptr<BlockStmt> body;
};

struct ClassDefStmt : Stmt {
    std::string name;
    std::vector<std::string> params;
    std::shared_ptr<FuncDefStmt> loadout;
    std::map<std::string, std::shared_ptr<FuncDefStmt>> methods;
};

struct EventDefStmt : Stmt {
    std::string name;
    std::string scope = "public";
    std::shared_ptr<BlockStmt> body; // optional if forward declaration
};

// --- Parser ---

class Parser {
public:
    explicit Parser(const std::vector<Token>& toks) : toks_(toks) {}

    std::vector<StmtPtr> parse_program() {
        std::vector<StmtPtr> stmts;
        while (!at_end()) {
            skip_semis();
            if (at_end()) break;
            if (auto s = parse_stmt()) {
                stmts.push_back(s);
            } else {
                advance();
            }
            skip_semis();
        }
        return stmts;
    }

private:
    const std::vector<Token>& toks_;
    size_t pos_ = 0;

    bool at_end() const { return pos_ >= toks_.size() || toks_[pos_].kind == TokKind::Eof; }
    const Token& peek(size_t offset = 0) const {
        if (pos_ + offset >= toks_.size()) return toks_.back();
        return toks_[pos_ + offset];
    }
    const Token& advance() {
        const Token& t = peek();
        if (pos_ < toks_.size() - 1) ++pos_;
        return t;
    }
    bool match(TokKind k) {
        if (peek().kind == k) { advance(); return true; }
        return false;
    }
    void skip_semis() {
        while (peek().kind == TokKind::Semi) advance();
    }

    std::optional<std::string> parse_optional_label() {
        if (peek().kind == TokKind::LParen) {
            size_t saved = pos_;
            advance(); // (
            if (peek().kind == TokKind::Ident && peek().text == "label") {
                advance(); // label
                match(TokKind::Colon);
                std::string lbl = peek().text;
                advance();
                if (peek().kind == TokKind::RParen) advance();
                return lbl;
            }
            pos_ = saved;
        }
        return std::nullopt;
    }

    std::shared_ptr<BlockStmt> parse_block() {
        auto blk = std::make_shared<BlockStmt>();
        if (!match(TokKind::LBrace)) return blk;
        while (!at_end() && peek().kind != TokKind::RBrace) {
            skip_semis();
            if (peek().kind == TokKind::RBrace || at_end()) break;
            if (auto s = parse_stmt()) blk->stmts.push_back(s);
            else advance();
            skip_semis();
        }
        match(TokKind::RBrace);
        return blk;
    }

    StmtPtr parse_stmt() {
        std::string scope = "public";
        bool has_scope = false;
        if (peek().kind == TokKind::Ident && (peek().text == "private" || peek().text == "public" || peek().text == "global")) {
            scope = peek().text;
            has_scope = true;
            advance();
        }

        if (peek().kind == TokKind::Ident && peek().text == "lock") {
            advance();
            if (peek().kind == TokKind::Ident && peek().text == "var") {
                return parse_var_decl(true, scope);
            }
            LockStmt ls;
            ls.name = peek().text;
            advance();
            return std::make_shared<LockStmt>(ls);
        }

        if (peek().kind == TokKind::Ident && peek().text == "var") {
            return parse_var_decl(false, scope);
        }

        if (peek().kind == TokKind::Ident && peek().text == "if") {
            return parse_if();
        }

        if (peek().kind == TokKind::Ident && peek().text == "while") {
            advance();
            ExprPtr cond = parse_bracket_single_expr();
            if (peek().kind == TokKind::Ident && peek().text == "then") advance();
            auto lbl = parse_optional_label();
            (void)lbl;
            auto ws = std::make_shared<WhileStmt>();
            ws->cond = cond;
            ws->body = parse_block();
            return ws;
        }

        if (peek().kind == TokKind::Ident && peek().text == "loop") {
            advance();
            ExprPtr cnt = parse_bracket_single_expr();
            auto ls = std::make_shared<LoopStmt>();
            ls->count_expr = cnt;
            ls->body = parse_block();
            return ls;
        }

        if (peek().kind == TokKind::Ident && peek().text == "break") {
            advance();
            if (peek().kind == TokKind::LBracket) {
                advance();
                match(TokKind::RBracket);
            }
            return std::make_shared<BreakStmt>();
        }

        if (peek().kind == TokKind::Ident && peek().text == "return") {
            advance();
            auto rs = std::make_shared<ReturnStmt>();
            if (peek().kind == TokKind::LBracket) {
                advance();
                if (peek().kind != TokKind::RBracket) {
                    rs->value_expr = parse_expr();
                }
                match(TokKind::RBracket);
                if (peek().kind == TokKind::Pipe) {
                    advance();
                    if (peek().kind == TokKind::LBracket) {
                        advance();
                        rs->cast_type = peek().text;
                        advance();
                        match(TokKind::RBracket);
                    }
                }
            }
            return rs;
        }

        if (peek().kind == TokKind::Ident && peek().text == "attempt") {
            advance();
            auto tc = std::make_shared<TryCatchStmt>();
            tc->attempt_block = parse_block();
            if (peek().kind == TokKind::Ident && peek().text == "handle") {
                advance();
                if (peek().kind == TokKind::LBracket) {
                    advance();
                    if (peek().kind == TokKind::Ident) {
                        tc->error_var = peek().text;
                        advance();
                    }
                    match(TokKind::RBracket);
                }
                tc->handle_block = parse_block();
            }
            return tc;
        }

        if (peek().kind == TokKind::Ident && peek().text == "define") {
            return parse_func_def();
        }

        if (peek().kind == TokKind::Ident && peek().text == "class") {
            return parse_class_def();
        }

        if (peek().kind == TokKind::Ident && peek().text == "event") {
            advance();
            auto ev = std::make_shared<EventDefStmt>();
            ev->scope = has_scope ? scope : "public";
            if (peek().kind == TokKind::LBracket) {
                advance();
                ev->name = peek().text;
                advance();
                match(TokKind::RBracket);
                if (peek().kind == TokKind::LBrace) {
                    ev->body = parse_block();
                }
            } else if (peek().kind == TokKind::Ident) {
                ev->name = peek().text;
                advance();
                if (peek().kind == TokKind::LBrace) {
                    ev->body = parse_block();
                }
            }
            return ev;
        }

        if (peek().kind == TokKind::Ident && peek().text == "program") {
            advance(); // program
            if (peek().kind == TokKind::Ident) advance(); // initalize
            if (peek().kind == TokKind::LBracket) {
                advance();
                match(TokKind::RBracket);
            }
            if (peek().kind == TokKind::LBrace) {
                auto blk = parse_block();
                return blk;
            }
        }

        if (peek().kind == TokKind::Ident && peek().text == "get") {
            advance();
            if (peek().kind == TokKind::String) advance();
            return std::make_shared<ExprStmt>(std::make_shared<LiteralExpr>(Value::make_null()));
        }

        ExprPtr e = parse_expr();
        if (!e) return nullptr;
        return std::make_shared<ExprStmt>(e);
    }

    StmtPtr parse_var_decl(bool locked, const std::string& scope) {
        advance(); // var
        auto vd = std::make_shared<VarDeclStmt>();
        vd->locked = locked;
        vd->scope = scope;
        vd->name = peek().text;
        advance();

        if (peek().kind == TokKind::LBracket) {
            advance();
            if (peek().kind != TokKind::RBracket) {
                vd->explicit_type = peek().text;
                advance();
            }
            match(TokKind::RBracket);
        }

        if (peek().kind == TokKind::Assign) {
            advance();
            if (peek().kind == TokKind::LBracket) {
                advance();
                if (peek().kind != TokKind::RBracket) {
                    vd->init_expr = parse_expr();
                } else {
                    vd->init_expr = std::make_shared<LiteralExpr>(Value::make_null());
                }
                match(TokKind::RBracket);
            } else {
                vd->init_expr = parse_expr();
            }
        }

        vd->label = parse_optional_label();
        return vd;
    }

    StmtPtr parse_if() {
        advance(); // if
        auto ifs = std::make_shared<IfStmt>();
        ExprPtr cond = parse_bracket_single_expr();
        if (peek().kind == TokKind::Ident && peek().text == "then") advance();
        auto lbl = parse_optional_label();
        auto body = parse_block();
        ifs->branches.push_back({cond, body, lbl});

        while (peek().kind == TokKind::Ident && peek().text == "else") {
            advance();
            if (peek().kind == TokKind::Ident && peek().text == "if") {
                advance();
                ExprPtr econd = std::make_shared<LiteralExpr>(Value::make_bool(true));
                if (peek().kind == TokKind::LBracket) {
                    econd = parse_bracket_single_expr();
                }
                if (peek().kind == TokKind::Ident && peek().text == "then") advance();
                auto elbl = parse_optional_label();
                auto ebody = parse_block();
                ifs->branches.push_back({econd, ebody, elbl});
            } else {
                auto elbl = parse_optional_label();
                auto ebody = parse_block();
                ifs->branches.push_back({nullptr, ebody, elbl});
                break;
            }
        }
        return ifs;
    }

    std::shared_ptr<FuncDefStmt> parse_func_def() {
        advance(); // define
        auto fn = std::make_shared<FuncDefStmt>();
        fn->name = peek().text;
        advance();
        if (peek().kind == TokKind::LBracket) {
            advance();
            while (!at_end() && peek().kind != TokKind::RBracket) {
                if (peek().kind == TokKind::Pipe) {
                    advance();
                    continue;
                }
                if (peek().kind == TokKind::Ident) {
                    std::string p = peek().text;
                    advance();
                    if (peek().kind == TokKind::Colon) {
                        advance();
                        if (peek().kind == TokKind::Ident) {
                            p = peek().text;
                            advance();
                        } else if (peek().kind == TokKind::LBracket) {
                            advance();
                            match(TokKind::RBracket);
                        }
                    }
                    fn->params.push_back(p);
                } else {
                    advance();
                }
                match(TokKind::Comma);
            }
            match(TokKind::RBracket);
        }
        fn->label = parse_optional_label();
        if (peek().kind == TokKind::LBrace) {
            fn->body = parse_block();
        }
        return fn;
    }

    StmtPtr parse_class_def() {
        advance(); // class
        auto cls = std::make_shared<ClassDefStmt>();
        cls->name = peek().text;
        advance();
        if (peek().kind == TokKind::LBracket) {
            advance();
            while (!at_end() && peek().kind != TokKind::RBracket) {
                if (peek().kind == TokKind::Ident) {
                    cls->params.push_back(peek().text);
                }
                advance();
                match(TokKind::Comma);
            }
            match(TokKind::RBracket);
        }
        if (peek().kind == TokKind::LBrace) {
            advance();
            while (!at_end() && peek().kind != TokKind::RBrace) {
                skip_semis();
                if (peek().kind == TokKind::RBrace) break;
                if (peek().kind == TokKind::Ident && peek().text == "define") {
                    auto m = parse_func_def();
                    if (m->name == "_loadout_") cls->loadout = m;
                    else cls->methods[m->name] = m;
                } else {
                    advance();
                }
                skip_semis();
            }
            match(TokKind::RBrace);
        }
        return cls;
    }

    ExprPtr parse_bracket_single_expr() {
        if (!match(TokKind::LBracket)) {
            return parse_expr();
        }
        ExprPtr e = parse_expr();
        match(TokKind::RBracket);
        return e ? e : std::make_shared<LiteralExpr>(Value::make_bool(true));
    }

    ExprPtr parse_expr() { return parse_comparison(); }

    ExprPtr parse_comparison() {
        ExprPtr left = parse_term();
        while (!at_end()) {
            TokKind k = peek().kind;
            std::string op;
            if (k == TokKind::EqEq || k == TokKind::Assign) {
                if (k == TokKind::Assign && peek(1).kind == TokKind::Assign) {
                    advance(); advance(); op = "==";
                } else if (k == TokKind::Assign) {
                    // Single '=' inside if[1 = 1]
                    advance(); op = "==";
                } else {
                    advance(); op = "==";
                }
            } else if (k == TokKind::BangEq) {
                advance(); op = "!=";
            } else if (k == TokKind::LAngle) {
                advance(); op = "<";
            } else if (k == TokKind::RAngle) {
                advance(); op = ">";
            } else if (k == TokKind::LtEq) {
                advance(); op = "<=";
            } else if (k == TokKind::GtEq) {
                advance(); op = ">=";
            } else {
                break;
            }
            ExprPtr right = parse_term();
            left = std::make_shared<BinaryExpr>(op, left, right);
        }
        return left;
    }

    ExprPtr parse_term() {
        ExprPtr left = parse_factor();
        while (!at_end() && (peek().kind == TokKind::Plus || peek().kind == TokKind::Minus)) {
            std::string op = advance().text;
            ExprPtr right = parse_factor();
            left = std::make_shared<BinaryExpr>(op, left, right);
        }
        return left;
    }

    ExprPtr parse_factor() {
        ExprPtr left = parse_postfix();
        while (!at_end() && (peek().kind == TokKind::Star || peek().kind == TokKind::Slash || peek().kind == TokKind::Percent)) {
            std::string op = advance().text;
            ExprPtr right = parse_postfix();
            left = std::make_shared<BinaryExpr>(op, left, right);
        }
        return left;
    }

    ExprPtr parse_postfix() {
        ExprPtr expr = parse_primary();
        while (!at_end()) {
            if (peek().kind == TokKind::Dot) {
                advance();
                std::string member = peek().text;
                advance();
                auto ma = std::make_shared<MemberAccessExpr>();
                ma->target = expr;
                ma->member = member;
                if (peek().kind == TokKind::LBracket) {
                    ma->has_call = true;
                    parse_bracket_args(ma->call_pos, ma->call_named);
                }
                expr = ma;
            } else if (peek().kind == TokKind::LBracket) {
                if (auto ve = std::dynamic_pointer_cast<VarExpr>(expr)) {
                    auto call = std::make_shared<BracketCallExpr>();
                    call->callee = ve->name;
                    parse_bracket_args(call->positional_args, call->named_args);
                    expr = call;
                } else {
                    break;
                }
            } else {
                break;
            }
        }
        return expr;
    }

    void parse_bracket_args(std::vector<ExprPtr>& pos_args, std::map<std::string, ExprPtr>& named_args) {
        if (!match(TokKind::LBracket)) return;
        while (!at_end() && peek().kind != TokKind::RBracket) {
            if (peek().kind == TokKind::Pipe || peek().kind == TokKind::Comma || peek().kind == TokKind::Semi) {
                advance();
                continue;
            }
            if (peek().kind == TokKind::Ident && peek(1).kind == TokKind::Colon) {
                std::string k = advance().text;
                advance(); // :
                ExprPtr v = parse_expr();
                if (v) named_args[k] = v;
            } else {
                ExprPtr v = parse_expr();
                if (v) pos_args.push_back(v);
            }
            if (peek().kind == TokKind::Comma || peek().kind == TokKind::Pipe) advance();
        }
        match(TokKind::RBracket);
    }

    ExprPtr parse_primary() {
        if (at_end()) return nullptr;
        const Token& t = peek();

        if (t.kind == TokKind::Number) {
            advance();
            if (t.text.find('.') != std::string::npos) {
                return std::make_shared<LiteralExpr>(Value::make_float(std::stod(t.text)));
            }
            return std::make_shared<LiteralExpr>(Value::make_int(std::stoll(t.text)));
        }

        if (t.kind == TokKind::String) {
            advance();
            return std::make_shared<LiteralExpr>(Value::make_str(unescape_string(t.text, false)));
        }

        if (t.kind == TokKind::RString) {
            advance();
            return std::make_shared<LiteralExpr>(Value::make_str(unescape_string(t.text, true)));
        }

        if (t.kind == TokKind::FString) {
            advance();
            return std::make_shared<FStringExpr>(unescape_string(t.text, false));
        }

        if (t.kind == TokKind::LAngle) {
            advance(); // <
            auto ae = std::make_shared<AngleExpr>();
            if (peek().kind == TokKind::Ident) {
                ae->tag = advance().text;
            }
            if (peek().kind == TokKind::LBracket) {
                advance();
                while (!at_end() && peek().kind != TokKind::RBracket) {
                    if (peek().kind == TokKind::Comma || peek().kind == TokKind::Pipe) { advance(); continue; }
                    if (auto a = parse_expr()) ae->args.push_back(a);
                }
                match(TokKind::RBracket);
            } else if (peek().kind == TokKind::Pipe) {
                advance();
                while (!at_end() && peek().kind != TokKind::RAngle) {
                    if (peek().kind == TokKind::Comma || peek().kind == TokKind::Pipe) { advance(); continue; }
                    if (auto a = parse_expr()) ae->args.push_back(a);
                }
            }
            match(TokKind::RAngle);
            return ae;
        }

        if (t.kind == TokKind::LBracket) {
            // List literal [...]
            advance();
            auto le = std::make_shared<ListExpr>();
            while (!at_end() && peek().kind != TokKind::RBracket) {
                if (peek().kind == TokKind::Comma) { advance(); continue; }
                if (auto item = parse_expr()) le->items.push_back(item);
            }
            match(TokKind::RBracket);
            return le;
        }

        if (t.kind == TokKind::LBrace) {
            // Dic literal {"k": v, ...}
            advance();
            auto de = std::make_shared<DicExpr>();
            while (!at_end() && peek().kind != TokKind::RBrace) {
                if (peek().kind == TokKind::Comma) { advance(); continue; }
                std::string key;
                if (peek().kind == TokKind::String || peek().kind == TokKind::Ident) {
                    key = advance().text;
                }
                match(TokKind::Colon);
                ExprPtr val = parse_expr();
                if (val) de->entries.emplace_back(key, val);
            }
            match(TokKind::RBrace);
            return de;
        }

        if (t.kind == TokKind::LParen) {
            advance();
            ExprPtr inner = parse_expr();
            match(TokKind::RParen);
            return inner;
        }

        if (t.kind == TokKind::Ident) {
            advance();
            std::string low = to_lower(t.text);
            if (low == "null") return std::make_shared<LiteralExpr>(Value::make_null());
            if (low == "true") return std::make_shared<LiteralExpr>(Value::make_bool(true));
            if (low == "false") return std::make_shared<LiteralExpr>(Value::make_bool(false));
            return std::make_shared<VarExpr>(t.text);
        }

        advance();
        return nullptr;
    }
};

// --- Evaluator ---

struct VarSlot {
    Value val;
    bool locked = false;
    std::string scope = "public";
};

struct ClassInstance {
    std::string class_name;
    std::map<std::string, Value> fields;
    std::map<std::string, std::shared_ptr<FuncDefStmt>> methods;
};

struct ReturnSignal {
    Value val;
};

struct BreakSignal {};

struct SpadeErrorSignal {
    std::string message;
};

struct Engine::Impl {
    std::map<std::string, VarSlot> vars;
    std::map<std::string, std::shared_ptr<FuncDefStmt>> funcs;
    std::map<std::string, std::shared_ptr<ClassDefStmt>> classes;
    std::map<std::string, ClassInstance> instances;
    std::map<std::string, std::shared_ptr<BlockStmt>> events;
    std::map<std::string, double> timers;
    std::ostringstream out_buf;
    std::mt19937_64 rng{std::random_device{}()};

    void log_line(const std::string& s) {
        out_buf << s << "\n";
    }

    Value eval_fstring(const std::string& tpl) {
        // Interpolates f(expr) inside f"..."
        std::string out;
        size_t i = 0;
        while (i < tpl.size()) {
            if (i + 2 < tpl.size() && tpl[i] == 'f' && tpl[i + 1] == '(') {
                i += 2;
                int depth = 1;
                size_t start = i;
                while (i < tpl.size() && depth > 0) {
                    if (tpl[i] == '(') ++depth;
                    else if (tpl[i] == ')') --depth;
                    if (depth > 0) ++i;
                }
                std::string inner_src = tpl.substr(start, i - start);
                if (i < tpl.size() && tpl[i] == ')') ++i;
                Lexer lx(inner_src);
                Parser ps(lx.tokenize());
                auto stmts = ps.parse_program();
                Value v = Value::make_null();
                for (auto& s : stmts) {
                    if (auto es = std::dynamic_pointer_cast<ExprStmt>(s)) {
                        v = eval_expr(es->expr);
                    }
                }
                out += v.to_string();
            } else {
                out.push_back(tpl[i++]);
            }
        }
        return Value::make_str(out);
    }

    Value eval_expr(const ExprPtr& e) {
        if (!e) return Value::make_null();

        if (auto lit = std::dynamic_pointer_cast<LiteralExpr>(e)) {
            return lit->val;
        }
        if (auto fs = std::dynamic_pointer_cast<FStringExpr>(e)) {
            return eval_fstring(fs->raw_template);
        }
        if (auto ve = std::dynamic_pointer_cast<VarExpr>(e)) {
            auto it = vars.find(ve->name);
            if (it != vars.end()) return it->second.val;
            return Value::make_null();
        }
        if (auto le = std::dynamic_pointer_cast<ListExpr>(e)) {
            std::vector<Value> items;
            for (const auto& item : le->items) items.push_back(eval_expr(item));
            return Value::make_list(std::move(items));
        }
        if (auto de = std::dynamic_pointer_cast<DicExpr>(e)) {
            std::map<std::string, Value> m;
            for (const auto& [k, v] : de->entries) m[k] = eval_expr(v);
            return Value::make_dic(std::move(m));
        }
        if (auto be = std::dynamic_pointer_cast<BinaryExpr>(e)) {
            Value l = eval_expr(be->left);
            Value r = eval_expr(be->right);
            if (be->op == "+") {
                if (l.type == ValueType::Str || r.type == ValueType::Str) {
                    return Value::make_str(l.to_string() + r.to_string());
                }
                if (l.type == ValueType::List && r.type == ValueType::List) {
                    auto merged = l.list_val;
                    merged.insert(merged.end(), r.list_val.begin(), r.list_val.end());
                    return Value::make_list(std::move(merged));
                }
                if (l.type == ValueType::Float || r.type == ValueType::Float) {
                    return Value::make_float(l.as_number() + r.as_number());
                }
                return Value::make_int(l.as_int() + r.as_int());
            }
            if (be->op == "-") {
                if (l.type == ValueType::Float || r.type == ValueType::Float)
                    return Value::make_float(l.as_number() - r.as_number());
                return Value::make_int(l.as_int() - r.as_int());
            }
            if (be->op == "*") {
                if (l.type == ValueType::Str && r.type == ValueType::Int) {
                    std::string s;
                    for (int64_t k = 0; k < r.int_val; ++k) s += l.str_val;
                    return Value::make_str(s);
                }
                if (l.type == ValueType::Float || r.type == ValueType::Float)
                    return Value::make_float(l.as_number() * r.as_number());
                return Value::make_int(l.as_int() * r.as_int());
            }
            if (be->op == "/") {
                double denom = r.as_number();
                if (denom == 0.0) throw SpadeErrorSignal{"Division by zero"};
                if (l.type == ValueType::Float || r.type == ValueType::Float)
                    return Value::make_float(l.as_number() / denom);
                return Value::make_int(l.as_int() / r.as_int());
            }
            if (be->op == "%") {
                int64_t denom = r.as_int();
                if (denom == 0) throw SpadeErrorSignal{"Modulo by zero"};
                return Value::make_int(l.as_int() % denom);
            }
            if (be->op == "==") return Value::make_bool(l.to_string() == r.to_string());
            if (be->op == "!=") return Value::make_bool(l.to_string() != r.to_string());
            if (be->op == "<") return Value::make_bool(l.as_number() < r.as_number());
            if (be->op == ">") return Value::make_bool(l.as_number() > r.as_number());
            if (be->op == "<=") return Value::make_bool(l.as_number() <= r.as_number());
            if (be->op == ">=") return Value::make_bool(l.as_number() >= r.as_number());
        }
        if (auto ae = std::dynamic_pointer_cast<AngleExpr>(e)) {
            std::string tag = to_lower(ae->tag);
            if (tag == "random") {
                int64_t lo = ae->args.size() >= 1 ? eval_expr(ae->args[0]).as_int() : 0;
                int64_t hi = ae->args.size() >= 2 ? eval_expr(ae->args[1]).as_int() : 100;
                if (hi < lo) std::swap(lo, hi);
                std::uniform_int_distribution<int64_t> dist(lo, hi);
                return Value::make_int(dist(rng));
            }
            if (tag == "timer") {
                std::string name = ae->args.size() >= 1 ? eval_expr(ae->args[0]).to_string() : "default";
                auto it = timers.find(name);
                return Value::make_float(it != timers.end() ? it->second : 0.0);
            }
            return Value::make_null();
        }
        if (auto ma = std::dynamic_pointer_cast<MemberAccessExpr>(e)) {
            std::string target_name;
            if (auto ve = std::dynamic_pointer_cast<VarExpr>(ma->target)) {
                target_name = ve->name;
            }

            // Built-in namespaces: list, timer, terminal
            if (target_name == "timer") {
                if (ma->member == "set") {
                    std::string tname = ma->call_named.count("name") ? eval_expr(ma->call_named["name"]).to_string() : "default";
                    double dur = ma->call_named.count("set") ? eval_expr(ma->call_named["set"]).as_number() : 0.0;
                    timers[tname] = dur;
                    return Value::make_bool(true);
                }
                if (ma->member == "clear") {
                    std::string tname = ma->call_named.count("name") ? eval_expr(ma->call_named["name"]).to_string() : "default";
                    timers.erase(tname);
                    return Value::make_bool(true);
                }
            }

            if (target_name == "terminal") {
                if (ma->member == "file") {
                    std::string mode = ma->call_named.count("mode") ? eval_expr(ma->call_named["mode"]).to_string() : "read";
                    std::string path = ma->call_named.count("path") ? eval_expr(ma->call_named["path"]).to_string() : "";
                    if (mode == "read" || mode == "r") {
                        std::ifstream ifs(path, std::ios::binary);
                        if (!ifs.is_open()) throw SpadeErrorSignal{"Failed to open file: " + path};
                        std::ostringstream ss;
                        ss << ifs.rdbuf();
                        return Value::make_str(ss.str());
                    }
                    if (mode == "write" || mode == "w") {
                        std::string content = ma->call_named.count("w") ? eval_expr(ma->call_named["w"]).to_string()
                                            : (ma->call_named.count("content") ? eval_expr(ma->call_named["content"]).to_string() : "");
                        std::ofstream ofs(path, std::ios::binary);
                        if (!ofs.is_open()) throw SpadeErrorSignal{"Failed to write file: " + path};
                        ofs << content;
                        return Value::make_bool(true);
                    }
                }
                if (ma->member == "command") {
                    std::string cmd = ma->call_pos.size() >= 1 ? eval_expr(ma->call_pos[0]).to_string() : "";
                    if (cmd.empty()) throw SpadeErrorSignal{"Empty terminal.command"};
                    int rc = std::system(cmd.c_str());
                    return Value::make_int(rc);
                }
            }

            // Class instance member access
            auto inst_it = instances.find(target_name);
            if (inst_it != instances.end()) {
                if (ma->has_call) {
                    auto mit = inst_it->second.methods.find(ma->member);
                    if (mit != inst_it->second.methods.end()) {
                        return invoke_func(mit->second, ma->call_pos, &inst_it->second);
                    }
                }
                auto fit = inst_it->second.fields.find(ma->member);
                if (fit != inst_it->second.fields.end()) return fit->second;
            }

            // Variable list/dict methods
            auto vit = vars.find(target_name);
            if (vit != vars.end()) {
                Value& v = vit->second.val;
                if (v.type == ValueType::List && (ma->member == "add" || ma->member == "append")) {
                    if (!vit->second.locked && !ma->call_pos.empty()) {
                        v.list_val.push_back(eval_expr(ma->call_pos[0]));
                    }
                    return v;
                }
                if (v.type == ValueType::Dic) {
                    auto dit = v.dic_val.find(ma->member);
                    if (dit != v.dic_val.end()) return dit->second;
                }
            }
            return Value::make_null();
        }
        if (auto bc = std::dynamic_pointer_cast<BracketCallExpr>(e)) {
            if (bc->callee == "write") {
                std::string line;
                for (size_t i = 0; i < bc->positional_args.size(); ++i) {
                    if (i > 0) line += " ";
                    line += eval_expr(bc->positional_args[i]).to_string();
                }
                log_line(line);
                return Value::make_str(line);
            }
            if (bc->callee == "cast") {
                Value target = bc->positional_args.size() >= 1 ? eval_expr(bc->positional_args[0]) : Value::make_null();
                std::string tname = bc->positional_args.size() >= 2 ? eval_expr(bc->positional_args[1]).to_string() : "str";
                return target.cast_to(tname);
            }
            if (bc->callee == "input") {
                std::string prompt = bc->positional_args.size() >= 1 ? eval_expr(bc->positional_args[0]).to_string() : "";
                log_line(prompt);
                return Value::make_str("");
            }
            if (bc->callee == "file") {
                std::string mode = bc->named_args.count("mode") ? eval_expr(bc->named_args["mode"]).to_string()
                                 : (bc->named_args.count("m") ? eval_expr(bc->named_args["m"]).to_string() : "read");
                std::string path = bc->named_args.count("path") ? eval_expr(bc->named_args["path"]).to_string()
                                 : (bc->named_args.count("p") ? eval_expr(bc->named_args["p"]).to_string() : "");
                if (mode == "read" || mode == "r") {
                    std::ifstream ifs(path, std::ios::binary);
                    if (!ifs.is_open()) throw SpadeErrorSignal{"File not found: " + path};
                    std::ostringstream ss;
                    ss << ifs.rdbuf();
                    return Value::make_str(ss.str());
                }
                if (mode == "write" || mode == "w") {
                    std::string data = bc->named_args.count("w") ? eval_expr(bc->named_args["w"]).to_string() : "";
                    std::ofstream ofs(path, std::ios::binary);
                    if (!ofs.is_open()) throw SpadeErrorSignal{"Cannot write file: " + path};
                    ofs << data;
                    return Value::make_bool(true);
                }
            }

            // Class instantiation
            auto cit = classes.find(bc->callee);
            if (cit != classes.end()) {
                ClassInstance inst;
                inst.class_name = cit->second->name;
                inst.methods = cit->second->methods;
                if (cit->second->loadout) {
                    invoke_func(cit->second->loadout, bc->positional_args, &inst);
                }
                std::string inst_key = bc->callee + "_instance";
                instances[inst_key] = inst;
                Value d = Value::make_dic();
                d.dic_val = inst.fields;
                return d;
            }

            // Custom function call
            auto fit = funcs.find(bc->callee);
            if (fit != funcs.end()) {
                return invoke_func(fit->second, bc->positional_args, nullptr);
            }

            return Value::make_null();
        }
        return Value::make_null();
    }

    Value invoke_func(const std::shared_ptr<FuncDefStmt>& fn, const std::vector<ExprPtr>& args, ClassInstance* self_inst) {
        std::map<std::string, VarSlot> saved_vars = vars;
        for (size_t i = 0; i < fn->params.size(); ++i) {
            if (fn->params[i] == "self" && self_inst) continue;
            Value arg_val = i < args.size() ? eval_expr(args[i]) : Value::make_null();
            vars[fn->params[i]] = VarSlot{arg_val, false, "private"};
        }

        Value ret = Value::make_null();
        try {
            if (fn->body) {
                for (const auto& s : fn->body->stmts) {
                    eval_stmt(s);
                }
            }
        } catch (const ReturnSignal& rs) {
            ret = rs.val;
        }

        if (self_inst) {
            for (const auto& [k, slot] : vars) {
                if (k != "self") self_inst->fields[k] = slot.val;
            }
        }

        vars = std::move(saved_vars);
        return ret;
    }

    void eval_stmt(const StmtPtr& s) {
        if (!s) return;

        if (auto blk = std::dynamic_pointer_cast<BlockStmt>(s)) {
            for (const auto& sub : blk->stmts) eval_stmt(sub);
            return;
        }
        if (auto vd = std::dynamic_pointer_cast<VarDeclStmt>(s)) {
            Value v = vd->init_expr ? eval_expr(vd->init_expr) : Value::make_null();
            if (vd->explicit_type.has_value()) {
                v = v.cast_to(*vd->explicit_type);
            }
            vars[vd->name] = VarSlot{v, vd->locked, vd->scope};
            if (vd->label.has_value()) {
                vars[*vd->label] = VarSlot{v, vd->locked, vd->scope};
            }
            return;
        }
        if (auto ls = std::dynamic_pointer_cast<LockStmt>(s)) {
            auto it = vars.find(ls->name);
            if (it != vars.end()) it->second.locked = true;
            return;
        }
        if (auto ifs = std::dynamic_pointer_cast<IfStmt>(s)) {
            for (const auto& br : ifs->branches) {
                if (!br.cond || eval_expr(br.cond).is_truthy()) {
                    if (br.body) {
                        for (const auto& sub : br.body->stmts) eval_stmt(sub);
                    }
                    break;
                }
            }
            return;
        }
        if (auto ws = std::dynamic_pointer_cast<WhileStmt>(s)) {
            int guard = 0;
            while (eval_expr(ws->cond).is_truthy() && guard++ < 100000) {
                try {
                    if (ws->body) {
                        for (const auto& sub : ws->body->stmts) eval_stmt(sub);
                    }
                } catch (const BreakSignal&) {
                    break;
                }
            }
            return;
        }
        if (auto ls = std::dynamic_pointer_cast<LoopStmt>(s)) {
            int64_t n = eval_expr(ls->count_expr).as_int();
            for (int64_t i = 0; i < n; ++i) {
                try {
                    if (ls->body) {
                        for (const auto& sub : ls->body->stmts) eval_stmt(sub);
                    }
                } catch (const BreakSignal&) {
                    break;
                }
            }
            return;
        }
        if (std::dynamic_pointer_cast<BreakStmt>(s)) {
            throw BreakSignal{};
        }
        if (auto rs = std::dynamic_pointer_cast<ReturnStmt>(s)) {
            Value v = rs->value_expr ? eval_expr(rs->value_expr) : Value::make_null();
            if (rs->cast_type.has_value()) v = v.cast_to(*rs->cast_type);
            throw ReturnSignal{v};
        }
        if (auto tc = std::dynamic_pointer_cast<TryCatchStmt>(s)) {
            try {
                if (tc->attempt_block) {
                    for (const auto& sub : tc->attempt_block->stmts) eval_stmt(sub);
                }
            } catch (const SpadeErrorSignal& err) {
                vars[tc->error_var] = VarSlot{Value::make_str(err.message), false, "private"};
                if (tc->handle_block) {
                    for (const auto& sub : tc->handle_block->stmts) eval_stmt(sub);
                }
            }
            return;
        }
        if (auto fn = std::dynamic_pointer_cast<FuncDefStmt>(s)) {
            funcs[fn->name] = fn;
            if (fn->label.has_value()) funcs[*fn->label] = fn;
            return;
        }
        if (auto cls = std::dynamic_pointer_cast<ClassDefStmt>(s)) {
            classes[cls->name] = cls;
            return;
        }
        if (auto ev = std::dynamic_pointer_cast<EventDefStmt>(s)) {
            if (ev->body) {
                events[ev->name] = ev->body;
            }
            return;
        }
        if (auto es = std::dynamic_pointer_cast<ExprStmt>(s)) {
            // Handle assignment like `x = 10` or `self.a = a`
            if (auto be = std::dynamic_pointer_cast<BinaryExpr>(es->expr)) {
                if (be->op == "=") {
                    Value rhs = eval_expr(be->right);
                    if (auto ve = std::dynamic_pointer_cast<VarExpr>(be->left)) {
                        auto it = vars.find(ve->name);
                        if (it != vars.end()) {
                            if (!it->second.locked) it->second.val = rhs;
                        } else {
                            vars[ve->name] = VarSlot{rhs, false, "public"};
                        }
                        return;
                    }
                    if (auto ma = std::dynamic_pointer_cast<MemberAccessExpr>(be->left)) {
                        if (auto tve = std::dynamic_pointer_cast<VarExpr>(ma->target)) {
                            auto iit = instances.find(tve->name);
                            if (iit != instances.end()) {
                                iit->second.fields[ma->member] = rhs;
                            }
                        }
                        return;
                    }
                }
            }
            eval_expr(es->expr);
        }
    }
};

Engine::Engine() : impl_(std::make_unique<Impl>()) {}
Engine::~Engine() = default;

EvalResult Engine::execute(const std::string& source) {
    EvalResult res;
    impl_->out_buf.str("");
    impl_->out_buf.clear();

    try {
        Lexer lx(source);
        auto toks = lx.tokenize();
        Parser ps(toks);
        auto stmts = ps.parse_program();

        for (const auto& s : stmts) {
            impl_->eval_stmt(s);
        }
        res.ok = true;
    } catch (const SpadeErrorSignal& err) {
        res.ok = false;
        res.error = err.message;
    } catch (const std::exception& ex) {
        res.ok = false;
        res.error = ex.what();
    }

    res.stdout_log = impl_->out_buf.str();
    return res;
}

EvalResult Engine::execute_file(const std::string& path) {
    std::ifstream ifs(path, std::ios::binary);
    if (!ifs.is_open()) {
        EvalResult res;
        res.ok = false;
        res.error = "Unable to open script file: " + path;
        return res;
    }
    std::ostringstream ss;
    ss << ifs.rdbuf();
    return execute(ss.str());
}

void Engine::set_variable(const std::string& name, const Value& val, bool locked, const std::string& scope) {
    impl_->vars[name] = VarSlot{val, locked, scope};
}

std::optional<Value> Engine::get_variable(const std::string& name) const {
    auto it = impl_->vars.find(name);
    if (it == impl_->vars.end()) return std::nullopt;
    return it->second.val;
}

bool Engine::trigger_event(const std::string& event_name) {
    auto it = impl_->events.find(event_name);
    if (it == impl_->events.end() || !it->second) return false;
    for (const auto& s : it->second->stmts) {
        impl_->eval_stmt(s);
    }
    return true;
}

std::string Engine::drain_output() {
    std::string s = impl_->out_buf.str();
    impl_->out_buf.str("");
    impl_->out_buf.clear();
    return s;
}

} // namespace spadescript
"""

    cmake = r"""cmake_minimum_required(VERSION 3.16)
project(spadescript LANGUAGES CXX)

set(CMAKE_CXX_STANDARD 17)
set(CMAKE_CXX_STANDARD_REQUIRED ON)
set(CMAKE_POSITION_INDEPENDENT_CODE ON)

add_library(spadescript STATIC
    spadescript.cpp
)

target_include_directories(spadescript PUBLIC
    ${CMAKE_CURRENT_SOURCE_DIR}
)
"""

    write_file(CORE_DIR / "spadescript.hpp", hpp)
    write_file(CORE_DIR / "spadescript.cpp", cpp)
    write_file(CORE_DIR / "CMakeLists.txt", cmake)


def generate_godot_extension():
    print("\n=== Generating Godot GDExtension ===")

    gd_hpp = r"""#pragma once

#include <godot_cpp/classes/ref_counted.hpp>
#include <godot_cpp/core/class_db.hpp>
#include <godot_cpp/variant/dictionary.hpp>
#include <godot_cpp/variant/string.hpp>
#include <godot_cpp/variant/variant.hpp>

#include "spadescript.hpp"

namespace godot {

class SpadeScriptRuntime : public RefCounted {
    GDCLASS(SpadeScriptRuntime, RefCounted)

private:
    spadescript::Engine engine_;
    String last_output_;
    String last_error_;

    static spadescript::Value variant_to_spade(const Variant& v);
    static Variant spade_to_variant(const spadescript::Value& v);

protected:
    static void _bind_methods();

public:
    SpadeScriptRuntime() = default;
    ~SpadeScriptRuntime() override = default;

    bool eval_code(const String& code);
    bool eval_file(const String& path);
    bool emit_spade_event(const String& event_name);

    void set_spade_var(const String& name, const Variant& value, bool locked = false);
    Variant get_spade_var(const String& name) const;

    String get_last_output() const { return last_output_; }
    String get_last_error() const { return last_error_; }
};

} // namespace godot
"""

    gd_cpp = r"""#include "spadescript_gdextension.hpp"

#include <godot_cpp/classes/file_access.hpp>
#include <godot_cpp/variant/array.hpp>
#include <godot_cpp/variant/utility_functions.hpp>

namespace godot {

void SpadeScriptRuntime::_bind_methods() {
    ClassDB::bind_method(D_METHOD("eval_code", "code"), &SpadeScriptRuntime::eval_code);
    ClassDB::bind_method(D_METHOD("eval_file", "path"), &SpadeScriptRuntime::eval_file);
    ClassDB::bind_method(D_METHOD("emit_spade_event", "event_name"), &SpadeScriptRuntime::emit_spade_event);
    ClassDB::bind_method(D_METHOD("set_spade_var", "name", "value", "locked"), &SpadeScriptRuntime::set_spade_var, DEFVAL(false));
    ClassDB::bind_method(D_METHOD("get_spade_var", "name"), &SpadeScriptRuntime::get_spade_var);
    ClassDB::bind_method(D_METHOD("get_last_output"), &SpadeScriptRuntime::get_last_output);
    ClassDB::bind_method(D_METHOD("get_last_error"), &SpadeScriptRuntime::get_last_error);

    ADD_SIGNAL(MethodInfo("script_output", PropertyInfo(Variant::STRING, "text")));
    ADD_SIGNAL(MethodInfo("script_error", PropertyInfo(Variant::STRING, "message")));
}

spadescript::Value SpadeScriptRuntime::variant_to_spade(const Variant& v) {
    switch (v.get_type()) {
        case Variant::NIL:
            return spadescript::Value::make_null();
        case Variant::BOOL:
            return spadescript::Value::make_bool(static_cast<bool>(v));
        case Variant::INT:
            return spadescript::Value::make_int(static_cast<int64_t>(v));
        case Variant::FLOAT:
            return spadescript::Value::make_float(static_cast<double>(v));
        case Variant::STRING: {
            String s = v;
            return spadescript::Value::make_str(std::string(s.utf8().get_data()));
        }
        case Variant::ARRAY: {
            Array arr = v;
            std::vector<spadescript::Value> out;
            out.reserve(arr.size());
            for (int i = 0; i < arr.size(); ++i) {
                out.push_back(variant_to_spade(arr[i]));
            }
            return spadescript::Value::make_list(std::move(out));
        }
        case Variant::DICTIONARY: {
            Dictionary dict = v;
            std::map<std::string, spadescript::Value> out;
            Array keys = dict.keys();
            for (int i = 0; i < keys.size(); ++i) {
                String ks = keys[i];
                out[std::string(ks.utf8().get_data())] = variant_to_spade(dict[keys[i]]);
            }
            return spadescript::Value::make_dic(std::move(out));
        }
        default: {
            String s = v.stringify();
            return spadescript::Value::make_str(std::string(s.utf8().get_data()));
        }
    }
}

Variant SpadeScriptRuntime::spade_to_variant(const spadescript::Value& v) {
    switch (v.type) {
        case spadescript::ValueType::Null:
            return Variant();
        case spadescript::ValueType::Bool:
            return v.bool_val;
        case spadescript::ValueType::Int:
            return v.int_val;
        case spadescript::ValueType::Float:
            return v.float_val;
        case spadescript::ValueType::Str:
            return String::utf8(v.str_val.c_str());
        case spadescript::ValueType::List: {
            Array arr;
            for (const auto& item : v.list_val) {
                arr.append(spade_to_variant(item));
            }
            return arr;
        }
        case spadescript::ValueType::Dic: {
            Dictionary dict;
            for (const auto& [k, val] : v.dic_val) {
                dict[String::utf8(k.c_str())] = spade_to_variant(val);
            }
            return dict;
        }
        case spadescript::ValueType::Raw: {
            PackedByteArray pba;
            for (uint8_t b : v.raw_val) pba.append(b);
            return pba;
        }
    }
    return Variant();
}

bool SpadeScriptRuntime::eval_code(const String& code) {
    std::string src(code.utf8().get_data());
    spadescript::EvalResult res = engine_.execute(src);
    last_output_ = String::utf8(res.stdout_log.c_str());
    if (!last_output_.is_empty()) {
        UtilityFunctions::print(last_output_);
        emit_signal("script_output", last_output_);
    }
    if (!res.ok) {
        last_error_ = String::utf8(res.error.c_str());
        UtilityFunctions::printerr("SpadeScript error: ", last_error_);
        emit_signal("script_error", last_error_);
        return false;
    }
    last_error_ = "";
    return true;
}

bool SpadeScriptRuntime::eval_file(const String& path) {
    Ref<FileAccess> f = FileAccess::open(path, FileAccess::READ);
    if (f.is_null()) {
        last_error_ = "Failed to open SpadeScript file: " + path;
        emit_signal("script_error", last_error_);
        return false;
    }
    return eval_code(f->get_as_text());
}

bool SpadeScriptRuntime::emit_spade_event(const String& event_name) {
    std::string name(event_name.utf8().get_data());
    bool ok = engine_.trigger_event(name);
    String out = String::utf8(engine_.drain_output().c_str());
    if (!out.is_empty()) {
        last_output_ = out;
        UtilityFunctions::print(out);
        emit_signal("script_output", out);
    }
    return ok;
}

void SpadeScriptRuntime::set_spade_var(const String& name, const Variant& value, bool locked) {
    std::string k(name.utf8().get_data());
    engine_.set_variable(k, variant_to_spade(value), locked, "public");
}

Variant SpadeScriptRuntime::get_spade_var(const String& name) const {
    std::string k(name.utf8().get_data());
    auto opt = engine_.get_variable(k);
    if (!opt.has_value()) return Variant();
    return spade_to_variant(*opt);
}

} // namespace godot
"""

    reg_cpp = r"""#include <gdextension_interface.h>
#include <godot_cpp/core/class_db.hpp>
#include <godot_cpp/core/defs.hpp>
#include <godot_cpp/godot.hpp>

#include "spadescript_gdextension.hpp"

using namespace godot;

void initialize_spadescript_module(ModuleInitializationLevel p_level) {
    if (p_level != MODULE_INITIALIZATION_LEVEL_SCENE) {
        return;
    }
    ClassDB::register_class<SpadeScriptRuntime>();
}

void uninitialize_spadescript_module(ModuleInitializationLevel p_level) {
    if (p_level != MODULE_INITIALIZATION_LEVEL_SCENE) {
        return;
    }
}

extern "C" {
GDExtensionBool GDE_EXPORT spadescript_library_init(
    GDExtensionInterfaceGetProcAddress p_get_proc_address,
    const GDExtensionClassLibraryPtr p_library,
    GDExtensionInitialization *r_initialization
) {
    godot::GDExtensionBinding::InitObject init_obj(p_get_proc_address, p_library, r_initialization);
    init_obj.register_initializer(initialize_spadescript_module);
    init_obj.register_terminator(uninitialize_spadescript_module);
    init_obj.set_minimum_library_initialization_level(MODULE_INITIALIZATION_LEVEL_SCENE);
    return init_obj.init();
}
}
"""

    sconstruct = r"""import os
import sys

env = SConscript("../third_party/godot-cpp/SConstruct")

env.Append(CXXFLAGS=["-std=c++17"])
env.Append(CPPPATH=["src", "../libspadescript"])

# Compile libspadescript sources directly into the shared library
core_sources = Glob("../libspadescript/*.cpp")
gd_sources = Glob("src/*.cpp")

library = env.SharedLibrary(
    "bin/libspadescript_godot{suffix}".format(suffix=env["SHLIBSUFFIX"]),
    source=core_sources + gd_sources,
)

Default(library)
"""

    gdextension_cfg = r"""[configuration]
entry_symbol = "spadescript_library_init"
compatibility_minimum = "4.2"

[libraries]
linux.debug.x86_64 = "res://addons/spadescript/bin/libspadescript_godot.linux.template_debug.x86_64.so"
linux.release.x86_64 = "res://addons/spadescript/bin/libspadescript_godot.linux.template_release.x86_64.so"
windows.debug.x86_64 = "res://addons/spadescript/bin/libspadescript_godot.windows.template_debug.x86_64.dll"
windows.release.x86_64 = "res://addons/spadescript/bin/libspadescript_godot.windows.template_release.x86_64.dll"
macos.debug = "res://addons/spadescript/bin/libspadescript_godot.macos.template_debug.framework"
macos.release = "res://addons/spadescript/bin/libspadescript_godot.macos.template_release.framework"
"""

    sample_ss = r"""// Sample SpadeScript executed from Godot
var greeting = ["Hello from SpadeScript!"];
lock var locked_val = [42];

attempt {
    write[greeting + " locked=" + cast[locked_val, str]];
    write[f"Random roll: f(<random[1, 20]>)"];
} handle[err] {
    write[f"Error: f(err)"];
};
"""

    write_file(GD_DIR / "src" / "spadescript_gdextension.hpp", gd_hpp)
    write_file(GD_DIR / "src" / "spadescript_gdextension.cpp", gd_cpp)
    write_file(GD_DIR / "src" / "register_types.cpp", reg_cpp)
    write_file(GD_DIR / "SConstruct", sconstruct)
    write_file(GD_DIR / "spadescript.gdextension", gdextension_cfg)
    write_file(ROOT / "examples" / "godot_demo.ss", sample_ss)


def build_core_library():
    print("\n=== Building libspadescript ===")
    if not shutil.which("cmake"):
        print("[warn] cmake not found yet; skipping core build for now.")
        return

    build_dir = CORE_DIR / "build"
    run_cmd(["cmake", "-S", str(CORE_DIR), "-B", str(build_dir)], check=False)
    run_cmd(["cmake", "--build", str(build_dir), "--config", "Release"], check=False)


def main():
    install_cpp_tools()
    download_godot_cpp(branch="4.3")
    generate_libspadescript()
    generate_godot_extension()
    build_core_library()
    print(f"\nDone. Project generated at: {ROOT}")
    print("To build the GDExtension shared library after godot-cpp is ready:")
    print(f"  cd {GD_DIR} && scons")


if __name__ == "__main__":
    main()
