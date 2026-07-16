import json

with open('/Users/nick/2_SideProjects/niko-flash/data/n3/171-places3.json') as f:
    data = json.load(f)

print(f'{len(data)} entries')
for i, e in enumerate(data, 1):
    issues = []
    if not e.get('romaji'):
        issues.append('empty romaji')
    if not e.get('wordEn'):
        issues.append('empty wordEn')
    if not e.get('meaningTh'):
        issues.append('empty meaningTh')
    issue_str = f"ISSUES: {', '.join(issues)}" if issues else "OK"
    print(f'{i}. {e["id"]} | {e["kanji"]} | {e["kana"]} | {issue_str}')

print('\nValidation complete')
