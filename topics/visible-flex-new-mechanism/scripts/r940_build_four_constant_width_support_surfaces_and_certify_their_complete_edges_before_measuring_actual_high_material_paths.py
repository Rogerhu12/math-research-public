"""Constant-width convex tops with actual directed contact, normal cone and material paths."""
from fractions import Fraction as F
import json
import math
from pathlib import Path
import numpy as np
import directed as d
import rangegate as rg
import highproof as hp
import last
q=d.q
OUT=Path('out')
DATA=[('large',['3.988','.76','-2.1','1.5','-.3']),
      ('medium',['3.970','.76','-2.1','1.5','-.3']),
      ('low',['3.940','.57','-1.55','1.05','-.25']),
      ('small',['3.925','.32','-.8','.3','0'])]
PHASES=['.810','.814','.815','.816','.817','.818','.819','.820','.822','.824','.826','.830']
def dump(path,data):
    (OUT/path).write_text(json.dumps(data,indent=1))
def strip(x):
    return str(x.lower()),str(x.upper())
class Support:
    def __init__(self,values):
        self.values=list(map(F,values))
        self.S,self.t,self.A,self.B,self.D=map(q,self.values)
        self.z0=F(7803,2500)
        self.floats=np.array([float(x) for x in self.values])
    def meridian(self,u):
        u2=u*u
        P=self.S-u*u2*(2*self.A+u2*(4*self.B+u2*6*self.D))
        M=P+(1-u2)*u*(6*self.A+u2*(20*self.B+42*self.D*u2))
        z=d.CZ+u*P+self.t+u2*(3*self.A+u2*(5*self.B+7*self.D*u2))
        return P,M,z
    def certify_support(self):
        lows=[];highs=[]
        for j in range(4096):
            ua=F(j,2048)-1
            u=d.bnd(q(ua),q(ua+F(1,2048)))
            P,M,_=self.meridian(u)
            lows.append(min(rg.lo(P),rg.lo(M)))
            highs.append(max(rg.hi(P),rg.hi(M)))
        assert min(lows)>0
        self.Rmax=q(F(max(highs),10**6))
        return [min(lows),max(highs)]
    def inverse(self,z):
        S,t,A,B,D=self.floats
        def float_inverse(v):
            u=np.clip((v-float(self.z0)-t)/S,-1,1)
            for _ in range(12):
                a=u*u
                P=S-u*a*(2*A+a*(4*B+a*6*D))
                M=P+(1-a)*u*(6*A+a*(20*B+42*D*a))
                w=float(self.z0)+t+u*P+a*(3*A+a*(5*B+7*D*a))
                u=np.clip(u-(w-v)/M,-1,1)
            return u
        lo0,hi0=z.lower(),z.upper()
        size=10**10
        l=math.floor(size*float_inverse(float(lo0)))
        h=math.ceil(size*float_inverse(float(hi0)))
        for i in range(24):
            step=2**i
            L=q(F(max(l-step,-size),size));H=q(F(min(h+step,size),size))
            if self.meridian(L)[2].upper()<lo0 and self.meridian(H)[2].lower()>hi0:
                return d.bnd(L,H)
        raise ArithmeticError('could not prove inverse of strictly monotone support meridian')
    def roof(self,Q):
        x,z=Q
        u=self.inverse(z)
        P,_,_=self.meridian(u)
        b2=P**2*(1-u**2)-x**2
        if not b2>0:raise ArithmeticError('positive roof radicand unresolved')
        y=b2.sqrt()
        return [x,y,z],[x/P,y/P,u]
    def certify_boundary(self,obj):
        leaves=[]
        def box(j,a,b):
            mid=(a+b)/2;c,t=obj.loc(j,mid)
            arc=obj.lengths[j]*q((b-a)/2);Q=d.inner(c,t)
            dq=(1+d.R)*arc;Q=[d.bnd(x-dq,x+dq) for x in Q]
            try:
                corner,n=self.roof(Q)
                dot=d.bnd(t[1]-arc,t[1]+arc)*n[0]-d.bnd(t[0]-arc,t[0]+arc)*n[2]
                gap=dot+(1+d.R)/self.Rmax
                if corner[1]>q(F(46,100)) and gap>0:
                    leaves.append([j,str(a),str(b),rg.lo(corner[1]),rg.lo(dot),rg.lo(gap)])
                    return
            except ArithmeticError:pass
            if b-a<F(1,65536):
                raise ArithmeticError(('full-meridian certificate inconclusive',j,str(a),str(b)))
            box(j,a,mid);box(j,mid,b)
        for j in range(len(obj.lengths)):box(j,F(0),F(1))
        assert sum(F(b)-F(a) for j,a,b,*_ in leaves)==len(obj.lengths)
        return leaves
def sphere(Q):
    x,z=Q;S=q(F(3991,1000));v=z-d.CZ
    y=(S**2-x**2-v**2).sqrt()
    return [x,y,z],[x/S,y/S,v/S]
def inputs(obj,model,tags,l,v):
    ratios=[]
    for st,a,unused in zip(tags,l,v):
        if st=='roof':ratios.append(1);continue
        j,u=obj.nearest_label(a);c,t=obj.loc(j,u);Q=d.inner(c,t)
        n0=[t[1],q(0),-t[0]];vals=[]
        for roof in (sphere,model.roof):
            P,n=roof(Q)
            val=P[1] if st=='wall' else sum(x*y for x,y in zip(n0,n)).acos()
            vals.append(d.nominal(val))
        ratios.append(vals[1]/vals[0])
    a=np.array(ratios)*v
    b=a.copy();b[[0,-1]]=v[[0,-1]]
    return [('rescaled',a),('end-heights',b),('absolute',v)]
def main():
    OUT.mkdir(exist_ok=True);obj=d.Longitude(F(261125,262144))
    last.mesh(obj);Z=np.load('newpaths.npz')
    terms={s:d.Longitude(F(s)) for s in PHASES}
    xi=d.nonnegative_root(q(F(999999,1000001)))
    allrows={}
    for name,values in DATA:
        cap=Support(values);bounds=cap.certify_support();d.S=cap.S;d.roof=cap.roof
        leaf=cap.certify_boundary(obj)
        pol=F(0),cap.z0+cap.values[1]
        assert last.roof_ok(pol)
        rec=dict(parameters=values,inner_meridian_radii_micro=bounds,normal_cone_leaves=len(leaf),
            wall_height_micro=min(x[3] for x in leaf),normal_slack_micro=min(x[5] for x in leaf),
            y_poles_world_xz=list(map(str,pol)),diameter=str(2*(cap.S+d.R)),leaves=leaf)
        dump(name+'-continuous-support-and-entire-join.json',rec)
        print('WHOLE_NEW_CONSTANT_WIDTH_CROWN',name,json.dumps({k:v for k,v in rec.items() if k!='leaves'}),flush=True)
        rows={}
        for stem in ['fit0','fit1','fit2','fit3']:
            tags=Z[stem+'_labels'];l=Z[stem+'_meridian_or_roof_x'];v=Z[stem+'_height_angle_or_roof_z']
            for kind,ns in inputs(obj,cap,tags,l,v):
                A,B,h,k,U,data=last.directed_path(obj,tags,l,ns)
                e1,e2=last.hinge(h),last.hinge(k);cost=U/xi+e1+e2
                gaps={s:strip(hp.position_price(term,A,B)-cost) for s,term in terms.items()}
                label=stem+'-'+kind
                rows[label]=dict(A=str(A),B=str(B),heights=[str(h),str(k)],path=str(U),
                    hinge=list(map(str,[e1,e2])),price=str(cost),gaps=gaps)
                dump(name+'-'+label+'-actual-material-witness.json',dict(summary=rows[label],route=data))
        allrows[name]=rows;dump(name+'-complete-foot-and-phase-prices.json',rows)
        mx={s:max(float(x['gaps'][s][0].split()[0].lstrip('[')) for x in rows.values()) for s in PHASES}
        print('NEW_CONSTANT_WIDTH_PATH_EXCESSES',name,json.dumps(mx),flush=True)
    dump('all-four-actual-crowns.json',allrows)
if __name__=='__main__':main()
