"""Signed response to the interior control using the stored degree-six physical operator."""
import json,sys,tempfile,subprocess
from pathlib import Path
import numpy as np

notes=Path(__file__).resolve().parent
area=Path(sys.argv[1]).resolve()
prefix='2026-12-07-e68bc6c3-'
def change(s,a,b):
    if s.count(a)!=1:raise ValueError(a)
    return s.replace(a,b)
def shell():
    old=np.concatenate([np.asarray(json.loads((area/f'packed-{k}.json').read_text())) for k in range(4)])
    old=old[np.argsort(old[:,0])]
    if old[0,0]!=0 or np.any(old[1:,0]!=old[:-1,1]):raise ValueError('source clock')
    (area/'specific-load-head.json').write_text(json.dumps(old.tolist(),separators=(',',':')))
    s=(notes/(prefix+'R577-interior-shell-response.py')).read_text().split('def apply(kind):')[0]
    for a,b in [('np.zeros(25)','np.zeros(47)'),('65536','524288'),('d=np.zeros((len(u),3)','g3=np.zeros(len(u),dtype=np.longdouble)\n        d=np.zeros((len(u),3)'),
            ('m=(self.prefix[i]+self.partial(i,q-self.x[i]))/self.mass', '''m=(self.prefix[i]+self.partial(i,q-self.x[i]))/self.mass
            local=self.values[i]+(q-self.x[i])*self.n*(self.values[i+1]-self.values[i])
            g3-=jump*local/(self.mass*height*width)'''),
            ('7e-12+5e-10*h+1e-6*h*h','5e-14+1e-11*h+3e-8*h*h'),('P=b.Ball([gp,gpp*h],5e-10+1e-6*h+third*h*h/2)',
            'fourth=np.where(transitions,6.72e8,0.)\n        P=b.Ball([gp,gpp*h,np.asarray(g3,dtype=float)*h*h/2],1e-11+3e-8*h+.001*h*h+fourth*h**3/6)'),
            ('"ritz-clock.json"','"operator6-clock.json"'),('"ritz-coefficients.bin"','"operator6-all.bin"'),
            ('8,49,5','8,93,8'),('range(4)],dt,v[:,:,:,4]','range(7)],dt,v[:,:,:,7]'),
            ('core.cball(c,k),24,k','core.cball(c,k),46,k'),('slice(25)','slice(47)'),('(len(ix),25,1)','(len(ix),47,1)'),
            ('(len(L),25,10)','(len(L),47,10)'),('np.r_[cm[:,0],cm[-1,1],np.linspace','np.r_[cm[:,0],cm[-1,1],old[:,0],np.linspace'),
            ('    for a in out:a[:]=0','    # Fresh w+ files vanish on the complementary support.'),
            ('range(0,len(active),48)','range(0,len(active),8)'),('active[j:j+48]','active[j:j+8]')]:
        s=change(s,a,b)
    sc={'__file__':str(notes/(prefix+'R577-interior-shell-response.py'))};exec(s,sc);sc['prepare']()
    for a,b in [('specific-load.bin','shell-value.bin'),('specific-flux.bin','shell-flux.bin'),('specific-load-head.json','shell-clock.json')]:
        (area/a).rename(area/b)
validator=notes/(prefix+'R581-sixth-order-signed-residual.py')
s=change(validator.read_text(),'def edit(s,a,b):','shell()\ndef edit(s,a,b):')
if sys.argv[2:]!=['unit-shell']:raise ValueError('one retained signed physical column is required')
exec(compile(s,str(validator),'exec'),dict(globals(),__file__=str(validator)))
