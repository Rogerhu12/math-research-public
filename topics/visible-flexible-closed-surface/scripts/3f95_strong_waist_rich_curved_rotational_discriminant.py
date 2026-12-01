"""Locate a certified real rotational meridian on the positive-curvature parts of the curved R434 waist walls."""
import argparse
from fractions import Fraction as Q
import importlib.util
import json
from pathlib import Path
import numpy as np

sp=importlib.util.spec_from_file_location('radial',Path(__file__).with_name('3f95_short_waist_correlated_radial.py'))
C=importlib.util.module_from_spec(sp);sp.loader.exec_module(C)
T,S,I=C.T,C.S,C.I


class Metric:
    def __init__(self,path,arc):
        self.coeff=T.Coeff(path,arc)
        C.exact_at(self.coeff.arc)
        ks=self.coeff.ks
        self.n=2*max(4,int(max(ks)))+7
        self.table=C.table(self.n,ks)
        self.cos=C.trig(self.n,3,True);self.sin=C.trig(self.n,3,False)
        with np.load(path,allow_pickle=False) as z:
            c=z['c'].reshape(self.coeff.n+self.coeff.mult-2,2*len(ks)+1,3)
        if np.any(c[:,:len(ks)+1,1]!=0) or np.any(c[:,len(ks)+1:][:,:,[0,2]]!=0):
            raise ValueError('the complete fixed reference must have zero angular-mean mixed term')
        self.root=S.F.Bound()

    def evaluate(self,upper,sub):
        ph=C.parts(self.root,sub,upper,False,sub[0][1]<=S.d)
        r,rv,rvv,z,zv,zvv,B,Bv,Bvv,H,Hv,Hvv=ph
        ep=C.rat(S.eps);cn=self.cos;sn=self.sin
        base=((rv-3*ep*Bv*cn,ep*Bv*sn,zv+ep*Hv*cn),
              (8*ep*B*sn,r,-3*ep*H*sn),
              (rvv-3*ep*Bvv*cn,ep*Bvv*sn,zvv+ep*Hvv*cn),
              (8*ep*Bv*sn,rv,-3*ep*Hv*sn),
              (24*ep*B*cn-r,8*ep*B*sn,-9*ep*H*cn))
        corrections=T.jets(self.coeff.params(sub,ph,upper,False),self.table)
        V,U,A,M,D=[[x+y for x,y in zip(a,b)] for a,b in zip(base,corrections[1:])]
        E=C.mean(S.norm2(V));G=C.mean(S.norm2(U))
        Ep=2*C.mean(S.dot(V,A));Gp=2*C.mean(S.dot(U,M))
        Gpp=2*C.mean(S.norm2(M)-S.dot(A,D))
        K=(Ep*Gp/E+Gp.square()/G-2*Gpp)/(4*E*G)
        W=1-Gp.square()/(4*E*G)
        return W,K,Gp,G

    def certify(self,upper,rad,depth):
        edges=sorted({Q(i,rad) for i in range(rad+1)}|{S.d,Q(1,10),Q(1,4),Q(1,2),Q(3,4)})
        rows=list(zip(edges,edges[1:]))
        history=[];paid=Q(0);lower=None;negative=None;rotational_curvature=0.
        for level in range(depth+1):
            unpaid=[]
            for early in (True,False):
                batch=[r for r in rows if (r[1]<=S.d)==early]
                for k in range(0,len(batch),8):
                    sub=batch[k:k+8]
                    mid=[((a+b)/2,(a+b)/2) for a,b in sub]
                    wc,kc,gpc,gc=self.evaluate(upper,mid)
                    wi,ki,gpi,gg=self.evaluate(upper,sub)
                    # F=G^1/2, s=meridian arclength. For W=1-F_s^2,
                    # W_v=G_v*K. This uses the full material target.
                    h=S.rows([C.rat((b-a)/2) for a,b in sub])
                    wm=wc+I(-h.h,h.h)*ki*gpi
                    for i,(a,b) in enumerate(sub):
                        lo=max(float(wi.l[i,0]),float(wm.l[i,0]))
                        hi=min(float(wi.h[i,0]),float(wm.h[i,0]))
                        if not np.isfinite([lo,hi]).all() or lo>hi:raise ArithmeticError('invalid W bounds')
                        if ki.h[i,0]<=0:
                            paid+=b-a
                        elif lo>0:
                            paid+=b-a;lower=lo if lower is None else min(lower,lo)
                            root=I(lo,hi).sqrt();f=gg[i,0].sqrt()
                            bound=max(float((root/f).h),float((ki[i,0]*f/root).h))
                            rotational_curvature=max(rotational_curvature,bound)
                        else:
                            if kc.l[i,0]>0 and wc.h[i,0]<0 and negative is None:
                                negative=dict(v=str(mid[i][0]),K=[float(kc.l[i,0]),float(kc.h[i,0])],W=[float(wc.l[i,0]),float(wc.h[i,0])])
                            unpaid.append((a,b))
            if paid+sum((b-a for a,b in unpaid),Q(0))!=1:raise ArithmeticError('radial coverage')
            history.append(dict(level=level,rows=len(rows),unpaid=len(unpaid),paid=str(paid)))
            if not unpaid or negative is not None:break
            rows=[(a,c) for l,h in unpaid for a,c in ((l,(l+h)/2),((l+h)/2,h))]
        return dict(upper_sheet=upper,whole=not unpaid,positive_curvature_with_negative_discriminant=negative,
                    lower_W_on_covered_positive_K=lower,absolute_rotational_principal_curvature_on_those_rows=rotational_curvature,history=history)

def main():
    p=argparse.ArgumentParser()
    p.add_argument('reference',type=Path);p.add_argument('--rad',type=int,default=512)
    p.add_argument('--arc',type=int,default=8192);p.add_argument('--depth',type=int,default=6)
    p.add_argument('--out',type=Path)
    o=p.parse_args();g=Metric(o.reference,o.arc)
    import hashlib
    rows=[g.certify(upper,o.rad,o.depth) for upper in (True,False)]
    ans=dict(metric=g.coeff.sha,archive=hashlib.sha256(o.reference.read_bytes()).hexdigest(),angle_nodes=g.n,rad=o.rad,arc=o.arc,depth=o.depth,rows=rows)
    print(json.dumps(ans),flush=True)
    if o.out:o.out.write_text(json.dumps(ans)+'\n')


if __name__=='__main__':main()
