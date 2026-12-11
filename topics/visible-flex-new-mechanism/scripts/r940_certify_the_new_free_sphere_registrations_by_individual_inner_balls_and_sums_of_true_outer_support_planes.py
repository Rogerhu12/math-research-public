"""Certify newly registered marked points on the true analytic rolling bodies by convex primal and dual witnesses."""
import json,sys
from pathlib import Path
from fractions import Fraction
import numpy as np
from scipy.optimize import minimize,linprog
from flint import arb,ctx
from r940_enclose_the_actual_anisotropic_steiner_controls_on_finite_rolling_phase_intervals import ar,enc,front,transverse,normal_bank,Directed,Boundary,load_single,material_sites,pieces,norm,dot
from r940_select_roll_material_marks_under_the_certified_continuous_steiner_control_boxes import signed_enclosure


def dy(v):return enc(Fraction.from_float(float(v)))
def vec(v):return list(map(dy,v))
def normed(v):
    w=norm(v);assert w>0
    return [x/w for x in v]
def ab(x):return float(x.mid())
def positive(x):return max(arb(0),x.lower()).union(max(arb(0),x.upper()))
def cap(p,c,r):
    co=dy(r).cos();return positive((dot(p,vec(c))-co)/(1-co))**4


def repair_bound(data):
    ret=arb(0)
    for c,r,M,h,b in zip(*[data[k] for k in ('centers','radii','quadratic','constant','coeff')]):
        C=vec(c);u=normed(C);A=[vec(row) for row in M]
        A=[[(A[i][j]+A[j][i])/2 for j in range(3)] for i in range(3)]
        def mul(a,b):return [[dot(row,col) for col in zip(*b)] for row in a]
        cub=mul(mul(A,A),A)
        op=1+sum((cub[i][j]-A[i][j])**2 for i in range(3) for j in range(3)).sqrt()
        leak=norm([dot(row,u) for row in A]);a=1-dy(r).cos();eta=abs(norm(C)-1)/a
        ret+=abs(dy(b))*(op*a*arb(256)/3125*(1+eta)**5+(abs(dy(h))+2*leak)*(1+eta)**4)
    return ret.upper()


def offset(p,original,smaller,larger,repair,joint):
    A=[vec(row) for row in original['quadratic']]
    total=dot(p,[dot(row,p) for row in A])/2*cap(p,original['center'],original['rad'])
    for z,k,l,amp in [(original,'other_centers','other_radii',arb(1)),(smaller,'centers','radii',dy(larger['former_fraction']) if larger is not None else arb(0)),(larger,'centers','radii',arb(1)),(joint,'centers','radii',arb(1))]:
        if z is None:continue
        for c,r,b in zip(z[k],z[l],z['coeff']):
            if b:total+=amp*dy(b)*cap(p,c,r)
    for c,r,A,h,b in zip(*[repair[k] for k in ('centers','radii','quadratic','constant','coeff')]):
        M=[vec(row) for row in A];total+=dy(b)*cap(p,c,r)*(dy(h)+dot(p,[dot(row,p) for row in M])/2)
    return total


class Bounder:
    def __init__(self,planes,center,s,R):
        self.data=[];self.C=center;self.s=s;self.R=R;self.raw=[v/s for v in center]
        for plane in planes:
            A=np.array([p[0] for p in plane],dtype=float);b=np.array([float(p[1]) for p in plane])
            n=np.linalg.norm(A,axis=1)
            self.data.append((plane,A/n[:,None],b/n,n))
    def proposal(self,u,side):
        C=np.array(list(map(ab,self.C)));v=np.array(list(map(ab,u)));s=ab(self.s);r=ab(self.R)
        planes,A,b,ns=self.data[side]
        def dz(y):return C+y[3]*v-s*y[:3]
        def ball(y):
            d=dz(y);return r*r-d@d
        def ball_jac(y):
            d=dz(y);return np.r_[2*s*d,-2*(d@v)]
        Az=np.c_[A,np.zeros(len(A))]
        # Constraint generation keeps the numerical proposal small. Its exact
        # verification below uses every inner facet and the true outer dual.
        slack=b-A@(C/s);live=set(np.argsort(slack)[:35]);y=np.r_[C/s,.7*r]
        for k in range(45):
            ids=np.array(sorted(live));fit=minimize(lambda w:-w[3],y,jac=lambda w:np.array([0.,0.,0.,-1.]),method='SLSQP',
                constraints=[dict(type='ineq',fun=lambda w:b[ids]-Az[ids]@w,jac=lambda w:-Az[ids]),dict(type='ineq',fun=ball,jac=ball_jac)],
                bounds=[(-20.,20.)]*3+[(0.,20.)],options=dict(ftol=7e-12,maxiter=90))
            y=fit.x;ex=Az@y-b;bad=np.flatnonzero(ex>8e-9)
            if not len(bad):break
            live.update(bad[np.argsort(ex[bad])[-18:]])
        return y,dz(y)
    def get(self,u):
        P,A,b,ns=self.data[0];y,n=self.proposal(u,0);v=vec(y[:3]);m=self.raw
        # Contract the feasible-point proposal towards the strictly interior
        # chart center until all stored exact rational facets contain it.
        for eps in ('1e-7','1e-6','.00001','.0001','.001','.005','.025','.1','.3','1'):
            k=ar(eps);v0=[(1-k)*a+k*z for a,z in zip(v,m)]
            if all(dot(a,v0)<=enc(h) for a,h in P):break
        else:raise ValueError('no directed inner point')
        y0=[self.s*a-z for a,z in zip(v0,self.C)];ca=dot(y0,u);disc=self.R**2-dot(y0,y0)+ca**2
        if disc>0:lower=(ca+disc.sqrt()).lower()
        else:lower=self.R.lower()
        lower=max(lower,self.R.lower())
        py,n=self.proposal(u,1);P,A,b,ns=self.data[1];n/=np.linalg.norm(n)
        lp=linprog(-n,A_ub=A,b_ub=b,bounds=[(None,None)]*3,method='highs');assert lp.success
        w=np.maximum(0.,-lp.ineqlin.marginals)/ns;sel=np.flatnonzero(w>0);g=[arb(0) for k in range(3)];h=arb(0)
        for i in sel:
            k=dy(w[i]);a,vv=P[i];h+=k*enc(vv)
            for j in range(3):g[j]+=k*int(a[j])
        gdot=dot(g,u);assert gdot>0
        upper=((self.s*h+self.R*norm(g)-dot(g,self.C))/gdot).upper()
        assert lower<upper
        return lower.union(upper)


def main():
    ctx.prec=192
    q=json.loads(Path(sys.argv[1]).read_text());geo=json.loads(Path(sys.argv[2]).read_text())
    ws=json.loads(Path(sys.argv[3]).read_text())['waists'];pp=load_single(sys.argv[4]);out=Path(sys.argv[5]);out.mkdir(exist_ok=True,parents=True)
    raw,sp,prev,repaired,joint=map(Path,sys.argv[6:11]);rr=sorted(raw.rglob('phase-*-complete-material-rays.npz'));pa=sorted(raw.rglob('physical-nonconvex-*.npz'))
    sc=sorted(sp.rglob('physical-spectral-step-*.npz'));st=sorted(prev.rglob('new-spatial-spectrum-and-curvature-phase-*.npz'));rp=sorted(repaired.rglob('repaired-smooth-rolling-section-*.npz'))
    jt=np.load(next(joint.rglob('joint-physical-and-positive-sphere-clock-2.npz')));weights=jt['measure']
    selected=np.flatnonzero(np.max(weights,axis=0)>0);D=Directed(Boundary(ws[pp['waist']],pp).waist);D.r=ar('.955');D.k=[ar('.985')*v for v in D.k]
    cy=transverse(D,q['transverse'],-6.35,5.57);nd=normal_bank(q['directions']);sites=material_sites(geo)
    ctx.prec=192;X=[];report=[];changes=[];all_rays=[]
    for side,j in enumerate((0,2)):
        v=np.load(rr[j]);C=vec(v['center']);s=dy(v['scale']);R=dy(v['parallel']);fixed=np.load(rp[j])
        changes.append(repair_bound(fixed))
        inner,outer=pieces(D,sites,cy,nd,[str(side)]*2,q['knots'],return_planes=True)
        bd=Bounder((inner,outer),C,s,R);P=[];rows=[];directions=[]
        for i in selected:
            x=vec(jt['x0' if j==0 else 'x1'][i]);p=normed([a-b for a,b in zip(x,C)])
            interval=bd.get(p);offs=offset(p,np.load(pa[j]),np.load(sc[1]) if j else None,np.load(st[1]) if j else None,fixed,jt if j else None)
            radius=interval+offs;assert radius>0
            P.append([cc+radius*w for cc,w in zip(C,p)]);directions.append(p)
            rows.append([int(i),str(interval),str(offs)])
        distinct=min((norm([a-b for a,b in zip(u,v)])).lower() for k,u in enumerate(directions) for v in directions[:k]);assert distinct>0
        all_rays.append(float(distinct));X.append(P);report.append(rows)
        print('TRUE PHYSICAL RADIAL BOXES',side,len(P),'repair displacement',changes[-1],'max radial width',max(float(arb(row[1]).rad())*2 for row in rows),flush=True)
    D0=ar('9.698602599')+2*changes[0]
    # The incoming parent has a proved positive radius everywhere exceeding .1004.
    # An exact nonnegative-support tiling bound below is used for possible added
    # negative terminal offsets; a signed sum cannot be bounded by the largest one.
    from r940_certify_the_actual_nonconvex_opened_rolling_endpoints_and_their_two_protected_axial_witnesses import positive_radius
    cen=[vec(z) for z in jt['centers']];rads=list(jt['radii']);co=[dy(z) for z in jt['coeff']]
    low,cells,dep=positive_radius(cen,rads,co,ar('.1004')-changes[1]-ar('.001'));assert ar('.1004')+low>changes[1]
    # Reconstruct the two true solid comparison rays to retain the sharper terminal diameter.
    b0=np.load(rr[2]);C=vec(b0['center']);s=dy(b0['scale']);R=dy(b0['parallel']);weak=[]
    for ss,y,sg in [('-2','4.683',1),('2.05','-4.758',-1)]:
        x,z=front(D,ar(ss));foot=[s*x,s*ar(y)+sg*R,s*z];u=normed([a-b for a,b in zip(foot,C)])
        for field in (np.load(rp[2]),jt):
            for c,rad in zip(field['centers'],field['radii']):weak.append((dy(rad).cos()-dot(u,vec(c))).lower())
    gap=min(weak);assert gap>0
    D1=ar('9.9613753');signs=[signed_enclosure(X[0],X[1],weights[i,selected],sg) for i,sg in enumerate((1,-1))]
    data=dict(D0_upper=str(D0),D1_lower=str(D1),hausdorff=str((D1-D0)/2),signed=list(map(str,signs)),required=str(ar('.3')*D0),
        positive_radius=str(ar('.1004')+low-changes[1]),positive_cells=cells,width_clearance=str(gap),active_labels=selected.tolist(),distinct_rays=all_rays,raw=report)
    (out/'true-free-sphere-registration-and-endpoint-widths.json').write_text(json.dumps(data,indent=2))
    print('FINAL TRUE FREE REGISTERED ENDPOINTS',json.dumps({k:v for k,v in data.items() if k not in ('raw','active_labels')}),flush=True)


if __name__=='__main__':main()
