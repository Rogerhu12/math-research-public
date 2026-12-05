"""Certify all ambient chord derivatives and continue a fixed Bishop sphere with full matrices and seven waves."""
import itertools
import json
from pathlib import Path
import sys
import numpy as np
from scipy.optimize import linprog
from flint import arb, ctx
import r938_carry_the_bishop_spheres_by_true_ambient_matrix_and_wave_fields_while_the_material_twist_runs_through_the_polar_caps as a

b=a.b;OLD_FREQ=a.FREQ.copy();OLD_BIAS=a.BIAS.copy()
FREQ=np.r_[OLD_FREQ,[[.71,-.33,.34],[-.16,.37,.76],[.23,.71,-.31]]]
BIAS=np.r_[OLD_BIAS,[.29,.66,-.73]];N=6+3*len(FREQ)
SIG=np.array(list(itertools.product([-1,1],repeat=len(FREQ))))
ELEV=np.array([[1,0,0],[.5,.5,0],[1/6,2/3,1/6],[0,.5,.5],[0,0,1.]])


def rows(z):
    return z[:-7].reshape(5,N)


def control(z,t):
    q=1-t;v=np.array([q**4,4*t*q**3,6*t*t*q*q,4*t**3*q,t**4])@rows(z)
    return np.eye(3)+np.einsum('k,kij->ij',v[:6],a.MATRICES),v[6:].reshape(-1,3)


def derivative_corners(z):
    G=rows(z);A=np.eye(3)[None]+np.einsum('tk,kij->tij',G[:,:6],a.MATRICES);V=G[:,6:].reshape(5,-1,3)
    corners=A[:,None]+np.einsum('cj,tji,jk->tcik',SIG,V,FREQ)
    H=np.einsum('tj,ji,jk->tik',np.linalg.norm(V,axis=2),FREQ,FREQ)
    return corners,H


def budget(z):
    corners,H=derivative_corners(z);C=(corners+corners.swapaxes(-1,-2))/2
    lower=np.linalg.eigvalsh(C)[:,:,0];upper=np.linalg.svd(corners,compute_uv=False)[:,:,0]
    m=float(np.min(lower));M=float(np.max(upper));h=float(np.max(np.linalg.eigvalsh(H)))
    # The true initial chord is vertical.  The selected terminal chord lies in the xz plane.
    P=C[-1][:,[0,2]][:,:,[0,2]];m1=float(np.min(np.linalg.eigvalsh(P)))
    M0=float(upper[0].max());M0z=float(np.linalg.norm(corners[0,:,:,2],axis=1).max())
    d0=7.03*M0;reach=m*m/(M+h);mac=(8.22482*m1-2.951*M0z)/2;hd=(8.22482*m1-d0)/2
    return dict(m=m,M=M,h=h,m1=m1,M0=M0,M0z=M0z,reach=reach,D0=d0,macro=mac,
            hausdorff=hd,margin=reach-d0/10,displacement_margin=mac-.3*d0,min_singular=m)


def setup():
    a.FREQ=FREQ;a.BIAS=BIAS;a.NGEOM=N;a.control=control;a.geometry_budget=budget


def old_data(z0):
    rows0=z0[:-7].reshape(3,6+3*len(OLD_FREQ))
    more=np.zeros((3,N));more[:,:rows0.shape[1]]=rows0
    return np.r_[(ELEV@more).ravel(),z0[-7:]]


def ar(x):
    a,b=float(x).as_integer_ratio()
    return arb(a)/b


def pos(M,n):
    if not M[0][0]>0:return False
    if not M[0][0]*M[1][1]-M[0][1]*M[1][0]>0:return False
    if n==2:return True
    return sum(M[0][i]*(M[1][(i+1)%3]*M[2][(i+2)%3]-M[1][(i+2)%3]*M[2][(i+1)%3]) for i in range(3))>0


def certify(z):
    ctx.prec=100;v=budget(z);scale=100000
    # Dyadic coefficients are read exactly; enclosure thresholds have decimal denominators.
    def outer(k,up):
        return (int(np.ceil(v[k]*scale))+2 if up else int(np.floor(v[k]*scale))-2)
    lo=outer('m',False);up=outer('M',True);hh=outer('h',True);mi=outer('m1',False);ma=outer('M0',True);mz=outer('M0z',True)
    aa=lambda i:arb(i)/scale
    Omega=[[ar(x) for x in w] for w in FREQ]
    for l,q in enumerate(rows(z)):
        c=[ar(x) for x in q[:6]];V=[[ar(x) for x in v] for v in q[6:].reshape(-1,3)]
        A=[[1+c[0],c[3],c[4]],[c[3],1+c[1],c[5]],[c[4],c[5],1+c[2]]]
        H=[[sum(sum(x*x for x in v).sqrt()*w[i]*w[j] for v,w in zip(V,Omega)) for j in range(3)] for i in range(3)]
        assert pos([[aa(hh)*(i==j)-H[i][j] for j in range(3)] for i in range(3)],3)
        for sig in SIG.tolist():
            D=[[A[i][j]+sum(c*v[i]*w[j] for c,v,w in zip(sig,V,Omega)) for j in range(3)] for i in range(3)]
            S=[[(D[i][j]+D[j][i])/2 for j in range(3)] for i in range(3)]
            gram=[[sum(D[k][i]*D[k][j] for k in range(3)) for j in range(3)] for i in range(3)]
            assert pos([[S[i][j]-(i==j)*aa(lo) for j in range(3)] for i in range(3)],3)
            assert pos([[(i==j)*aa(up if l else ma)**2-gram[i][j] for j in range(3)] for i in range(3)],3)
            if l==0:assert gram[2][2]<aa(mz)**2
            if l==4:assert pos([[S[i][j]-(i==j)*aa(mi) for j in [0,2]] for i in [0,2]],2)
    d0=arb('7.03')*aa(ma);rch=aa(lo)**2/(aa(up)+aa(hh));mac=(arb('8.22482')*aa(mi)-arb('2.951')*aa(mz))/2
    he=(arb('8.22482')*aa(mi)-d0)/2
    assert rch>d0/10 and mac>arb('.3')*d0 and he>0
    return dict(integer_thresholds=[lo,up,hh,mi,ma,mz],denominator=scale,D0=str(d0),reach=str(rch),material=str(mac),hausdorff=str(he))


def constraints(z):
    g=budget(z)
    return np.array([g['margin']-.006,g['displacement_margin']-.008,g['hausdorff']-.012])


def main():
    cfg=json.load(open(sys.argv[1]));out=Path(sys.argv[2])
    zz=np.load('previous/recover.npz');z=old_data(zz['controls'])
    setup();ts=np.linspace(0.,1.,9);work=a.Family(ts[::2]);whole=a.Family(ts)
    result=dict(previous_archive_sha256=cfg['previous_archive_sha256'],steps=[],parent_certificate=certify(z))
    def save():(out/'summary.json').write_text(json.dumps(result,indent=2,default=lambda v:v.item())+'\n')
    print('BISHOP_PARENT_CERT',json.dumps(result['parent_certificate']),flush=True);save()
    prev=a.observe(whole,z,cfg['guard'],.097)
    for it in range(cfg['stages']):
        s,u=b.layout(*cfg['work'],.103+.113*it,a.P);I,_=work.read(z,s,u);g,ev,V=b.comparison(I)
        er=abs(ev-1).ravel();order=np.argsort(er);idx=np.unique(np.r_[order[-640:],order[::max(1,len(order)//640)]])
        tt,ii,side=np.unravel_index(idx,ev.shape);v=V[tt,ii,:,side];val=ev[tt,ii,side];sg=np.sign(val-1)
        n=len(z);ng=len(idx);Ds=[];DG=[];cg=constraints(z)
        for j in range(n):
            zz=z.copy();zz[j]+=8e-6;I1,_=work.read(zz,s,u)
            dI=I1[tt,ii]-I[tt,ii]-val[:,None,None]*((I1[0,ii]+I1[-1,ii])/2-g[ii])
            Ds.append(sg*np.einsum('ni,nij,nj->n',v,dI,v)/8e-6)
            DG.append((constraints(zz)-cg)/8e-6 if j<n-7 else np.zeros(3))
        D=np.stack(Ds,axis=1);E=np.stack(DG,axis=1)
        K=np.block([[D,np.zeros((ng,n)),-np.ones((ng,1))],[-E,np.zeros((3,n)),np.zeros((3,1))],
                [np.eye(n),-np.eye(n),np.zeros((n,1))],[-np.eye(n),-np.eye(n),np.zeros((n,1))]])
        bd=[(-.008,.008) if j<n-7 else (-.043,.043) if j<n-2 else (-.014,.014) for j in range(n)]
        sol=linprog(np.r_[np.zeros(n),np.full(n,.0019),1.],A_ub=K,b_ub=np.r_[-er[idx],cg,np.zeros(2*n)],
             bounds=bd+[(0,None)]*n+[(0,None)],method='highs')
        if not sol.success:raise RuntimeError(sol.message)
        step=sol.x[:n];best=prev['error'];use=None;trials=[]
        for amp in [1.,.55,.26,.11,.04]:
            cc=z+amp*step;q=a.observe(whole,cc,cfg['guard'],.097);gg=q['budget']
            jac=(1-2*max(abs(cc[-2:]))) * (1-.5*(abs(cc[-4])+abs(cc[-3])))
            ok=jac>.4 and np.min(constraints(cc))>=-.004 and max(q['balls'])<3e-7 and q['curv']*.1*gg['D0']<.996
            trials.append([amp,q['error'],q['curv'],gg['margin'],gg['displacement_margin'],bool(ok)])
            if ok and q['error']<best-1e-8:best=q['error'];use=cc,q
        if use is not None:z,prev=use
        item=dict(it=it,old=float(er.max()),lp=float(sol.x[-1]),trials=trials,accepted=use is not None,error=prev['error'],
                  step=step.tolist(),controls=z.tolist())
        result['steps'].append(item);save();print('BISHOP_SEVEN_STEP',json.dumps({k:v for k,v in item.items() if k not in ['controls','step']}),flush=True)
    result['final_certificate']=certify(z);result['controls']=z.tolist()
    result['held']=[a.observe(whole,z,l,ph) for l,ph in zip(cfg['held'],[.211,.433])]
    print('BISHOP_FINAL_CERT',json.dumps(result['final_certificate']),flush=True)
    print('BISHOP_SEVEN_HELD',json.dumps([{k:v for k,v in q.items() if k!='frames'} for q in result['held']]),flush=True);save()
    np.savez_compressed(out/'recover.npz',controls=z,frequency=FREQ,bias=BIAS,times=ts)

if __name__=='__main__':main()
