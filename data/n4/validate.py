import json

data = json.load(open('data/n4/142-final8.json'))
print(f'Valid JSON: {len(data["words"])} words')
for w in data['words']:
    print(f"  {w['id']}: {w['kana']} ({w['meaningTh']})")
