import os

import pandas as pd
import json

# prefix = "kanji_training_data_256_min_5"
prefix = ""
input_csv = os.path.join(prefix, "metadata.csv")
output_jsonl = os.path.join(prefix, "metadata.jsonl")

df = pd.read_csv(input_csv)

with open(output_jsonl, "w", encoding="utf-8") as f:
    for _, row in df.iterrows():
        json_line = {
            "file_name": row["file_name"],
            "prompt": row["prompt"][1:-1]
        }
        f.write(json.dumps(json_line, ensure_ascii=False) + "\n")

print(f"JSONL saved to: {output_jsonl}")
