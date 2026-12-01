import json,os,urllib.request as u
U=os.environ["MAKEFUN_ENV_URL"]
R=(0,1,2,3);DS=[0,(0,1),R,(2,3),R];CR=[15<<28,15]
ST=[[-1]*4 for _ in range(32)];MID=[[-1]*32 for _ in range(32)]
for s in range(32):
 r=s>>2;f=s%4*2+r%2
 for d in R:
  x=1-2*(d//2);y=2*(d%2)-1;a=r+x;c=f+y
  if 0<=a<8 and 0<=c<8:
   t=a*4+c//2;ST[s][d]=t;a+=x;c+=y
   if 0<=a<8 and 0<=c<8:MID[s][a*4+c//2]=t
MN=[c-48 for c in b"/:5:000/266369959==:?BB>EFFF000/"]
KG=[c-48 for c in b"(04,084,08<48@<44<@84<80,480,40("]
VA=[0,100,300,-100,-300]
PA=[0,MN,KG]+[[-x for x in t[::-1]]for t in(MN,KG)]
Z=[i*2654435769 for i in range(9,138)]
TS=[0]*(1<<18);TM=TS[:];HS=[0]*1024;B=[0]*32
class AB(Exception):pass
def jp(sq,p,path,out,sd):
 b=B;f=False
 for d in DS[p]:
  mid=ST[sq][d];land=ST[mid][d] if mid>=0 else -1
  if mid>=0 and land>=0:
   y=b[mid]
   if y and(y-1)//2!=sd and not b[land]:
    f=True;b[mid]=0;b[sq]=0;b[land]=p
    if p%2==1 and(1<<land)&CR[sd]:out.append(path+(land,))
    elif not jp(land,p,path+(land,),out,sd):out.append(path+(land,))
    b[land]=0;b[mid]=y;b[sq]=p
 return f
def gen(sd):
 b=B;caps=[];ms=[]
 for s,p in enumerate(b):
  if p and(p-1)//2==sd:
   S=ST[s]
   for d in DS[p]:
    t=S[d]
    if t>=0:
     y=b[t]
     if not y:ms.append((s,t))
     elif(y-1)//2!=sd:
      u=ST[t][d]
      if u>=0 and not b[u]:jp(s,p,(s,),caps,sd);break
 return caps or ms
def do(m,sd):
 global H,MT,PS,PC
 b=B;caps=[]
 for a,c in zip(m,m[1:]):
  mid=MID[a][c]
  if mid>=0:
   v=b[mid]
   if v:
    caps.append((mid,v));b[mid]=0;MT-=VA[v];PS-=PA[v][mid];PC-=1;H^=Z[(v-1)*32+mid]
 p=b[m[0]];b[m[0]]=0;q=m[-1];np=p;cr=False
 if p%2==1 and(1<<q)&CR[sd]:np=p+1;cr=True
 MT+=VA[np]-VA[p];PS+=PA[np][q]-PA[p][m[0]]
 H^=Z[(p-1)*32+m[0]]^Z[(np-1)*32+q]^Z[128];b[q]=np
 return caps,cr
def un(m,sd,caps,cr):
 global H,MT,PS,PC
 b=B;q=m[-1];p=b[q];np=p-1 if cr else p
 MT-=VA[p]-VA[np];PS-=PA[p][q]-PA[np][m[0]]
 H^=Z[(p-1)*32+q]^Z[(np-1)*32+m[0]]^Z[128];b[q]=0;b[m[0]]=np
 for mid,c in caps:
  b[mid]=c;MT+=VA[c];PS+=PA[c][mid];PC+=1;H^=Z[(c-1)*32+mid]
def ok(m):
 b=B
 if m==TMV:return 999999
 if MID[m[0]][m[1]]>=0:return 10000+sum(abs(VA[b[MID[a][c]]])for a,c in zip(m,m[1:]))
 return HS[m[0]*32+m[1]]
def srch(sd,d,a,be,q):
 global N,TMV
 N+=1
 if N>=LIM:raise AB
 if q>=40:return 0
 ms=gen(sd)
 if not ms:return-10**5
 if d<=0 and MID[ms[0][0]][ms[0][1]]<0:
  v=MT+PS
  return(v if sd==0 else-v)+3*len(ms)
 k=H&262143;TMV=TM[k];K=H^(q<<39)
 if(e:=TS[k])>>27==K and(e>>2&127)>=d:
  s=(e>>9&262143)-100001;f=e&3
  if f==1:return s
  if f==2:a=max(a,s)
  else:be=min(be,s)
  if a>=be:return s
 if len(ms)>1:ms.sort(key=ok,reverse=True)
 best=-10**5-1;bm=ms[0];a0=a
 for i,m in enumerate(ms):
  caps,cr=do(m,sd);nq=0 if caps else q+1
  w=-be if i==0 else -a-1
  v=-srch(1-sd,d-1,w,-a,nq)
  if i and a<v<be:v=-srch(1-sd,d-1,-be,-a,nq)
  un(m,sd,caps,cr)
  if v>best:best=v;bm=m
  a=max(a,v)
  if a>=be:HS[m[0]*32+m[1]]+=d*d+1;break
 TM[k]=bm
 if d>=0 and abs(best)<99999:TS[k]=K<<27|(best+100001<<9)|(d<<2)|3-2*(best>a0)+(best>=be)
 return best
def choose(sd,q,ms):
 global N,H,LIM,MT,PS,PC
 N=0;H=Z[128]*sd;MT=0;PS=0;PC=0
 for s,y in enumerate(B):
  if y:H^=Z[(y-1)*32+s];MT+=VA[y];PS+=PA[y][s];PC+=1
 LIM=9000*(2+(PC>=9)+(PC>=16))
 best=ms[0];order=ms[:]
 for d in range(1,40):
  try:
   sc=[];a=-10**5-1
   for i,m in enumerate(order):
    caps,cr=do(m,sd);nq=0 if caps else q+1
    w=-10**5-1 if i==0 else -a-1
    v=-srch(1-sd,d-1,w,-a,nq)
    if i and v>a:v=-srch(1-sd,d-1,-10**5-1,-a,nq)
    un(m,sd,caps,cr)
    sc.append((v,m));a=max(a,v)
   sc.sort(key=lambda t:-t[0]);best=sc[0][1];order=[m for _,m in sc]
  except AB:break
 return best
def post(p,b):return json.load(u.urlopen(U+p,json.dumps(b).encode()))
while(g:=post("/game",{}))["status"]!="done":
 while g["status"]=="your_move":
  f=g["position"].split();B=list(map(".bBwW".find,f[0]))
  sd=f[1]!="b";q=int(f[2]);ms=gen(sd)
  mv=ms[0] if len(ms)==1 else choose(sd,q,ms)
  mvstr="".join("acegbdfh"[s%8]+str(s//4+1)for s in mv)
  if mvstr not in g["legal_moves"]:mvstr=g["legal_moves"][0]
  g=post("/move",{"game":g["game"],"move":mvstr})
