import json
import os

mapped_path = "sampling_-pred-major-voting-sqls_CLEANED.json"

with open(mapped_path, "r") as f:
    data = json.load(f)

question_ids = list(data.keys())

qid_map = {}

for i, quid in enumerate(question_ids):
    qid_map[quid] = str(i)

data = []
with open("spider2-lite.jsonl", "r") as f:
    for line in f:
        data.append(json.loads(line))
    
    for item in data:
        item["instance_id"] = qid_map[item["instance_id"]]


with open("spider2-lite.jsonl", "w") as f:
    for item in data:
        f.write(json.dumps(item) + "\n")

