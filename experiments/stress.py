from model import *
def sub(c):
 b=len(c)
 a=np.repeat(np.arange(b),c)
 diff=a[::-1]-a
 end=np.flatnonzero(diff>0)[-1]
 diff[end:-1]-=1
 return np.bincount(diff%b,minlength=b)
def predicted(c):
 m=len(c)//2
 l=np.cumsum(c[:m]);r=np.cumsum(c[::-1][:m])
 lo=np.minimum(l,r)-np.r_[0,np.maximum(l,r)[:-1]]
 w=abs(l-r)
 g=lo.copy();g[1:]+=w[-2::-1]
 y=np.zeros(m,dtype=int)
 for i in range(m):y[min(2*i,2*m-1-2*i)]=g[i]
 z=np.r_[y,y[::-1]];z[-1]+=w[-1]
 return z
rng=np.random.default_rng(20261219)
for m in range(3,19):
 b=2*m;L,_=settings(m)
 failures=outside=0
 for j in range(500):
  h=rng.integers(93,108,b)
  a=sub(h); ok=np.max(abs(np.r_[h[:m].cumsum(),h[::-1][:m].cumsum()]-np.tile(np.arange(1,m+1),2)*h.mean()))<h.mean()/4;outside+=int(not ok)
  if ok: assert np.array_equal(a,predicted(h))
  c=a.copy()
  for k in range(1,L+1):
   c=sub(c)
   ret=all(len({a[i] for i in o})==1 for o in orbits(m,k))
   if np.array_equal(a,c)!=ret:
    assert not ok;failures+=1;break
 print(b,500,outside,failures)
