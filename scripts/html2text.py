import re,sys,html
def h2t(t):
    t=re.sub(r'(?s)<(script|style|noscript|svg)[^>]*>.*?</\1>',' ',t)
    t=re.sub(r'(?i)<(br|/p|/div|/li|/tr|/h\d|/td|/th)[^>]*>','\n',t)
    t=re.sub(r'<[^>]+>',' ',t)
    t=html.unescape(t)
    t=re.sub(r'[ \t\xa0]+',' ',t)
    t=re.sub(r'\n\s*\n+','\n',t)
    return t.strip()
if __name__=='__main__':
    for f in sys.argv[1:]:
        open(f.rsplit('.',1)[0]+'.txt','w').write(h2t(open(f,errors='ignore').read()))
