from integrate import *
import multiprocessing as mp,csv
def job(args):
 m,t,k=args
 return [2*m,t,k,*est(m,t,10000000*m+10000*t+k,18 if m==8 and t==2 else 16,k%2)]
if __name__=='__main__':
 jobs=[(m,t,k) for k in range(64) for m in range(3,19) for t in sorted(set([1]+settings(m)[1])) if k<16 or (m==8 and t==2)]
 with mp.Pool(7) as pool,open('replicates.csv','w') as f:
  w=csv.writer(f);w.writerow(['base','divisor','rep','estimate','coefficient_of_variation'])
  for row in pool.imap(job,jobs):
   w.writerow(row);f.flush()
