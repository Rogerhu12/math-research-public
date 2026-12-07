"""A different initial metric at S=3.920. Reconstruct all actual material points before measuring a path."""
import json
from fractions import Fraction as F
from pathlib import Path
import numpy as np
import directed as d
import rangegate as rg
import highproof as hp
import last as old
q=hp.q
S0=F(3991,1000);S1=F(98,25)
def material_options(obj,tags,par1,par2):
    co=[]
    for s,a,b in zip(tags,par1,par2):
        if s=='roof':co.append(None);continue
        j,u=obj.nearest_label(float(a));c,t=obj.loc(j,u);Q=d.inner(c,t)
        norms=[]
        for S in (S0,S1):
            d.S=q(S);p,n=d.roof(Q);n0=[t[1],q(0),-t[0]];angle=sum(xx*yy for xx,yy in zip(n0,n)).acos()
            norms.append(d.nominal(p[1] if s=='wall' else angle))
        co.append(norms[1]/norms[0])
    d.S=q(S1)
    sr=np.array([1 if v is None else v for v in co])
    frac=par2*sr
    held=frac.copy();held[[0,-1]]=par2[[0,-1]]
    return [('scaled-interior-and-ends',frac),('kept-end-heights',held),('all-absolute-inputs',par2)]
def main():
    out=Path('out');out.mkdir(exist_ok=True);Z=np.load('newpaths.npz')
    M=d.Longitude(F(261125,262144));d.S=q(S1);old.mesh(M);xi=d.nonnegative_root(q(F(999999,1000001)))
    paths={};rows={}
    for stem in ['fit0','fit1','fit2','fit3']:
        tag=Z[stem+'_labels'];p1=Z[stem+'_meridian_or_roof_x'];p2=Z[stem+'_height_angle_or_roof_z']
        for name,ns in material_options(M,tag,p1,p2):
            st=stem+'-'+name
            A,B,h,k,U,data=old.directed_path(M,tag,p1,ns)
            e1,e2=old.hinge(h),old.hinge(k);cost=U/xi+e1+e2
            rec=dict(st=st,A=str(A),B=str(B),h=str(h),k=str(k),new_path=str(U),finite_horizontal=[str(e1),str(e2)],
                     total=str(cost),snap=len(data['snap']),roof_nodes=data['roof'])
            paths[st]=(A,B,cost);rows[st]=rec
            (out/(st+'-new-crown-true-material-route.json')).write_text(json.dumps(dict(**rec,actual=data),indent=2))
            print('NEW_3920_REAL_WALL_CANAL_ROOF_PATH',json.dumps(rec),flush=True)
    (out/'new-radius-paths.json').write_text(json.dumps(rows,indent=2))
    phases=[F(81,100),F(163,200),F(817,1000),F(41,50),F(33,40),F(83,100),F(21,25),F(17,20),F(43,50)]
    fixed={};use=[]
    for lam in phases:
        T=d.Longitude(lam);z={st:rg.lo(hp.position_price(T,A,B)-cost) for st,(A,B,cost) in paths.items()}
        best=max(z,key=z.get);fixed[str(lam)]=z
        if z[best]>0:use.append(lam)
        print('NEW_3920_DIRECTED_HARD_PHASE',str(lam),best,z[best],flush=True)
    (out/'new-radius-complete-fixed-candidates.json').write_text(json.dumps(fixed,indent=2))
    active=set(max(vals,key=vals.get) for vals in fixed.values());leaves=[]
    def box(a,b):
        try:
            term=d.Longitude(d.bnd(q(a),q(b)))
            weights={}
            for st in sorted(active):
                A,B,cost=paths[st];v=hp.position_price(term,A,B)-cost
                if v.is_finite():weights[st]=rg.lo(v)
            if weights and max(weights.values())>0:
                st=max(weights,key=weights.get);leaves.append([str(a),str(b),st,int(weights[st])]);return True
        except (ValueError,ZeroDivisionError,OverflowError):pass
        if b-a<F(1,200000):return False
        m=(a+b)/2;return box(a,m) and box(m,b)
    spans=[]
    for a,b in zip(phases,phases[1:]):
        if a in use and b in use:spans.append([str(a),str(b),box(a,b)])
    (out/'new-radius-whole-phase-intervals.json').write_text(json.dumps(dict(leaves=leaves,spans=spans),indent=2))
    print('NEW_3920_CONTINUOUS_HIGH_PATH',json.dumps(dict(spans=spans,leaves=len(leaves),min_gap=min((v[3] for v in leaves),default=None))),flush=True)
if __name__=='__main__':main()
