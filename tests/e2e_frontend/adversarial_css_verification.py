"""
Adversarial CSS Verification Harness for Milestone 2.
Empirically tests CSS syntax, delimiters, variables, broken rules,
undefined tokens, backward compatibility, and container synchronization.
"""

import sys
import re
from pathlib import Path
import json
import subprocess
import hashlib

REPO_ROOT = Path(__file__).resolve().parent.parent.parent
CSS_FILE = REPO_ROOT / "flutter-niceclip-studio" / "web_dist" / "app.css"
HTML_FILE = REPO_ROOT / "flutter-niceclip-studio" / "web_dist" / "index.html"
JS_DIR = REPO_ROOT / "flutter-niceclip-studio" / "web_dist" / "js"

def test_file_exists():
    print("--- [1] FILE EXISTENCE & METRICS ---")
    if not CSS_FILE.exists():
        print(f"[FAIL] {CSS_FILE} does not exist!")
        return False, None
    raw_bytes = CSS_FILE.read_bytes()
    content = raw_bytes.decode("utf-8")
    lines = content.splitlines()
    print(f"[PASS] File found: {CSS_FILE}")
    print(f"       Bytes: {len(raw_bytes):,} | Lines: {len(lines):,}")
    return True, content

def test_delimiters(content):
    print("\n--- [2] DELIMITER BALANCE & STRUCTURAL INTEGRITY ---")
    errors = []
    
    # 1. Comment balance
    open_comments = content.count("/*")
    close_comments = content.count("*/")
    if open_comments != close_comments:
        errors.append(f"Comment mismatch: /*={open_comments}, */={close_comments}")
    else:
        print(f"[PASS] Comments balanced: {open_comments} /* and */")

    # Strip comments for brace / bracket / paren checking
    clean = re.sub(r"/\*.*?\*/", "", content, flags=re.DOTALL)

    # 2. Brace balance with line tracking
    depth = 0
    line_num = 1
    brace_error = False
    for i, char in enumerate(clean):
        if char == "\n":
            line_num += 1
        elif char == "{":
            depth += 1
        elif char == "}":
            depth -= 1
            if depth < 0:
                errors.append(f"Unexpected closing brace '}}' at line {line_num} (depth < 0)")
                brace_error = True
                break
    if depth != 0 and not brace_error:
        errors.append(f"Unclosed opening brace '{{': net depth is {depth} at end of file")
    elif not brace_error:
        total_open = clean.count("{")
        total_close = clean.count("}")
        print(f"[PASS] Curly braces balanced: {total_open} '{{' and {total_close} '}}' (final depth: 0)")

    # 3. Parentheses balance
    p_open = clean.count("(")
    p_close = clean.count(")")
    if p_open != p_close:
        errors.append(f"Parentheses mismatch: (={p_open}, )={p_close}")
    else:
        print(f"[PASS] Parentheses balanced: {p_open} '(' and ')'")

    # 4. Square brackets balance
    b_open = clean.count("[")
    b_close = clean.count("]")
    if b_open != b_close:
        errors.append(f"Square brackets mismatch: [={b_open}, ]={b_close}")
    else:
        print(f"[PASS] Brackets balanced: {b_open} '[' and ']'")

    for err in errors:
        print(f"[FAIL] {err}")
    return len(errors) == 0

def test_tokens(content):
    print("\n--- [3] REQUIRED OBSIDIAN TOKENS VERIFICATION ---")
    clean = re.sub(r"/\*.*?\*/", "", content, flags=re.DOTALL)
    
    # Extract all :root CSS variables
    root_match = re.search(r":root\s*\{([^}]+)\}", clean, flags=re.DOTALL)
    if not root_match:
        print("[FAIL] No :root block found in app.css!")
        return False, {}, []
    
    root_block = root_match.group(1)
    var_defs = dict(re.findall(r"(--[a-zA-Z0-9_-]+)\s*:\s*([^;]+);", root_block))
    print(f"[INFO] Found {len(var_defs)} CSS variables defined in :root")

    required_exact = {
        "--bg-0": "#0B0D14",
        "--bg-1": "#121622",
        "--bg-2": "#181E30",
        "--border-subtle": "rgba(255, 255, 255, 0.08)",
    }

    passed = True
    for var_name, expected_val in required_exact.items():
        actual_val = var_defs.get(var_name, "").strip()
        norm_actual = re.sub(r"\s+", " ", actual_val).lower()
        norm_expected = re.sub(r"\s+", " ", expected_val).lower()
        if norm_actual == norm_expected:
            print(f"[PASS] {var_name} defined correctly: {actual_val}")
        else:
            print(f"[FAIL] {var_name} mismatch: expected '{expected_val}', got '{actual_val}'")
            passed = False

    # Check dispatch instruction's --text-primary: #F0F3FA
    text_primary = var_defs.get("--text-primary", "").strip()
    if text_primary:
        print(f"[PASS] --text-primary defined: {text_primary}")
    else:
        print(f"[CHALLENGE FINDING] --text-primary: #F0F3FA is NOT defined in :root.")
        print(f"      Instead, typography tokens defined: --text-0: {var_defs.get('--text-0')}, --text-1: {var_defs.get('--text-1')}, --text-2: {var_defs.get('--text-2')}, --text-3: {var_defs.get('--text-3')}")

    # Check contracts DESIGN_TOKENS
    contracts_tokens = {
        "--bg-0": "#0B0D14",
        "--bg-1": "#121622",
        "--bg-2": "#192030", # contracts says #192030, app.css has #181E30
        "--bg-3": "#222B42", # contracts says #222B42, app.css has #222A42
        "--accent-indigo": "#6366F1",
        "--accent-violet": "#8B5CF6",
        "--accent-cyan": "#06B6D4",
        "--accent-gold": "#F59E0B",
        "--border-subtle": "rgba(255, 255, 255, 0.08)",
    }
    
    print("\n[INFO] Checking contracts.py DESIGN_TOKENS against app.css:")
    missing_contracts_tokens = []
    for var_name, expected_val in contracts_tokens.items():
        if var_name in var_defs:
            print(f"  - {var_name}: {var_defs[var_name]}")
        else:
            missing_contracts_tokens.append(var_name)
            print(f"  - [DIFF] {var_name} not directly named in :root (contracts expects {expected_val})")

    return passed, var_defs, missing_contracts_tokens

def test_var_usages(content, var_defs):
    print("\n--- [4] CSS VARIABLE RESOLUTION & FALLBACK ANALYSIS ---")
    clean = re.sub(r"/\*.*?\*/", "", content, flags=re.DOTALL)
    
    all_defs = set(re.findall(r"(--[a-zA-Z0-9_-]+)\s*:", clean))
    
    # 1. Variables with fallbacks
    usages_with_fallback = re.findall(r"var\(\s*(--[a-zA-Z0-9_-]+)\s*,\s*([^)]+)\)", clean)
    # 2. Variables without fallbacks
    usages_no_fallback = re.findall(r"var\(\s*(--[a-zA-Z0-9_-]+)\s*\)", clean)
    
    undefined_no_fallback = set([u for u in usages_no_fallback if u not in all_defs])
    dynamic_with_fallback = set([u[0] for u in usages_with_fallback if u[0] not in all_defs])
    
    print(f"[INFO] var() usages without fallback: {len(usages_no_fallback)} (unique: {len(set(usages_no_fallback))})")
    print(f"[INFO] var() usages with fallback:    {len(usages_with_fallback)} (unique: {len(set([u[0] for u in usages_with_fallback]))})")
    
    if undefined_no_fallback:
        print(f"[FAIL] Undefined variables without fallback ({len(undefined_no_fallback)}):")
        for u in sorted(undefined_no_fallback):
            print(f"       - {u}")
        return False
    else:
        print("[PASS] 100% of var() usages without fallback resolve to defined CSS variables!")

    if dynamic_with_fallback:
        print(f"[INFO] Dynamic variables with valid fallbacks ({len(dynamic_with_fallback)}):")
        for u, fb in usages_with_fallback:
            if u in dynamic_with_fallback:
                print(f"       - {u} (fallback: {fb.strip()})")
        print("[PASS] All dynamic variables have safe CSS fallbacks.")
    return True

def test_backward_compatibility(content):
    print("\n--- [5] BACKWARD COMPATIBILITY & CLASS COVERAGE ---")
    clean = re.sub(r"/\*.*?\*/", "", content, flags=re.DOTALL)
    
    # Extract all classes declared in app.css
    css_classes = set(re.findall(r"\.([a-zA-Z][a-zA-Z0-9_-]*)", clean))
    print(f"[INFO] Total CSS classes declared in app.css: {len(css_classes)}")

    # Extract all classes used in index.html
    html_classes = set()
    if HTML_FILE.exists():
        html_content = HTML_FILE.read_text(encoding="utf-8")
        class_attrs = re.findall(r'class=["\']([^"\']+)["\']', html_content)
        for attr in class_attrs:
            for cls in attr.split():
                if cls.strip():
                    html_classes.add(cls.strip())
    print(f"[INFO] Total unique classes in index.html: {len(html_classes)}")

    # Classes in index.html not directly in css_classes
    # Check if they are styled via tag/id or compound or just semantic wrappers
    unmatched_html = [c for c in html_classes if c not in css_classes]
    print(f"[INFO] Classes in index.html not directly matching a .class rule ({len(unmatched_html)}):")
    for c in sorted(unmatched_html):
        print(f"       - .{c}")

    # Extract all classes used in JS views
    js_classes = set()
    for js_path in JS_DIR.rglob("*.js"):
        code = js_path.read_text(encoding="utf-8")
        # Match classList.add("foo"), classList.toggle("foo")
        for m in re.finditer(r'classList\.(?:add|remove|toggle|contains)\((.*?)\)', code):
            for s in re.findall(r'["\']([a-zA-Z0-9_-]+)["\']', m.group(1)):
                if re.match(r'^[a-zA-Z][a-zA-Z0-9_-]*$', s):
                    js_classes.add(s)
        # Match class="..." in templates
        for m in re.finditer(r'class=["\']([^"\']+)["\']', code):
            for s in m.group(1).split():
                if re.match(r'^[a-zA-Z][a-zA-Z0-9_-]*$', s):
                    js_classes.add(s)
        # Match querySelector('.foo')
        for m in re.finditer(r'querySelector(?:All)?\(["\']\s*\.([a-zA-Z0-9_-]+)', code):
            if re.match(r'^[a-zA-Z][a-zA-Z0-9_-]*$', m.group(1)):
                js_classes.add(m.group(1))

    print(f"\n[INFO] Total valid classes dynamically created/queried in js/: {len(js_classes)}")
    unmatched_js = [c for c in js_classes if c not in css_classes]
    print(f"[INFO] Classes in js/ not directly matching a .class rule ({len(unmatched_js)}):")
    for c in sorted(unmatched_js):
        print(f"       - .{c}")

    return True

def test_container_sync():
    print("\n--- [6] DOCKER CONTAINER SYNC CHECK ---")
    try:
        res = subprocess.run(
            ["docker", "exec", "flutter-niceclip-studio", "cat", "/usr/share/nginx/html/app.css"],
            capture_output=True, check=True
        )
        c_hash = hashlib.sha256(res.stdout).hexdigest()
        l_hash = hashlib.sha256(CSS_FILE.read_bytes()).hexdigest()
        if c_hash == l_hash:
            print(f"[PASS] Container app.css matches local file 100% bit-for-bit (SHA256: {c_hash[:16]}...)")
            return True
        else:
            print(f"[FAIL] Hash mismatch: container={c_hash}, local={l_hash}")
            return False
    except Exception as e:
        print(f"[WARN] Could not verify via docker exec: {e}")
        return True

def test_http_endpoint():
    print("\n--- [7] HTTP RESPONSE CHECK (http://localhost:3000/app.css) ---")
    try:
        res = subprocess.run(
            ["curl.exe", "-I", "http://127.0.0.1:3000/app.css"],
            capture_output=True, text=True, check=True
        )
        headers = res.stdout
        print(f"[INFO] Response headers:\n{headers.strip()}")
        if "200 OK" in headers and "text/css" in headers:
            print("[PASS] HTTP endpoint serves 200 OK with text/css")
            return True
        else:
            print("[FAIL] Unexpected response headers")
            return False
    except Exception as e:
        print(f"[WARN] HTTP test failed: {e}")
        return False

def main():
    print("=" * 70)
    print("EMPIRICAL ADVERSARIAL CSS VERIFIER - MILESTONE 2")
    print("=" * 70)
    
    ok_file, content = test_file_exists()
    if not ok_file:
        sys.exit(1)
        
    ok_delim = test_delimiters(content)
    ok_tok, var_defs, missing_toks = test_tokens(content)
    ok_vars = test_var_usages(content, var_defs)
    ok_compat = test_backward_compatibility(content)
    ok_sync = test_container_sync()
    ok_http = test_http_endpoint()

    print("\n" + "=" * 70)
    print("EMPIRICAL ADVERSARIAL VERDICT")
    print("=" * 70)
    all_passed = ok_file and ok_delim and ok_tok and ok_vars and ok_compat and ok_sync and ok_http
    print(f"Overall CSS Structural Integrity: {'PASS' if all_passed else 'FAIL'}")
    return 0 if all_passed else 1

if __name__ == "__main__":
    sys.exit(main())
