"""Two actual reflection meridians of the R607 scalar at both true roots."""
from pathlib import Path
import sys, hashlib
import numpy as np
from r508_material_scalar import Ball

src=Path(__file__).with_name('r634_original_physical_curvature_slopes.py').read_text()
prefix=src[:src.index('        Ct=(AAA')]
# Keep the original loader and scalar estimates. Substitute the two exact angular evaluations.
prefix=prefix[:prefix.index('    C,S=root_table(n)')]+'''
    a=Ball(.43)
    cc=Ball(np.array([1.,-1.]))
    J=3*(1+a*a+2*a*cc)/(1-a*a)
    k=np.arange(degree)[:,None]
    co=Ball(np.where((k*np.arange(2))%2==0,1.,-1.))
    return [co,co*0,-co*k*k*J*J,co*0],J

'''+prefix[prefix.index('def load_data('):]
exec(prefix+'''
        Q=-skin*C/V0.sqrt()
        R=(1-ut.at(sl)*ut.at(sl)).sqrt()
        values=[Q,R,Q-R]
        out.append(np.column_stack([nodes[:-1][sl],nodes[1:][sl]]+[a for z in values for a in z.hull()]))
    return np.concatenate(out)
''')
if __name__=='__main__':
    a=load_data(Path(sys.argv[1]),Path(sys.argv[2]),2)
    assert a.shape==(3484,12)
    for t in [4.671418214845624,5.45176731631273,6.230920331077978]:
        x=a[(a[:,0]<=t+2.1e-12)&(a[:,1]>=t-2.1e-12)]
        assert len(x)
        print('cut',t,'intersecting',len(x))
        for name,col,n in [('Q',2,2),('rotation',6,1),('difference',8,2)]:
            print(name,(x[:,col:col+n].min(axis=0)-1e-12).tolist(),
                  (x[:,col+n:col+2*n].max(axis=0)+1e-12).tolist())
