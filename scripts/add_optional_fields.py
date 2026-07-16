import json
import glob

def add_optional_fields(entry):
    """Add optional fields to a vocabulary entry"""
    
    # Add source field
    entry['source'] = entry.get('source', 'generated')
    
    # Add wordEn field (English word corresponding to the meaning)
    if 'wordEn' not in entry:
        entry['wordEn'] = entry.get('meaningEn', '')
    
    # Add japaneseEquivalent field
    if 'japaneseEquivalent' not in entry:
        entry['japaneseEquivalent'] = entry.get('kanji', entry.get('kana', ''))
    
    # Add examples section (separate from hamburger, more detailed)
    if 'examples' not in entry:
        hamburger = entry.get('hamburger', {})
        simple = hamburger.get('simpleSentence', {})
        context = hamburger.get('contextSentence', {})
        
        entry['examples'] = [
            {
                'ja': simple.get('ja', ''),
                'kana': simple.get('kana', ''),
                'th': simple.get('th', ''),
                'en': simple.get('en', ''),
                'vocabularyBreakdown': [],
                'grammarNotes': None
            },
            {
                'ja': context.get('ja', ''),
                'kana': context.get('kana', ''),
                'th': context.get('th', ''),
                'en': context.get('en', ''),
                'vocabularyBreakdown': [],
                'grammarNotes': None
            }
        ]
    
    # Add kanjiRefs field (list of kanji characters in the word)
    if 'kanjiRefs' not in entry:
        kanji = entry.get('kanji', '')
        kana = entry.get('kana', '')
        
        # Extract kanji characters (not kana)
        if kanji and kanji != kana:
            import re
            kanji_chars = re.findall(r'[\u4e00-\u9fff]', kanji)
            entry['kanjiRefs'] = kanji_chars
        else:
            entry['kanjiRefs'] = []
    
    # Ensure audioUrl is kana
    entry['audioUrl'] = entry.get('kana', '')
    
    return entry

def process_file(filepath):
    """Process a single JSON file"""
    with open(filepath, 'r', encoding='utf-8') as f:
        data = json.load(f)
    
    modified = False
    for entry in data:
        if not isinstance(entry, dict):
            print(f'  ⚠️  Skipping non-dict entry in {filepath.split("/")[-1]}')
            continue
        original = entry.copy()
        add_optional_fields(entry)
        if entry != original:
            modified = True
    
    if modified:
        with open(filepath, 'w', encoding='utf-8') as f:
            json.dump(data, f, ensure_ascii=False, indent=2)
    
    return len(data), modified

# Process all N5 and N4 files
files = sorted(glob.glob('/Users/nick/2_SideProjects/niko-flash/data/n5/*.json') + 
               glob.glob('/Users/nick/2_SideProjects/niko-flash/data/n4/*.json'))

total_entries = 0
modified_files = 0

for filepath in files:
    count, modified = process_file(filepath)
    total_entries += count
    if modified:
        modified_files += 1
    print(f'✅ {filepath.split("/")[-1]} ({count} entries)')

print(f'\n🎉 Done!')
print(f'Total: {total_entries} entries across {len(files)} files')
print(f'Modified: {modified_files} files')
