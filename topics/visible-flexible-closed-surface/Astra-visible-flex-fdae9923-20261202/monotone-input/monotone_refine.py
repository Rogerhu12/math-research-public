"""Refine one frozen complete shell using signed curvature and spectral Gram inequalities."""
import argparse
import numpy as np
from scipy.interpolate import BSpline
from scipy.optimize import linprog
from scipy.sparse import coo_matrix,hstack,vstack,eye,csr_matrix
from monotone_closed import PARS,physical_spline
from monotone_fixed import EXPECTED,FixedChart,Grid,digest


def raise_space(archive,spans,modes):
    old=np.load(archive)
    oldm=int(old['modes'])
    assert str(old['source'])==EXPECTED and modes>=oldm
    c=np.pad(old['control'],((3,3),(0,0)))
    spl=BSpline(old['knots'],c,5)
    new=np.arange(1,spans)/spans
    assert all(x in new for x in np.unique(spl.t)[1:-1])
    for x in new:
        if x not in spl.t:
            spl=spl.insert_knot(x)
    assert np.max(abs(spl.c[:3]))==np.max(abs(spl.c[-3:]))==0
    b=BSpline(spl.t,np.eye(len(spl.t)-6),5)
    return b,np.pad(spl.c[3:-3],((0,0),(0,3*(modes-oldm))))


def row_state(grid,i,ctrl):
    ref,E,G,hy,hu=grid.data[i]
    R,R1,R2=[a[i] for a in grid.rad]
    W,Wu,Wuu=grid.w
    p,py,pyy=(a@ctrl for a in (R,R1,R2))
    x,xy,xu,xyy,xyu,xuu=ref
    xy,xu=xy+W@py,xu+Wu@p
    xyy,xyu,xuu=xyy+W@pyy,xyu+Wu@py,xuu+Wuu@p
    A,U=xy-hy[:,None]*xu,hu[:,None]*xu
    dot=lambda x,z:np.sum(x*z,axis=1)
    e,f,g=dot(A,A)/E-1,dot(A,U)/np.sqrt(E*G),dot(U,U)/G-1
    err=(abs(e+g)+np.hypot(e-g,2*f))/2
    v1,v2,v3=dot(xy,xy),dot(xy,xu),dot(xu,xu)
    det=v1*v3-v2*v2
    n=np.cross(xy,xu)/np.sqrt(det)[:,None]
    l,m,c=(dot(n,z) for z in (xyy,xyu,xuu))
    tr=(v3*l+v1*c-2*v2*m)/det
    delta=np.sqrt(np.maximum(0,tr**2-4*(l*c-m*m)/det))
    k1,k2=(tr+delta)/2,(tr-delta)/2
    k=np.where(abs(k1)>abs(k2),k1,k2)
    return locals()


def sample(grid,ctrl):
    states=[row_state(grid,i,ctrl) for i in range(len(grid.y))]
    err=np.stack([r['err'] for r in states])
    kk=np.stack([abs(r['k']) for r in states])
    def select(z,limit,per):
        ids=np.argpartition(z.ravel(),-min(limit,z.size))[-min(limit,z.size):]
        a=np.argpartition(z,-per,axis=1)[:,-per:]
        more=(np.arange(len(a))[:,None]*z.shape[1]+a).ravel()
        return set(map(int,np.r_[ids,more]))
    return states,select(err,330,2),select(kk,190,1)


def system(grids,ctrl,cap):
    nrad,nmode=ctrl.shape
    nc=ctrl.size
    ids=[]
    vals=[]
    offs=[0]
    bounds=[]
    last=[]
    def put(idx,a,b,ist):
        ids.extend(idx)
        vals.extend(a.ravel())
        offs.append(len(vals))
        bounds.append(b)
        last.append(-1 if ist else 0)
    for grid in grids:
        states,eg,ek=sample(grid,ctrl)
        nu=len(grid.u)
        for loc in sorted(eg|ek):
            i,j=divmod(loc,nu)
            d=states[i]
            R,R1,R2=d['R'],d['R1'],d['R2']
            rr=np.flatnonzero((R!=0)|(R1!=0)|(R2!=0))
            if not len(rr):
                continue
            idx=(rr[:,None]*nmode+np.arange(nmode)).ravel()
            rr0,rr1,rr2=[a[rr,None] for a in (R,R1,R2)]
            W,Wu,Wuu=(a[j] for a in grid.w)
            E,G,hy,hu=d['E'],d['G'],d['hy'][j],d['hu'][j]
            A,U=d['A'][j],d['U'][j]
            e,f,g=[d[k][j] for k in ('e','f','g')]
            if loc in eg:
                # Current eigenvector directions, and the two coordinate and two diagonal Rayleigh quotients.
                theta=.5*np.arctan2(2*f,e-g)
                for t in (theta,theta+np.pi/2,0.,np.pi/2,np.pi/4,-np.pi/4):
                    s,c=np.sin(t),np.cos(t)
                    z=c*A/np.sqrt(E)+s*U/np.sqrt(G)
                    row=2*((c/np.sqrt(E))*rr1*(z@W)+(s*hu/np.sqrt(G)-c*hy/np.sqrt(E))*rr0*(z@Wu))
                    value=e*c*c+2*f*s*c+g*s*s
                    put(idx,row,-value,True)
                    put(idx,-row,value,True)
            if loc in ek:
                k=d['k'][j]
                if abs(k)<5.6:
                    continue
                v1,v2,v3,det,l,m,c=[d[a][j] for a in ('v1','v2','v3','det','l','m','c')]
                a,b,cc=l-k*v1,m-k*v2,c-k*v3
                if a*a+b*b>b*b+cc*cc:
                    vy,vu=-b,a
                else:
                    vy,vu=-cc,b
                mag=np.sqrt(v1*vy*vy+2*v2*vy*vu+v3*vu*vu)
                if mag<1e-12:
                    continue
                vy/=mag
                vu/=mag
                xy,xu,xyy,xyu,xuu,n=[d[a][j] for a in ('xy','xu','xyy','xyu','xuu','n')]
                xv=vy*xy+vu*xu
                av=vy*vy*xyy+2*vy*vu*xyu+vu*vu*xuu
                p1,p2=av@xy,av@xu
                alpha,beta=(v3*p1-v2*p2)/det,(v1*p2-v2*p1)/det
                card=(vy*vy*rr2-alpha*rr1)*(n@W)+(2*vy*vu*rr1-beta*rr0)*(n@Wu)+vu*vu*rr0*(n@Wuu)
                card-=2*k*(vy*rr1*(xv@W)+vu*rr0*(xv@Wu))
                sg=np.sign(k)
                put(idx,sg*card,cap-abs(k),False)
    J=csr_matrix((np.asarray(vals),np.asarray(ids),np.asarray(offs)),shape=(len(bounds),nc))
    return J,np.asarray(bounds),np.asarray(last)


def main():
    p=argparse.ArgumentParser()
    p.add_argument('--start',required=True)
    p.add_argument('--spans',type=int,default=64)
    p.add_argument('--modes',type=int,default=8)
    p.add_argument('--iters',type=int,default=6)
    p.add_argument('--cap',type=float,default=7.39)
    p.add_argument('--output',required=True)
    a=p.parse_args()
    sp,_=physical_spline(PARS,output=True)
    assert digest(sp.c)==EXPECTED
    chart=FixedChart(sp,768)
    radial,ctrl=raise_space(a.start,a.spans,a.modes)
    configs=[(89,47,.41,.23),(157,71,.317,.731),(113,61,.23,.591),(173,83,.693,.389)]
    grids=[Grid(chart,radial,a.spans,a.modes,*g) for g in configs]
    nc=ctrl.size
    for it in range(a.iters+1):
        checks=[g.evaluate(ctrl) for g in grids]
        peak=max(q[0][0] for q in checks)
        maxk=max(q[3] for q in checks)
        print('iteration',it,'controls',digest(ctrl),'size',nc,'peaks',[float(q[0][0]) for q in checks],
              'inner',max(q[2] for q in checks),'maxk',maxk,flush=True)
        if it==a.iters:
            break
        J,rhs,col=system(grids,ctrl,a.cap)
        # Minimize the worst signed directional Gram residual with an L1 penalty.
        E=eye(nc,format='csr')
        zero=csr_matrix((nc,1))
        A=vstack([hstack([J,csr_matrix(J.shape),csr_matrix(col[:,None])]),
                  hstack([E,-E,zero]),hstack([-E,-E,zero])],format='csr')
        B0=np.r_[rhs,np.zeros(2*nc)]
        ok=False
        for width,pen in ((.00035,.003),(.00014,.008),(.00007,.015)):
            sol=linprog(np.r_[np.zeros(nc),np.full(nc,pen),1.],A_ub=A,b_ub=B0,
                        bounds=[(-width,width)]*nc+[(0,width)]*nc+[(0,2*peak)],
                        method='highs',options={'time_limit':90.})
            if not sol.success:
                print('LP',sol.status,sol.message,flush=True)
                continue
            v=sol.x[:nc].reshape(ctrl.shape)
            for scale in (1.,.5,.25,.125,.0625,.03125):
                ca=ctrl+scale*v
                vals=[g.evaluate(ca) for g in grids]
                e=max(z[0][0] for z in vals)
                k=max(z[3] for z in vals)
                # A cap-restoration step must improve both observed quantities.
                if e<peak*(1-1e-6) and k<=max(a.cap+.015,maxk-1e-5):
                    ctrl=ca
                    print('accepted width L1 fraction LPbound',width,pen,scale,sol.x[-1],flush=True)
                    ok=True
                    break
            if ok:
                break
        if not ok:
            print('no joint decrease',flush=True)
            break
    np.savez(a.output,control=ctrl,knots=radial.t,modes=a.modes,source=EXPECTED)


if __name__=='__main__':
    main()
