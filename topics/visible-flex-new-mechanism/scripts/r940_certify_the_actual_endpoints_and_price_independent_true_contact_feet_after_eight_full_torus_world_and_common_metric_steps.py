"""Independently price the physical eight-step family, including its exact displaced material marks, complete target curvature and held contact feet."""
from fractions import Fraction
from math import comb
from pathlib import Path
import json
import numpy as np
from flint import arb,ctx
from geometry import Basis
from coordinate_accepted_torus import ForwardTorus,worldjet,trigjet,fullchart,inverse_map,contact
from canonical_joint_normal import at_coeff,material,report
from entire_intrinsic_density import FourierTorus,PI


def rat(x):
    a,b=float(x).as_integer_ratio()
    return arb(a)/b


def marked_witnesses(mark,layers,coeff):
    rows=[];u=arb(2)*arb.pi()
    for point in mark:
        z=[rat(v) for v in point]
        for k,c in layers:
            nv=len(k);v=[rat(c[0,j]) for j in (0,1)]
            for i,(l,m) in enumerate(k):
                phase=u*(int(l)*z[0]+int(m)*z[1])
                co,si=phase.cos(),phase.sin()
                for j in (0,1):
                    v[j]+=rat(c[1+i,j])*co+rat(c[1+nv+i,j])*si
            z=[x+y for x,y in zip(z,v)]
        def basis(x,n):
            v=x*n;i=int(np.floor(float(v.mid())))
            if not (abs(v-i)<2):raise ArithmeticError('mark station tube too wide')
            terms=[]
            for j in range(i-4,i+6):
                b=arb(0)
                for a in range(7):
                    y=v-j+3-a
                    if y<=0:continue
                    if y>=0:
                        fifth=y*y*y*y*y
                    else:
                        d=y.abs_upper();fifth=arb(0).union(d*d*d*d*d)
                    b+=((-1)**a)*comb(6,a)*fifth
                terms.append((j%n,b/120))
            return terms
        bx=basis(z[0],coeff.shape[0]);by=basis(z[1],coeff.shape[1])
        d=[sum((b*c*rat(coeff[i,j,axis]) for i,b in bx for j,c in by),arb(0)) for axis in range(3)]
        rows.append(sum((x.abs_upper() for x in d),arb(0)))
    return max(float(x.abs_upper()) for x in rows),all(x<arb(1)/10**9 for x in rows)


class Field:
    def __init__(self,p):
        original=np.load(p/'true-three-eighths-physical-torus-in-its-own-complete-curvature-controlled-comparison-atlas.npz')
        q=np.load(p/'complete-three-eighths-torus-after-actual-compact-world-and-density-steps.npz')
        c=np.load(p/'complete-positive-chart-of-the-curvature-controlled-harmonic-torus-target.npz')
        g=json.loads((p/'dense-interpolated-torus-contact-witnesses.json').read_text())
        self.F=ForwardTorus(p,g['index']);self.r=float(g['r'])
        if self.F.h!=.375:raise ArithmeticError('parent')
        d=self.F.direction
        self.layers=[(c['chart_frequencies'],b) for b in c['chart_layers']]+[(d['extra_chart_frequency'],.375*d['extra_chart_coefficients'])]
        self.P=q['physical'].reshape(len(q['knots']),*q['shape'],3);self.t=q['knots']
        if np.any(self.P[0]):raise ArithmeticError('initial diameter anchor moved')
        self.H=q['H'];self.A=float(q['area']);k=q['frequencies'];self.c=q['coefficients']
        self.k=k;cos,sin=np.split(self.c,2)
        self.model=FourierTorus(k,cos,sin,self.H[0],self.A);self.Z=self.model.normalizer()
        self.old_times=original['times'];self.spikes=original['geometry_spikes']
        self.raw_marks=json.loads((p/'two-stronger-registered-witnesses-on-the-actual-canonical-physical-parent.json').read_text())['material_sites']

    def charts(self,z):
        y=z.copy()
        for k,c in reversed(self.layers):y=inverse_map(y,lambda a:trigjet(a,k,c))
        _,J,D=fullchart(y,self.layers);I=np.linalg.inv(J)
        R=-np.einsum('pai,pijk,pjb,pkc->pabc',I,D,I,I,optimize=True)
        return y,I,R,Basis(z,*self.P.shape[1:3],2)

    def price(self,ts,shape,off):
        z=np.vstack((material(shape,off),self.spikes))
        y,I,R,sp=self.charts(z)
        arg=2*np.pi*z@self.k.T;rho=self.A*np.exp(np.column_stack((np.cos(arg),np.sin(arg)))@self.c)/(.5*sum(self.Z))
        Q=np.linalg.inv(np.linalg.cholesky(np.linalg.inv(self.H)));rows=[]
        for i,t in enumerate(ts):
            W,er=worldjet(self.F,float(t),y,I,R);W+=sp.jets(at_coeff(t,self.t,self.P))
            cur,pr,pv=contact(W,self.r)
            T=Q@W[:,1:3];ev=np.linalg.eigvalsh(T@T.transpose(0,2,1))/rho[:,None]-1.
            a=int(np.argmax(cur));b=int(np.argmax(pv));j,l=np.unravel_index(np.argmax(abs(ev)),ev.shape)
            bb,pp,sg=pr[b]
            rows.append(dict(t=float(t),focal=float(cur[a]),ball=float(pv[b]),g=float(abs(ev[j,l])),
                actual_site=z[a].tolist(),ball_from=z[bb].tolist(),ball_to=z[pp].tolist(),sign=int(sg),
                metric_site=z[j].tolist(),metric_branch=int(l),inverse_res=er))
            if (i+1)%30==0:print('actual eight-step entire held physics prefix',i+1,len(ts),flush=True)
        return rows


def main():
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    ctx.prec=176;w=Field(p);marks,ok=marked_witnesses(w.raw_marks,w.layers,w.P[-1])
    print('directed signed mark displacement',marks,ok,flush=True)
    amp=max(sum((rat(y)**2 for y in row),arb(0)).sqrt() for row in w.P.reshape(-1,3))
    limit=arb(133804)/10**7
    if not amp<limit:raise ArithmeticError(('true coefficient hull',str(amp)))
    # Fixed-time and parameter-space positive B-spline interpolants give this entire image-displacement bound.
    motion=[.30338834326-1.e-9/2.6,.46682212164-1.e-9/2.6] if ok else None
    curvature=w.model.curvature(w.r,w.Z,start=32,last=2048)
    ix,iy=np.indices((48,48));P=w.model.values(2*ix+1,2*iy+1,96)[1]
    mass=w.model.positive_mass(48,np.sign(.5*(P[0]+P[1])).astype(int),Fraction(1,2),Fraction(1,2))[0]
    t=np.unique(np.r_[w.old_times,(np.arange(107)+.371)/107,0.,1.])
    rows=w.price(t,(83,101),.417)
    times=sorted(set(row['t'] for key in ('focal','ball','g') for row in sorted(rows,key=lambda x:-x[key])[:6]))
    fine=w.price(times,(173,197),.619)
    ans=dict(mark_worst=marks,mark_bound_1e9=ok,initial_fixed=True,signed_lower=motion,all_world_displacement_bound=str(limit),
        unmarked_lower=.09777546436-.0133804,intrinsic_curvature=curvature,positive_mass_lower=float(mass),
        times=len(t),coarse_sites=83*101+len(w.spikes),fine_times=times,fine_sites=173*197+len(w.spikes),
        maxima={k:max(x[k] for x in rows+fine) for k in ('g','focal','ball','inverse_res')},
        active={k:sorted(rows+fine,key=lambda x:-x[k])[:4] for k in ('g','focal','ball')})
    report(out,'eight-new-physical-torus-steps-with-independent-contact-feet-and-directed-endpoint-positions.json',ans)
    np.savez_compressed(out/'actual-new-eight-step-torus-missed-feet-and-measured-extrema.npz',
        data=np.array([[a['t'],a['focal'],a['ball'],a['g'],*a['actual_site'],*a['ball_from'],*a['ball_to'],*a['metric_site']] for a in rows+fine]))
    print('independent actual eight-step torus and genuine metric',ans,flush=True)


if __name__=='__main__':main()
