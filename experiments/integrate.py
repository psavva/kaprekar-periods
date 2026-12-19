from model import *
from scipy.special import ndtr,ndtri
from scipy.stats import qmc
import sys
def est(m,t,seed,power,reverse=False):
 d,scale,M=model(m,t)
 F=np.eye(m)-np.eye(m,k=-1)
 J=F.T@F+4*M
 if reverse:J=J[::-1,::-1]
 C=np.linalg.cholesky(np.linalg.inv(J))
 u=qmc.Sobol(m,scramble=True,seed=seed).random_base2(power).T.copy()
 w=np.ones(u.shape[1])*2*scale*C.diagonal().prod()
 for i in range(m):
  y=C[i,:i]@u[:i] if i else np.zeros(len(w))
  p=ndtr(y/C[i,i])
  u[i]=-ndtri(u[i]*p)
  x=y+C[i,i]*u[i]
  w*=p
  if i:w*=1+np.exp(-2*last*x)
  last=x
 return w.mean(),w.std()/w.mean()
if __name__=='__main__':
 for m in range(3,19):
  for t in sorted(set([1]+settings(m)[1])):
   print(2*m,t,*[tuple(round(j,5) for j in est(m,t,91234,15,r))for r in (False,True)],flush=True)
