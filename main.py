import json,os,sys,urllib.request as u
E=os.environ["MAKEFUN_ENV_URL"]
M=100000;N=25000;V=130;T={};K=[[] for _ in range(256)];n=0
def I(r,f):return r*4+(f-r%2)//2 if 0<=r<8 and 0<=f<8 else-1
G=[]
for i in range(32):
 r=i//4;f=(i%4)*2+r%2;G.append(tuple((I(r+a,f+b),I(r+2*a,f+2*b))for a,b in((1,1),(1,-1),(-1,1),(-1,-1))))
A=[0,0,2,4,7,11,16,0];P=[0]*32;Q=[0]*32
for i in range(32):
 r=i//4;f=(i%4)*2+r%2;P[i]=A[r]+(3 if 2<=r<=5 and 2<=f<=5 else 0)-(f in(0,7))+(8 if r==0 and f in(2,6) else 4 if r==0 and f==4 else 0);Q[i]=3*(min(f,7-f)+min(r,7-r))-6
def C(b,w,k,s,q,p,c,o):
 t=w if s==0 else b;z=b|w;g=(k>>q)&1;d=range(4)if g else(range(2)if s==0 else range(2,4));f=0
 for j in d:
  a,l=G[q][j]
  if a<0 or l<0:continue
  if(t>>a)&1 and not(z>>l)&1:
   f=1
   if s==0:x=(b&~(1<<q))|(1<<l);y=w&~(1<<a)
   else:y=(w&~(1<<q))|(1<<l);x=b&~(1<<a)
   v=(k&~(1<<q))|(((k>>q)&1)<<l)
   if not g and((s==0 and l>=28)or(s==1 and l<4)):o.append((p+(l,),c+(a,)))
   else:C(x,y,v,s,l,p+(l,),c+(a,),o)
 if not f and len(p)>1:o.append((p,c))
def D(b,w,k,s):
 m=b if s==0 else w;o=[]
 while m:
  q=(m&-m).bit_length()-1;m&=m-1;C(b,w,k,s,q,(q,),(),o)
 return o
def L(b,w,k,s):
 o=D(b,w,k,s)
 if o:return o
 m=b if s==0 else w;z=b|w
 while m:
  q=(m&-m).bit_length()-1;m&=m-1;g=(k>>q)&1
  for j in(range(4)if g else(range(2)if s==0 else range(2,4))):
   a,_=G[q][j]
   if a>=0 and not(z>>a)&1:o.append(((q,a),()))
 return o
def Y(b,w,k,s,v):
 p,c=v;a,e=p[0],p[-1]
 if s==0:x=(b&~(1<<a))|(1<<e);y=w
 else:y=(w&~(1<<a))|(1<<e);x=b
 u=0
 for z in c:u|=1<<z
 if s==0:y&=~u
 else:x&=~u
 z=k&~(1<<a)&~u
 if(k>>a)&1 or(s==0 and e>=28)or(s==1 and e<4):z|=1<<e
 return x,y,z
def W(b,w,k,s):
 m=p=0
 for z,t in((b,1),(w,-1)):
  while z:
   q=(z&-z).bit_length()-1;z&=z-1
   j=q if t>0 else 31-q
   if(k>>q)&1:m+=t*V;p+=t*Q[j]
   else:m+=t*100;p+=t*P[j]
 v=m+p+m*(24-(b|w).bit_count())//96
 return v if s==0 else-v
class A_(Exception):pass
def O(b,w,k,m,t,p):
 o=[];d=set()
 if t in m:o.append(t);d.add(t)
 for v in sorted((x for x in m if x[1]),key=lambda x:-sum(V if(k>>c)&1 else 100 for c in x[1])):
  if v not in d:o.append(v);d.add(v)
 if p<256:
  for v in K[p]:
   if v in m and v not in d:o.append(v);d.add(v)
 for v in m:
  if v not in d:o.append(v)
 return o
def S(b,w,k,s,d,a,B,p,q):
 global n;n+=1
 if n>N:raise A_
 if q>39:return 0
 y=(b,w,k,s,q);e=T.get(y);t=None
 if e and e[0]>=d:
  _,g,c,v=e
  if g==0:return c
  if g==1:a=max(a,c)
  else:B=min(B,c)
  if a>=B:return c
 if d<=0:return Z(b,w,k,s,a,B,p,q)
 m=L(b,w,k,s)
 if not m:return-M+p
 if e:t=e[3]
 m=O(b,w,k,m,t,p);o=a;x=-M;v=m[0]
 for j in m:
  z=Y(b,w,k,s,j);c=-S(z[0],z[1],z[2],1-s,d-1,-B,-a,p+1,0 if j[1]else q+1)
  if c>x:x=c;v=j
  if x>a:a=x
  if a>=B:
   if not j[1] and p<256 and j not in K[p]:K[p]=[j]+K[p][:1]
   break
 if len(T)>200000:T.clear()
 T[y]=(d,(x<=o)*2+(x>=B),x,v)
 return x
def Z(b,w,k,s,a,B,p,q):
 global n;n+=1
 if n>N:raise A_
 t=W(b,w,k,s)
 if t>=B:return B
 if t>a:a=t
 c=D(b,w,k,s)
 if not c:
  if q>38:return 0
  if not L(b,w,k,s):return-M+p
  return a
 for j in O(b,w,k,c,None,0):
  z=Y(b,w,k,s,j);v=-Z(z[0],z[1],z[2],1-s,-B,-a,p+1,0)
  a=max(a,v)
  if a>=B:break
 return a
def X(b,w,k,s,q):
 global n
 m=L(b,w,k,s)
 if len(m)==1:return m[0]
 n=0;v=m[0];d=1
 try:
  while 1:
   m=O(b,w,k,m,v,0);a=-M;u=v;z=-M
   for j in m:
    y=Y(b,w,k,s,j);c=-S(y[0],y[1],y[2],1-s,d-1,-M,-a,1,0 if j[1]else q+1)
    if c>z:z=c;u=j
    if c>a:a=c
   v=u;d+=1
 except A_:pass
 return v
def P_(p,y):
 r=u.Request(E+p,data=json.dumps(y).encode())
 with u.urlopen(r)as s:return json.load(s)
def J(o):
 f,t,q=o.split();b=w=k=0
 for i,h in enumerate(f):
  if h=='b':b|=1<<i
  elif h=='B':b|=1<<i;k|=1<<i
  elif h=='w':w|=1<<i
  elif h=='W':w|=1<<i;k|=1<<i
 return b,w,k,t!='b',int(q)
def U(v):
 return"".join(chr(97+((q%4)*2+(q//4)%2))+str(q//4+1)for q in v[0])
while(g:=P_("/game",{}))["status"]!="done":
 while g["status"]=="your_move":
  b,w,k,s,q=J(g["position"]);g=P_("/move",{"game":g["game"],"move":U(X(b,w,k,s,q))})
print(f"done: {g.get('wins')} won, {g.get('draws')} drawn, {g.get('losses')} lost",file=sys.stderr)
