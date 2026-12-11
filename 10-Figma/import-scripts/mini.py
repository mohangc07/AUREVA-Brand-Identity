import re,sys,json
def mini(s, nd=2):
    s=re.sub(r'<title>.*?</title>','',s)
    parts=re.split(r'(transform="[^"]*")',s)
    for i in range(0,len(parts),2):
        parts[i]=re.sub(r'-?\d+\.\d+', lambda m: (('%.'+str(nd)+'f')%float(m.group())).rstrip('0').rstrip('.'), parts[i])
    s=''.join(parts)
    s=re.sub(r'transform="[^"]*"', lambda m: re.sub(r'(\d+\.\d{4})\d+', r'\1', m.group()), s)
    s=re.sub(r'>\s+<','><',s).strip()
    return s
if __name__=="__main__":
    out={}
    for f in sys.argv[2:]:
        out[f.split('/')[-1][:-4]]=mini(open(f).read(), int(sys.argv[1]))
    print(json.dumps(out,separators=(',',':')))
