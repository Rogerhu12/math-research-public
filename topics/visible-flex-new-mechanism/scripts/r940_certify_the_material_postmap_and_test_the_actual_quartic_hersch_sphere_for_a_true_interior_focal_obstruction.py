"""Prove a recorded material postmap stays positive and test intermediate true focal radii on its physical sphere."""
import json
import numpy as np
from flint import arb
import r940_refine_only_the_remaining_material_and_time_cells_of_the_balanced_sphere_and_test_actual_representative_contacts as prior
import r940_certify_the_true_inverse_material_witnesses_and_the_physical_tube_of_the_joined_five_hersch_spheres as directed

dy=prior.dy
dot,cross,unit=directed.dot,directed.cross,directed.unit

def tensor(c):
    u,v,a,b,d=c
    q=arb(2).sqrt();k=arb(6).sqrt()
    return [[u/q+v/k,a/q,b/q],[a/q,-u/q+v/k,d/q],[b/q,d/q,-2*v/k]]


def spectral(S):
    estimate=float(np.linalg.norm(np.array([[float(x.mid()) for x in row] for row in S]),2))
    h=dy(estimate)+arb('1e-9')
    for sign in (-1,1):
        A=[[h*(i==j)+sign*x for j,x in enumerate(row)] for i,row in enumerate(S)]
        assert A[0][0]>0 and A[0][0]*A[1][1]-A[0][1]**2>0 and dot(A[0],cross(A[1],A[2]))>0
    return h


def post_row(row):
    c=[dy(x) for x in row]
    return c[:3],c[3:6],tensor(c[6:11]),tensor(c[11:])


def post_bounds(C):
    a=b=arb(0)
    for row in C:
        A,B,S,T=post_row(row)
        u=dot(A,A).sqrt();v=dot(B,B).sqrt();m=spectral(S);n=spectral(T)
        a+=u+v+m+n;b+=2*u+v+4*m+2*n
    t=1/(1+a*a).sqrt();low=t*(t-b);assert low>0
    return low**2,1/low


def post_value(y,parts):
    A,B,S,T=parts;sy=[dot(row,y) for row in S];ty=[dot(row,y) for row in T]
    da,ds=dot(A,y),dot(sy,y);c1,c2=cross(y,B),cross(y,ty)
    return unit([v+x-v*da+r-v*ds+z+k for v,x,r,z,k in zip(y,A,sy,c1,c2)])


def focal_witnesses(fields,P,axes,E0,M0,off,D0,cfg,out):
    n=cfg['focal_grid']
    rule=prior.mass.WorldGrid.axes(None,2*n,False,False)
    ids=np.arange(2*n*n,dtype=np.int64)
    table=np.stack([prior.full.cert.sample.sparse_grid(rule,ids,blob,n) for blob in fields])
    candidates=[[] for _ in range(3)];scales={}
    for t in np.linspace(0,1,cfg['focal_times']):
        x=2*t-1;m=4*t*(1-t);w=np.array([1-t,t,m,m*x,m*m]);field=np.einsum('i,iabc->abc',w,fields)
        (A,M),_,_=prior.initial.price.true_moments(field);sc=(E0/(M*M-4*arb.pi()*A)).sqrt()
        d=off+(M0-sc*M)/(4*arb.pi());scales[t]=(sc,d)
        q=prior.ratemode(np.einsum('i,ijc->jc',w,table),float(sc.mid()),float(d.mid()))
        for k in range(3):
            for j in np.argsort(q[:,k])[:6]:
                th=(j//(2*n))*np.pi/n;ph=(j%(2*n))*np.pi/n
                y=[np.sin(th)*np.cos(ph),np.sin(th)*np.sin(ph),np.cos(th)]
                candidates[k].append((float(q[j,k]),float(t),int(j),y))
    axis=[[dy(x) for x in row] for row in axes]
    answers=[];failed=False
    for k,rows in enumerate(candidates):
        used=[]
        for _,t,_,y in sorted(rows):
            if any(abs(u-t)<.025 and np.dot(y,p)>.992 for u,p in used):continue
            s=dy(t);m=4*s*(1-s);ws=[1-s,s,m,m*(2*s-1),m*m]
            coefficients=[sum(f*dy(v) for f,v in zip(ws,values)) for values in P.T]
            val=prior.bridge.section_values(y,coefficients,axis,*scales[t])
            if val is None or val[k] is None:continue
            q=val[k];answers.append([k,t,y,str(q)]);used.append((t,y))
            if k<2 and q>0 and q<D0.lower()/10:failed=True
            if len(used)>=cfg['focal_witness_count']:break
    print('TRUE POSITIVE NEGATIVE AND SUPPORT RADII AT THE WORST INTERMEDIATE SITES',answers,'actual focal failure',failed,flush=True)
    (out/'directed-actual-intermediate-focal-witnesses.json').write_text(json.dumps(dict(addresses=answers,failure=failed)))
    return failed
