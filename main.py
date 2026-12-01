import os,json,urllib.request as u
U=os.getenv("MAKEFUN_ENV_URL")or""
M=100000
Z=[(i+1)*0x9E3779B97F4A7C15%(1<<64)for i in range(161)]
T=[[-1]*4 for _ in range(32)];J=[[(-1,-1)]*4 for _ in range(32)];N=[[-1]*32 for _ in range(32)]
P=[-1,8,4,8,0,0,0,-1,1,5,5,2,4,7,7,3,6,10,10,7,11,14,14,10,15,16,16,16,0,0,0,-1]
for s in range(32):
 r=s>>2;f=(s&3)*2+(r&1)
 for d in range(4):
  a=1 if d<2 else-1;b=2*(d%2)-1
  x,y=r+a,f+b
  if 0<=x<8 and 0<=y<8:T[s][d]=x*4+(y>>1)
  x+=a;y+=b
  if 0<=x<8 and 0<=y<8:t=x*4+(y>>1);m=(r+a)*4+((f+b)>>1);J[s][d]=(t,m);N[s][t]=m
H={};O=B=L=W=0;K=[0]*802;Y=[0]*1024
def h(c,t):return abs(c)!=2 and(t>=28 if c>0 else t<4)
def i(b,p):
 m=v=0
 for x,y in zip(p,p[1:]):
  if(y>>2)-(x>>2)in(2,-2):
   q=N[x][y];m|=1<<q;v+=130 if abs(b[q])==2 else 100
 return m,v
def F(b,c,w,s,p,o):
 a=0
 for d in w:
  t,m=J[c][d]
  if t<0 or b[t]:continue
  j=b[m]
  if j==0 or(j>0)==(s>0):continue
  a=1;u=b[c];b[c]=0;b[m]=0;b[t]=u;p.append(t)
  if h(u,t):o.append(tuple(p))
  else:F(b,t,w,s,p,o)
  p.pop();b[t]=0;b[m]=j;b[c]=u
 if not a and len(p)>1:o.append(tuple(p))
def G(b,s):
 c=[];q=[]
 for x,p in enumerate(b):
  if p==0 or(p>0)!=(s>0):continue
  k=p in(2,-2);w=(0,1,2,3)if k else(0,1)if s>0 else(2,3);a=[]
  F(b,x,w,s,[x],a)
  for t in a:c.append((t,*i(b,t),h(p,t[-1])))
  q+=[((x,t),0,0,h(p,t))for d in w if(t:=T[x][d])>=0 and b[t]==0]
 return c if c else q
def z(c,x):
 global W;W^=Z[(c+2)*32+x]
def D(b,v):
 p,m,_,k=v;o=b[p[0]];z(o,p[0]);b[p[0]]=0;c=[]
 while m:
  s=(m&-m).bit_length()-1;m&=m-1;z(b[s],s);c.append((s,b[s]));b[s]=0
 t=p[-1];u=(2 if o>0 else-2)if k else o;z(u,t);b[t]=u
 return c,o
def R(b,v,c,o):
 p=v[0];t=p[-1];z(b[t],t);b[t]=0
 for s,x in c:z(x,s);b[s]=x
 z(o,p[0]);b[p[0]]=o
def E(b,s,q):
 a=y=o=n=0
 for x,c in enumerate(b):
  if c:
   n+=1
   r=x>>2;f=(x&3)*2+(r&1)
   g=1 if c>0 else-1;w=(0,1,2,3)if abs(c)==2 else(0,1)if c>0 else(2,3)
   for d in w:
    t=T[x][d]
    if t>=0 and b[t]==0:o+=g;break
   v=100 if abs(c)==1 else 130;w=P[x]if c==1 else P[31-x]if c==-1 else 3*(min(f,7-f)+min(r,7-r))-6;a+=v*g;y+=w*g
 v=(a+y+o*6)*s
 if a*s<=0:v+=(24-n)*3+q*2
 return v
def S(b,s,d,a,e,p,q,g):
 global O,B
 O+=1
 if O>=12000:B=1;return 0
 if q>=40 or g>=400:return 0
 k=(W^(Z[160]if s<0 else 0),q);t=H.get(k)
 if t:
  if t[0]>=d:
   r=t[2]
   if t[1]==0 or(t[1]==1 and r>=e):return r
 m=G(b,s)
 if not m:return -M+p
 if d<=0 and not m[0][1]:return E(b,s,q)
 m.sort(key=lambda u:-(500000+u[2]if u[1] else 400000 if u[3] else 300000 if K[p*2]==u or K[p*2+1]==u else Y[u[0][0]*32+u[0][-1]]))
 a0=a;f=-M-1
 for u in m:
  c,x=D(b,u);r=-S(b,-s,d-1,-e,-a,p+1,0 if u[1] else q+1,g+1);R(b,u,c,x)
  if B:return 0
  if r>f:f=r
  if r>a:a=r
  if a>=e:
   if not u[1]:
    if K[p*2]!=u:K[p*2+1]=K[p*2];K[p*2]=u
    Y[u[0][0]*32+u[0][-1]]+=d*d+1
   break
 if len(H)<200000:H[k]=(d,(f>=e)-(f<=a0),f)
 return f
def X(b,s,l,q,g):
 global O,B,W
 if len(l)==1:return l[0]
 W=0
 for x,c in enumerate(b):
  if c:z(c,x)
 O=0;B=0;f=l[0];d=1
 while d<65:
  a=-M-1;r={}
  for u in l:
   c,o=D(b,u);v=-S(b,-s,d-1,-M-1,-a,1,0 if u[1] else q+1,g+1);R(b,u,c,o)
   if B:break
   r[u]=v
   if v>a:a=v
  if B:break
  l.sort(key=lambda u:-r[u]);f=l[0]
  d+=1
 return f
def q(a,b):
 return json.load(u.urlopen(U+a,json.dumps(b).encode(),timeout=30))
def main():
 if not U:return
 while 1:
  try:g=q("/game",{})
  except Exception:continue
  if g["status"]=="done":break
  while g["status"]=="your_move":
   l=g.get("legal_moves")or[]
   if not l:break
   try:
    b=[[0,1,2,-1,-2][".bBwW".find(c)]for c in g["position"].split()[0]];s=1 if g["colour"][0]=="b" else-1;v=X(b,s,[(p,*i(b,p),h(b[p[0]],p[-1]))for p in[tuple((ord(m[j+1])-49)*4+((ord(m[j])-97)>>1)for j in range(0,len(m),2))for m in l]],g["no_capture_plies"],g["plies"]);w="".join("abcdefgh"[(x&3)*2+((x>>2)&1)]+str((x>>2)+1)for x in v[0])
   except Exception:w=l[0]
   for m in(w,l[0]):
    try:g=q("/move",{"game":g["game"],"move":m});break
    except Exception:pass
   else:
    try:g=q("/game",{})
    except Exception:g={"status":"done"}
    break
__name__=="__main__"and main()
