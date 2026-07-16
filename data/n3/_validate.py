import json
with open('/Users/nick/2_SideProjects/niko-flash/data/n3/103-expressions11.json') as f:
    data = json.load(f)
print(f'Valid JSON - {len(data)} entries')
for i, e in enumerate(data, 1):
    print(f'{i}. {e["id"]} | {e["kana"]} | {e["meaningTh"][:40]}')
