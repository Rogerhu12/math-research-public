"""Full marked Gram of a shaped fixed-g eight-packet child using local Bernstein matrix controls."""
import argparse,hashlib,importlib.util,json,subprocess
from math import comb
from pathlib import Path
from fractions import Fraction as Q
from functools import lru_cache
import numpy as np
HERE=Path(__file__).resolve().parent
def module(n):
    sp=importlib.util.spec_from_file_location(n,HERE/(n+'.py'));s=importlib.util.module_from_spec(sp);sp.loader.exec_module(s);return s
S=module('3f95_strong_eight_packet_geometry');J=S.J;P=S.P;C=S.C;I=P.I
F='2b4f42a259f0afcfd1c1b052f6cb5daeecbfaa5fc2311d43646a4a4268ee8ec9'
def near(v,scale):
    mid=float(Q(v.l+v.h,2*P.D))
    if max(abs(Q.from_float(mid)-Q(j,P.D)) for j in (v.l,v.h))>scale*Q(1,2**51):raise ArithmeticError('component precision')
    return mid
def yterms(y,ps,total):
    u=y/S.W
    if u>=4:return [0.]*6
    k=int(u);z=u-k;Z=S.phases();ar=ai=dr=di=I(0)
    for j in range(k,4):
        p,g,m=total if j>k else C.integrals(z,ps);h=(j-u)*g+m;r,i=Z[j]
        ar-=r*p*S.T*S.W;ai-=i*p*S.T*S.W;dr+=(r*r-i*i)*h*S.T**2*S.W**2;di+=2*r*i*h*S.T**2*S.W**2
    a,l,q=next(s for s in ps if s[0]<=z<=s[0]+s[1]);pol=[i*v for i,v in enumerate(q[0]) if i]
    p=P.at(pol,(z-a)/l);r,i=Z[k]
    vals=[ar,ai,dr,di,r*S.T*p,i*S.T*p];scale=list(map(Q,['.001','.001','.000001','.000001','.05','.05']))
    return [near(v,s) for v,s in zip(vals,scale)]
def xterms(x):
    if x<=Q('.108'):return [1.,0.,0.]
    if x>=Q('.374'):return [0.,0.,0.]
    arr=S.jets((x-Q('.108'))/S.L)[:3];return [near(I(v),s) for v,s in zip(arr,[1,7,242])]
def inv(n):
    u=[Q(j*j,j*j+(n-j)**2) for j in range(n+1)]
    A=[[comb(n,j)*h**j*(1-h)**(n-j) for j in range(n+1)]+[Q(k==i) for k in range(n+1)] for i,h in enumerate(u)]
    for i in range(n+1):
        p=A[i][i];A[i]=[v/p for v in A[i]]
        for j in range(n+1):
            if i!=j:
                h=A[j][i];A[j]=[v-h*w for v,w in zip(A[j],A[i])]
    h=[row[n+1:] for row in A];ni=max(sum(map(abs,row)) for row in h)
    return u,np.array(h,float),ni
def expanded(k,u,n):
    return [a+(b-a)*(i+v)/n for a,b in zip(k,k[1:]) for i in range(n) for v in u]
def inputs(files):
    src=J.filehash(HERE/'3f95_strong_eight_curved_envelope.py')
    if src!=F:raise ValueError('native input')
    hs=[];gens=[]
    for p in files:
        with np.load(p,allow_pickle=False) as z:
            if str(z['seed'])!=F or list(map(str,z['background']))!=hs:raise ValueError('physical background')
            c=z['C'];m=int(z['modes']);x,y=map(J.qs,(z['tx'],z['ty']))
            if not np.array_equal(c,c[:,::-1]*[1.,-1.,1.]) or not np.array_equal(z['ty'],-z['ty'][::-1]):raise ValueError('literal y parity')
            if not 1<=m<=12 or c.shape!=(len(x)-12,len(y)-12,2*m+1,3):raise ValueError('invalid field')
            gens.append((c,m,x,y));hs.append(J.filehash(p))
    return hs,gens
def extras():
    # True native tangents minus (1,0,a' A) and (0,1,a v); these enclose the coefficients of all six cross terms with delta first derivatives.
    m,q=P.moments(10);t=S.T;co=1-t*t/2;h=lambda z:Q(z.h,P.D);d=Q(q[0].l,P.D)*co
    b=t*t*h(m[2])/(4*d);b1=(t*t*h(m[2])/2+b*t*t*h(q[2])/2)/d
    b2=(t*t*h(m[2])/2+(2*b1+b)*t*t*h(q[2])/2)/d
    y1=4*S.W*(b1*h(q[0])+t*t*(h(m[2])+b*h(q[2]))/2)
    y2=4*S.W*(b2*h(q[0])+t*t*(2*b1*h(q[2])+h(m[2])+b*h(q[2]))/2)
    zerr=4*S.W*((b1+b)*t*Q(71,100)*h(q[1])+t**3*h(m[3])/4)
    z1=Q(1571,1000)*t*S.W*h(m[1])+zerr
    z2=4*S.W*((b2+2*b1)*t*Q(71,100)*h(q[1])+t**3*(h(m[3])+b*h(q[3]))/2)
    cy=b1+(1+b)*t**2;cz=(b1+1+b)*t
    qy=(1+b)*(y1+t*z1);qay=(1+b)*(y2+t*z2)+y1*cy+z1*cz
    dx=242*4*S.W*qy+Q('6.12')**2*4*S.W*qay;dy=Q('6.12')*qy
    # g is the mean of native first forms with E>=(1-dx)^2, G>=1, |F|<=dx dy.
    lo=min(1,(1-dx)**2)-dx*dy
    return [dx,Q('6.12')*y1,Q('6.12')*zerr],[dy,b+t*t/2,b*t+t**3/6],lo
def proof(o):
    hs,gens=inputs(o.files);ms=max(m for c,m,tx,ty in gens)
    ux,bx,hx=inv(12);uy,by,hy=inv(10)
    ps=C.pieces();total=C.integrals(Q(0),ps)
    xedge={Q(0),Q('.374')}|{Q('.108')+S.L*v for v in {Q(i,8) for i in range(9)}|{Q('.04'),Q('.46'),Q('.54'),Q('.96')}}
    yedge={S.W*(k+v) for k in range(4) for a,l,t in ps for v in (a,a+l)}
    for _,_,tx,ty in gens:xedge.update(tx);yedge.update(y for y in ty if y>=0)
    xedge=sorted(xedge);yedge=sorted(yedge)
    xs=expanded(xedge,ux,o.sub);ys=expanded(yedge,uy,o.sub)
    # Repeated edge nodes share bit-identical directed rational source data.
    xcache={v:xterms(v) for v in set(xs)};ycache={v:yterms(v,ps,total) for v in set(ys)}
    ax=np.array([xcache[v] for v in xs]);ay=np.array([ycache[v] for v in ys])
    ph=J.phase_nodes(o.phase,max(2,ms))
    deriv=[[],[]];maxrad=np.zeros((2,3));maxnet=0.
    for c,m,tx,ty in gens:
        for ii,(dx,dy) in enumerate(((1,0),(0,1))):
            net,bd=J.derivative_controls(c,tx,ty,dx,dy);maxrad[ii]+=bd
            if max(bd)>4e-4:raise ValueError('error budget needs rescaling')
            # One directed difference and multiplication with per-mode amplitude at most 4e-4. This bounds its midpoint's absolute error by 5e-19.
            m0=np.max(abs(net));maxnet=max(maxnet,m0)
            X=J.design(tx,xs,dx);Y=J.design(ty,ys,dy)
            pre=(X@net.reshape(net.shape[0],-1)).reshape(len(xs),net.shape[1],2*m+1,3)
            deriv[ii].append((pre,Y,m))
    if len(gens)>3 or max(maxrad.ravel())>.0004:raise ValueError('aggregate derivative budget')
    cs,sn,c2,s2=ph[:,1:5].T;N=len(ph);peak=0.;at=None
    for i in range(0,len(xs),13):
        a,p,b=ax[i:i+13].T;A=a*b+p*p;H=-a*b/2
        for j in range(0,len(ys),44):
            n=min(44,len(ys)-j);nc=n//11;ar,ai,dr,di,vr,vi=ay[j:j+n].T
            raw=[]
            for groups in deriv:
                v=np.zeros((13,n,3,N))
                for xp,yp,m in groups:
                    x=xp[i:i+13]
                    co=(yp[j:j+n]@x.swapaxes(0,1).reshape(x.shape[1],-1)).reshape(n,13,2*m+1,3).transpose(1,0,3,2)
                    v+=co@ph[:,:2*m+1].T
                raw.append(v)
            V,U=raw
            z=ar[:,None]*cs-ai[:,None]*sn;vy=vr[:,None]*cs-vi[:,None]*sn
            d=dr[:,None]*c2-di[:,None]*s2;az=(ar**2-ai**2)[:,None]*c2-(2*ar*ai)[:,None]*s2
            aa=a[:,None,None];pp=p[:,None,None]
            e=A[:,None,None]*d+H[:,None,None]*az+2*(V[:,:,0]+pp*z*V[:,:,2])+np.sum(V*V,axis=2)
            f=U[:,:,0]+V[:,:,1]+pp*z*U[:,:,2]+aa*vy*V[:,:,2]+np.sum(U*V,axis=2)
            g=2*(U[:,:,1]+aa*vy*U[:,:,2])+np.sum(U*U,axis=2)
            h=np.stack((e,f,g),axis=-1).reshape(13,nc,11,N,3)
            B=np.einsum('ia,bc,aqctk->iqbtk',bx,by,h,optimize=True)
            a0,bb,d0=np.moveaxis(B,-1,0);v=(abs(a0+d0)+np.hypot(a0-d0,2*bb))/2
            index=np.unravel_index(np.argmax(v),v.shape);val=v[index]
            if val>peak:peak=float(val);at=[i//13,j//11+int(index[1]),int(index[0]),int(index[2]),int(index[3])]
    # Each positive blend contains <=6 weights along either spatial direction. IEEE roundoff at values up to 4e-4, <=25 time terms, two such blends and <=3 groups costs <1.5e-17 in any derivative. In the present amplitude the explicit stronger bound below uses the actual component-control suprema. Each input stage costs at most 120 unit roundoffs times its coefficient absolute sum.
    delta=max(Q.from_float(float(x)) for x in maxrad.ravel());eps=Q(1,2**52)
    pre_error=Q(2800)*eps*(delta+Q(1,1000000))+Q(1,10**21)
    discrete=4*hx*hy*pre_error
    # Bound the outward errors of Bx @ samples @ By.T by the same row norms. Matrix evaluation and eigenvalue arithmetic are also covered by the factor four above.
    factor=1-Q(max(2,2*ms)**2,2*o.phase**2)
    if factor<=0:raise ValueError('time norming factor')
    source=HERE/'3f95_strong_eight_fourth_order_remainder.cjs'
    fourth=json.loads(subprocess.check_output(['node',str(source)],text=True))
    d=Q(fourth['scale']);r=[(Q(a)+Q(b))/d for a,b in zip(fourth['quartic'],fourth['tail'])]
    oldv,oldu,lo=extras();v,u=[list(map(Q.from_float,row)) for row in maxrad]
    dot=lambda a,b:sum(h*k for h,k in zip(a,b))
    r[0]+=2*dot(oldv,v);r[1]+=dot(oldv,u)+dot(oldu,v);r[2]+=2*dot(oldu,u)
    upper=((Q.from_float(peak)+discrete)/factor+max(r[0]+r[1],r[1]+r[2]))/lo
    return dict(fields=hs,target=F,xy_cells=[len(xs)//13,len(ys)//11],phases=N,peak_control=peak,
       control_index=at,row_norm=[float(hx),float(hy)],discrete_loss=float(discrete),rem=list(map(float,r)),
       derivative_bounds=maxrad.tolist(),lo=float(lo),whole_upper=I(upper).h,units=P.D,approx=float(upper),beats_bare_point=upper<Q('0.00000293290888916'))
if __name__=='__main__':
    q=argparse.ArgumentParser();q.add_argument('files',nargs='+',type=Path);q.add_argument('--sub',type=int,default=2);q.add_argument('--phase',type=int,default=44)
    print(json.dumps(proof(q.parse_args())),flush=True)
