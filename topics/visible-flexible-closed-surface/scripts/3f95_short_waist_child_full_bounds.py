"""Complete metric and independent normal-tube gates on the same physical fitted waist field."""
import argparse,hashlib,importlib.util,json
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
spec=importlib.util.spec_from_file_location('tensor',Path(__file__).with_name('3f95_short_waist_child_tensor_bounds.py'));T=importlib.util.module_from_spec(spec);spec.loader.exec_module(T)
S=T.S;I,rat,box=T.I,T.rat,T.box
def plus(a,b):return [x+y for x,y in zip(a,b,strict=True)]
def one(phys,sgn,th,point,extra,other):
    cn,sn,c1,s1=th;ep=rat(S.eps)
    r,rv,rvv,z,zv,zvv,B,Bv,Bvv,C,Cv,Cvv=phys
    P=(r-3*ep*B*cn,ep*B*sn,z+ep*C*cn)
    V=(rv-3*ep*Bv*cn,ep*Bv*sn,zv+ep*Cv*cn);U=(8*ep*B*sn,r,-3*ep*C*sn)
    A=(rvv-3*ep*Bvv*cn,ep*Bvv*sn,zvv+ep*Cvv*cn)
    M=(8*ep*Bv*sn,rv,-3*ep*Cv*sn);L=(24*ep*B*cn-r,8*ep*B*sn,-9*ep*C*cn)
    X,V1,U1,A1,M1,L1=[plus(a,b) for a,b in zip((P,V,U,A,M,L),extra,strict=True)]
    n=S.cross(U1,V1);nn=S.norm2(n).sqrt();n=[sgn*x/nn for x in n]
    E=S.norm2(V1);G=S.norm2(U1);F=S.dot(V1,U1);ks=S.dot(A1,n);km=S.dot(M1,n);ku=S.dot(L1,n)
    K=rat(S.ceiling);gates=[]
    for si in (-1,1):
        aa=K*E+si*ks;dd=K*G+si*ku;bb=K*F+si*km;gates+=[aa.l,(aa*dd-bb.square()).l]
    rr=S.norm2(X[:2]).sqrt();support=S.dot(X,n)-rat(S.axis)*S.dot(X[:2],n[:2])/rr
    offs=rat(S.axis)*(X[0]*n[1]-X[1]*n[0]).square()/S.powi(rr-rat(S.tube),3)
    Y=plus((r+3*ep*B*cn,-ep*B*sn,z-ep*C*cn),other)
    xx,yy,zz=point;dist=S.norm2((xx*c1+yy*s1-Y[0],-xx*s1+yy*c1-Y[1],zz-Y[2]))
    g0=rv.square()+zv.square()+ep.square()*(10*Bv.square()+Cv.square())/2;g1=r.square()+ep.square()*(64*B.square()+9*C.square())/2
    dV,dU=extra[1:3]
    a=(ep.square()*(8*Bv.square()+Cv.square())*(cn.square()-rat(Q(1,2)))+2*S.dot(V,dV)+S.norm2(dV))/g0
    d=(ep.square()*(64*B.square()+9*C.square())*(sn.square()-rat(Q(1,2)))+2*S.dot(U,dU)+S.norm2(dU))/g1
    b=(ep.square()*(-24*Bv*B-3*Cv*C)*cn*sn+S.dot(V,dU)+S.dot(U,dV)+S.dot(dV,dU))/(g0*g1).sqrt()
    spec=((a+d).square().sqrt()+((a-d).square()+4*b.square()).sqrt())/2
    return [min(float(np.min(t)) for t in gates),float(np.min(support.l)),float(np.max(offs.h)),float(np.max(S.norm2(X).h)),float(np.min(dist.l)),float(np.max(spec.h)),float(np.min(rr.l)),float(np.min(X[0].l))]
def main():
    p=argparse.ArgumentParser();p.add_argument('field',type=Path);p.add_argument('--rad',type=int,default=2048);p.add_argument('--ang',type=int,default=256)
    p.add_argument('--arc',type=int,default=65536);p.add_argument('--batch',type=int,default=12);p.add_argument('--chart',choices=['upper-outer','lower-outer','upper-flat','lower-flat','all'],default='all')
    p.add_argument('--shard',type=int,nargs=2);p.add_argument('--receipt',type=Path);a=p.parse_args()
    root=S.F.Bound();co=T.Coeff(a.field,a.arc)
    base=rat(S.R+S.a)+box(S.F.lo,S.F.hi);_,av=root.enclose(Q(1),Q(1));lw=3*rat(S.eps*S.c*S.p*S.fz)*box(*av)
    waist=base+lw;th0=co.cell(I(.5))[0]
    modes=np.r_[1.,np.ones(len(co.ks)),np.zeros(len(co.ks))]
    point=[sum(th0[i,j]*I(modes[i]) for i in range(len(modes))) for j in range(3)];point[0]+=waist
    # At the bare equator and u=0, the angular generalized Rayleigh quotient is negative with this absolute size.
    B=rat(S.c*S.p*S.fz)*box(*av);u2=64*rat(S.eps).square()*B.square()/2
    seed_lower=float((u2/(base.square()+u2)).l)
    ed=sorted({Q(i,a.rad) for i in range(a.rad+1)}|{S.d,Q(1,10),Q(1,4),Q(1,2),Q(3,4)})
    total=0;stats=[np.inf,np.inf,0.,0.,np.inf,0.,np.inf,np.inf];bad=[]
    charts=['upper-outer','lower-outer','upper-flat','lower-flat'] if a.chart=='all' else [a.chart]
    theta=[(T.angle_table(a.ang,co.ks,half,0),T.angle_table(a.ang,co.ks,half,1)) for half in (0,1)]
    for chart in charts:
        upper=chart.startswith('upper');flat=chart.endswith('flat');sgn=(-1 if upper else 1)
        for k in range(0,len(ed)-1,a.batch):
            if a.shard and (k//a.batch)%a.shard[1]!=a.shard[0]:continue
            batch=list(zip(ed[k:k+a.batch],ed[k+1:k+a.batch+1]))
            for sub,early in [([v for v in batch if v[1]<=S.d],True),([v for v in batch if v[0]>=S.d],False)]:
                if not sub:continue
                v=S.rows([box(l,h) for l,h in sub])
                if flat:phys=list(S.flat(v))
                else:
                    q=[root.enclose(l,h) for l,h in sub];P,A=[S.rows([box(*z) for z in c]) for c in zip(*q)]
                    phys=list(S.physical(v,P,A,True,early))
                if not upper:
                    for j in (3,4,5,9,10,11):phys[j]=-phys[j]
                mat=co.params(sub,phys,upper,flat)
                for half,(t0,t1) in enumerate(theta):
                    ang=[S.D.trig_table(a.ang,k,cs)*((-1)**(half*k)) for k,cs in [(3,True),(3,False),(1,True),(1,False)]]
                    fields=T.jets(mat,t0);other=T.jets(mat,t1,True)[0]
                    val=one(phys,sgn,ang,point,fields,other);total+=len(sub)*a.ang
                    for j in range(8):stats[j]=(min if j in (0,1,4,6,7) else max)(stats[j],val[j])
                    if not (val[0]>0 and val[1]>.37000000001 and val[2]<2 and val[3]<3.4224999999 and val[4]>.03422500001 and val[6]>.37000000001 and val[7]>.86250000001):
                        bad.append((chart,half,float(sub[0][0]),float(sub[-1][1]),val))
    covered=len(charts)==4 and (not a.shard or a.shard==[0,1])
    out=dict(input_archive=hashlib.sha256(a.field.read_bytes()).hexdigest(),coefficient=co.sha,spans=co.n,angular_modes=list(map(int,co.ks)),
             root=root.diagnostic,arclength=[float(co.arc.L.l),float(co.arc.L.h)],rad=a.rad,ang=a.ang,arc=a.arc,chart=a.chart,shard=a.shard,physical_cells=total,
             bounds=stats,unresolved_batches=len(bad),first_unresolved=bad[:9],complete_domain=covered,
             original_W0_lower=seed_lower,strict_whole_decrease=covered and stats[5]<seed_lower,whole_new_geometry=covered and not bad)
    if a.receipt:a.receipt.write_text(json.dumps(out))
    print(json.dumps(out),flush=True)
if __name__=='__main__':main()
