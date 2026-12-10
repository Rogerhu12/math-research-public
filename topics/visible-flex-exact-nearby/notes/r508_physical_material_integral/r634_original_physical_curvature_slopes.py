"""Physical Riemann speed and slope enclosures from the original balanced scalar."""
import json,hashlib,sys
from pathlib import Path
import numpy as np
from r508_material_scalar import Ball,Scalar,root_table,dot_matrix
from r508_material_field import bubble_primitives

def angle_basis(n,degree):
    C,S=root_table(n)
    def wide(z,dk):
        return Ball(z.c,z.r+(3.142/n)*(dk+0*z.c)*(1+1e-12)+1e-14)
    a=Ball(.43);cc,ss=wide(C,1.),wide(S,1.)
    J=3*(1+a*a+2*a*cc)/(1-a*a);Jy=-6*a*ss/(1-a*a);Jyy=-6*a*cc/(1-a*a)
    k=np.arange(degree)[:,None];ix=(k*np.arange(n))%n
    co=wide(Ball(C.c[ix],C.r[ix]),k);si=wide(Ball(S.c[ix],S.r[ix]),k)
    yy=-si*k;yyy=-co*k*k
    return [co,yy*J,yyy*J*J+yy*Jy*J,si*(k**3)*J*J*J+3*yyy*J*J*Jy+yy*J*(Jy*Jy+J*Jyy)], J

def load_data(ref,clock,n):
    raw=clock.read_bytes()
    assert hashlib.sha256(raw).hexdigest()=='c6eb28248e8b582c2bbd546b21d5eede6c5f9ac228fc6a8135ea1b2e409ca599'
    rows=json.loads(raw);L,R=[np.array([v[k] for v in rows]) for k in ('l','r')]
    assert np.array_equal(L[1:],R[:-1])
    Z=Scalar(ref/'meta.json',ref/'jets.bin');S=4.671418214845624;N=6.230920331077978;mid=5.45176731631273
    low=max(L[0],S-2.2e-11);high=min(R[-1],N+2.2e-11)
    print('coverage',L[0],R[-1],low,high,flush=True)
    nodes=np.unique(np.r_[Z.times,L,R,5.05,6.,mid,low,high]);nodes=nodes[(nodes>=low)&(nodes<=high)]
    vlist=[];plist=[]
    # Horner coefficient bounds for the original integrated quintic, on every whole intersected cell.
    for l,r in zip(nodes[:-1],nodes[1:]):
        i=Z.times.searchsorted(l,'right')-1; assert r<=Z.times[i+1]
        v,p,h,cs=Z.data(i)
        x=Ball.endpoints(l,r)-Ball(Z.times[i]);y=x/h
        ps=Ball(0.);vs=Ball(0.)
        for j in reversed(range(len(cs))):
            ps=ps*y+cs[j]/(j+1);vs=vs*y+cs[j]/((j+1)*(j+2))
        p1=p+x*ps;v1=v+x*(p+x*vs)
        reg='before' if r<=5.05 else ('after' if l>=6. else 'inside')
        for coef,(pa,va) in zip([Z.ca,Z.cb],bubble_primitives(l,r,reg)):
            p1=p1+pa.rng()*coef;v1=v1+va.rng()*coef
        vlist.append(v1);plist.append(p1)
    # Reference coefficient construction on w_b,u_b. The clock is at R607 and is widened back to both metrics.
    ix=L.searchsorted(nodes[:-1],'right')-1
    assert np.all(nodes[1:]<=R[ix])
    def column(key,side):
        return np.array([row[key][side] for row in rows])[ix,None]
    def clockbox(key,eps):
        return Ball.endpoints(column(key,0)-eps,column(key,1)+eps)
    u=clockbox('u',1e-8);w=clockbox('w',1e-8);k0=column('q',0);k1=column('q',1)
    k=Ball.endpoints(np.sqrt(np.maximum(0,k0))*(1-1e-13),np.sqrt(np.maximum(0,k1))*(1+1e-13)+1e-70)
    wt=clockbox('w',1e-14);ut=clockbox('u',1e-14)
    B,angJ=angle_basis(n,Z.jets.shape[1]);out=[]
    def hull(z,a,b):
        l,h=z.hull();l=np.maximum(l,a);h=np.minimum(h,b);assert np.all(l<=h)
        return Ball.endpoints(l,h)
    for l in range(0,len(ix),24):
        sl=slice(l,min(l+24,len(ix)))
        def pack(vv):
            a=vv[sl]
            return Ball(np.array([v.c for v in a]),np.array([v.r for v in a]))
        v,p=pack(vlist),pack(plist);f=[dot_matrix(v,b) for b in B];g=[dot_matrix(p,b) for b in B[:3]]
        U=u.at(sl);W=w.at(sl);J=W*W;skin=wt.at(sl);K=k.at(sl)
        V,A,AA,AAA=f;T,TA,TAA=g
        C=hull((AA+U*T)/J-1+Ball(0.,1.00001e-5),-7.526,-.386)
        M=hull((TA-U*A)/J+Ball(0.,1.80001e-5),-1.142,1.142)
        V0=hull(2*V-(T*T+A*A)/J+Ball(0.,2.00001e-6),.630,4.426)
        Ct=(AAA+U*TA)/J+Ball(0.,.00200001);Mt=(TAA-U*AA)/J+Ball(0.,.00360001)
        Vt=(2*A-2*(T*TA+A*AA)/J)+Ball(0.,.00040001)
        def checked(b,token):
            lower,upper=b.hull()
            z=(np.abs(b.c)-b.r)*(1-2.**-48)-1e-300
            bad=(~np.isfinite(z))|(z<=0)
            if np.any(bad):
                i,j=np.argwhere(bad)[0]
                raise ArithmeticError(f'{token}: row={l+i},arc={j},time={nodes[l+i:l+i+2]},'
                                     f'center={b.c[i,j]},radius={b.r[i,j]},endpoints={lower[i,j],upper[i,j]}')
            return b
        c=-M/checked(C,'C')
        d=-V0.sqrt()/checked(skin*C,'wC')
        ct=-(Mt+c*Ct)/C;dt=d*(Vt/(2*V0)-Ct/C)
        Rm=c-K*d;Rp=c+K*d;rtm=ct-K*dt;rtp=ct+K*dt
        def m(x):return np.max(x.mag(),axis=1)
        def low(x):return np.min(x.hull()[0],axis=1)-2e-13
        km=K.hull()[0][:,0]
        P=Rp*Rm; ureal=ut.at(sl)
        a=ureal*(1+2*P)
        # The off-diagonal coefficient is formed at the same angle and sign before enclosure.
        bp=rtp+ureal*Rp*Rp;bm=rtm+ureal*Rm*Rm
        def high(x):return np.max(x.hull()[1],axis=1)+1e-12
        gn=np.maximum(high(-a+Ball(bp.mag())),high(-a+Ball(bm.mag())))
        gs=np.maximum(high(a+Ball(bp.mag())),high(a+Ball(bm.mag())))
        eb=ureal/(C*C)+Ball(0.,2.65)/(C*V0)
        cf=m(Ct/(C*C*C))+m(ureal*c/(C*C))+m(K*d*eb)
        ff=m((C*C).recip())
        qbar=(3*(d*angJ).recip()).sum(axis=1)/n
        ll=np.maximum(m(d*rtm),m(d*rtp))
        z=qbar.mag()*ll*(1+1e-12)
        out.append(np.stack([nodes[:-1][sl],nodes[1:][sl],m(Rm),m(Rp),m(rtm),m(rtp),m(ct),m(dt),low(d),low(V0),np.max(ureal.hull()[1],axis=1),km,gn,gs,cf,ff,z,qbar.hull()[0]-1e-12,qbar.hull()[1]+1e-12,m(P),m(c),m(d),m(Ct),m(Mt)],axis=1))
    return np.concatenate(out)

if __name__=='__main__':
    a=load_data(Path(sys.argv[1]),Path(sys.argv[2]),int(sys.argv[3]));np.save(sys.argv[4],a)
    for ix in (a[:,1]<=5.45176731631273,a[:,0]>=5.45176731631273):
        b=a[ix];print('leg',len(b),'ints',np.sum((b[:,1]-b[:,0])[:,None]*b[:,2:8],axis=0),'max',np.max(b[:,2:8],axis=0),flush=True)
