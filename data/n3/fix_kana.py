import json

with open('81-abstract3.json', 'r') as f:
    data = json.load(f)

# Fix 技術 entry: はばす should be しんぽ
data[12]['hamburger']['contextSentence']['kana'] = 'ぎじゅつのしんぽのはやいです。'
data[12]['examples'][1]['kana'] = 'ぎじゅつのしんぽのはやいです。'

# Fix 知識 entry: じんじん should be じかん (時間)
data[10]['hamburger']['simpleSentence']['kana'] = 'にほんごのちしきをふかめるにはじかんがかかります。'
data[10]['examples'][0]['kana'] = 'にほんごのちしきをふかめるにはじかんがかかります。'

with open('81-abstract3.json', 'w') as f:
    json.dump(data, f, ensure_ascii=False, indent=2)

print("Fixed kana issues")
