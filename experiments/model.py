import numpy as np
from math import lcm,prod,pi
def orbits(m,t=1):
 a=set(range(1,m));o=[]
 while a:
  i=min(a);c=[]
  while i in a:
   c.append(i);a.remove(i)
   for _ in range(t):i=min(2*i,2*m-1-2*i)
  o.append(c)
 return o
def model(m,t=1):
 o=orbits(m,t)
 p=np.eye(m-1)
 for c in o:
  k=np.array(c)-1;p[np.ix_(k,k)]-=1/len(c)
 A=np.zeros((m-1,m))
 for i in range(1,m):
  A[i-1,m-i-1]=1;A[i-1,i-1:i+1]-=.5
 d=m-1-len(o)
 return d,(2*m/pi)**(d/2)/prod(map(len,o))**.5,A.T@p@A
def settings(m):
 L=lcm(*map(len,orbits(m)))
 div=[k for k in range(1,L) if L%k==0]
 d=min(model(m,t)[0] for t in div)
 return L,[t for t in div if model(m,t)[0]==d]
if __name__=='__main__':
 for m in range(3,19):
  L,t= settings(m)
  print(2*m,L,orbits(m),model(m)[0],t,model(m,t[0])[0])
