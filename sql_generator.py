import json
import os

json_path = "sampling_-pred-major-voting-sqls_CLEANED.json"
output_dir = "omni_32b_sampling"

os.makedirs(output_dir, exist_ok = True)

with open(json_path, "r") as f:
    data = json.load(f)

for key in data.keys():
    
    output_path = os.path.join(output_dir, f"{key}.sql")
    with open(output_path, "w") as f:
        f.write(data[key])
