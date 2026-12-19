from itertools import product,combinations
from flint import acb,arb,arb_mat,ctx
ctx.prec=520
pi=arb.pi()
def volume(R):
 a=[]
 for i,j in [(0,1),(0,2),(1,2),(2,3),(1,3),(0,3)]:
  r=R[i,j]
  a.append(acb(-r,(1-r*r).sqrt()))
 def mul(s):
  v=acb(1)
  for i in s:v*=a[int(i)-1]
  return v
 q0=sum(mul(k) for k in ('14','25','36','126','135','234','456','123456'))
 q2=q0.conjugate()
 q1=4*sum(a[i].imag*a[i+3].imag for i in range(3))
 z=(-q1+4*R.det().sqrt())/(2*q2)
 def li(v):return v.polylog(2)
 L=li(z)+sum(li(z/mul(k)) for k in ('1245','1346','2356'))-sum(li(-z/mul(k)) for k in ('123','156','246','345'))
 L+=sum(a[i].log()*a[i+3].log() for i in range(3))
 val=-L.real/2+pi*((-q2).arg()+sum(x.arg() for x in a)/2)-3*pi*pi/2
 x=val/(2*pi*pi)
 x=x-x.floor()
 assert x>0 and x<.5,(x,z)
 return x
def ortho(C):
 R=arb_mat([[C[i,j]/(C[i,i]*C[j,j]).sqrt() for j in range(5)] for i in range(5)])
 P2=sum((arb(1)/4+R[i,j].asin()/(2*pi)) for i,j in combinations(range(5),2))
 P4=sum(volume(arb_mat([[R[i,j] for j in k] for i in k])) for k in combinations(range(5),4))
 return (1-P2/2+P4)/2
for m in [3,4,5]:
 n=m-1
 V=arb_mat([[min(i,j)+1 for i in range(m)] for j in range(m)])
 A=arb_mat(n,m)
 for i in range(1,m):
  A[i-1,m-i-1]=1
  for j in [i-1,i]:A[i-1,j]-=arb(1)/2
 P=arb_mat([[int(i==j) for i in range(n)] for j in range(n)])
 for block in ([[0,1]],[[0,1,2]],[[0,1,3],[2]])[m-3]:
  for i in block:
   for j in block:P[i,j]-=arb(1)/len(block)
 total=arb(0)
 for ss in product([1,-1],repeat=m-1):
  s=(1,)+ss
  S=arb_mat([[int(i==j)*s[i] for j in range(m)]for i in range(m)])
  Q=(S*V.inv()*S+4*A.transpose()*P*A).inv()
  R=arb_mat([[Q[i,j]/(Q[i,i]*Q[j,j]).sqrt() for j in range(m)] for i in range(m)])
  if m==3:p=arb(1)/8+sum(R[i,j].asin() for i,j in combinations(range(m),2))/(4*pi)
  if m==4:p=volume(R)
  if m==5:p=ortho(Q)
  total+=2*p*Q.det().sqrt()
 d=1 if m==3 else 2
 print(m*2,total*((2*m/pi)**d/(d+1)).sqrt())
