import zipfile
import xml.etree.ElementTree as ET

with zipfile.ZipFile('SRS.docx') as docx:
    tree = ET.XML(docx.read('word/document.xml'))
    ns = {'w':'http://schemas.openxmlformats.org/wordprocessingml/2006/main'}
    text = '\n'.join(''.join(t.text for t in p.findall('.//w:t', ns) if t.text) for p in tree.findall('.//w:p', ns) if list(p.findall('.//w:t', ns)))
    with open('srs_content.txt', 'w', encoding='utf-8') as f:
        f.write(text)
