import os,json,urllib.request as U
def init():
 b=['.']*64
 for y in range(8):
  for x in range(8):
   if(x+y)%2==0:b[y*8+x]='w'if y<3 else'b'if y>4 else'.'
 return b
def dirs(p):return[(-1,1),(1,1),(-1,-1),(1,-1)]if p.isupper()else[(-1,1),(1,1)]if p=='w'else[(-1,-1),(1,-1)]
def foe(p):return'b'if p.lower()=='w'else'w'
def caps(b,i):
 p=b[i];x,y=i%8,i//8;r=[]
 for dx,dy in dirs(p):
  tx,ty=x+2*dx,y+2*dy
  if 0<=tx<8 and 0<=ty<8:
   m,t=(y+dy)*8+x+dx,ty*8+tx
   if b[m].lower()==foe(p)and b[t]=='.':
    nb=b[:];nb[i]=nb[m]='.'
    pr=p=='w'and ty==7 or p=='b'and ty==0
    nb[t]=p.upper()if pr else p
    if pr:r.append([i,t])
    else:
     s=caps(nb,t);r+=[[i]+q for q in s]if s else[[i,t]]
 return r
def moves(b,s):
 c=[];q=[]
 for i,p in enumerate(b):
  if p.lower()!=s:continue
  c+=caps(b,i)
  for dx,dy in dirs(p):
   x,y=i%8+dx,i//8+dy
   if 0<=x<8 and 0<=y<8 and b[y*8+x]=='.':q.append([i,y*8+x])
 return c or q
def apply(b,path):
 b=b[:];p=b[path[0]];b[path[0]]='.'
 for a,c in zip(path,path[1:]):
  if abs(c-a)>9:b[(a+c)//2]='.'
 if p=='w'and path[-1]//8==7 or p=='b'and path[-1]<8:p=p.upper()
 b[path[-1]]=p;return b
def ev(b,s):
 return sum((300 if p.isupper()else 100+(i//8 if p=='w'else 7-i//8)*6)*(1 if p.lower()==s else-1)for i,p in enumerate(b)if p!='.')
N=0
def search(b,s,d,a,be):
 global N;N+=1;ms=moves(b,s)
 if not ms:return-99999-d
 if d==0 or N>25000:return ev(b,s)
 best=-10**9
 for m in sorted(ms,key=len,reverse=True):
  v=-search(apply(b,m),foe(s),d-1,-be,-a);best=max(best,v);a=max(a,v)
  if a>=be:break
 return best
def ranked(b,s):
 global N;N=0
 return[m for _,m in sorted(((-search(apply(b,m),foe(s),6,-10**9,10**9),m)for m in moves(b,s)),reverse=True)]
def name(p):return''.join(chr(97+i%8)+str(i//8+1)for i in p)
def pm(t):
 t=''.join(c for c in str(t).lower()if c.isalnum())
 return[(int(t[i+1])-1)*8+ord(t[i])-97 for i in range(0,len(t)-1,2)]
def find(d,ks):
 if isinstance(d,dict):
  for k in ks:
   if k in d:return d[k]
  for v in d.values():
   r=find(v,ks)
   if r is not None:return r
def board(v):
 if isinstance(v,list):
  if len(v)==8:v=[c for r in reversed(v)for c in r]
  v=''.join(str(c)[0]if str(c)else'.'for c in v)
 if isinstance(v,str):
  v=''.join(c for c in v if c in'wWbB.12xXoO-_')
  if len(v)>=64:
   return[{'1':'w','2':'b','x':'b','X':'B','o':'w','O':'W'}.get(c,c if c in'wWbB'else'.')for c in v[:64]]
def post(base,path,data):
 q=U.Request(base.rstrip('/')+path,data=json.dumps(data).encode(),headers={'Content-Type':'application/json'})
 try:
  with U.urlopen(q,timeout=9)as r:return json.loads(r.read()or b'{}')
 except Exception as e:
  try:return json.loads(e.read()or b'{}')
  except Exception:return{}
def play(base):
 for _ in range(9):
  st=post(base,'/game',{})
  if not st:break
  gid=find(st,['game','id'])
  b=board(find(st,['board','state','fen']))or init()
  s='b'if str(find(st,['color','side','turn'])).lower()in('b','black','2')else'w'
  for _ in range(99):
   ms=ranked(b,s)
   if not ms:break
   ok=0
   for m in ms:
    st=post(base,'/move',{'game':gid,'move':name(m)})
    if st and not find(st,['error'])and find(st,['ok','valid'])is not False:ok=1;break
   if not ok:break
   nb=board(find(st,['board','state','fen']))
   if nb:b=nb;continue
   om=find(st,['opponent_move','reply'])
   if om:b=apply(apply(b,m),pm(om));continue
   break
def test():
 assert len(moves(init(),'w'))>6
 b=['.']*64;b[18]='w';b[27]=b[45]='b';assert moves(b,'w')==[[18,36,54]]
 b=['.']*64;b[40]='w';b[49]=b[51]='b';assert moves(b,'w')==[[40,58]]
 b=['.']*64;b[36]='W';b[27]='b';assert moves(b,'w')==[[36,18]]
 b=init()
 for i in range(20):
  ms=ranked(b,'wb'[i%2])
  if not ms:break
  b=apply(b,ms[0])
 print('ok',name(ranked(init(),'w')[0]))
base=os.environ.get('ENV_URL')or os.environ.get('BASE_URL')
play(base)if base else test()
