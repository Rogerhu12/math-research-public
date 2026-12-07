"""Use the new derivative enclosures with the original signed RHS and selected trial."""
from pathlib import Path
import json,sys,tempfile,subprocess
import numpy as np
area=Path(sys.argv[1]).resolve();here=Path(__file__).resolve().parent
prefix='2026-12-07-e68bc6c3-'
original=here/(prefix+'R580-material47-response-certification.py')
clock=np.array(json.loads((area/'ritz-clock.json').read_text()))
N=len(clock);degree=6
coeff=np.memmap(area/'ritz-coefficients.bin',dtype='<f8',mode='r',shape=(N,8,97,4))
full=np.memmap(area/'operator6-all.bin',dtype='<f8',mode='w+',shape=(N,8,93,8))
seen=set();ix={(c[0],c[1]):i for i,c in enumerate(clock)};times=[None]*N
for k in range(4):
    c=np.array(json.loads((area/f'operator6-{k}.json').read_text()))
    model=np.memmap(area/f'operator6-{k}.bin',dtype='<f8',mode='r',shape=(len(c),7,93,8))
    for row in c:
        i=ix[row[0],row[1]]
        if i in seen: raise ValueError('repeated cell')
        seen.add(i); loc=int(clock[i,2])
        full[i,:7]=model[int(row[2])]
        full[i,7,:,3:7]=0
        full[i,7,:,:3]=coeff[loc,7,:93,:3];full[i,7,:,7]=coeff[loc,7,:93,3]
        t=row.tolist();t[2]=i;times[i]=t
if len(seen)!=11906 or not np.isfinite(full).all():raise ValueError('incomplete physical clock')
full.flush();del full
(area/'operator6-clock.json').write_text(json.dumps(times,separators=(',',':')))
def edit(s,a,b):
    if s.count(a)!=1:raise ValueError(a)
    return s.replace(a,b)
s=original.read_text()
for a,b in [("data.read('ritz-clock.json')","data.read('operator6-clock.json')"),("area/'ritz-coefficients.bin'","area/'operator6-all.bin'"),
    ("len(clock),8,97,4","len(clock),8,93,8"),("range(3)],tt,block[:,:,:,3]","range(7)],tt,block[:,:,:,7]"),
    ("range(3)],tt,cl[:,6,None,None]","range(7)],tt,cl[:,10,None,None]"),("cl[:,7+k,None,None]","cl[:,11+k,None,None]"),
    ("range(3)],tt,cl[:,10,None,None]","range(7)],tt,cl[:,18,None,None]")]:
    s=edit(s,a,b)
with tempfile.NamedTemporaryFile(dir=here,suffix='.py',mode='w') as new:
    new.write(s);new.flush()
    for role in sys.argv[2:]:
        args=[str(area),role]
        proc=subprocess.run([sys.executable,new.name,*args],stdout=subprocess.PIPE,text=True,check=True)
        print(proc.stdout,end='',flush=True);(area/(role+'.log')).write_text(proc.stdout)
        for target in ['R581-graded-particular-residual.py','R581-positive-nodal-residual.py']:
            text=(here/(prefix+target)).read_text().replace(original.name,Path(new.name).name)
            with tempfile.NamedTemporaryFile(dir=here,suffix='.py',mode='w') as f:
                f.write(text);f.flush();subprocess.run([sys.executable,f.name,*args],check=True)
