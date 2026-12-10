"""Price the boundary Herglotz flux without fixing any interior cap donor. All normals and the positive orientation are tied to the saved true port."""
import hashlib,json,sys
from pathlib import Path
from types import SimpleNamespace
import numpy as np
from scipy.interpolate import BSpline,CubicSpline
from flint import arb,ctx
from r940_enclose_all_horizontal_rolling_centers_and_test_the_actual_chiral_support_for_two_separated_maximizers import ar,box,diff_table
from r940_enclose_every_real_rolling_contact_and_the_complete_thermal_cap_on_the_constant_geodesic_curvature_port import Orbit
def dot(x,y):return (x*y).sum(axis=-1)
def vec(a):return a[...,None]
def ad(a,b):return sum(x*y for x,y in zip(a,b))
def cross(a,b):return [a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0]]
def bb(x):return [np.nextafter(float(x.lower()),-np.inf),np.nextafter(float(x.upper()),np.inf)]
def main():
    ctx.prec=192;cfg=json.loads(Path(sys.argv[1]).read_text());inp=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(parents=True,exist_ok=True)
    def load(n,sha):
        f=next(inp.rglob(n));assert hashlib.sha256(f.read_bytes()).hexdigest()==sha;return np.load(f)
    z=load('constant-curvature-chiral-rim-with-exact-vanishing-codazzi-period.npz',cfg['curve'])
    g=load('flux-closed-chiral-cap-directed-polygon-and-normal-lanes.npz',cfg['polygon'])
    x=BSpline(z['knots'],z['position_controls'],9,extrapolate='periodic');d=BSpline(z['knots'],z['height_direction_controls'],9,extrapolate='periodic')
    lam=z['root_interval'].mean();u=g['parameter'];P=g['period'].mean();N=len(u);c=float(z['c'])
    X,v,a,j=[x(u,k)+lam*d(u,k) for k in range(4)];sp=np.linalg.norm(v,axis=1);T=v/vec(sp);s1=dot(T,a)
    Tu=(a-T*vec(s1))/vec(sp);q=np.linalg.norm(Tu,axis=1);n=Tu/vec(q);b=np.cross(T,n)
    s2=dot(Tu,a)+dot(T,j);Tuu=(j-T*vec(s2)-2*Tu*vec(s1))/vec(sp);qu=dot(n,Tuu);nu=(Tuu-n*vec(qu))/vec(q);bu=np.cross(Tu,n)+np.cross(T,nu)
    kappa=q/sp;kapu=qu/sp-q*s1/sp**2;zeta=c/kappa;zu=-zeta*kapu/kappa;cs=np.sqrt(1-zeta*zeta)
    normal=-vec(cs)*n+vec(zeta)*b;Nu=vec(zeta*zu/cs)*n-vec(cs)*nu+vec(zu)*b+vec(zeta)*bu
    V=np.cross(T,normal);k=dot(Nu,T)/sp;m=dot(Nu,V)/sp
    assert np.min(k)>0 and np.max(abs(normal-g['lanes'][:,1].mean(axis=2)))<.15
    ss=g['arclength'].mean(axis=1);t=np.arange(N)*P/N
    def eq(v):return CubicSpline(np.r_[ss,P],np.concatenate((v,v[:1])),bc_type='periodic')(t)
    K,M=eq(k),eq(m);A0,A1=eq(dot(X,V)),eq(dot(X,T));B0,B1=eq(V),eq(T)
    def corr(a,b):
        z=np.fft.irfft(np.fft.rfft(a,axis=0)*np.fft.rfft(b,axis=0).conj(),n=N,axis=0)
        return z*P/N
    f=corr(K,A0)-corr(M,A1);vv=corr(K[:,None],B0)-corr(M[:,None],B1)
    fc=f[0]-f;vc=vv[0]-vv;xp=g['X'].mean(axis=2);alist=xp[::8];rows=[]
    for j0 in range(0,N,128):
        F=fc[j0:j0+128,None]-vc[j0:j0+128]@alist.T;ids=np.argmin(F,axis=1)
        rows.extend([[j0+i,8*idx,F[i,idx],F[i].max()] for i,idx in enumerate(ids)])
    rows=np.array(rows);phase=rows[:,0]/N;sel=(phase>=1/128)&(phase<=1-1/128)
    normed=rows[sel,2]/(4*np.sin(np.pi*phase[sel])**2)
    worst=int(rows[sel][np.argmin(normed),0]);meanbase=fc.mean();vmean=vc.mean(axis=0);amean=int(np.argmax(xp@vmean));meanmin=float(meanbase-xp[amean]@vmean)
    pick=list(dict.fromkeys([worst,int(rows[sel][np.argmin(rows[sel,2]),0]),N//4,N//2]))
    S=SimpleNamespace(X=x,raw=d,r0=float(z['r']));_,kn,tab,_=diff_table(S);root=box(*map(ar,z['root_interval']))
    rc={i:(center,[[a,b,v+root*d] for a,b,v,d in vs]) for i,(center,vs) in tab.items()};o=Orbit(ar(c))
    sl=g['arclength'];per=g['period'];sub=N//len(rc);h=arb(1)/N
    Kint=[];Mint=[];vals=[];Mtot=arb(0);Ktot=arb(0);M0=arb(0);pck=[];ck=[];mass=[]
    for i in rc:
        for j in range(sub):
            s=kn[i]+j*h;I=box(s,s+h);Xj,Tj,Nj,_,_,speed=o.data(rc[i],I)
            point=[v[0] for v in Xj];Tj=[v[0] for v in Tj];nn=[v[0] for v in Nj];njp=[v[1] for v in Nj];vs=cross(Tj,nn)
            kk=ad(njp,Tj)/speed[0];mm=ad(njp,vs)/speed[0]
            # True Simpson node arclength bounds also cover mass without spatial interval inflation.
            ii=len(vals);s0=box(*map(ar,sl[ii]));s1=box(*map(ar,sl[ii+1] if ii+1<N else per));ds=s1-s0
            assert ds>0
            Ktot+=kk*ds;Mtot+=mm*ds;A=[point[j]-box(*map(ar,g['X'][amean,j])) for j in range(3)]
            M0+=ds*ad(A,vs);ck.append(ds*ad(A,Tj));Kint.append(bb(kk));Mint.append(bb(mm));pck.append(ds*(kk*ad(A,vs)-mm*ad(A,Tj)))
            mass.append(ds);vals.append((point,Tj,vs,kk,mm))
    ptrue=box(*map(ar,per));mean_direct=sum(pck)-Ktot*M0/ptrue+Mtot*sum(ck)/ptrue
    kI=np.array(Kint);mI=np.array(Mint);proof=[]
    for ph in pick:
        ai=int(rows[ph,1]);pa=[box(*map(ar,x)) for x in g['X'][ai]];alpha=arb(ph)/N
        allstart=np.concatenate((sl[:,0],sl[:,0]+per[0]));allend=np.concatenate((sl[1:,1],[per[1]],sl[1:,1]+per[1],[2*per[1]]))
        accum=arb(0)
        for i,(point,tt,vv,ki,mi) in enumerate(vals):
            l=sl[i,0]+(ph/N)*per[0]-1e-12;u=(sl[i+1,1] if i+1<N else per[1])+(ph/N)*per[1]+1e-12
            first=np.searchsorted(allend,l,side='left');last=np.searchsorted(allstart,u,side='right')
            ids=np.arange(first,last)%N;assert len(ids)
            kh=box(ar(kI[ids,0].min()),ar(kI[ids,1].max()));mh=box(ar(mI[ids,0].min()),ar(mI[ids,1].max()))
            v=[x-y for x,y in zip(point,pa)]
            accum+=mass[i]*((ki-kh)*ad(v,vv)-(mi-mh)*ad(v,tt))
        proof.append(dict(phase=[ph,N],origin_node=ai,floating=rows[ph,2],directed=bb(accum)))
    # Two actual rim points are present in every proposed cap and every initial placement retaining this same rim.
    maxd=0.;ij=(0,0)
    for i0 in range(0,N,32):
        dsq=((xp[i0:i0+32,None,:]-xp[None,:,:])**2).sum(axis=2);ii,jj=np.unravel_index(dsq.argmax(),dsq.shape)
        if dsq[ii,jj]>maxd:maxd=float(dsq[ii,jj]);ij=(i0+int(ii),int(jj))
    X1,X2=g['X'][ij[0]],g['X'][ij[1]]
    chord=sum((box(*map(ar,a))-box(*map(ar,b)))**2 for a,b in zip(X1,X2)).sqrt()
    ans=dict(rim_chord_lower=bb(chord)[0],rim_pair=ij,curve=cfg['curve'],period=per.tolist(),min_k=float(np.min(k)),mean_origin=amean,mean_worst_sample=meanmin,mean_worst_directed=bb(mean_direct),
        minimum_normalized_sample=float(normed.min()),positive_phases=int((rows[sel,2]>0).sum()),total_tested=int(sel.sum()),selected=proof,mixed_period_raw=bb(Mtot))
    dst=out/'actual-zero-period-port-herglotz-angular-and-origin-profiles.npz';np.savez_compressed(dst,rows=rows,fc=fc,vc=vc,selected=pick)
    ans['member']=hashlib.sha256(dst.read_bytes()).hexdigest();print(json.dumps(ans),flush=True);(out/'boundary-flux.json').write_text(json.dumps(ans))
if __name__=='__main__':main()
