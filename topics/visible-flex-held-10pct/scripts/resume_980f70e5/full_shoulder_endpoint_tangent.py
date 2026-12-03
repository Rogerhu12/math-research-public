"""Differentiate all six Cartesian endpoint jets of the original shoulder reader.

The original nodal field, nodal slopes, material labels, meridian stages and
Schur directions are inputs. All raw/Frenet/material-angle target directions
come from R272. No new interior primal is solved here.
"""
import argparse
import gzip
import hashlib
import json
import math
from pathlib import Path

import numpy as np


def sha(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def angular(values, order=1):
    count=values.shape[0]
    freq=np.fft.fftfreq(count)*count
    z=np.fft.fft(values,axis=0)
    factor=(1j*freq)**order
    if order==1:
        factor[count//2]=0
    return np.fft.ifft(z*factor.reshape((count,)+(1,)*(values.ndim-1)),axis=0).real


def nodal_slopes(bundle,directions):
    y=np.asarray(bundle['y'])
    K=bundle['identity']['K']
    S=np.asarray(bundle['projection']['S']);C=np.asarray(bundle['projection']['C'])
    phase=np.asarray(bundle['projection']['phase'])
    frequency=2*np.arange(1,K+1)
    Sm=S*frequency;Cm=C[:,1:]*frequency
    result=np.empty_like(directions)
    projection_scale=np.r_[np.full(K,2.),1.,np.full(K,2.)]/len(S)
    for i,(row,D,t,profile) in enumerate(zip(y,directions,bundle['grid'],bundle['profileNodes'])):
        r,rp,rpp=profile
        x=min(1.,max(0.,t/.8))
        eta=1-x*x*x*(10-15*x+6*x*x);ep=-30*x*x*(1-x)**2/.8
        J=1+eta*phase[:,1];v=ep*phase[:,0]
        M=S@row[:K];N=C@row[K:]
        Mt=Cm@row[:K];Nt=-Sm@row[K+1:]
        dM=S@D[:K];dN=C@D[K:]
        dMt=Cm@D[:K];dNt=-Sm@D[K+1:]
        L=(M*M-r*rpp)/N;Lt=(2*M*Mt-L*Nt)/N
        dL=(2*M[:,None]*dM-L[:,None]*dN)/N[:,None]
        dLt=(2*Mt[:,None]*dM+2*M[:,None]*dMt-Nt[:,None]*dL-L[:,None]*dNt-Lt[:,None]*dN)/N[:,None]
        fm=(dLt+v[:,None]*dMt)/J[:,None]-rp/r*dM
        fn=(dMt+v[:,None]*dNt)/J[:,None]+r*rp*dL+rp/r*dN
        result[i,:K]=S.T@fm
        result[i,K:]=C.T@fn
        result[i]*=projection_scale[:,None]
        if i%80==0:
            print(json.dumps(dict(stage='original nodal slope directions',node=i,total=len(y))),flush=True)
    return result


def free_initial(bundle,directions):
    """Differentiate the original fixed-material free equator quadrature."""
    K=bundle['identity']['K'];nvar=directions.shape[-1]
    left=np.asarray(bundle['y'][0]);n=left[K:].copy()
    coeff=np.asarray(bundle['equator']['coefficients'])
    J=np.r_[1.,(1-(2*np.arange(1,len(coeff)+1))**2)*coeff]
    dn=directions[0,K:].copy()
    dshift=-dn[0]-.5*J[1:K+1]@dn[1:len(J)]
    n[0]+=bundle['meanShift'];dn[0]+=dshift
    B=np.zeros(len(n)+len(J)-1);dB=np.zeros((len(B),nvar))
    for i in range(len(n)):
        for j in range(len(J)):
            w=J[j]/2
            B[i+j]+=n[i]*w;B[abs(i-j)]+=n[i]*w
            dB[i+j]+=dn[i]*w;dB[abs(i-j)]+=dn[i]*w
    frequency=2*np.arange(1,len(B))

    def data(t):
        t=np.atleast_1d(t)
        sn=np.sin(t[:,None]*frequency)
        sf=sn/frequency
        phi=t-sf@B[1:]
        dphi=-sf@dB[1:]
        C=np.cos(t[:,None]*(2*np.arange(len(J))))
        jac=C@J
        return phi,dphi,jac

    gx=np.array([.1834346424956498,.525532409916329,.7966664774136267,.9602898564975363])
    gw=np.array([.362683783378362,.3137066458778873,.2223810344533745,.1012285362903763])

    def integral(l,r):
        h=(r-l)/2;mid=(r+l)/2
        nodes=np.array([mid+sign*h*x for x in gx for sign in [-1,1]])
        weights=np.repeat(gw,2)*h
        phi,dphi,jac=data(nodes)
        return np.stack(((weights*jac*np.cos(phi))@dphi,
                         (-weights*jac*np.sin(phi))@dphi))

    panels=256;width=math.pi/(2*panels)
    cumulative=np.zeros((panels+1,2,nvar))
    for i in range(panels):
        cumulative[i+1]=cumulative[i]+integral(i*width,(i+1)*width)
    u=np.asarray(bundle['u']);xi=u.copy()
    # The material map of the equatorial support is fixed. Its inverse varies
    # only in the auxiliary coordinate column, not in the raw shape columns.
    active=np.ones(len(u),dtype=bool)
    for _ in range(16):
        f=2*np.arange(1,len(J))
        sx=np.sin(xi[:,None]*f);cx=np.cos(xi[:,None]*f)
        uv=xi+(sx/f)@J[1:];jac=1+cx@J[1:]
        residual=uv-u
        xi[active]-=residual[active]/jac[active]
        active &= abs(residual)>=2e-15
        if not active.any():break
    _,dphi,jac=data(xi)
    free=bundle['free']
    T=np.asarray(free['T']);normal=np.asarray(free['normal'])
    nbase=np.asarray(free['N'])
    gamma_shape=np.empty((len(u),3,nvar));gamma_shape[:,2]=0
    for i,x in enumerate(xi):
        arg=((x%(2*math.pi))+2*math.pi)%(2*math.pi)
        q=math.floor(arg/(math.pi/2))
        t=(q+1)*math.pi/2-arg if q%2 else arg-q*math.pi/2
        k=max(0,min(panels-1,math.floor(t/width)))
        value=cumulative[k]+integral(k*width,t)
        gamma_shape[i,0]=(1 if math.cos(x)>=0 else -1)*(cumulative[-1,0]-value[0])
        gamma_shape[i,1]=(1 if math.sin(x)>=0 else -1)*value[1]
    Tshape=-normal[:,:,None]*dphi[:,None,:]
    Nshape=T[:,:,None]*dphi[:,None,:]
    f=2*np.arange(K+1)
    cxi=np.cos(xi[:,None]*f);sxi=np.sin(xi[:,None]*f)
    nshape=cxi@dn
    nu=(-sxi*(f*n)[None,:]).sum(axis=1)/jac
    width=nvar+2
    states=np.zeros((len(u),12,width))
    states[:,5,0]=1
    states[:,6:9,0]=T;states[:,9:12,0]=normal
    states[:,6:9,1:-1]=Tshape;states[:,9:12,1:-1]=Nshape
    states[:,6:9,-1]=normal*nbase[:,None]
    states[:,9:12,-1]=-T*nbase[:,None]
    return dict(states=states,gamma_shape=gamma_shape,Tshape=Tshape,Nshape=Nshape,
                nshape=nshape,nu=nu,dshift=dshift,T=T,normal=normal,nbase=nbase)


def evolve(bundle,directions,dslopes,initial,folder,program_sha):
    K=bundle['identity']['K'];nvar=directions.shape[-1];d=2*K+1;width=nvar+2
    u=np.asarray(bundle['u']);count=len(u)
    Y=np.zeros((len(bundle['grid']),d,width));F=Y.copy()
    Y[:,:,0]=bundle['y'];Y[:,:,1:-1]=directions
    F[:,:,0]=bundle['fy'];F[:,:,1:-1]=dslopes
    shift=np.r_[bundle['meanShift'],initial['dshift'],0.]
    states=initial['states']
    q0=np.asarray(bundle['warp']['q0']);q1=np.asarray(bundle['warp']['q1']);ww=bundle['warp']['width']
    sine=np.sin(u[:,None]*(2*np.arange(1,K+1)))
    cosine=np.cos(u[:,None]*(2*np.arange(K+1)))
    frequency=2*np.arange(1,K+1)

    def qdata(x):
        a0=x/ww;lo=np.floor(a0).astype(np.int64);f=a0-lo
        a=lo%len(q0);b=(a+1)%len(q0)
        p=(1-f)**2*(1+2*f)*q0[a]+f*(1-f)**2*ww*q1[a]+f*f*(3-2*f)*q0[b]+f*f*(f-1)*ww*q1[b]
        dp=6*f*(f-1)*(q0[a]-q0[b])/ww+(1-4*f+3*f*f)*q1[a]+(3*f*f-2*f)*q1[b]
        return p,dp

    def basis(t):
        x0=max(0.,min(1.,t/.8));eta=1-x0*x0*x0*(10-15*x0+6*x0*x0)
        if eta==0:return sine,cosine,np.ones(count)
        x=u.copy();qd0,qd1=qdata(x);active=np.ones(count,dtype=bool)
        for _ in range(6):
            er=x+eta*qd0-u
            x[active]-=er[active]/(1+eta*qd1[active])
            active &= abs(er)>=2e-15
            if not active.any():break
            a,b=qdata(x[active]);qd0[active]=a;qd1[active]=b
        S=np.empty((count,K));C=np.empty((count,K+1));C[:,0]=1
        a=np.cos(2*x);b=np.sin(2*x);v=np.ones(count);s=np.zeros(count)
        for k in range(K):
            v,s=v*a-s*b,s*a+v*b
            C[:,k+1]=v;S[:,k]=s
        return S,C,1+eta*qd1

    def values(i,fraction,profile):
        h=bundle['grid'][i+1]-bundle['grid'][i];t=bundle['grid'][i]+fraction*h
        a=(1-fraction)**2*(1+2*fraction);b=fraction*(1-fraction)**2*h
        c=fraction*fraction*(3-2*fraction);e=fraction*fraction*(fraction-1)*h
        co=a*Y[i]+b*F[i]+c*Y[i+1]+e*F[i+1]
        S,C,J=basis(t)
        M=S@co[:K];N=C@co[K:]+shift
        M[:,-1]=(C[:,1:]@(frequency*co[:K,0]))/J
        N[:,-1]=(-S@(frequency*co[K+1:,0]))/J
        r,rp,rpp=profile
        if not np.all(N[:,0]<0):raise ValueError('Lost original negative N')
        L=np.empty_like(M);L[:,0]=(M[:,0]**2-r*rpp)/N[:,0]
        L[:,1:]=(2*M[:,0,None]*M[:,1:]-L[:,0,None]*N[:,1:])/N[:,0,None]
        return L,M/r

    def rhs(state,L,m):
        out=np.empty_like(state)
        A=state[:,3:6];T=state[:,6:9];normal=state[:,9:12]
        out[:,:3]=A;out[:,2,0]-=1
        out[:,3:6,0]=L[:,0,None]*normal[:,:,0]
        out[:,6:9,0]=m[:,0,None]*normal[:,:,0]
        out[:,9:12,0]=-L[:,0,None]*A[:,:,0]-m[:,0,None]*T[:,:,0]
        out[:,3:6,1:]=L[:,None,0,None]*normal[:,:,1:]+normal[:,:,0,None]*L[:,None,1:]
        out[:,6:9,1:]=m[:,None,0,None]*normal[:,:,1:]+normal[:,:,0,None]*m[:,None,1:]
        out[:,9:12,1:]=-L[:,None,0,None]*A[:,:,1:]-A[:,:,0,None]*L[:,None,1:]-m[:,None,0,None]*T[:,:,1:]-T[:,:,0,None]*m[:,None,1:]
        return out

    checkpoint=folder/'evolution-checkpoint.npz';start=0
    if checkpoint.exists():
        with np.load(checkpoint) as old:
            if str(old['program_sha'])!=program_sha or str(old['field_sha'])!=bundle['identity']['field_sha256']:
                raise ValueError('Foreign evolution checkpoint')
            states=old['states'];start=int(old['next_cell'])
        print(json.dumps(dict(stage='resume original Cartesian tangent',cell=start)),flush=True)
    for i in range(start,len(bundle['grid'])-1):
        h=bundle['grid'][i+1]-bundle['grid'][i];spec=bundle['profiles'][i]
        n=spec['parts'];dt=h/n
        L0,m0=values(i,0,spec['at'][0])
        for j in range(n):
            Lm,mm=values(i,(j+.5)/n,spec['at'][2*j+1])
            Le,me=values(i,(j+1)/n,spec['at'][2*j+2])
            k1=rhs(states,L0,m0)
            k2=rhs(states+dt*k1/2,Lm,mm)
            k3=rhs(states+dt*k2/2,Lm,mm)
            k4=rhs(states+dt*k3,Le,me)
            states+=dt*(k1+2*k2+2*k3+k4)/6
            L0,m0=Le,me
        if (i+1)%25==0 or i==len(bundle['grid'])-2:
            temp=checkpoint.with_suffix('.partial.npz')
            np.savez_compressed(temp,states=states,next_cell=i+1,program_sha=program_sha,field_sha=bundle['identity']['field_sha256'])
            temp.replace(checkpoint)
            print(json.dumps(dict(stage='original Cartesian tangent',cell=i+1,total=len(bundle['grid'])-1)),flush=True)
    last=len(bundle['grid'])-2
    L,m=values(last,1.,bundle['profiles'][last]['at'][-1])
    return states,L


def endpoint(bundle,states,L,initial,port):
    nvar=port.shape[0];count=port.shape[1]
    dphi=port[:,:,0].T;djac=port[:,:,3].T
    jac=np.array([row[3] for row in bundle['right']]);jac1=angular(jac)
    dtarget=port[:,:,4:].reshape(nvar,count,6,3).transpose(2,1,3,0)
    U=states[:,:3];A=states[:,3:6];normal=states[:,9:12]
    movingU=U[:,:,:-1].copy();movingA=A[:,:,:-1].copy()
    movingU[:,:,1:]+=U[:,:,-1,None]*dphi[:,None,:]
    movingA[:,:,1:]+=A[:,:,-1,None]*dphi[:,None,:]
    T=initial['T'];N=initial['normal'];nb=initial['nbase']
    Tshape=initial['Tshape']+(N*nb[:,None])[:,:,None]*dphi[:,None,:]
    Nshape=initial['Nshape']-(T*nb[:,None])[:,:,None]*dphi[:,None,:]
    nshape=initial['nshape']+initial['nu'][:,None]*dphi
    gamma_shape=initial['gamma_shape']+T[:,:,None]*dphi[:,None,:]
    U1=angular(movingU);U2=angular(movingU,2);A1=angular(movingA)
    jets=np.empty((6,count,3,nvar+1))
    jets[0,:,:,0]=np.asarray(bundle['free']['gamma'])+U[:,:,0]
    jets[0,:,2,0]+=bundle['grid'][-1]
    jets[0,:,:,1:]=gamma_shape+movingU[:,:,1:]
    jets[1]=movingA
    jets[2,:,:,0]=T+U1[:,:,0]/jac[:,None]
    jets[2,:,:,1:]=Tshape+U1[:,:,1:]/jac[:,None,None]-U1[:,:,0,None]*djac[:,None,:]/jac[:,None,None]**2
    jets[3,:,:,0]=normal[:,:,0]*L[:,0,None]
    fixed=normal[:,:,1:-1]*L[:,None,0,None]+normal[:,:,0,None]*L[:,None,1:-1]
    coordinate=normal[:,:,-1]*L[:,0,None]+normal[:,:,0]*L[:,-1,None]
    jets[3,:,:,1:]=fixed+coordinate[:,:,None]*dphi[:,None,:]
    jets[4,:,:,0]=A1[:,:,0]/jac[:,None]
    jets[4,:,:,1:]=A1[:,:,1:]/jac[:,None,None]-A1[:,:,0,None]*djac[:,None,:]/jac[:,None,None]**2
    C=U2[:,:,0]-U1[:,:,0]*jac1[:,None]/jac[:,None]
    dC=U2[:,:,1:]-U1[:,:,1:]*jac1[:,None,None]/jac[:,None,None]-U1[:,:,0,None]*(angular(djac)/jac[:,None]-jac1[:,None]*djac/jac[:,None]**2)[:,None,:]
    jets[5,:,:,0]=N*nb[:,None]+C/jac[:,None]**2
    jets[5,:,:,1:]=Nshape*nb[:,None,None]+N[:,:,None]*nshape[:,None,:]+dC/jac[:,None,None]**2-2*C[:,:,None]*djac[:,None,:]/jac[:,None,None]**3
    original=np.asarray(bundle['edge']['final']).transpose(1,0,2)
    targets=np.asarray(bundle['edge']['target']).transpose(1,0,2)
    replay_error=np.linalg.norm(jets[:,:,:,0]-original,axis=2).max(axis=1)
    base=original-targets
    base[0,:,2]-=bundle['edge']['dz']
    derivative=jets[:,:,:,1:]-dtarget
    dz=derivative[0,:,2].mean(axis=0)
    derivative[0,:,2]-=dz[None,:]
    return base,derivative,dz,replay_error


def main():
    p=argparse.ArgumentParser(description=__doc__);p.add_argument('folder',type=Path)
    a=p.parse_args();folder=a.folder;program=sha(__file__)
    with gzip.open(folder/'state.json.gz','rt') as f:bundle=json.load(f)
    K=bundle['identity']['K'];nvar=len(bundle['identity']['columns']);count=bundle['identity']['count']
    with gzip.open(folder/'directions.f64.gz','rb') as f:
        directions=np.frombuffer(f.read(),dtype='<f8').reshape(len(bundle['grid']),2*K+1,nvar)
    with gzip.open(folder/'port-directions.f64.gz','rb') as f:
        port=np.frombuffer(f.read(),dtype='<f8').reshape(nvar,count,22)
    derivative_file=folder/'nodal-slope-directions.npz'
    if derivative_file.exists():
        with np.load(derivative_file) as prior:
            if str(prior['field_sha'])!=bundle['identity']['field_sha256']:raise ValueError('Foreign nodal slope checkpoint')
            dslopes=prior['directions']
    else:
        dslopes=nodal_slopes(bundle,directions)
        np.savez_compressed(derivative_file,directions=dslopes,field_sha=bundle['identity']['field_sha256'])
    initial=free_initial(bundle,directions)
    states,L=evolve(bundle,directions,dslopes,initial,folder,program)
    base,jac,dz,replay=endpoint(bundle,states,L,initial,port)
    result=folder/'cartesian-response.npz'
    np.savez_compressed(result,base=base,jacobian=jac,vertical_shift=dz,units=bundle['identity']['units'],
                        target=np.asarray(bundle['edge']['target']).transpose(1,0,2),u=bundle['u'])
    receipt=dict(identity=bundle['identity'],source=program,original_replay_maximum_by_jet=replay.tolist(),
                 original_base_peak_by_jet=np.linalg.norm(base,axis=2).max(axis=1).tolist(),
                 response_sha256=sha(result),format='base [jet,raw_ray,xyz], jacobian [jet,raw_ray,xyz,unit_column]',
                 meaning='all six actual Cartesian endpoint jets; original raw label and unique vertical shift differentiated',
                 warning='finite analytic linear response, not a continuous or interval certificate')
    (folder/'cartesian-response.json').write_text(json.dumps(receipt,indent=2)+'\n')
    print(json.dumps(receipt),flush=True)


if __name__=='__main__':main()
