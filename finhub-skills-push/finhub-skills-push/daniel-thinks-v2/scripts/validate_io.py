#!/usr/bin/env python3
"""Genius-tier IO validator for daniel-thinks-v3."""
import json, os, sys

def validate_io(skill_dir):
    checks = []
    
    # Output template fields
    output_tmpl = os.path.join(skill_dir, "templates/output.md")
    if os.path.exists(output_tmpl):
        with open(output_tmpl) as f:
            c = f.read()
        for field in ["Mode", "Position", "Reasoning", "Counterargument", "Recommended Action", "Confidence"]:
            checks.append({"check": f"Output has '{field}'", "pass": field in c})
    
    # Examples non-empty
    for ex in ["examples/example-input.md", "examples/example-output.md"]:
        p = os.path.join(skill_dir, ex)
        checks.append({"check": f"{ex} exists+non-empty", "pass": os.path.exists(p) and os.path.getsize(p) > 100})
    
    # Extended frameworks coverage
    ext = os.path.join(skill_dir, "references/extended-frameworks.md")
    if os.path.exists(ext):
        with open(ext) as f:
            c = f.read()
        for fw in ["TRIZ", "Theory of Constraints", "Cynefin", "Jobs to Be Done", "Effectuation", "Kepner-Tregoe", "Scientific Method", "Leverage Points", "Via Negativa"]:
            checks.append({"check": f"Extended has '{fw}'", "pass": fw in c})
    
    passed = sum(1 for c in checks if c["pass"])
    print(json.dumps({"passed": passed, "total": len(checks)}, indent=2))
    return 0 if passed == len(checks) else 1

if __name__ == "__main__":
    sys.exit(validate_io(sys.argv[1] if len(sys.argv) > 1 else "."))
