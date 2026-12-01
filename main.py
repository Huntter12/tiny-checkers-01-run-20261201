import os,json,http.client as H,urllib.parse as U,random
random.seed(1);Z=[random.getrandbits(64)for _ in range(161)]
MP=[];KP=[];NM=[];ST=[];JP=[]
for i in range(32):
 r=i>>2;f=(i&3)*2+(r&1);NM.append(chr(97+f)+str(r+1));MP.append(r*8+6*(2<f<5)-4*(f%7==0));KP.append(7-abs(f-3)-abs(r-3));s=[];j=[]
 for a in(1,-1):
  for b in(1,-1):
   x,y=f+a,r+b
   if 0<=x<8 and 0<=y<8:
    t=y*4+x//2;s.append(t);p,q=f+2*a,r+2*b
    if 0<=p<8 and 0<=q<8:j.append((t,q*4+p//2))
 ST.append(s);JP.append(j)
TS={};TM={};HI=[0]*1024;N=0;LIM=9000;A=Exception
def ev(b,s):
 t=0
 for i,c in enumerate(b):
  if c:
   j=i if c>0 else 31-i;v=100+MP[j] if abs(c)==1 else 300+KP[j];t+=v if c>0 else-v
 return t if s>0 else-t
def jp(b,i,p,v,o,s,k):
 f=0
 for m,l in JP[i]:
  e=b[m]
  if e*s<0 and not b[l] and(k or((l>>2)-(i>>2))*s>0):
   f=1;n=b[:];n[i]=n[m]=0;n[l]=b[i];w=v+100+200*(abs(e)==2)
   if b[i]==s and(l>>2)==(7+7*s)//2:o.append((p+[l],w))
   else:jp(n,l,p+[l],w,o,s,k)
 if f<1<len(p):o.append((p,v))
def gn(b,s):
 c=[];t=[]
 for i,x in enumerate(b):
  if x*s<=0:continue
  k=abs(x)==2;o=[];jp(b,i,[i],0,o,s,k);c+=o
  if not o:
   for y in ST[i]:
    if not b[y] and(k or((y>>2)-(i>>2))*s>0):t.append(((i,y),0))
 return c or t
def ap(b,H,m,s):
 n=b[:];c=n[m[0]];h=H^Z[(c+2)*32+m[0]]^Z[160];cp=0
 for x,y in zip(m,m[1:]):
  if abs(y-x)>5:
   d=(x+y)//2+(x>>2&1);e=n[d]
   if e:n[d]=0;cp=1;h^=Z[(e+2)*32+d]
  n[x]=0
 if c==s and(m[-1]>>2)==(7+7*s)//2:c=2*s
 n[m[-1]]=c;h^=Z[(c+2)*32+m[-1]]
 return n,h,cp
def qs(b,H,s,a,bb,mv,pl):
 global N
 N+=1
 if N>LIM:raise A
 st=ev(b,s)
 if st>=bb:return st
 if st>a:a=st
 if mv[0][1]==0:return st+3*len(mv)
 mv.sort(key=lambda m:-m[1])
 for m,cv in mv:
  nb,h2,cp=ap(b,H,m,s);sc=-sr(nb,h2,-s,-1,-bb,-a,pl+1,0)
  if sc>=bb:return sc
  if sc>a:a=sc
 return a
def sr(b,H,s,d,a,bb,pl,q):
 global N
 N+=1
 if N>LIM:raise A
 if q>=40:return 0
 mv=gn(b,s)
 if not mv:return-99999+pl
 if d<=0:return qs(b,H,s,a,bb,mv,pl)
 k=(H,q);e=TS.get(k);tm=TM.get(k)
 if e:
  sc=(e>>8)-200000;dd=(e>>2)&63;fl=e&3
  if dd>=d:
   if fl==0:return sc
   if fl==1:a=max(a,sc)
   else:bb=min(bb,sc)
   if a>=bb:return sc
 mv.sort(key=lambda m:(m[0]!=tm,-m[1],-HI[m[0][0]<<5|m[0][1]]))
 be=-10**9;bm=None;a0=a
 for j,(m,cv) in enumerate(mv):
  nb,h2,cp=ap(b,H,m,s);q2=0 if cp else q+1
  if j==0:sc=-sr(nb,h2,-s,d-1,-bb,-a,pl+1,q2)
  else:
   sc=-sr(nb,h2,-s,d-1,-a-1,-a,pl+1,q2)
   if a<sc<bb:sc=-sr(nb,h2,-s,d-1,-bb,-sc,pl+1,q2)
  if sc>be:be=sc;bm=m
  if be>a:a=be
  if a>=bb:HI[m[0]<<5|m[1]]+=d*d+1;break
 TM[k]=bm
 if abs(be)<90000:TS[k]=((be+200000)<<8)|(d<<2)|((be>=bb)+2*(be<=a0))
 return be
def st(m):return ''.join(NM[i]for i in m)
def ch(po,lg):
 global N,LIM
 p=po.split();b=[[1,2,-1,-2,0]['bBwW.'.find(c)]for c in p[0]];q=int(p[2]);s=1-2*(p[1]=='w');H=0
 for i,c in enumerate(b):
  if c:H^=Z[(c+2)*32+i]
 if s<0:H^=Z[160]
 mv=gn(b,s)
 if len(mv)==1:be=mv[0][0]
 else:
  pc=32-b.count(0);LIM=9000*(2+(pc>=16)+(pc>=9));N=0;rm=mv[:];be=rm[0][0];d=1;SC={}
  while 1:
   try:
    a=-10**9;bb=10**9
    for j,(m,cv) in enumerate(rm):
     nb,h2,cp=ap(b,H,m,s);q2=0 if cp else q+1
     if j==0:sc=-sr(nb,h2,-s,d-1,-bb,-a,1,q2)
     else:
      sc=-sr(nb,h2,-s,d-1,-a-1,-a,1,q2)
      if a<sc<bb:sc=-sr(nb,h2,-s,d-1,-bb,-sc,1,q2)
     SC[m]=sc
     if sc>a:a=sc
    rm.sort(key=lambda x:-SC[x[0]]);be=rm[0][0];d+=1
    if abs(SC[be])>90000:break
   except A:break
 r=st(be)
 return r if r in lg else lg[0]
V=U.urlparse(os.getenv('MAKEFUN_ENV_URL'));C=None
def cn():return H.HTTPConnection(V.hostname,V.port,timeout=30)
def ps(p,o):
 global C
 for _ in'123':
  try:
   C.request('POST',p,json.dumps(o));r=C.getresponse()
   return json.loads(r.read()) if r.status<400 else{}
  except Exception:C=cn()
 return{}
def main():
 global C
 C=cn()
 while 1:
  g=ps('/game',{})
  if not g or g.get('status')=='done':break
  n=g['game']
  while g.get('status')=='your_move':
   lm=g['legal_moves']
   try:m=ch(g['position'],lm)
   except Exception:m=lm[0]
   g=ps('/move',{'game':n,'move':m}) or ps('/move',{'game':n,'move':lm[0]})
   if not g:break
if __name__=='__main__':main()
