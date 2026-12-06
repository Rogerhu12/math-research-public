"""Stronger hard-to-hard tests on a previously solved Goursat patch. No characteristic equation is solved here."""
import json,sys
from fractions import Fraction as F
from pathlib import Path
import numpy as np
from scipy.spatial.transform import Rotation
import directed as exact

k=1.000002;rad=.463
def price_radius():
    q,H,a,rs,e=map(F,['.8352','2.0048','.9426','.47005','.0004'])
    p=q-q**3/3;hh=H+q*q+2*rs+e;m=(1-q*q)/(1+q*q);n=2*q/(1+q*q)
    def gap(r):return (a+p+r*n)**2+(hh-r*(1+m))**2-64*r*r
    lower=F('.463')
    assert gap(lower)>0 and hh-lower*(1+m)>0
    l,r=lower,F('.48')
    for _ in range(70):
        t=(l+r)/2
        if gap(t)>0:l=t
        else:r=t
    print('DIRECTED_INTRINSICALLY_REQUIRED_RADIUS',str(lower),str(gap(lower)),float(l),float(r),flush=True)
    return [str(lower),str(gap(lower)),str(l),str(r)]
def xyz(p,u,t,base):
    f=p*np.exp(1j*u)-p**3*np.exp(-1j*(4*t+3*u))/3
    return np.stack([f.real,f.imag,base+p*p*np.cos(2*(u+t))],axis=-1)
def unit(x):
    return x/np.maximum(1e-24,np.linalg.norm(x,axis=-1,keepdims=True))
def loss(x):
    a=np.clip(abs(x),0,1)
    return rad*(np.arcsin(a)-a)
def lid(legs):
    # New half-step material angles and additional points on each real roll.
    P=[];M=[];access=[];az=[]
    def append(x,n,l,u):
        P.append([exact.coord(v) for v in x]);M.append([exact.coord(v) for v in n]);access.append(l);az.append(u)
    z=exact.arb(0);one=exact.arb(1)
    for j in range(64):
        u=(2*j+1)*exact.pi/64;co,si=u.cos(),u.sin()
        append([exact.a*co,exact.a*si,z],[z,z,one],z,u)
        assert abs(exact.cc*si)>exact.rat('.0001')
        dx=exact.ell*co;dy=exact.ell*si+(exact.cc if si>0 else z)
        flat=exact.norm([dx-exact.a*co,dy-exact.a*si])
        for frac in (0,.125,.375,.625,.875,1):
            w,drop,angle=exact.quarter(frac);s=exact.rat(frac)*exact.L
            for back in (False,True):
                h=-2*exact.g-exact.side+drop if back else -drop
                append([dx+w*co,dy+w*si,h],[angle.sin()*co,angle.sin()*si,(-1 if back else 1)*angle.cos()],
                       flat+(2*exact.L+exact.side-s if back else s),u)
        for frac in (0,.45,.85,1):
            x=exact.rat(frac)*exact.ell*co;y=exact.rat(frac)*exact.ell*si
            append([x,y,-2*exact.g-exact.side],[z,z,-one],flat+2*exact.L+exact.side+exact.norm([x-dx,y-dy]),u)
    static=np.array([[exact.ceil_scale(L+exact.a*exact.acos_upper(er[0]*u.cos()+er[1]*u.sin())+s)
                      for u,s in zip(az,access)] for _,er,L in legs],dtype=np.int64)
    return np.array(P)*1e-6,unit(np.array(M)*1e-6),static
def costs(radii,ids,legs,static):
    cap=[]
    for ri,num in zip(radii,ids):
        p=exact.rat(ri);u=exact.pi*int(num)/256
        ds=[]
        for v,_,_ in legs:
            dot=p*exact.q*(u-v).cos()
            ds.append(exact.ceil_scale(exact.root(p*p+exact.q**2-2*dot)*(1+(p*p+exact.q**2+dot)/3)))
        cap.append(ds)
    return np.min(np.array(cap)[:,:,None]+static[None,:,:],axis=1)*1e-6*k
def test(P,N,A,b,Y,M,U,initial,extra,out,tag):
    n=unit(N@A.T);X=P@A.T+b
    d=X[:,None,:]-Y[None,:,:];dist=np.linalg.norm(d,axis=-1)
    d0=np.linalg.norm(initial[:,None,:]-Y[None,:,:],axis=-1)
    need=2*rad*np.sin(np.minimum(np.pi/2,d0/(2*k*rad)))
    gates=[dist-U,need-dist]
    for s,t,mul in ((-1,1,2),(1,-1,2),(-1,0,1),(1,0,1),(0,-1,1),(0,1,1)):
        Z=d+rad*(s*n[:,None,:]-t*M[None,:,:])
        gates.append(mul*rad-np.linalg.norm(Z,axis=-1))
    assert U.min()>np.pi*rad
    rays=np.vstack(([0,0,1],[0,0,-1],extra))
    peak=np.full(U.shape,-np.inf);D=np.full((*U.shape,3),np.nan)
    # Three pair-adapted directions and a genuine solid-angle net, not only vertical supporting planes.
    v=unit(d)
    for v1 in (v,unit(v+.3*np.sign(np.sum(n[:,None,:]*v,axis=2))[:,:,None]*n[:,None,:]),
                 unit(v+.3*np.sign(np.sum(M[None,:,:]*v,axis=2))[:,:,None]*M[None,:,:])):
        val=np.sum(v1*d,axis=2)+loss(np.sum(v1*n[:,None,:],axis=2))+loss(np.sum(v1*M[None,:,:],axis=2))-U
        select=val>peak;peak[select]=val[select];D[select]=v1[select]
    for w in rays:
        val=np.einsum('ijk,k->ij',d,w)+loss(n@w)[:,None]+loss(M@w)[None,:]-U
        take=val>peak;D[take]=w;peak[take]=val[take]
    gates.append(peak);g=np.stack(gates)
    index=tuple(map(int,np.unravel_index(np.argmax(g),g.shape)))
    tops=[]
    for ix,h in enumerate(gates):
        i,j=map(int,np.unravel_index(np.argmax(h),h.shape))
        tops.append([ix,i,j,float(h[i,j])])
    rec=dict(tag=tag,position_rows=len(P),lid_rows=len(Y),radius=rad,maximum=float(g[index]),active=index,
             per_gate=tops,ray=D[index[1:]].tolist(),source_position=X[index[1]].tolist(),
             source_normal=n[index[1]].tolist(),lid_position=Y[index[2]].tolist(),lid_normal=M[index[2]].tolist(),
             price=float(U[index[1:]]),source_initial=initial[index[1]].tolist())
    print('STRONGER_NEW_MATERIAL_TEST',json.dumps(rec),flush=True)
    # Store the complete material fields and gate arrays at the middle. Archive all other extrema with their labels.
    if tag.endswith('middle'):
        np.savez_compressed(out/(tag+'.npz'),P=P,N=N,A=A,pole=b,initial=initial,Y=Y,M=M,U=U,all_gates=g,
                            tangent_ray=D,lower_threshold=need)
    return rec
def main(path,previous,old,out):
    out.mkdir(exist_ok=True,parents=True)
    rr=price_radius()
    held=np.load(path/'held-560.npz');F=np.load(path/'chosen-560-disk.npz')
    A=held['A'];b=held['pole'];rot=Rotation.from_matrix(A).as_rotvec()
    rays=[]
    for j in range(96):
        c=1-2*(j+.5)/96;s=np.sqrt(1-c*c);v=np.pi*(3-np.sqrt(5))*j
        rays.append([s*np.cos(v),s*np.sin(v),c])
    rays=np.array(rays)
    p=np.r_[0,np.repeat(.8352*np.array([.35,.67,1.]),24)]
    u=np.r_[0,np.tile(np.arange(24)*np.pi/12,3)]
    orig=np.load(old);Y=orig['lower']*1e-6;M=unit(orig['lower_normal']*1e-6);U=orig['distance']*1e-6*k
    results=[test(held['X'],held['N'],A,b,Y,M,U,xyz(p,u,0,2.0048),rays,out,'original-labels-middle')]
    legs=exact.upper_legs();Y,M,static=lid(legs)
    rin=F['radius'];uid=np.arange(0,512,8);ridx=np.array([0,32,64,96,128,160,192],int)
    ix=np.repeat(ridx,len(uid));iu=np.tile(uid,len(ridx));p=rin[ix];u=iu*np.pi/256
    rational=[str(Fraction) for Fraction in [Fq(i) for i in ix]]
    U=costs(rational,iu,legs,static)
    X0=xyz(p,u,0,2.0048)
    height=np.array([0.,0.,2.0048]);pos=F['six'][:,0];normal=F['normals']
    for tindex in range(1,8):
        t=np.pi*tindex/16;ii=(iu+16*tindex)%512
        Rphase=Rotation.from_rotvec([0,0,-t]).as_matrix()
        P=(pos[ix,ii]-height)@Rphase.T;N=normal[ix,ii]@Rphase.T
        weight=np.sin(2*t)
        Q=Rotation.from_rotvec(weight*rot).as_matrix();pole=height+weight*(b-height)
        results.append(test(P,N,Q,pole,Y,M,U,X0,rays,out,'new-material-'+('middle' if tindex==4 else str(tindex))))
    (out/'summary.json').write_text(json.dumps(dict(radius_proof=rr,observations=results)))
def Fq(i):
    # np.linspace(.12,.8352,193) is the numerical read at this exact prescribed material radius.
    return F('.12')+(F('.8352')-F('.12'))*int(i)/192
if __name__=='__main__':main(*map(Path,sys.argv[1:5]))
