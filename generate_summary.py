# summary/generate_summary.py - 

import os, json

project_name = os.getenv("PROJECT_NAME", "projectx")
summary = {"project": project_name, "tools": []}

for root, dirs, files in os.walk("tools-reports"):
    for f in files:
        if f.endswith(".json"):
            with open(os.path.join(root, f)) as j:
                try:
                    summary["tools"].append(json.load(j))
                except Exception:
                    summary["tools"].append({"file": f, "error": "invalid json"})

with open("summary/tools-summary.json", "w") as out:
    json.dump(summary, out, indent=2)

print(f"[+] Summary generated for {project_name} at summary/tools-summary.json")

