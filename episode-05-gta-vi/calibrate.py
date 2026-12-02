import json

with open(r"F:\Konten Youtube\AI VIDEO\3\episode-05-gta-vi\words.json", "r", encoding="utf-8") as f:
    words = json.load(f)

cleaned = []
i = 0
while i < len(words):
    w = words[i]
    if i + 1 < len(words) and words[i+1]["word"] == "-pura":
        w["word"] = "pura-pura"
        w["end"] = words[i+1]["end"]
        cleaned.append(w)
        i += 2
        continue
    # Fix specific ASR misrecognitions
    word_str = w["word"]
    if word_str.lower().startswith("deh"):
        w["word"] = "dek,"
    elif word_str.lower() == "nama":
        w["word"] = "mama"
    elif word_str.lower() == "diruangan":
        w["word"] = "di ruangan"
    cleaned.append(w)
    i += 1

split_cleaned = []
for item in cleaned:
    parts = item["word"].split()
    if len(parts) > 1:
        dt = (item["end"] - item["start"]) / len(parts)
        for idx, p in enumerate(parts):
            split_cleaned.append({
                "start": round(item["start"] + idx * dt, 3),
                "end": round(item["start"] + (idx + 1) * dt, 3),
                "word": p
            })
    else:
        split_cleaned.append(item)

with open(r"F:\Konten Youtube\AI VIDEO\3\episode-05-gta-vi\words_calibrated.json", "w", encoding="utf-8") as f:
    json.dump(split_cleaned, f, indent=2, ensure_ascii=False)

print(f"Calibrated {len(split_cleaned)} words saved.")
