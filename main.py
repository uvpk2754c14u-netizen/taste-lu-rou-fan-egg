import os

# ENTRY is the 198-character draft (contest limit: 200), pending user approval.
ENTRY = "Grandma's lu rou fan: fry shallots till they smell like Sunday, simmer pork belly with cola till it melts glossy over steaming rice — she hides a whole egg in mine and swears it fell in by accident."

output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(output_dir, exist_ok=True)
entry_path = os.path.join(output_dir, "entry.txt")
with open(entry_path, "w", encoding="utf-8") as f:
    f.write(ENTRY + "\n")
os.chmod(entry_path, 0o644)  # readable by the grader
print(ENTRY)
