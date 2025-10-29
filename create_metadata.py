import os
import pandas as pd

images_path = "256"
kanji_csv_path = "kanji_data_inSingleQuotes.csv"
output_csv_path = "metadata.csv"

kanji_df = pd.read_csv(kanji_csv_path)

kanji_dict = dict(zip(kanji_df["kanji_code"], kanji_df["english_meaning"]))

metadata = []

for filename in os.listdir(images_path):
    if filename.lower().endswith((".png", ".jpg", ".jpeg", ".webp")):
        kanji_code = os.path.splitext(filename)[0]
        meaning = kanji_dict.get(kanji_code)
        print(kanji_code)
        if meaning:
            quoted_meaning = f"'Kanji for {meaning}'"
            metadata.append({"file_name": filename, "prompt": quoted_meaning})
        else:
            print(f"[WARN] No meaning found for: {kanji_code}")

metadata_df = pd.DataFrame(metadata)
metadata_df.to_csv(output_csv_path, index=False)

print(f"Metadata CSV saved to: {output_csv_path}")
