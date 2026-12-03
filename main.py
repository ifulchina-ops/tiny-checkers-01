import json,os,urllib.request as q
U=os.getenv("MAKEFUN_ENV_URL")
F=lambda i:i%4*2+i//4%2
N=[tuple(j if 0<=j<32 and abs(F(j)-F(i))<2 else-1 for j in(i+4+q,i+3+q,i-4+q,i-5+q))for i in range(32)for q in[i//4&1]]
D=(0,1),(2,3),range(4),range(4);P=b'AEECEGGCEIIGJLLHLPPNSUUQW[[Yacc__ccaY[[WQUUSNPPLHLLJGIIECGGECEEAAEECEGGCEIIGGIIEEIIGGIIECGGECEEA'
NB=[sum(1<<j for j in x[:2]if j>=0)for x in N];NW=[sum(1<<j for j in x[2:]if j>=0)for x in N];NK=[a|b for a,b in zip(NB,NW)]
CB=[0]*33;CW=[0]*33
for i in range(32):x,y=N[i],N[31-i];CW[i]=NW[i]|CW[x[2]]|CW[x[3]];CB[31-i]=NB[31-i]|CB[y[0]]|CB[y[1]]
NM=(NB,NW,NK,NK)
def gen(a,b,c,w,s,y=0):
 u=s*2;o=2-u;oc=a|b|c|w;ow=(a|b,c|w)[s];fe=oc^ow;kb=(b,w)[s];R,st,m=[],[],ow
 while m:i=(m&-m).bit_length()-1;m&=m-1;kg=kb>>i&1;NM[kg*2+s][i]&fe and st.append(([a,b,c,w],i,(i,),0,0,kg,oc,fe))
 while st:
  bd,i,pa,n,vs,kg,oc,fo=st.pop();f=0
  for d in D[kg*2+s]:
   j=N[i][d];k=N[j][d]if j>=0 and fo>>j&1 else-1
   if k<0 or oc>>k&1:continue
   nb=bd[:];nb[u+kg]^=1<<i;nb[o]&=~(1<<j);nb[o+1]&=~(1<<j);cr=not kg and k//4==7-7*s;nb[u+cr|kg]|=1<<k;f=1;nv=vs+100+200*(bd[o+1]>>j&1);pk=pa+(k,)
   R.append((nb,pk,n+1,nv))if cr else st.append((nb,k,pk,n+1,nv,kg,oc^1<<i^1<<j^1<<k,fo^1<<j))
  if not f and n:R.append((bd,pa,n,vs))
 if R or y:return R
 m=ow
 while m:
  i=(m&-m).bit_length()-1;m&=m-1;kg=kb>>i&1;ds=NM[kg*2+s][i]&~oc
  while ds:k=(ds&-ds).bit_length()-1;ds&=ds-1;nb=[a,b,c,w];nb[u+kg]^=1<<i;nb[u+kg|(k//4==7-7*s)]|=1<<k;R.append((nb,(i,k),0,0))
 return R
def ev(a,b,c,w,s,nc,bc=int.bit_count):
 E=~(a|b|c|w);v=100*(bc(a)-bc(c))+285*(bc(b)-bc(w))
 for bt,nm,cn,sg,fo,pt in ((a,NB,CB,1,c|w,0),(c,NW,CW,-1,a|b,32),(b,NK,0,1,c|w,64),(w,NK,0,-1,a|b,64)):
  while bt:
   i=(bt&-bt).bit_length()-1;bt&=bt-1;av=i//4;sg<0 and(av:=7-av)
   v+=sg*(P[pt+i]-65+(35+6*av)*(cn and not cn[i]&fo)+3*bc(nm[i]&E))
 return 4+(v if s<1 else-v)
T,SN,HH,PS={},{},{},set();ND,BD,CE=[0],[0],[0];BB=[40000];KL=[[0,0]]*128
O=Exception
def sr(a,b,c,w,s,nc,d,al,be,pl):
 ND[0]+=1
 if ND[0]>BD[0]:raise O
 if nc>=40:return 0
 k=(a,b,c,w,s,nc);k5=k[:5]
 if k5 in PS:return(CE[0],-CE[0])[pl%2<1]
 e=T.get(k)
 if e and e[0]>=d:
  v=e[2]
  if e[1]<1:return v
  al,be=(max(al,v),be)if e[1]<2 else(al,min(be,v))
  if al>=be:return v
 sp=ev(a,b,c,w,s,nc)if d<1 else-10**6
 if sp>=be:return sp
 al=max(al,sp)
 ms=gen(a,b,c,w,s,d<1)
 if not ms:return al if d<1 else pl-100000
 PS.add(k5)
 if len(ms)>1:ms.sort(key=lambda m:(m[1]==(e and e[3]),m[3],m[1]in KL[pl],HH.get(m[1][0]*32+m[1][-1],0)),reverse=True)
 bs=sp;bp=ms[0][1];fl=2
 for ix,m in enumerate(ms):
  bd,pa,n,vs=m
  if d<1 and sp+vs+99<al:continue
  cn=0 if n else nc+1;rd=(ix>2 and d>2 and not n)*(1+(ix>3 and d>4))
  if ix:
   v=-sr(*bd,1-s,cn,d-1-rd,-al-1,-al,pl+1)
   if v>al and(rd or v<be):v=-sr(*bd,1-s,cn,d-1,-be,-al,pl+1)
  else:v=-sr(*bd,1-s,cn,d-1,-be,-al,pl+1)
  if v>bs:bs=v;bp=pa
  if v>al:al=v;fl=0
  if al>=be:
   fl=1
   if not n:
    h=pa[0]*32+pa[-1];HH[h]=HH.get(h,0)+d*d;k2=KL[pl]
    if pa!=k2[0]:KL[pl]=[pa,k2[0]]
   break
 if d>0 and(not e or d>=e[0]):T[k]=(d,fl,bs,bp)
 PS.discard(k5)
 if pl==1 and SN.get(k5,0)>1:bs+=CE[0]
 return bs
def choose(pos,lg):
 z=pos.split();a,b,c,w=[sum(1<<i for i in range(32)if z[0][i]==x)for x in"bBwW"];s=z[1]>'b';nc=int(z[2]);kp=(a,b,c,w,s);SN[kp]=SN.get(kp,0)+1
 if len(lg)<2:return lg[0]
 ND[0]=0;len(T)>99999 and T.clear();PS.clear();KL[:]=[[0,0]]*128;BD[0]=BB[0]
 ce=ev(a,b,c,w,s,nc);CE[0]=(25,-10)[ce<0]if ce else 0;bs=lg[0];k0=kp+(nc,)
 for d in range(1,99):
  try:sr(a,b,c,w,s,nc,d,-10**6,10**6,0)
  except O:break
 e=T.get(k0);bp=e and e[3]
 if bp:
  mv=''.join("abcdefgh"[F(i)]+str(i//4+1)for i in bp)
  if mv in lg:bs=mv
  for m in gen(a,b,c,w,s):
   if m[1]==bp:ck=(*m[0],1-s);SN[ck]=SN.get(ck,0)+1
 return bs
def post(p,b):
 r=q.Request(U+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 with q.urlopen(r)as x:return json.load(x)
g={"status":"x"}
while g["status"]!="done":
 g=post("/game",{});SN.clear();T.clear()
 while g["status"]=="your_move":g=post("/move",{"game":g["game"],"move":choose(g["position"],g["legal_moves"])})
