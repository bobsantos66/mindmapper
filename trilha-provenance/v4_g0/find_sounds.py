import re, sys, json, time, subprocess, urllib.parse, html
UA="Mozilla/5.0 (X11; Linux x86_64) audio-research"
def get(u):
    return subprocess.run(['curl','-s','-m','30','-A',UA,u],capture_output=True,text=True).stdout
out={}
for label,q in [('galo','rooster crow'),('sino','cow bell'),('passaros','birds morning chirping')]:
    s=get('https://freesound.org/search/?q='+urllib.parse.quote_plus(q)+'&f=license%3A%22Creative+Commons+0%22')
    links=list(dict.fromkeys(re.findall(r'href="(/people/[^"]+/sounds/\d+/)"',s)))[:5]
    res=[]
    for l in links:
        time.sleep(1.5)
        p=get('https://freesound.org'+l)
        title=re.search(r'<title>(.*?)</title>',p,re.S); title=html.unescape(title.group(1).strip())[:70] if title else '?'
        lic='CC0' if re.search(r'creativecommons.org/publicdomain/zero',p) else ('?' )
        prev=re.findall(r'https://cdn\.freesound\.org/previews/[^"\']+?\.(?:mp3|ogg)',p)
        dur=re.search(r'"duration":\s*([\d.]+)',p)
        res.append({'page':l,'title':title,'lic':lic,'dur':dur.group(1) if dur else None,'prev':list(dict.fromkeys(prev))[:2]})
    out[label]=res
    print('==',label)
    for r in res: print(' ',r['lic'],r['dur'],r['title'],'|',r['page'],'|',(r['prev'] or ['sem preview'])[0][-60:])
json.dump(out,open('sounds_found.json','w'),ensure_ascii=False,indent=1)
