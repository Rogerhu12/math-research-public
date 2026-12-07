"""Resolve the remaining signed weak load into a central functional and its enclosure."""
from pathlib import Path
import sys
import numpy as np

notes=Path(__file__).resolve().parent
directory=Path(sys.argv[1]).resolve()
source=notes/'2026-12-07-e68bc6c3-R570-selected-split-residual.py'

def one(s,a,b):
    if s.count(a)!=1:
        raise ValueError('unmatched source stage '+a[:90])
    return s.replace(a,b)

body=source.read_text().replace('3.326e-15','2.62e-17')
body=one(body,'self.weak2=0.','self.weak2=0.;self.components=np.zeros(3);self.force_by_mode=np.zeros(len(j))')
body=one(body,'def add_piece(self,b,p,q,first,last,ix,tx):',
    'def add_piece(self,b,p,q,first,last,ix,tx,force_error):')
body=one(body,'P=b.Ball(p.c);Q=b.Ball(q.c)','''self.components+=np.array([fsum(h*np.sum(pe*pe/self.nu,axis=1)),fsum(h*np.sum(qe*qe/(self.nu*self.om),axis=1)),fsum(h*np.sum(force_error**2/(self.nu*self.om),axis=1))])
        self.force_by_mode+=np.sum(h[:,None]*force_error**2/(self.nu*self.om),axis=0)
        P=b.Ball(p.c);Q=b.Ball(q.c)''')
body=one(body,'splitting.add_piece(b,p,q,L[ix],R[ix],i,tx)','splitting.add_piece(b,p,q,L[ix],R[ix],i,tx,vol.e[:,:,0])')
body=one(body,'        return nodal,zero','''        print("MATERIAL25_SIGNED_COMPONENTS",dict(centralNodal=sqrt(omega),nodalArithmetic=sqrt(delta/.00003203295),centralZero=sqrt(z2),zeroArithmetic=sqrt(zr),coefficientRadius=err,fluxValueForce=np.sqrt(self.components).tolist(),forceModes=np.sqrt(self.force_by_mode).tolist()),flush=True)
        return nodal,zero''')
# Reuse the directed trial and its frozen radial shape. The new calculation has
# zero polar centers and uses the verified entire physical signed flux as an error.
marker="    exec(compile(original,str(notes/base),'exec'),"
body=one(body,marker,'''    original=original.replace("    data=np.fromfile(area/'negative-newton-nodes.bin',dtype='<f8')", """    for key,rs in [('south',srows),('north',cap['rows'])]:
        for rr in rs: rr[key]={'loQ128':'0','hiQ128':'0'}
    data=np.fromfile(area/'negative-newton-nodes.bin',dtype='<f8')""")
    lo=original.index("    scope['splitMeans']=False")
    hi=original.index("else:raise ValueError(stage)",lo)
    original=original[:lo]+"""    print('MATERIAL25_POLAR_VERIFIED_RESIDUAL',json.dumps(result,separators=(',',':')),flush=True)
"""+original[hi:]
    original=original.replace('3.326e-15','2.62e-17')
''' + marker)
sys.argv=[str(source),str(directory),'validate']
exec(compile(body,str(source),'exec'),{'__file__':str(source),'__name__':'__main__'})
