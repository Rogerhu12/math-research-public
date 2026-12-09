"""Diagnose saved actual leaves by separating width, center bias and failure of a specific normal inequality."""
import hashlib
import json
import sys
from pathlib import Path
import numpy as np
import r940_continue_the_saved_nonharmonic_chiral_rectangles_using_a_centered_normal_and_tangent_pencil as c
s=c.s
R=s.R
Z=s.Z
O=s.O
pack=s.pack
P=s.P
H=s.H
clamp01=s.clamp01
pos=s.pos
def trigonometry(u,second):
    # A single cell lies in one closed half of 0 <= u <= pi.
    x=P-u if second else u
    length=R(3,4)*P/(2*(R(14,5)-R(1,4)))
    trans=R(1,25)
    v=(x-length+trans/2)/trans
    z=clamp01(v)
    f=z*z*z*(10-15*z+6*z*z)
    df=30*z*z*(1-z)*(1-z)
    ddf=60*z*(1-z)*(1-2*z)
    jump=R(14,5)-R(1,4)
    a=R(14,5)*x-jump*trans*((z*z)*(z*z)*(R(5,2)-3*z+z*z)+pos(v-1))
    if second: a=P-a
    e=clamp01((u-R(1,20))/R(3,10))
    b=e*(1-e);p=1-2*e
    a+=R(32,5)*b*b*b*b
    k=R(14,5)-jump*f+R(32,5)*4*b*b*b*p/R(3,10)
    k1=(1 if second else -1)*jump*df/trans+R(32,5)*(12*b*b*p*p-8*b*b*b)/R(3,10)**2
    k2=-jump*ddf/trans**2+R(32,5)*(24*b*p*p*p-72*b*b*p)/R(3,10)**3
    # Enlarge interval dependency safely by intersecting the two analytic global bounds.
    k=k.intersection(H(R(1,4),R(21,5)))
    return (-a.sin(),a.cos()),k,k1,k2

angle_at=trigonometry
s.angle_at=angle_at



class Stable(s.ModeBank):
    def angular(self,u,mid,second,prim):
        T,k,k1,k2=angle_at(u,second);N=(T[1],-T[0]);wa=prim.waist(u,mid,second)
        e=(u.cos(),u.sin());eu=(-e[1],e[0])
        vec=lambda x,y:(x,y,Z)
        quarter=lambda v:tuple((-y,x,z) for x,y,z in v)
        E=(vec(*e),vec(*eu),vec(-e[0],-e[1]))
        A=(vec(wa[0]-e[0],wa[1]-e[1]),vec(T[0]-eu[0],T[1]-eu[1]),vec(-k*N[0]+e[0],-k*N[1]+e[1]))
        raw=(wa,T,(-k*N[0],-k*N[1]))
        old=[[3*E[d0][i]-R(7,2)*raw[d0][i] if i<2 else Z for i in range(3)] for d0 in range(3)]
        fields=[E,quarter(E),A,quarter(A)]
        for j,sine,ax in self.keys:
            v=(j*u).sin() if sine else (j*u).cos()
            d=j*(j*u).cos() if sine else -j*(j*u).sin()
            xs=(v,d,-j*j*v);axis=[]
            for i,x in enumerate(xs):
                val=[Z,Z,Z];val[ax]=x;axis.append(val)
                old[i][ax]+=sum(c.end for c in self.groups[(j,sine,ax)])*x
            fields.append(axis)
        ik=1/k
        if not ik.is_finite():raise ArithmeticError(("curvature reciprocal",str(u),str(k)))
        wanted=[(N[0]*ik,N[1]*ik),tuple(T[i]-(k1*ik*ik)*N[i] for i in range(2)),
            tuple((-k-k2*ik*ik+2*(k1*ik)*(k1*ik)*ik)*N[i]-(k1*ik)*T[i] for i in range(2))]
        correction=tuple(tuple((self.c*wanted[d][i] if i<2 else Z)-old[d][i] for i in range(3)) for d in range(3))
        fields.extend((((Z,Z,O),(Z,Z,Z),(Z,Z,Z)),correction))
        # [world axis, angular derivative, mode]
        return pack(np.asarray(fields,dtype=object).transpose(2,1,0))


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text())
    fi=next(Path(sys.argv[2]).rglob("installed-nonharmonic-physical-cap.npz"))
    if hashlib.sha256(fi.read_bytes()).hexdigest()!=cfg["previous_seed_sha"]:raise ValueError("world hash")
    saved=next(Path(sys.argv[5]).rglob("true-unresolved-rectangles.npz"))
    old=np.load(saved)["level_i_j"]
    model=Stable(np.load(fi),cfg);mass=s.Mass(cfg["profile_blocks"]);prim=c.Primitive(cfg["waist_blocks"])
    chart=sys.argv[4];end=R(7,8) if chart=="pole" else R(3,4)
    report=[]
    for row in np.unique(np.rint(np.linspace(0,len(old)-1,21)).astype(int)):
        n,i,j=map(int,old[row]); D=2**n; rows=[]
        for extra in (0,2,5,9,15,36):
            h=R(1,2**(n+extra+1));x=R(2*i+1,2*D);b=R(2*j+1,2*D)
            rr=model.radial(end*s.H(x-h,x+h),chart,mass)
            aa=model.angular(s.P*s.H(b-h,b+h),float(b.mid()),j>=D//2,prim)
            if not (np.isfinite(rr).all() and np.isfinite(aa).all()):
                bad=np.argwhere(~np.isfinite(aa[0]) | ~np.isfinite(aa[1]))
                print("bad valid address",str((n,i,j,extra)),str(bad.tolist()),flush=True)
                T,kap,k1,k2=angle_at(s.P*s.H(b-h,b+h),j>=D//2)
                idx=int(float(b.mid())*prim.n);v=s.P*s.H(b-h,b+h)
                print("angular scalars",*[str(e) for e in (v,kap,k1,k2,1/kap,T,prim.left[idx],prim.half,prim.waist(v,float(b.mid()),j>=D//2))],flush=True)
                for q in bad:
                    ax,ord,col=map(int,q)
                    print("factor",ax,ord,col,"correction strength/keys",str(model.c),len(model.keys),str(model.width),flush=True)
                # Keep the failed source address, with an explicit unsupported normal pencil.
                rows.append([extra,0,0,[],[],[]])
                break
            F=s.contract(s.stack_blocks([rr]),s.stack_blocks([aa]))
            modern,lo=c.verify(F);classic,lc=s.lower_geometry(F)
            rows.append([extra,int(modern[0]),int(classic[0]),np.round(lo[0],7).tolist(),np.round(lc[0],7).tolist(),
                         np.max(F.e,axis=(0,2)).tolist()])
            if extra==36 and row==0:print("true enclosed normalized center six jets",F.m[0].tolist(),F.e[0].tolist(),flush=True)
        report.append([n,i,j,rows])
        if len(rows)<6:break
    out=Path(sys.argv[3]);out.mkdir(parents=True,exist_ok=True)
    (out/"isolated-true-chiral-jets-and-six-normal-margins.json").write_text(json.dumps(report,allow_nan=False))
    for n,i,j,rows in report:
        print(json.dumps({"chart":chart,"address":[n,i,j],"pass_by_depth":[max(z[1:3]) for z in rows],"at_point":rows[-1][3],
                          "radius":rows[-1][5],"coarse":rows[0][3]}),flush=True)

if __name__=="__main__":main()
