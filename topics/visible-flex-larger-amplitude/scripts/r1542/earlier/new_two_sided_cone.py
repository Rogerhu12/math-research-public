"""Integrate the true oriented tangent frame of noncircular Gauss loops between two flat ports."""
import json,sys
import numpy as np
from scipy.integrate import cumulative_simpson,cumulative_trapezoid,simpson
from scipy.optimize import least_squares
from scipy.spatial.distance import pdist
from scipy.spatial import ConvexHull
from loaded_port import profile
from fixed_large_asymmetric_receiver import sw,collar
from ordinary_cuff_shallow_receiver import low
from arbitrarily_oriented_cap_gate import RY


def smooth(v):
    v=np.clip(v,0.,1.)
    return v**3*(10+v*(-15+6*v))


def dq(a):
    n=a.shape[1]
    k=np.fft.rfftfreq(n)*n
    k[-1]=0
    return np.fft.irfft(np.fft.rfft(a,axis=1)*(1j*k)[None,:,None],n=n,axis=1)


def norm(v):
    return np.linalg.norm(v,axis=-1)


def dot(v,w):
    return np.sum(v*w,axis=-1)


def rotate_y(point,angle):
    c=np.cos(angle)[:,None];s=np.sin(angle)[:,None]
    return np.stack((c*point[:,:,0]+s*point[:,:,2],point[:,:,1],-s*point[:,:,0]+c*point[:,:,2]),axis=2)


def frames(o,c,mesh,offset):
    a,R,H,dx,tilt,b,*_=o
    n,m,f=mesh
    c1=c[:27]
    seam=c[27:31]
    c=c1
    u=np.linspace(0,1,n)
    q=2*np.pi*(np.arange(m)+offset)/m
    phi=np.linspace(0,2*np.pi,f+1)
    peak=1.97+.72*c[0]
    split=.50+.16*c[1]
    end=.027
    width=.052
    side=u>split
    v=np.where(side,(1-end-u)/(1-end-split-width),(u-end)/(split-end-width))
    z=smooth(v)
    # Interpolate the two center axes and the entire normal loop. At both
    # the turn and true flat ends all shape perturbations have vanishing jets.
    sign=np.where(side,-1.,1.)
    frac=.50+.16*c[2]
    z2=smooth(z)
    dz2=30*z*z*(1-z)**2
    delta=np.where(side,tilt*(1-frac)*z2,tilt*(1-frac*z2))
    deltaz=np.where(side,tilt*(1-frac)*dz2,-tilt*frac*dz2)
    zz=np.maximum(0.,z*(1-z))
    w=64*zz**3
    dw=192*(zz**2)*(1-2*z)
    # The normal-colatitude profile has genuine angular derivatives and
    # physical q-Fourier tails through its implicit area clock.
    cosine=np.cos(np.arange(1,6)[:,None]*phi)
    sine=np.sin(np.arange(1,6)[:,None]*phi)*np.arange(1,6)[:,None]
    branch=c[7:].reshape(2,2,5)
    xi=2*z-1
    g=.22*(branch[side.astype(int),0]+xi[:,None]*branch[side.astype(int),1])
    gz=.44*branch[side.astype(int),1]
    ax=c[3:7].reshape(2,2)[side.astype(int)]
    delta+=.26*w*(ax[:,0]+xi*ax[:,1])
    deltaz+=.26*(dw*(ax[:,0]+xi*ax[:,1])+2*w*ax[:,1])
    th=peak*z[:,None]+w[:,None]*(g@cosine)
    thz=peak+dw[:,None]*(g@cosine)+w[:,None]*(gz@cosine)
    thp=-w[:,None]*(g@sine)
    j=np.arange(1,5)[:,None]
    amp=np.array([.090,.038,.014,.006])*seam
    cut=peak+amp@np.cos(j*phi)
    cutp=-amp@(j*np.sin(j*phi))
    cut2=-amp@(j*j*np.cos(j*phi))
    sc,cc=np.sin(cut),np.cos(cut)
    direction=(cc*(sc**2+2*cutp**2)-sc*cut2)/(sc**2+cutp**2)
    pturn=np.mean(cc[:-1])
    # Hairpin normal curves remain strictly convex on the sphere. Its true
    # geodesic-curvature clock makes the junction an actual spatial cone.
    safeP=min(-.045,pturn)
    qstar=direction/safeP
    tzstar=peak*sc[:-1].mean()*qstar/np.maximum(.04,sc)
    blend=smooth(z);dblend=30*z*z*(1-z)**2
    correction=(cut-peak)+(z[:,None]-1)*(tzstar-peak)
    th+=blend[:,None]*correction
    thz+=dblend[:,None]*correction+blend[:,None]*(tzstar-peak)
    # Periodic centered derivative on the native angular integration ring.
    ff=np.fft.rfftfreq(f)*f
    ccorr=np.fft.irfft(np.fft.rfft(correction[:,:-1],axis=1)*(1j*ff),n=f,axis=1)
    thp+=blend[:,None]*np.c_[ccorr,ccorr[:,0]]
    sb,cb=np.sin(th),np.cos(th)
    area=sb*(thz+deltaz[:,None]*np.cos(phi))+deltaz[:,None]*thp*cb*np.sin(phi)
    mean=np.mean(area[:,:-1],axis=1)
    raw=np.ones_like(area)
    active=z>1.e-9
    raw[active]=area[active]/np.maximum(mean[active,None],1.e-12)
    # Positive Jacobian is a hard geometrical condition. The guarded
    # surrogate lets failed trial fields return finite residuals for fitting.
    guarded=np.maximum(.018,raw)
    clock=cumulative_trapezoid(guarded,x=phi,axis=1,initial=0)
    clock*=2*np.pi/clock[:,-1,None]
    ph=np.stack([np.interp(q,row,phi) for row in clock])
    interp=lambda val:np.stack([np.interp(xx,phi,vv) for xx,vv in zip(ph,val)])
    theta=interp(th)
    slope=cb[:,:-1].mean(axis=1)
    prim=cumulative_trapezoid(cb,x=phi,axis=1,initial=0)
    ga=slope[:,None]*q-interp(prim)
    s,cs=np.sin(theta),np.cos(theta);cp,sp=np.cos(ph),np.sin(ph)
    N=rotate_y(np.stack((s*cp,s*sp,cs),axis=2),delta)
    e=rotate_y(np.stack((cs*cp,cs*sp,-s),axis=2),delta)
    f0=rotate_y(np.stack((-sp,cp,0*cp),axis=2),delta)
    U=e*np.cos(ga)[:,:,None]+f0*np.sin(ga)[:,:,None]
    T=-e*np.sin(ga)[:,:,None]+f0*np.cos(ga)[:,:,None]
    mean_slope=simpson(slope,x=u)
    length=(R-a)/max(.04,mean_slope)
    radius=a+length*cumulative_simpson(slope,x=u,initial=0)
    p0=a*sw(q)@RY(tilt).T+[dx,0,H]
    pend=R*sw(q)+[0,0,b*(1+.05*np.pi/2)]
    X=p0+length*cumulative_simpson(U,x=u,axis=0,initial=0)
    return u,q,raw,mean_slope,length,radius,slope,N,U,T,X,pend,split,width,pturn,qstar


def eval_field(o,c,mesh,offset,fit=False,complete=False):
    u,q,J,slopebar,L,r,rp,N,U,T,X,target,mid,coreWidth,pturn,qstar=frames(o,c,mesh,offset)
    diff=lambda x:np.gradient(x,u,axis=0,edge_order=2)
    Cq=dq(U)-rp[:,None,None]*T-r[:,None,None]*diff(T)/L
    curl=dot(Cq,N);ct=Cq-curl[:,:,None]*N
    X=X-np.array([o[3],0.,o[2]])
    end=target-X[-1]
    Xb=X+end
    ii=np.argmin(abs(u-mid)); orient=U[ii];pt=min(-.045,pturn)
    center=(Xb[ii]-r[ii]/pt*orient).mean(axis=0)
    center[1]=0.
    cone=center+r[ii]/pt*orient
    place=(cone-X[ii]).mean(axis=0)
    place[1]=0.
    mismatchL=cone-X[ii]-place
    mismatchR=cone-Xb[ii]
    dl=mid-coreWidth-.036;dr=1.-mid-coreWidth-.036
    aL=np.clip((u-.024)/dl,0,1);aR=np.clip((1.-u-.024)/dr,0,1)
    left=u<mid
    XCleft=X+place+smooth(aL)[:,None,None]*mismatchL
    XCright=Xb+smooth(aR)[:,None,None]*mismatchR
    Xc=np.where(left[:,None,None],XCleft,XCright)
    S=L*U+np.where(left[:,None,None],(30*aL**2*(1-aL)**2/dl)[:,None,None]*mismatchL,
                   -(30*aR**2*(1-aR)**2/dr)[:,None,None]*mismatchR)
    end=np.vstack((mismatchL,mismatchR))
    actualO=list(o);actualO[3]=float(place[0]);actualO[2]=float(place[2])
    Q=dq(Xc)
    E,F,G=dot(S,S),dot(S,Q),dot(Q,Q)
    cross=np.cross(S,Q);area=norm(cross);n0=cross/np.maximum(1.e-12,area)[:,:,None]
    aa=dot(diff(S),n0);bb=dot(dq(S),n0);cc=dot(dq(Q),n0)
    h=(aa*G-2*bb*F+cc*E)/np.maximum(2*area**2,1.e-12)
    K=(aa*cc-bb*bb)/np.maximum(area**2,1.e-12);C=abs(h)+np.sqrt(np.maximum(0.,h*h-K))
    if fit:
        return np.r_[curl.ravel(),.12*ct.ravel(),1.8*end.ravel(),.20*np.maximum(0,C-1).ravel(),
                     .24*(F/(L*np.maximum(r[:,None],.1))).ravel(),
                     .22*(G/np.maximum(r[:,None]**2,.1)-1).ravel(),
                     .80*np.maximum(0,.22-J[:,::4]).ravel(),.035*c,
                     12*max(0,.14-slopebar),.35*max(0,6.2-L),max(0,-r.min()),
                     2*np.maximum(0,.28-qstar[::4]),.6*max(0,pturn+.16),
                     .28*max(0,3.5-place[2]),.20*max(0,.55-place[0])]
    out=dict(mesh=mesh,length=L,rmin=r.min(),meanSlope=slopebar,Jmin=J.min(),trainCurl=abs(curl).max(),
             tangentCurl=norm(ct).max(),endMismatch=norm(end).max(),angleClockMin=J.min(),C=C.max(),
             close=norm(Xc[-1]-target).max(),support=dot(n0,Xc).min(),areaMin=area.min(),
             normalZ=n0[:,:,2].min(),
             formalG=np.max(np.abs(G/r[:,None]**2-1)),formalF=np.max(np.abs(F/(L*r[:,None]))),
             formalE=np.max(abs(E/L**2-1)))
    out.update(freePlace=actualO[2:5],coneCenter=center.tolist(),coneSlope=pturn,coneClockMin=qstar.min(),
               coneFrameSampleError=norm(dq(U)[ii]-pturn*T[ii]).max(),
               leftShapeMismatch=norm(mismatchL).max(),rightShapeMismatch=norm(mismatchR).max())
    lim=0.
    for k in range(len(q)):
        e,f,g=[np.roll(t,k,axis=1) for t in (E,F,G)]
        tr=(e*G+g*E-2*f*F)/np.maximum(1.e-12,area**2)
        d=(e*g-f*f)/np.maximum(1.e-12,area**2)
        l=.5*(tr+np.sqrt(np.maximum(0,tr*tr-4*d)))
        lim=max(lim,np.max(np.maximum(l-1,1-d/np.maximum(l,1.e-12))))
    out['allRelativePhases']=lim
    if complete:
        a,R,H,dx,tilt,b,bl,shift,psi,al,bu,top=actualO
        rr,zz,an,shaft=profile(a,al,bu,top,17)
        cap=(rr[:,None,None]*sw(q)+zz[:,None,None]*[0.,0.,1.])@RY(tilt).T+[dx,0,H]
        side,sn,w,zr=collar(R,b,1,23,len(q));Y,Yn,Clo,cen=low(w,shift,psi,23,len(q),bl)
        pts=np.vstack((Xc.reshape(-1,3),cap.reshape(-1,3),side,Y,cen))
        diam=max(pdist(pts[ConvexHull(pts).vertices]))
        mi=len(q)//4;mov=np.vstack((Xc[ii,::mi],Xc[0,::mi],cap[-1,0]))
        fix=np.vstack((w*sw(2*np.pi*np.arange(8)/8),cen))
        ds0=pdist(np.vstack((mov,fix)));lower=0.
        for hh in range(1,len(q)):
            ang=hh*2*np.pi/len(q);ca,sa=np.cos(ang),np.sin(ang)
            rot=np.array([[ca,-sa,0.],[sa,ca,0.],[0,0,1.]])
            a0=np.vstack((np.roll(Xc[ii],-hh,axis=0)[::mi],np.roll(Xc[0],-hh,axis=0)[::mi],cap[-1,0]))@rot
            lower=max(lower,.5*abs(pdist(np.vstack((a0,fix)))-ds0).max())
        out.update(Dcloud=diam,CDcloud=diam*max(C.max(),1/bu,1/(1.05*b),Clo),
                   materialDistancePairLower=lower,materialOverDcloudDiagnostic=lower/diam)
    return out


def main():
    rows=json.load(open('crown_windows_fine.json'))['result']['best']
    ans=[]
    for idx in (0,1,3):
        o=rows[idx]['o']
        c=np.zeros(31)
        c[0]=.29
        c[27:]=[.25,.65,-.30,.35]
        # Independent input on two regular Gauss-map sheets with a common
        # turning ring. Leave both hard plane germs fixed through each trial.
        mesh=(37,28,112)
        init=eval_field(o,c,mesh,.13)
        res=least_squares(lambda v:eval_field(o,v,mesh,.13,True),c,bounds=(-1,1),
                          max_nfev=22,ftol=2e-7,gtol=1e-7,xtol=1e-7)
        np.save('two_sided_cone_'+str(idx)+'.npy',res.x)
        fine=eval_field(o,res.x,(129,96,768),.31,complete=True)
        ans.append({'idx':idx,'nfev':res.nfev,'acceptedStatus':res.status,'initial':init,'fine':fine})
    print('FREE_CONE '+json.dumps(ans),flush=True)


if __name__=='__main__':main()
