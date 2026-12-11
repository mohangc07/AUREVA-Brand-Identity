import sys,json,re,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
import prep
def item(path, k=10, name=None):
    raw=open(path).read()
    raw=re.sub(r'<image x="([\d.]+)" y="([\d.]+)" width="([\d.]+)" height="([\d.]+)"[^>]*/>', r'<rect x="\1" y="\2" width="\3" height="\4" fill="#D6DFD6"/>', raw)
    open('/tmp/_z.svg','w').write(raw)
    s,wm=prep.full('/tmp/_z.svg',k)
    return {"n": name or path.split('/')[-1][:-4], "svg": s, "wm": wm}
if __name__=="__main__":
    k=int(sys.argv[1]); print(json.dumps([item(p,k) for p in sys.argv[2:]],separators=(',',':'), ensure_ascii=False))
