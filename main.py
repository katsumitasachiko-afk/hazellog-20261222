import os,re
d=os.environ.get('MAKEFUN_INPUT_DIR','/input')
i=next(f for f in os.listdir(d)if f.endswith('.in'))
t=open(d+'/'+i).read()
s=sum(int(x)for L in t.splitlines()for x in re.findall(r'took=(\d{1,30})ms',L))
open(os.getenv('MAKEFUN_OUTPUT_DIR','/output')+'/'+i[:-3]+'.out','w').write(str(s)+'\n')