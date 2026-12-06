import json,os,re
F=lambda s:re.findall(r'[^\W_]+',s)
G=lambda s:[w for w in F(s)if w[0].isupper()and w!='I']
i=[f for f in os.listdir('/input')if f.endswith('.in')][0]
d=json.load(open('/input/'+i))
n,m,h,t=d['name'],d['mood'],d['history'],d['message']
w={'happy':'yay','sad':'sorry','tired':'rest','anxious':'breathe','angry':'vent','excited':'thrilling','lonely':'company','bored':'game'}[m]
M={x.lower()for x in F(t)if len(x)>2}
R=[]
for l in h:
 if l[:6]=='user: ':
  u=l[6:]
  if any(x.lower()in M for x in F(u)if len(x)>2):R+=G(u)
R=list(dict.fromkeys(R))
r=f"{n}, {w}! I hear you"+(" — "+', '.join(R)if R else '')+'.'
C=[l[11:]for l in h if l[:11]=='companion: ']
a=0
while C and [x.lower()for x in F(r)]==[x.lower()for x in F(C[-1])]:
 r+=(' again'if a<1 else ' once more');a+=1
 if a>2:break
e=[]
for x in G(t):
 if e and len(e[-1])+1+len(x)<=100:e[-1]+=' '+x
 else:e.append(x)
open('/output/'+i[:-3]+'.out','w',encoding='utf-8').write(json.dumps({'reply':r,'remember':e},ensure_ascii=False)+'\n')
