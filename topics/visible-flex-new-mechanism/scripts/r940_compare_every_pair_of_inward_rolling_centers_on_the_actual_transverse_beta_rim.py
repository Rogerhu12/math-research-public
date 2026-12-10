"""Cover all ordered supporting-center pairs on the genuine transverse rim. Direct world boxes handle distant pairs; arclength integrals of the two actual tangents handle the diagonal and intermediate pairs."""
import hashlib,json,sys
from pathlib import Path
import numpy as np
EPS=3e-10
def product(a,b,c,d):
    v=[a*c,a*d,b*c,b*d];return np.minimum.reduce(v)-EPS,np.maximum.reduce(v)+EPS
def budget(lo,hi):
    n=len(lo);N=lo[:,3:6];nH=hi[:,3:6];lowY=lo[:,:3];upY=hi[:,:3]
    C0,C1=lo[:,12],hi[:,12];h0=np.maximum(.3069,lo[:,13]);h1=np.minimum(4.450,hi[:,13]);assert np.all(h0<h1)
    k0,k1=1/h1-EPS,1/h0+EPS;rad=.296
    # Fermi material length of each whole bin: at .42 du/dx=2*cos(f)/(J*cos(psi)); then follow the scalar C characteristic.
    k=np.maximum(1/4.441673,lo[:,14]);K=np.minimum(3.174604,hi[:,14]);m=lo[:,15];M=hi[:,15]
    sq=np.where(m*M<=0,0,np.minimum(abs(m),abs(M))**2);SQ=np.maximum(abs(m),abs(M))**2
    tl,_=product(sq-.25,SQ-.25,1/K,1/k);_,tu=product(sq-.25,SQ-.25,1/K,1/k);tl+=k;tu+=K
    kl=(tl+np.hypot(tl,1))/2;ku=(tu+np.hypot(tu,1))/2;c=1/np.hypot(1,2*ku);C=1/np.hypot(1,2*kl)
    minv=np.maximum(.7071067,lo[:,17]);maxv=np.minimum(1,hi[:,17]);J=np.cosh(.21);ell=(7.67906878/n)*2*c/(J*maxv)*.9755-EPS;ELL=(7.67906882/n)*2*C/(J*minv)*1.0251+EPS
    assert np.all(ell>0) and np.all(ell<ELL)
    shape=1/np.maximum(.3069,lo[:,13]);J2=1.048
    def dotbox(alo,ahi,blo,bhi):
        l=0;h=0
        for j in range(3):
            a,b=product(alo[:,None,j],ahi[:,None,j],blo[None,:,j],bhi[None,:,j]);l=l+a;h=h+b
        return l-EPS,h+EPS
    tl=lo[:,6:9];th=hi[:,6:9];vl=lo[:,9:12];vh=hi[:,9:12]
    tt,tT=dotbox(tl,th,tl,th);vv,vV=dotbox(vl,vh,vl,vh);tv,tvH=dotbox(tl,th,vl,vh)
    # Bounding the distance even when the two feet lie at opposite edges of those bins.
    U=np.r_[0,np.cumsum(ELL)];period=U[-1]
    d=np.minimum((U[1:][None,:]-U[:-1][:,None])%period,(U[1:][:,None]-U[:-1][None,:])%period)+2e-8
    i=np.arange(n);d[i,i]=ELL+2e-8
    # At adjacent bins one of the candidate differences may literally be zero modulo period.
    for j in (-1,1):
        ii=(i+j)%n;d[i,ii]=ELL+ELL[ii]+2e-8
    dd=np.minimum(1,.107*d+.5*.51*1.024**2*3.259*d*d)+EPS
    tv=np.maximum(tv,-dd);tvH=np.minimum(tvH,dd);tt=np.maximum(tt,1-.5*(3.6*d)**2-EPS);tT=np.minimum(tT,1+EPS);vv=np.maximum(vv,1-.5*(1.2*d)**2-EPS);vV=np.minimum(vV,1+EPS)
    kt0,kt1=product(C0[:,None],C1[:,None],tv.T,tvH.T);a0=tt+kt0;a1=tT+kt1
    bv,bV=product(C0[:,None],C1[:,None],vv,vV);b0,b1=tv+bv,tvH+bV
    c0,c1=product(C0,C1,-rad*k1,-rad*k0);p0,p1=product(a0,a1,(1-rad*k1)[None,:],(1-rad*k0)[None,:]);p2,p3=product(b0,b1,c0[None,:],c1[None,:]);F,Fmax=product(k0[:,None],k1[:,None],p0+p2,p1+p3)
    # Transfer positivity near the diagonal from D_ii >= k_i(1-r*kappa+) via the exact change of the vector T+C V.
    dq=np.minimum(203*d,np.maximum(abs(C1[:,None]-C0[None,:]),abs(C1[None,:]-C0[:,None]))+EPS)
    Cabs=np.maximum(abs(C0),abs(C1));bsize=np.sqrt((1-rad*k0)**2+(rad*k1*Cabs)**2)+EPS
    alt=1-rad*3.258146-(3.6*d+dq+1.2*d*Cabs[None,:])*np.minimum(1,bsize)[None,:]
    F=np.maximum(F,np.where(alt>=0,k0[:,None]*alt,k1[:,None]*alt))-EPS
    F=np.where(F>=0,F,J2*F)-EPS
    # Direct support dot product evaluated on coordinate differences; its error is proportional to center separation.
    nm=(N+nH)/2;nr=(nH-N)/2;ym=(lowY+upY)/2;yr=(upY-lowY)/2
    dist=ym[:,None,:]-ym[None,:,:];der=yr[:,None,:]+yr[None,:,:];direct=np.einsum('ijk,ik->ij',dist,nm)-np.sum(nr[:,None,:]*abs(dist)+(abs(nm)[:,None,:]+nr[:,None,:])*der,axis=-1)-EPS
    levels=np.r_[ELL,ELL]
    def traverse(f,base,els,ELS,sgn):
        k=len(base);a=np.r_[np.arange(k),np.arange(k)];width=els[a];Wide=ELS[a]
        G=f[a[:,None],a[None,:]];GK=np.where(G>0,G*(width[:,None]*width[None,:]),G*(Wide[:,None]*Wide[None,:]))-EPS
        neg=np.minimum(0,GK);pref=np.vstack([np.zeros(2*k),np.cumsum(GK,axis=0)]);bad=[];kinds=[0,0,0];worst=1.;unresolved_ring=[]
        for ii in range(k):
            s=ii;mini=f[ii,ii];intlow=0.;negfirst=0.
            for length in range(0,k//2+1):
                j=s+length;jj=j%k;orig_i=ii if sgn>0 else k-1-ii;orig_j=jj if sgn>0 else k-1-jj
                if length>0:
                    if length>=2:
                        q=j-1;intlow+=.5*GK[q,q]+(pref[q,q]-pref[s+1,q]);negfirst+=neg[s,q]
                    mini=min(mini,float(np.min(G[s:j+1,j])),float(np.min(G[j,s:j+1])))
                if mini>EPS:kinds[0]+=1;continue
                direct_lo=base[ii,jj]
                if direct_lo>EPS:kinds[1]+=1;continue
                if length>=2:
                    endpart=np.sum(neg[s+1:j,j]);bound=intlow+negfirst+endpart+neg[s,j]+.5*(neg[s,s]+neg[j,j])-1e-7
                    if bound>EPS:kinds[2]+=1;continue
                else:bound=-1.
                worst=min(worst,direct_lo)
                bad.append([orig_i,orig_j,float(direct_lo),float(mini),float(bound)])
        return kinds,bad,worst
    a,A,_=traverse(F,direct,ell,ELL,1)
    # Reversed traversal (s,t still index source then target): both oriented arclength differentials change sign.
    b,B,_=traverse(F[::-1,::-1],direct[::-1,::-1],ell[::-1],ELL[::-1],-1)
    # Each pair of distinct feet has an orientation of length at most n/2 bins. The duplicated antipodal/diagonal classes are harmless.
    return dict(ordered_covers=[a,b],unresolved=len(A)+len(B),first_errors=(A+B)[:20],sampled_failure_families=[(q[0],q[1]) for q in A+B],max_bin_arclength=float(ELL.max()),min_bin_arclength=float(ell.min()),full_normalaz_vertical_upper=float(nH[:,2].max()))
def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());out=Path(sys.argv[2]);out.mkdir(exist_ok=True,parents=True)
    file=next(Path(sys.argv[3]).rglob(cfg['member']));assert hashlib.sha256(file.read_bytes()).hexdigest()==cfg['sha256'];f=np.load(file);assert float(f['rolling_radius'])==.296
    report=budget(f['lower'],f['upper']);pairs=report.pop('sampled_failure_families')
    np.savez_compressed(out/'actual-unresolved-order-pairs-if-any.npz',bins=np.asarray(pairs,dtype=np.int32))
    print(json.dumps(report),flush=True);(out/'directed-parabolic-rim-exposure.json').write_text(json.dumps(report))
if __name__=='__main__':main()
