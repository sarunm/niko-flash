import json

# Fix three issues in 131-nature4.json
with open('data/n3/131-nature4.json', 'r', encoding='utf-8') as f:
    content = f.read()

fixes = [
    ('おおくはおおい', 'りょうはおおい'),
    ('かいごかつどう', 'ほごかつどう'),
    ('destruction / destruction', 'destruction'),
]

for old, new in fixes:
    if old in content:
        content = content.replace(old, new)
        print(f'Fixed: {old} -> {new}')
    else:
        print(f'NOT FOUND: {old}')

with open('data/n3/131-nature4.json', 'w', encoding='utf-8') as f:
    f.write(content)

with open('data/n3/131-nature4.json', 'r', encoding='utf-8') as f:
    d = json.load(f)
print(f'Valid JSON. {len(d)} entries.')
