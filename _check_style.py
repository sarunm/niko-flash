import json
data = json.load(open('data/n3/13-animals.json'))
for i, e in enumerate(data[:2]):
    print(f"--- 13-animals {e['id']} ---")
    for layer in ['word', 'phrase', 'simpleSentence', 'contextSentence']:
        k = e['hamburger'][layer]['kana']
        print(f"  {layer}: {k}")
    for j, ex in enumerate(e['examples']):
        print(f"  example[{j}]: {ex['kana']}")

import os
for f in ['data/n3/131-nature4.json', 'data/n3/132-nature5.json']:
    if os.path.exists(f):
        data = json.load(open(f))
        e = data[0]
        print(f"--- {f} {e['id']} ---")
        for layer in ['word', 'phrase', 'simpleSentence', 'contextSentence']:
            k = e['hamburger'][layer]['kana']
            print(f"  {layer}: {k}")
        print(f"  example[0]: {e['examples'][0]['kana']}")
