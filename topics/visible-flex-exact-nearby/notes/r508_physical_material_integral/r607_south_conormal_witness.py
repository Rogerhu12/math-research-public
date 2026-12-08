"""A polynomial pressure witness for the signed southern turning column."""
import argparse
import json
from fractions import Fraction
from pathlib import Path

import numpy as np
from numpy.polynomial.legendre import leggauss,legvander
from r607_south_physical_dtn import CollarBank,digest


def even_fourier_tables(coeffs, reads, modes):
    m, j = reads[:,None],modes[None,:]
    d, s, g, v = np.pad(coeffs,((0,0),(0,2*modes.max()+1)))
    q, p = np.abs(m-j),m+j
    return (-(d[q]+d[p]),3*j*(s[p]-np.sign(m-j)*s[q]),
            s[p]+np.sign(m-j)*s[q], -3*j*(g[q]-g[p]), -(v[q]+v[p]))


def coordinate(l,r,a,b,x):
    # Construct the local coordinate directly from both intervals' endpoints.
    return ((l-a)+(r-b)+(r-l)*x)/(b-a)


def antiderivative(x,d):
    p=legvander(x,d+1)
    return np.column_stack((x+1,*[(p[:,j+1]-p[:,j-1])/(2*j+1) for j in range(1,d+1)]))


def exact_shape_coefficients(local):
    result=np.zeros((len(local),len(local)))
    L=[Fraction.from_float(float(x)) for x in local]
    for i,a in enumerate(L):
        p=[Fraction(1)]
        den=Fraction(1)
        for j,b in enumerate(L):
            if j==i:continue
            p=[-b*p[0],*[p[k-1]-b*p[k] for k in range(1,len(p))],p[-1]]
            den*=a-b
        result[:,i]=[float(x/den) for x in p]
    return result


def gauss_certificate(x,w):
    # All nine disjoint rational boxes sign-bracket the roots of P9.
    # Markov twice gives |P9''| <= 9^4 on [-1,1].
    def value(u):
        a,b=Fraction(1),u
        for k in range(1,9):a,b=b,((2*k+1)*u*b-k*a)/(k+1)
        return a,b
    for xx,ww in zip(x,w):
        c=Fraction(float(xx)); radius=Fraction(1,10**14); lo,hi=c-radius,c+radius
        if not -1<lo<hi<1 or value(lo)[1]*value(hi)[1] >=0:raise ValueError("unverified Gauss root")
        for _ in range(42):
            m=(lo+hi)/2
            if value(lo)[1]*value(m)[1]<=0:hi=m
            else:lo=m
        if max(abs(c-lo),abs(c-hi))>Fraction(2,10**15):raise ValueError("Gauss node discrepancy")
        c=(lo+hi)/2; radius=(hi-lo)/2
        p8,p9=value(c)
        d=abs(9*(p8-c*p9)/(1-c*c))
        r=9**4*radius
        dmin,dmax=d-r,d+r
        bottom=1-max(lo*lo,hi*hi);top=1-(0 if lo<=0<=hi else min(lo*lo,hi*hi))
        wlo=2/(top*dmax*dmax);whi=2/(bottom*dmin*dmin)
        if not (dmin>0 and Fraction(float(ww))*(1-Fraction(2,10**13)) <= wlo <= whi <= Fraction(float(ww))*(1+Fraction(2,10**13))):
            raise ValueError("unverified Gauss weight")
    if np.min(np.diff(x))<=2.e-14:raise ValueError("overlapping Gauss boxes")


def polynomial_radii(z,local,width):
    # Convert the candidate to powers of the element's [0,1] coordinate.
    # Values are centers; each radial/angle coefficient gets an error radius.
    b=exact_shape_coefficients(local)
    shape=z.shape
    c=(b@z.reshape(len(local),-1)).reshape(shape)
    rad=(4.e-15*(abs(b)@abs(z).reshape(len(local),-1))).reshape(shape)+1.e-140
    k=np.arange(len(local))[:,None,None]
    cc=np.abs(c)+rad
    vel=cc.sum(axis=0)
    der=(k*cc).sum(axis=0)
    dder=(k*(k-1)*cc).sum(axis=0)
    # The Legendre node enclosure is 1e-14. On the local intersection the
    # [0,1] coordinate has absolute error <= 2e-14, including arithmetic.
    er=(rad.sum(axis=0)+2.e-14*der+4.e-15*vel)*(1+1.e-12)+1.e-140
    ep=((k*rad).sum(axis=0)+2.e-14*dder+6.e-15*der)/width*(1+1.e-12)+1.e-140
    return c,er,ep

def norm(a,axis=0):
    return np.sqrt(np.sum(a*a,axis=axis))*(1+1e-11)+1e-143


def markov_tail(sup):
    s=.07158
    h=1-np.exp(-s)
    lead=2*sup*np.exp(-709*s)/h*(1+1e-10)
    return lead,3*lead*(709+np.exp(-s)/h)*(1+1e-10)


def correction(op):
    # On the full closed R607 southern 1/16, chi=1. The radial Hessian spike
    # drops from G in favor of M,K,C,W; it still appears in the true potential.
    transfer=np.array([4.77e-9,2.54e-9,1.26e-7,.00749])
    supremum=np.array([157.,12.3,36.3,130.])
    t,dt=markov_tail(supremum)
    low=11*np.array(op)+t
    delta=low+t+transfer
    differential=2124*low+dt+np.e*transfer*np.log(1e9/transfer)/.004
    return delta*(1+1e-10),differential*(1+1e-10)


def bounds(physical_coeffs,cell,model_lo,model_hi,actual_delta,dd,starts):
    # Bound each raw model on this overlap, first enclosing all time powers.
    x=(model_lo+model_hi)/2
    difference=(model_hi-model_lo)/2
    f=np.array([1.,x,x*x,x**3])@physical_coeffs[0]
    slopes=np.sum(np.arange(4)[:,None]*abs(physical_coeffs[0]),axis=0)
    e=difference*slopes+2e-13*np.sum(abs(physical_coeffs[0]),axis=0)+1e-140
    mind=float(-f[0]-e[0]-2*np.sum(abs(f[1:])+e[1:]))-actual_delta[0]
    Dmin=max(.0215,mind*(1-1e-10)-1e-125)
    Emax=min(5.46,float(2*np.sum(abs(physical_coeffs[1])))*(1+1e-10)+actual_delta[1])
    Cmax=min(5.12,Emax/Dmin)*(1+1e-10)
    # The mean of 2kJ preserves the sign of the scalar clock k at every time.
    v0=physical_coeffs[3,:,0]
    k0=float(np.dot([1,x,x*x,x**3],v0)-difference*np.dot(np.arange(4),abs(v0))-2e-13*np.sum(abs(v0)))
    Klo=max(0.,(k0-11*cell[5]-1e-16)/(2*1.726**2*1.936)-2.15e-9)
    d=starts[0]-starts[2]
    if starts[0]-starts[1]<.005999:
        # The original R487 positive clock is k=-u_tau=w^2 K.
        Klo=max(Klo,6.4*max(0.,d))
    h=3*np.arange(f.size)
    Dmax=min(26.,float(abs(f[0])+e[0]+2*np.sum(abs(f[1:])+e[1:]))*(1+1e-12)+actual_delta[0])
    deriv=2*np.sum(abs(physical_coeffs[:2])*h[None,None,:],axis=(1,2))*(1+1e-11)+dd[:2]
    ctheta=(deriv[1]+Cmax*deriv[0])/Dmin
    return Dmin,Cmax,Klo/36.1,Dmax,min(2e4,ctheta*(1+1e-10))




def witness(archive,trial,out):
    with np.load(trial,allow_pickle=False) as t:
        nodes,local,modes,launches,fields=[t[name] for name in ("nodes","local","modes","launches","trial")]
        expected=json.loads(str(t["bank"]))
    bank=CollarBank(archive,nodes[0],nodes[-1])
    if len(expected)!=24 or bank.files!=expected:raise ValueError("signed bank does not match the trial")
    if not (np.all(np.diff(nodes)>0) and local[0]==0 and local[-1]==1 and
            np.all(fields[0,0]==0) and np.array_equal(fields[1:,0],fields[:-1,-1])
            and np.array_equal(fields[-1,-1],(modes[:,None]==launches).astype(float))):
        raise ValueError("trial endpoints do not equal the prescribed incidence")
    reads=np.arange(709+modes[-1])
    mass=np.where(reads==0,1.,2.)
    pzero=np.zeros((len(reads),len(launches)))
    gx,gw=leggauss(9)
    gauss_certificate(gx,gw)
    L=legvander(gx,7)
    S=L.T*(gw/2)
    S*=(2*np.arange(8)+1)[:,None]
    primitive=antiderivative(gx,7)
    pieces=[]
    costs=[]
    signed=np.zeros((len(launches),len(launches)))
    nout=len(launches)
    cumerr=np.zeros(nout)
    bilerr=np.zeros((nout,nout))
    slot2=np.zeros(nout)
    corezero=np.zeros(nout)
    coretrace=np.zeros(nout)
    modelerr=np.zeros_like(bilerr)
    gates=sorted([nodes[-1]-1.e-9*2**i for i in range(27) if 1.e-9*2**i<1/16]+[nodes[-1]-.0059985])
    for idx,(start,end) in enumerate(zip(nodes,nodes[1:])):
        j=max(0,bank.starts.searchsorted(start,side="right")-1)
        left=start
        z=fields[idx]
        hc,err_h,err_p=polynomial_radii(z,local,end-start)
        kk=np.arange(len(local))
        while left<end:
            hdr=bank.rows[j][0]
            a,b=hdr[:2]; ucut=np.searchsorted(gates,left,side="right")
            right=min(b,end,gates[ucut] if ucut<len(gates) else end)
            length=right-left
            if length<=0:raise ValueError("invalid physical intersection")
            x=(coordinate(left,right,start,end,gx)+1)/2
            coeff_h=np.column_stack([x**k for k in kk])
            coeff_p=np.column_stack([np.zeros_like(x)]+[k*x**(k-1)/(end-start) for k in kk[1:]])
            h=np.einsum("ta,ajq->tjq",coeff_h,hc)/np.sqrt(2.)
            ht=np.einsum("ta,ajq->tjq",coeff_p,hc)/np.sqrt(2.)
            htang=h*(3*modes[None,:,None])
            y=coordinate(left,right,a,b,gx)
            coeff=bank.coeff(j)
            cp=np.einsum("tk,ckn->tcn",np.column_stack((np.ones_like(y),y,y*y,y**3)),coeff)
            ps=np.empty((len(gx),*pzero.shape)); ss=np.empty_like(ps)
            ef=np.abs(coeff).sum(axis=1); A=(2*ef.sum(axis=1)-ef[:,0])*(1+1e-10)+1e-140
            H=norm(h,1)*np.sqrt(2); T=norm(ht,1)*np.sqrt(2); Ang=norm(htang,1)*np.sqrt(2)
            eh=norm(err_h); et=norm(err_p); ea=norm(err_h*(3*modes[:,None]))
            # Entrywise dot-product errors are bounded by the L1 norm of each
            # signed Fourier multiplier, using Young's inequality after +/- reflection.
            pe=(A[0]*(et+3e-13*T)+A[1]*(ea+3e-13*Ang))*(1+1e-10)+1e-135
            qe=(A[1]*(et+3e-13*T)+A[2]*(ea+3e-13*Ang))*(1+1e-10)+1e-135
            ve=A[3]*(eh+3e-13*H)*(1+1e-10)+1e-135
            se=(ve+3*reads[-1]*qe)*(1+1e-10)
            be=np.zeros((nout,nout))
            for k in range(len(gx)):
                d,st,sr,g,v=even_fourier_tables(cp[k],reads,modes)
                ps[k]=d@ht[k]+st@h[k]
                qt=sr@ht[k]+g@h[k]
                value=v@h[k]
                ss[k]=value+3*reads[:,None]*qt
                sel=np.searchsorted(reads,modes)
                # Q coefficients are pure imaginary. For h_theta(+n)=+i n h_n,
                # angular cosine inner products contribute 2*qt*htang.
                signed+=length*gw[k]*(ps[k,sel].T@ht[k]+qt[sel].T@htang[k]+value[sel].T@h[k])
                for v0,u0,dv,du in ((ps[k],T[k],pe[k],et),(qt,Ang[k],qe[k],ea),(value,H[k],ve[k],eh)):
                    nv=norm(v0*np.sqrt(mass)[:,None])
                    be+=length*gw[k]/2*(np.outer(dv,u0+du)+np.outer(nv,du)+8e-13*np.outer(nv,u0))
            scoef=(S@ss.reshape(len(gx),-1)).reshape(8,*pzero.shape)
            pv=pzero+length/2*(primitive@scoef.reshape(8,-1)).reshape(len(gx),*pzero.shape)
            residual=ps-pv
            def norm2(k,fac):
                return length/2*np.einsum("t,m,tmq,tmq->q",gw,fac,k,k,optimize=True)
            h2=norm2(h,np.full(len(modes),2.))
            ht2=norm2(ht,np.full(len(modes),2.))
            ha2=norm2(htang,np.full(len(modes),2.))
            rp2=norm2(residual,mass)
            rpa2=norm2(residual,mass*(3*reads)**2)
            snorm=norm(ss*np.sqrt(mass)[None,:,None],1).max(axis=0)
            oldp=norm(pzero*np.sqrt(mass)[:,None])
            # Numerical antiderivative is a fixed sum of nine Gauss
            # observations of a degree-seven polynomial. Keep its propagated radius.
            emid=cumerr+length*(18*np.max(se,axis=0)+1.2e-10*snorm)+2.e-14*oldp
            cumerr=(cumerr+length*(np.max(se,axis=0)+1.e-12*snorm)+4.e-15*(oldp+length*snorm))*(1+1e-13)+1e-135
            pzero+=length*scoef[0]
            sqr=np.sqrt(length)
            hh=np.sqrt(h2)*(1+1e-11)+sqr*eh
            pp=np.sqrt(ht2)*(1+1e-11)+sqr*et
            aa=np.sqrt(ha2)*(1+1e-11)+sqr*ea
            pr=np.sqrt(rp2)*(1+1e-11)+sqr*(np.max(pe,axis=0)+emid)
            prt=np.sqrt(rpa2)*(1+1e-11)+3*reads[-1]*sqr*(np.max(pe,axis=0)+emid)
            delta,dd=correction(hdr[2:6])
            d0,ca,ell,dmax,ctheta=bounds(coeff,hdr,coordinate(left,right,a,b,-1.)-2e-14,
                             coordinate(left,right,a,b,1.)+2e-14,delta,dd,(nodes[-1],left,right))
            dp=pr+delta[0]*pp+delta[1]*aa
            dq=delta[1]*pp+delta[2]*aa
            vv=delta[3]*hh
            if right<=nodes[-1]-1e-9:
                if ell<=0:raise ValueError("uncovered positive tangential coefficient")
                slot2+=(dp**2/d0+(dq+ca*dp)**2/ell+(vv+1.276*dp)**2/(.00275*d0))*(1+1e-10)
            else:
                dpt=prt+dd[0]*pp+dd[1]*aa+3*modes[-1]*(delta[0]*pp+delta[1]*aa)
                dqt=dd[1]*pp+dd[2]*aa+3*modes[-1]*dq
                rr=dqt+ca*dpt+2e4*dp+vv+1.276*dp
                slot2+=dp**2/d0*(1+1e-10)
                coretrace+=1.0001*sqr*rr
                corezero+=1.0001*np.sqrt((nodes[-1]-left+4.e-13)/.0215)*sqr*rr
            bilerr+=be*(1+1e-10)
            modelerr+=(delta[0]*np.outer(pp,pp)+delta[1]*(np.outer(pp,aa)+np.outer(aa,pp))
                       +delta[2]*np.outer(aa,aa)+delta[3]*np.outer(hh,hh))*(1+1e-10)
            pieces.append([left,right,*hdr[2:6],dmax,ctheta])
            costs.append(np.stack((h2,ht2,ha2,rp2,rpa2)))
            left=right
            if right==b:j+=1
    out.mkdir(exist_ok=True,parents=True)
    file=out/"southern-canonical-witness.npz"
    # Actual turn is less than 4e-13 above the fixed trial top. The derivative
    # of the literal lift is zero on this time pad; the equilibrated pressure is constant.
    pad=4.e-13; amax=3*launches
    Epad=5.46; Gpad=40.; Dpad=.0215
    ypn=norm(pzero*np.sqrt(mass)[:,None])+cumerr
    dp=Epad*amax+ypn
    tv=2e4*dp+Gpad*amax**2+1e6*amax+5.12*(3*reads[-1]*ypn+1.e5*amax+Epad*amax**2)
    slot2+=pad*dp**2/Dpad
    corezero+=1.0001*pad*np.sqrt(pad/Dpad)*(tv+300+1.276*dp)
    coretrace+=1.0001*pad*(tv+300+1.276*dp)
    modelerr+=pad*(Gpad*np.outer(amax,amax)+300.)
    radius=(np.sqrt(slot2)+corezero)*(1+1e-8)+1e-120
    pair=(np.outer(radius,radius)+np.maximum(bilerr,bilerr.T)+modelerr+1e-10)*(1+1e-8)
    # Trace extension supported on the true first .00007. Angular drift is straightened
    # there, and n-dependent linear cutoff has length .00007/(1+n*n)^(1/3).
    # On a true collar of width T the angular Jacobian lies in exp(+/-int |c_theta|).
    # For each physical harmonic use a linear cutoff T/(1+n^2)^(1/3).
    # R607's .006 moment bound and K=k/w^2 give ell(t) <= 1e5 t there.
    last_header=bank.rows[-1][0]
    padD=26.
    if last_header[1]>=nodes[-1]+5e-13:
        coeff=bank.coeff(len(bank.rows)-1)
        padD=min(26.,2*np.sum(abs(coeff[0]))*(1+1e-10)+correction(last_header[2:6])[0][0])
    controls=[]
    for T in (.00007,.0002,.0005,.001,.002,.003,.004,.0059):
        nearby=[p for p in pieces if p[1]>=nodes[-1]-T-1e-12]
        distortion=sum(max(0.,p[1]-max(p[0],nodes[-1]-T-1e-12))*p[7] for p in nearby)+4e-13*2e4
        drift=np.exp(min(30.,distortion*(1+1e-9)+1e-10))
        if distortion>=29 or not nearby:continue
        D=max(padD,max(p[6] for p in nearby))
        energy=drift*(D/T+1e5*T*T/12+300*T/3)+1.719
        controls.append([T,D,distortion,np.sqrt(energy)*(1+1e-8)])
    port=min([800.,*[v[-1] for v in controls]])
    full=(port*radius+coretrace+cumerr)*(1+1e-8)+1e-120
    projected=pzero.copy()
    projected[1:]*=np.sqrt(2.)
    np.savez_compressed(file,slabs=np.asarray(pieces),values=np.asarray(costs),pressure=projected,
                        gram=(signed+signed.T)/2,formRadius=pair,residualNorm=radius,wholePressureRadius=full,roundoff=bilerr,modelFee=modelerr,launches=launches,order=reads,trialSHA=digest(trial))
    diagnostic={"member":digest(file),"rows":len(pieces),"rootMode355":projected[347:364,8].tolist(),
                "gramMode355":signed[:,8].tolist(),"radialResidL2":np.sqrt(np.asarray(costs)[:,3,:].sum(axis=0)).tolist(),
                "residualNorms":radius.tolist(),"pairedErrors":pair[:,8].tolist(),"wholePressure":full[8],
                "extensionFactor":port,"extensionChoices":controls,"pressureArithmetic":cumerr[8],"model355":modelerr[:,8].tolist(),"real355":bilerr[:,8].tolist()}
    print("SOUTHERN_PRESSURE_WITNESS",json.dumps(diagnostic),flush=True)
if __name__=="__main__":
    p=argparse.ArgumentParser()
    p.add_argument("archive",type=Path)
    p.add_argument("trial",type=Path)
    p.add_argument("output",type=Path)
    a=p.parse_args()
    witness(a.archive,a.trial,a.output)
