"""Quantitative inverse and angular weights on a previously certified open elliptic shape arc."""
from pathlib import Path
import hashlib
import json
import sys
from math import hypot
import numpy as np
from scipy.optimize import linprog
from flint import arb as A, acb as C, arb_poly as Poly, ctx
import r940_calibrate_the_three_complete_mirror_arcs_on_every_time_of_the_certified_118_chord_motion as arc
import r940_trace_the_complete_elliptic_curvature_shape_arcs_of_the_actual_118_piece_sphere as shape
import r940_118_physical_source as src

def maxabs(z):
    return abs(z).upper()

def restore(options, folder):
    cfg=json.loads((folder/'controls.json').read_text()); spec=cfg['sources'][0]
    fp=folder/spec['input']
    if hashlib.sha256(fp.read_bytes()).hexdigest()!=spec['sha']:raise ValueError('different physical motion')
    V,shared,K,n=arc.controls(cfg,np.load(fp));src.waist_k=shared
    cfg.update(L=A(str(cfg['length'])),C=A(str(cfg['perimeter_scale'])),k0=A(1),
               top=max(2*cfg['modes']+1,4*cfg['seam_order'],2*n),mesh=[A(str(k)) for k in cfg['knots']])
    rr=A(str(options['latitude']));az=A(options['angular_pi'][0])/options['angular_pi'][1]
    seg=next(i for i,(a,b) in enumerate(zip(cfg['mesh'],cfg['mesh'][1:])) if a<rr and rr<b)
    poses=[]
    for v in V:
        _,intercept,_=arc.angle_data(v[:n],options['panels'],options['degree'],cfg['C'])
        basis=shape.basis_on_ray(cfg,v[:n],az,intercept,options['panels'],options['degree'])
        poses.append(shape.material_jet(src.bernstein(cfg,v[n:],K).tolist(),seg,rr,basis,cfg['mesh']))
    rows=arc.cardinal_rows(cfg);rows+= [w[::-1] for w in rows[-2::-1]]
    nodes=[shape.combine(poses,w) for w in rows]
    P=[shape.polynomials(x,y) for x,y in zip(nodes,nodes[1:])]
    mix=A(str(cfg['fraction']))
    weights=[mix/18*(A(1)/2 if i in (0,18) else A(1))+(1-mix if i==9 else 0) for i in range(19)]
    def gram(x):return [sum(a*b for a,b in zip(x[j],x[k])) for j,k in ((0,0),(0,1),(1,1))]
    mats=[gram(x) for x in poses]
    W=[sum(q*g[i] for q,g in zip(weights,mats)) for i in range(3)]
    d=W[0].sqrt();c=W[1]/d;b=(W[2]-c*c).sqrt()
    signals=[]
    for X,Y in zip(nodes,nodes[1:]):
        jets=[[Poly([v,w-v]) for v,w in zip(a,q)] for a,q in zip(X[:2],Y[:2])]
        g,h,k=[v-w for v,w in zip(gram(jets),W)]
        aa=g*(1/W[0]);ab=(h*(1/d)-aa*c)*(1/b);bb=(k-ab*(2*c*b)-aa*(c*c))*(1/(b*b))
        signals.append((500*(aa-bb),1000*ab))
    ticks=[A(i)/cfg['den'] for i in cfg['breakpoints']]
    ticks+= [1-v for v in ticks[-2::-1]]
    return P,signals,ticks


def geometry(P,s):
    l,m,e=[p(s) for p in P]
    x=m/l; y=(e/l-x*x).sqrt()
    return C(x,y)


def positive_lower(values):
    return max([A(0),*values])


def base_prices(P,ticks):
    records=[];smallj=[];slices=4;zmod=A(0)
    for i,polys in enumerate(P):
        for j in range(slices):
            a,b=A(j)/slices,A(j+1)/slices
            box,D=shape.make_cell(polys,a,b)
            l=arc.transformed(polys[0],a,b-a)
            ld=max(maxabs(x) for x in shape.bern(l,3))
            dt=(ticks[i+1]-ticks[i])/slices
            rounds=(ticks[i]+a*(ticks[i+1]-ticks[i]),ticks[i]+b*(ticks[i+1]-ticks[i]))
            records.append((box,D,dt,ld,rounds))
            zmod=max(zmod,src.exact(float(np.max(box[:,3]))).sqrt().upper())
    def directed(c1,c2):
        # The tested binary64 direction is treated as an exact finite real coefficient.
        z=np.stack([c1[1],c2[1]])
        p=shape.middle(z.reshape(-1,4));unit=p/np.maximum(1e-290,np.linalg.norm(p,axis=1))[:,None]
        best=A(0)
        for n in [np.mean(unit,axis=0),*unit]:
            norm=(src.exact(n[0])**2+src.exact(n[1])**2).sqrt()
            if not norm>0:continue
            res=[]
            for c in (c1,c2):
                lo=src.exact(shape.projections(c[1],n)[0])
                res.append((lo/(norm*c[3]**2*c[2])).lower())
            best=max(best,min(res))
        return best
    for a,b in zip(records,records[1:]):
        smallj.append(directed(a,b))
    far=A(1e20);worst=None
    for i,c in enumerate(records):
        for j in range(i+2,len(records)):
            d=records[j];A0,B0=c[0],d[0]
            # First try a coordinate with direct outward extrema.
            gap=max(src.exact(float(np.min(B0[:,0])))-src.exact(float(np.max(A0[:,1]))),
                    src.exact(float(np.min(A0[:,0])))-src.exact(float(np.max(B0[:,1]))),
                    src.exact(float(np.min(B0[:,2])))-src.exact(float(np.max(A0[:,3]))),
                    src.exact(float(np.min(A0[:,2])))-src.exact(float(np.max(B0[:,3]))))
            if not gap>0:
                S,T=shape.middle(A0),shape.middle(B0);dirs=[np.mean(S,axis=0)-np.mean(T,axis=0)]
                for q in (S,T):
                    for k in range(4):
                        for h in range(k):
                            dd=q[k]-q[h];dirs.append([dd[1],-dd[0]])
                for n in dirs:
                    nrm=(src.exact(n[0])**2+src.exact(n[1])**2).sqrt()
                    if not nrm>0:continue
                    a0,a1=shape.projections(A0,n);b0,b1=shape.projections(B0,n)
                    gap=max(gap,((src.exact(b0)-src.exact(a1))/nrm).lower(),((src.exact(a0)-src.exact(b1))/nrm).lower())
            ratio=(gap/(d[4][1]-c[4][0])).lower()
            if ratio<far:far,worst=ratio,[i,j]
    local=min(smallj)
    return dict(local_Psi_speed_lower=str(local),all_disjoint_Psi_secant_lower=str(far),limiting_parts=worst,
                complex_shape_secant_lower=str((min(local,far)/(1+4*zmod*zmod).sqrt()).lower()))


def target_at(signals,ticks,i,s,which):
    if which=='clock':return C(ticks[i]+s*(ticks[i+1]-ticks[i])-A(1)/2)
    return C(signals[i][0](s),signals[i][1](s))


def corners(P,signals,ticks,epsilons,which):
    best=[(A(0),None) for e in epsilons]
    bestcross=(A(0),None)
    for i in range(1,len(P)):
        z=geometry(P[i],A(0));f=target_at(signals,ticks,i,A(0),which)
        for l in range(1,32):
            h=A(1)/(2**l)
            za=geometry(P[i-1],1-h);zb=geometry(P[i],h)
            fa=target_at(signals,ticks,i-1,1-h,which);fb=target_at(signals,ticks,i,h,which)
            a=z-za;b=zb-z
            if not abs(a)>0 or not abs(b)>0:continue
            det=abs(a.real*b.imag-a.imag*b.real)/(abs(a)*abs(b))
            if l==26 and det.lower()>bestcross[0]:bestcross=(det.lower(),i)
            d=abs((f-fa)/a-(fb-f)/b)
            radius=max(abs(z).upper(),abs(za).upper(),abs(zb).upper())
            y=min(z.imag.lower(),za.imag.lower(),zb.imag.lower())
            second=6*(1+radius*radius)/y**4
            for j,eps in enumerate(epsilons):
                mass=((d-2*eps*(1/abs(a)+1/abs(b)))/(second*(abs(a)+abs(b))/2)).lower()
                if mass>best[j][0]:best[j]=(mass,[i,l])
    return dict(kind=which,best_finite_turn_sine=[str(bestcross[0]),bestcross[1]],
                necessary_total_angular_weights=[[str(e),str(m),w] for e,(m,w) in zip(epsilons,best)])


def fit_finite_grid(P,signals,ticks,which,budgets):
    z=[];f=[]
    for i in range(len(P)):
        for s in [A(j)/8 for j in range(8)]+([A(1)] if i==len(P)-1 else []):
            x=geometry(P[i],s);v=target_at(signals,ticks,i,s,which)
            z.append(complex(float(x.real),float(x.imag)));f.append(complex(float(v.real),float(v.imag)))
    z=np.array(z);f=np.array(f);theta=np.arange(128)*np.pi/128
    K=(np.sin(theta)[None,:]-z[:,None]*np.cos(theta)[None,:])**(-2)
    B=np.vstack((K.real,K.imag,-K.real,-K.imag));g=np.r_[f.real,f.imag,-f.real,-f.imag]
    mat=np.vstack((np.column_stack((B,-np.ones(len(B)))),np.r_[np.ones(128),0]))
    out=[]
    for budget in budgets:
        result=linprog(np.r_[np.zeros(128),1.],A_ub=mat,b_ub=np.r_[g,budget],bounds=(0,None),method='highs')
        if result.success:
            w=result.x[:-1];out.append(dict(budget=budget,gridded_component_error=float(np.max(np.abs(B@w-g))),
                weight_mass=float(sum(w)),positive=[[k,float(v)] for k,v in enumerate(w) if v>0]))
    return out


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());folder=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True);ctx.prec=cfg['precision']
    P,f,t=restore(cfg,folder)
    data=base_prices(P,t)
    print('CERTIFIED TIME TO SHAPE LOWER SECANT',json.dumps(data),flush=True)
    e=[A(str(x)) for x in cfg['uniform_tolerances']]
    for which in ('clock','physical'):
        info=corners(P,f,t,e,which)
        data[which]=dict(lower_bounds=info,finite_fits=fit_finite_grid(P,f,t,which,cfg['budgets']))
        print('ANGULAR LOAD PRICES',json.dumps(info),json.dumps([[q['budget'],q['gridded_component_error']] for q in data[which]['finite_fits']]),flush=True)
        (out/'certified-inverse-time-and-positive-angular-load-prices.json').write_text(json.dumps(data,indent=2)+'\n')
if __name__=='__main__':main()
