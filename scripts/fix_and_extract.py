import json
import glob
import re

def fix_corrupted_files():
    """Fix corrupted N4 files by removing non-dict entries"""
    corrupted_files = [
        '102-health6.json', '104-shopping7.json', '113-nouns9.json',
        '123-weather8.json', '130-shopping8.json', '133-nouns10.json',
        '142-final8.json', '32-health2.json', '85-time4.json',
        '29-adjectives3.json', '30-places2.json'
    ]
    
    base_path = '/Users/nick/2_SideProjects/niko-flash/data/n4/'
    
    for filename in corrupted_files:
        filepath = base_path + filename
        with open(filepath, 'r', encoding='utf-8') as f:
            data = json.load(f)
        
        # Filter out non-dict entries
        clean_data = [entry for entry in data if isinstance(entry, dict)]
        
        removed = len(data) - len(clean_data)
        if removed > 0:
            with open(filepath, 'w', encoding='utf-8') as f:
                json.dump(clean_data, f, ensure_ascii=False, indent=2)
            print(f'Fixed {filename}: removed {removed} corrupted entries, {len(clean_data)} remain')
        else:
            print(f'{filename}: no corruption found')

def extract_unique_kanji():
    """Extract unique kanji characters from N5 and N4 vocabulary files"""
    n5_files = sorted(glob.glob('/Users/nick/2_SideProjects/niko-flash/data/n5/*.json'))
    n4_files = sorted(glob.glob('/Users/nick/2_SideProjects/niko-flash/data/n4/*.json'))
    
    n5_kanji = {}
    n4_kanji = {}
    
    for filepath in n5_files:
        with open(filepath, 'r', encoding='utf-8') as f:
            data = json.load(f)
        for entry in data:
            if not isinstance(entry, dict):
                continue
            kanji = entry.get('kanji', '')
            kana = entry.get('kana', '')
            if kanji and kanji != kana:
                for char in kanji:
                    if '\u4e00' <= char <= '\u9fff':
                        if char not in n5_kanji:
                            n5_kanji[char] = []
                        n5_kanji[char].append(entry.get('kana', ''))
    
    for filepath in n4_files:
        with open(filepath, 'r', encoding='utf-8') as f:
            data = json.load(f)
        for entry in data:
            if not isinstance(entry, dict):
                continue
            kanji = entry.get('kanji', '')
            kana = entry.get('kana', '')
            if kanji and kanji != kana:
                for char in kanji:
                    if '\u4e00' <= char <= '\u9fff':
                        if char not in n4_kanji:
                            n4_kanji[char] = []
                        n4_kanji[char].append(entry.get('kana', ''))
    
    # Save kanji lists
    with open('/Users/nick/2_SideProjects/niko-flash/data/n5-kanji-list.json', 'w', encoding='utf-8') as f:
        json.dump(n5_kanji, f, ensure_ascii=False, indent=2)
    
    with open('/Users/nick/2_SideProjects/niko-flash/data/n4-kanji-list.json', 'w', encoding='utf-8') as f:
        json.dump(n4_kanji, f, ensure_ascii=False, indent=2)
    
    print(f'N5 unique kanji: {len(n5_kanji)} characters')
    print(f'N4 unique kanji: {len(n4_kanji)} characters')
    
    return n5_kanji, n4_kanji

# Run
fix_corrupted_files()
print()
n5_kanji, n4_kanji = extract_unique_kanji()
