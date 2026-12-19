from scipy.special import ndtri
from scipy.stats import qmc
import numpy as np
from multiprocessing import Pool
def test(i):
 S=abs(np.cumsum(ndtri(qmc.Sobol(8,scramble=True,seed=i+107).random_base2(18)),axis=1))
 a,b,c,d,e,f,g,h=S.T
 x=g-(a+b+d-e)/2
 y=f-a+(g+h-b-c)/2
 return 8/np.pi*np.exp(-x*x-y*y).mean()
if __name__=='__main__':
 with Pool(6) as pool:
  a=np.array(pool.map(test,range(128)))
  print(a.mean(),a.std(ddof=1)/np.sqrt(len(a)))
