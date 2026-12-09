"""Symmetric C2 compact world fields placed at actual remaining tensor errors."""
import numpy as np
from r940_sew_a_complete_developable_polar_disk_to_the_actual_185_step_sphere_using_only_jets_from_one_side import J,jvars

def choose_centers(s,u,values,edge):
    angle=np.arctan2(np.abs(np.sin(u)),np.abs(np.cos(u)))
    centers=[]
    for mode in (0,1,2,3):
        added=0
        for i in np.argsort(values[:,mode])[::-1]:
            x,theta=float(s[i]),float(angle[i])
            w=min(.115,.82*x,.82*(edge-x))
            if w<.022:continue
            if any(((x-a)/.085)**2+((theta-b)/.27)**2<1 for a,b,_ in centers):continue
            centers.append((x,theta,w));added+=1
            if added==5:break
    return np.array(centers,dtype=float).reshape(-1,3)

def orbit_columns(s,u,centers):
    R,T=jvars(s,u)
    columns=[]
    for x,theta,w in centers:
        vectors=[np.zeros((len(s),6)) for _ in range(3)]
        for a,sgx,sgz in ((theta,1,1),(-theta,1,-1),(np.pi-theta,-1,1),(np.pi+theta,-1,-1)):
            d=1-((R-x)/w)**2-(2/.46*(.5*(T-a)).sin())**2
            nonnegative=J.raw(tuple(np.where(d.v>0.,q,0.) for q in d.q))
            basis=np.stack((nonnegative**3).q,axis=1)
            for ax,sgn in enumerate((sgx,1,sgz)):
                vectors[ax]+=sgn*basis
        for ax,vals in enumerate(vectors):
            columns.append((ax,vals*(w/.115)**2))
    return columns
