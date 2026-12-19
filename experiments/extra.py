from integrate import *
import multiprocessing as mp,csv
def job(args):
 m,t,k=args
 return [2*m,t,k,*est(m,t,10000000*m+10000*t+k,18 if m==8 and t==2 else 16,k%2)]
if __name__=='__main__':
 jobs=[(m,t,k) for k in range(16) for m in range(3,19) for t in range(2,settings(m)[0]) if settings(m)[0]%t==0 and t not in settings(m)[1]]
 with mp.Pool(7) as pool,open('extra.csv','w') as f:
  w=csv.writer(f);w.writerow(['base','divisor','rep','estimate','coefficient_of_variation'])
  for row in pool.imap(job,jobs):
   w.writerow(row);f.flush()
