import sys,json,re,os
HERE=os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0,HERE); import mk
def size(svg):
    m=re.search(r'width="([\d.]+)" height="([\d.]+)"',svg); return float(m.group(1)),float(m.group(2))
def build(specs, page, out):
    items=[]
    for sp in specs:
        it=mk.item(sp['path'], sp.get('k',10)); it.update({k:v for k,v in sp.items() if k!='path'})
        items.append(it)
    js=f'const page = await figma.getNodeByIdAsync("{page}"); await figma.setCurrentPageAsync(page);\nconst ITEMS={json.dumps(items,separators=(",",":"),ensure_ascii=False)};\n'+open(os.path.join(HERE,'body.js')).read()
    open(out,'w').write(js); print(out,len(js))
