import re
import os
import html
from datetime import datetime

def sanitize_filename(filename):
    # Remove characters that are invalid in filenames
    return re.sub(r'[\\/*?:"<>|]', "_", filename)

def convert_wikitext_to_markdown(text):
    # Basic Wikitext to Markdown conversion
    
    # 1. Links: [[Caption|Link]] -> [Caption](Link), [[Link]] -> [[Link]]
    # For internal links, we'll keep the [[Link]] or [[Link|Caption]] style 
    # as it's common in many MD editors (Obsidian, etc.)
    # But TW uses [[Caption|Link]] which is different from Obsidian's [[Link|Caption]]
    # Wait, TW actually uses [[Caption|Link]]? No, TW5 uses [[Link|Caption]].
    # Let's check... actually TW5 uses [[Caption|Link]].
    text = re.sub(r'\[\[([^\]|]+)\|([^\]]+)\]\]', r'[\1](\2)', text)
    
    # 2. Formatting:
    # Bold: ''text'' -> **text**
    text = re.sub(r"''([\s\S]*?)''", r"**\1**", text)
    # Italic: //text// -> *text*
    text = re.sub(r"//([\s\S]*?)//", r"*\1*", text)
    # Underline: __text__ -> <u>text</u>
    text = re.sub(r"__([\s\S]*?)__", r"<u>\1</u>", text)
    
    # 3. Lists (handle nested) - DO THIS BEFORE HEADERS
    # Bullets: * -> -
    text = re.sub(r'^(\*+)', lambda m: '  ' * (len(m.group(1)) - 1) + '- ', text, flags=re.MULTILINE)
    # Numbered: # -> 1.
    text = re.sub(r'^(#+)', lambda m: '  ' * (len(m.group(1)) - 1) + '1. ', text, flags=re.MULTILINE)
    
    # 4. Headers: ! -> #
    # Only add a space if there isn't one already
    def header_repl(m):
        hashes = '#' * len(m.group(1))
        suffix = m.group(2)
        if suffix.startswith(' '):
            return hashes + suffix
        else:
            return hashes + ' ' + suffix
            
    text = re.sub(r'^(!+)(.*)', header_repl, text, flags=re.MULTILINE)
    
    # 5. Code blocks: {{{ ... }}} -> ``` ... ```
    text = re.sub(r'\{\{\{([\s\S]*?)\}\}\}', r'```\1```', text)
    
    return text

def tw_timestamp_to_iso(ts):
    if not ts: return ""
    try:
        # TiddlyWiki format: YYYYMMDDHHMMSSmmm
        dt = datetime.strptime(ts[:14], "%Y%m%d%H%M%S")
        return dt.isoformat()
    except:
        return ts

def main():
    input_file = "/Users/Shared/code/ORBIS/wiki/index.html"
    output_dir = "/Users/Shared/code/ORBIS/wiki/exported_markdown"
    
    if not os.path.exists(output_dir):
        os.makedirs(output_dir)
        
    with open(input_file, 'r', encoding='utf-8') as f:
        content = f.read()
        
    # Find the storeArea
    store_match = re.search(r'<div id="storeArea"[^>]*>([\s\S]*)', content)
    if not store_match:
        print("Could not find storeArea")
        return

    # Instead of finding the end of storeArea, we just look for tiddlers in the rest of the file
    # since they are mostly inside storeArea anyway.
    store_content = store_match.group(1)
    
    # Find each tiddler div
    # Improved pattern to be more flexible with attribute order
    tiddler_pattern = re.compile(r'<div\s+([^>]*?title="([^"]+)"[^>]*?)>\s*<pre>([\s\S]*?)</pre>\s*</div>')
    
    count = 0
    for match in tiddler_pattern.finditer(store_content):
        attr_str = match.group(1)
        title = match.group(2)
        raw_text = match.group(3)
        
        # Skip system tiddlers
        if title.startswith("$:/"):
            continue
            
        # Extract other attributes
        tags = ""
        tags_match = re.search(r'tags="([^"]*)"', attr_str)
        if tags_match:
            tags = tags_match.group(1)
            
        created = ""
        created_match = re.search(r'created="([^"]*)"', attr_str)
        if created_match:
            created = tw_timestamp_to_iso(created_match.group(1))
            
        modified = ""
        modified_match = re.search(r'modified="([^"]*)"', attr_str)
        if modified_match:
            modified = tw_timestamp_to_iso(modified_match.group(1))
            
        # Process text
        text = html.unescape(raw_text)
        md_content = convert_wikitext_to_markdown(text)
        
        # Create Front Matter
        front_matter = "---\n"
        front_matter += f"title: \"{title}\"\n"
        if tags:
            front_matter += f"tags: [{tags}]\n"
        if created:
            front_matter += f"created: {created}\n"
        if modified:
            front_matter += f"modified: {modified}\n"
        front_matter += "---\n\n"
        
        # Save to file
        safe_title = sanitize_filename(title)
        file_path = os.path.join(output_dir, f"{safe_title}.md")
        
        with open(file_path, 'w', encoding='utf-8') as f_out:
            f_out.write(front_matter + md_content)
            
        count += 1
        
    print(f"Successfully exported {count} tiddlers to {output_dir}")

if __name__ == "__main__":
    main()
