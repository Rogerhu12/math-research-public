"""Local physical B-spline/Fourier fields added to the third-jet repaired shell."""
import json
from pathlib import Path
import numpy as np
from scipy.interpolate import BSpline

class ParabolicField:
    def __init__(self,released,record):
        self.released=released
        self.bands=[]
        if isinstance(record,(str,Path)):record=json.loads(Path(record).read_text())
        for b in record:
            terms=b.get('terms') or [dict(m=0,pol=0,component=j,coefficients=b[k]) for k,j in [('radial',0),('vertical',2)]]
            c=np.column_stack([v['coefficients'] for v in terms]);c=np.pad(c,((3,3),(0,0)))
            self.bands.append((b['left'],b['right'],terms,BSpline(b['knots'],c,5,extrapolate=False)))
    def jets(self,y,u):
        y=np.asarray(y);ans=[v.copy() for v in self.released.jets(y,u)]
        for left,right,terms,s in self.bands:
            ids=np.where((y>=left)&(y<=right))[0]
            if not len(ids):continue
            controls=[s(y[ids],nu=d) for d in range(3)]
            for j,t in enumerate(terms):
                m,pol,comp=t['m'],t['pol'],t['component']
                trig=np.sin if pol else np.cos
                f,f1,f2=[m**k*trig(m*u+k*np.pi/2) for k in range(3)]
                for k,(i,a) in enumerate(((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))):
                    p=controls[i][:,j,None]
                    if comp==2:ans[k][ids,:,2]+=p*(f,f1,f2)[a]
                    elif a==0:ans[k][ids,:,0]+=p*f
                    elif a==1:
                        ans[k][ids,:,0]+=p*f1;ans[k][ids,:,1]+=p*f
                    else:
                        ans[k][ids,:,0]+=p*(f2-f);ans[k][ids,:,1]+=2*p*f1
        return tuple(ans)
