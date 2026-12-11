import re,sys,json
from mini import mini
MAP={"AV Display Light Italic":('Newsreader',300,'italic'),"AV Display Light":('Newsreader',300,None),"AV Display Medium":('Newsreader',500,None),"AV Display":('Newsreader',400,None),
"AV Text Medium":('Newsreader',500,None),"AV Text Italic":('Newsreader',400,'italic'),"AV Text":('Newsreader',400,None),
"AV Sans SemiBold":('Instrument Sans',600,None),"AV Sans Medium":('Instrument Sans',500,None),"AV Sans":('Instrument Sans',400,None)}
def fix(s):
    def rep(m):
        fam,w,st=MAP[m.group(1)]
        return f'font-family="{fam}" font-weight="{w}"'+(f' font-style="{st}"' if st else '')
    return re.sub(r'font-family="(AV [^"]*)"',rep,s)
def prep(path,nd=2):
    s=open(path).read()
    s=re.sub(r'<title>.*?</title>','',s)
    s=fix(s)
    return mini(s,nd)
if __name__=="__main__":
    nd=int(sys.argv[1]); out={}
    for f in sys.argv[2:]: out[f.split('/')[-1][:-4]]=prep(f,nd)
    print(json.dumps(out,separators=(',',':')))
def px(s,k=10):
    m=re.search(r'viewBox="0 0 ([\d.]+) ([\d.]+)"',s); w,h=float(m.group(1)),float(m.group(2))
    s=re.sub(r'width="[\d.]+mm" height="[\d.]+mm"', f'width="{w*k:g}" height="{h*k:g}"', s,count=1)
    return s
WM_RE=re.compile(r'<g transform="translate\(([-\d.]+),([-\d.]+)\) scale\(([-\d.]+)\)"><path d="([^"]{1500,})" fill="(#[0-9A-Fa-f]{6})"[^>]*/></g>')
def strip_wm(s):
    found=[]
    def rep(m):
        d=m.group(4)
        kind = 'Horizontal' if d.startswith('M15.') else ('Stacked' if d.startswith('M315') else 'Primary Wordmark')
        found.append(dict(x=float(m.group(1)),y=float(m.group(2)),s=float(m.group(3)),fill=m.group(5).upper(),kind=kind))
        return ''
    s=WM_RE.sub(rep,s)
    return s,found
def full(path,k=10,nd=2):
    raw=open(path).read()
    raw=re.sub(r'>\s+<','><',raw)
    raw,wm=strip_wm(raw)
    open('/tmp/_x.svg','w').write(raw)
    s=px(prep('/tmp/_x.svg',nd),k)
    return s,wm
