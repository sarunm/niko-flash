import json
with open('data/n3/18-family.json', 'r') as f:
    data = json.load(f)
print(f'Valid JSON: {len(data)} entries')
for i, e in enumerate(data):
    print(f'  {i+1}. {e["id"]} - {e["kanji"]} ({e["kana"]}) - {e["meaningTh"]}')
