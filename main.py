import os
parts = []
parts.append("I wore jeans to the bins at 8:12, ")
parts.append("met three neighbours, ")
parts.append("and used up my entire personality ")
parts.append("before breakfast.")
entry = "".join(parts)
out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
os.makedirs(out, exist_ok=True)
with open(os.path.join(out, "entry.txt"), "w") as f:
    f.write(entry)
print(entry)
