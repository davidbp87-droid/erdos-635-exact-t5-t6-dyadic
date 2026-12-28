import numpy as np, json, sys
from fractions import Fraction
from scipy.optimize import linprog
from scipy.sparse import lil_matrix
def build(t,N):
 adj=[set() for _ in range(N+1)];e=set();d=t
 while 2*d<=N:
  k=1
  while (k+1)*d<=N:e.add((k*d,(k+1)*d));k+=1
  d+=1
 for u,v in e:adj[u].add(v);adj[v].add(u)
 tris=set()
 for u,v in e:
  for w in adj[u]&adj[v]:tris.add(tuple(sorted((u,v,w))))
 cons=[tuple(sorted(x)) for x in e]+sorted(tris)
 return e,cons
def solve(t,N):
 e,cons=build(t,N)
 A=lil_matrix((len(cons),N))
 for i,c in enumerate(cons):
  for v in c:A[i,v-1]=1
 res=linprog(-np.ones(N),A_ub=A.tocsr(),b_ub=np.ones(len(cons)),bounds=[(0,1)]*N,method='highs')
 print(t,N,'LP',-res.fun,'cons',len(cons),flush=True)
 w=-np.array(res.ineqlin.marginals); z=-np.array(res.upper.marginals)
 print('w nonzero',np.sum(w>1e-9),'z nonzero',np.sum(z>1e-9),'sum',w.sum()+z.sum())
 vals=sorted(set(np.round(w[w>1e-9],6)))
 print('w values',vals[:30]); print('z values',sorted(set(np.round(z[z>1e-9],6)))[:30])
 # round to nearest 1/12
 def rnd(x):
  import math
  return Fraction(math.ceil((x+1e-10)*1000000),1000000)
 cert=[]
 for c,wi in zip(cons,w):
  if wi>1e-9:cert.append((list(c),str(rnd(float(wi)))))
 zc=[(i+1,str(rnd(float(z[i])))) for i in range(N) if z[i]>1e-9]
 # exact verify
 cover=[Fraction(0)]*(N+1); total=Fraction(0)
 for c,ws in cert:
  f=Fraction(ws);total+=f
  for v in c:cover[v]+=f
 for v,zs in zc:
  f=Fraction(zs);total+=f;cover[v]+=f
 print('rounded total',total,float(total),'min cover',min(cover[1:]))
 return cert,zc,total
if __name__=='__main__':
 t=int(sys.argv[1]);Ns=[int(x) for x in sys.argv[2:]]
 out={}
 for N in Ns:
  cert,zc,total=solve(t,N);out[str(N)]={'cliques':cert,'vertex':zc,'total':str(total)}
 json.dump(out,open(f'/home/hatch/workspace/erdos-research/w3-work/cert_t{t}.json','w'))
