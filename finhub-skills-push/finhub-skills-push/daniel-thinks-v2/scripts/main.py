#!/usr/bin/env python3
"""daniel-thinks-v3 — validation."""
import json, os, sys

def validate(skill_dir):
    errors, warnings = [], []
    skill_md = os.path.join(skill_dir, "SKILL.md")
    
    if not os.path.exists(skill_md):
        errors.append("SKILL.md not found")
        return {"errors": errors, "warnings": warnings}
    
    with open(skill_md) as f:
        content = f.read()
    
    # Required sections
    for section in ["Prime Directive", "Bias Engine", "Output Standards", "Anti-Pattern", "IRON RULE", "Error Handling", "Mode Routing", "Domain", "Combination", "Cross-Skill"]:
        if section.lower() not in content.lower():
            errors.append(f"Missing section: {section}")
    
    # 39 framework coverage
    for fw in ["TRIZ", "Theory of Constraints", "Cynefin", "Jobs to Be Done", "Effectuation", "Kepner-Tregoe", "Scientific Method", "Leverage Points", "Via Negativa"]:
        if fw not in content:
            errors.append(f"Missing extended framework: {fw}")
    
    # Calibration references
    for cal in ["finhub-build-discipline", "finhub-deep-research", "mercury-crm-assistant"]:
        if cal not in content:
            errors.append(f"Missing calibration: {cal}")
    
    # Version check
    if "3.0.0" not in content:
        warnings.append("Version not bumped to 3.0.0")
    
    # Genius-tier structure
    for d in ["templates", "examples", "references", "memory", "scripts"]:
        if not os.path.isdir(os.path.join(skill_dir, d)):
            errors.append(f"Missing directory: {d}/")
    
    for f in ["templates/output.md", "templates/error-report.md", "examples/example-input.md", "examples/example-output.md"]:
        if not os.path.exists(os.path.join(skill_dir, f)):
            errors.append(f"Missing file: {f}")
    
    # Extended frameworks reference
    ext = os.path.join(skill_dir, "references/extended-frameworks.md")
    if not os.path.exists(ext):
        errors.append("Missing references/extended-frameworks.md")
    
    lines = content.count('\n')
    if lines > 500:
        warnings.append(f"SKILL.md is {lines} lines (limit 500)")
    
    return {"errors": errors, "warnings": warnings, "line_count": lines}

if __name__ == "__main__":
    d = sys.argv[1] if len(sys.argv) > 1 else "."
    r = validate(d)
    print(json.dumps(r, indent=2))
    sys.exit(1 if r["errors"] else 0)
