from model import *
import csv
data=np.vstack([np.loadtxt(f,delimiter=',',skiprows=1) for f in ['replicates.csv','extra.csv']])
low={int(line.split()[0]):line.split('[')[1].split()[0][:18] for line in open('small.txt')}
with open('Even-base-coefficients.csv','w') as f:
 w=csv.writer(f)
 w.writerow(['base','full_period','period_divides','rank','exponent','coefficient','method','estimated_standard_error','leading_for_shorter_periods','fixed_point','orbits_excluding_zero'])
 for m in range(3,19):
  L,ts=settings(m)
  for t in range(1,L):
   if L%t:continue
   d=model(m,t)[0];x=data[(data[:,0]==2*m)&(data[:,1]==t),3];assert len(x)>=16
   est,se=x.mean(),x.std(ddof=1)/np.sqrt(len(x))
   method='scrambled Sobol'
   if 2*m in low:est,se,method=low[2*m],'','ball arithmetic (rounded display)'
   if (m,t)==(8,2):est,se=open('refined.txt').read().split();method='refined scrambled Sobol'
   w.writerow([2*m,L,t,d,d/2,est,method,se,t in ts,t==1,str(orbits(m,t))])
