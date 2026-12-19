from integrate import *
from multiprocessing import Pool
def test(i):return est(8,2,791000+i,20,i%2)[0]
if __name__=='__main__':
 with Pool(5) as pool:
  x=np.array(pool.map(test,range(64)))
  print(x.mean(),x.std(ddof=1)/8)
