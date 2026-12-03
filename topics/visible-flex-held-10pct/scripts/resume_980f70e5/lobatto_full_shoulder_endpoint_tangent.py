"""Differentiate all six Cartesian endpoint jets of the original shoulder reader.

The original nodal field, nodal slopes, material labels, meridian stages and
Schur directions and exact original Lobatto stage matrices are inputs.
All raw/Frenet/material-angle target directions
come from R272. No new interior primal is solved here.
"""
import argparse
import gzip
import hashlib
import json
import math
from pathlib import Path

import numpy as np
from scipy.linalg import lu_factor, lu_solve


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


class LocalStageDirections:
    """Differentiate the two original implicit Lobatto stages and dense bubbles."""
    def __init__(self,bundle,directions,folder,program):
        self.bundle=bundle;self.directions=directions;self.folder=folder;self.program=program
        self.d=directions.shape[1];self.nvar=directions.shape[2]
        self.matrix_index=-1;self.matrices=None;self.dense_index=-1;self.dense_value=None
        q=math.sqrt(5.)
        self.c=np.array([0.,(5-q)/10,(5+q)/10,1.])
        self.A=np.array([[0.,0.,0.,0.],[(11+q)/120,(25-q)/120,(25-13*q)/120,(-1+q)/120],
                         [(11-q)/120,(25+13*q)/120,(25+q)/120,(-1-q)/120],[1/12,5/12,5/12,1/12]])
        if not np.array_equal(self.c,bundle['stage_c']):raise ValueError('Different original stage constants')
        if bundle['identity']['radial_rule']!='lobatto6' or not bundle['identity']['dense_words_exact']:
            raise ValueError('Not an unchanged original Lobatto field')
        self.checks=[None]*(len(bundle['grid'])-1)
        self.checkfile=folder/'stage-direction-checks.json'
        if self.checkfile.exists():
            old=json.loads(self.checkfile.read_bytes())
            if old['field']!=bundle['identity']['field_sha256'] or old['program']!=program:raise ValueError('Foreign local derivative checkpoint')
            self.checks=old['cells']

    def load(self,i):
        if i==self.matrix_index:return self.matrices
        record=self.bundle['stage_matrices'][i];path=Path(record['file']);data=path.read_bytes()
        if hashlib.sha256(data).hexdigest()!=record['sha256']:raise ValueError('Changed original stage matrix')
        key=record['key']
        if key['field']!=self.bundle['identity']['field_sha256'] or key['index']!=i or key['K']!=self.bundle['identity']['K']:raise ValueError('Foreign matrix binding')
        value=np.frombuffer(gzip.decompress(data),dtype='<f8').reshape(4,self.d,self.d)
        self.matrix_index=i;self.matrices=value
        return value

    def nodal_slopes(self):
        result=np.empty_like(self.directions);prior=None
        for i in range(len(self.bundle['grid'])-1):
            mats=self.load(i)
            if i==0:result[0]=mats[0]@self.directions[0]
            elif not np.array_equal(prior,mats[0]):raise ValueError('Original common node Jacobians differ')
            result[i+1]=mats[1]@self.directions[i+1];prior=mats[1].copy()
        return result

    def global_check(self):
        maximum=0.
        for i,record in enumerate(self.bundle['stage_matrices']):
            p=Path(record['file'].replace('.f64.gz','.json.gz'))
            with gzip.open(p,'rt') as f:local=json.load(f)
            if local['key']!=record['key']:raise ValueError('Foreign cell endpoint Jacobian')
            lo=np.asarray(local['result']['lo']).reshape(self.d,self.d)
            hi=np.asarray(local['result']['hi']).reshape(self.d,self.d)
            maximum=max(maximum,float(np.abs(lo@self.directions[i]+hi@self.directions[i+1]).max()))
        K=self.bundle['identity']['K'];coeff=np.asarray(self.bundle['equator']['coefficients'])
        mean=np.r_[1.,(1-(2*np.arange(1,K+1))**2)*np.pad(coeff,(0,max(0,K-len(coeff))))[:K]/2]
        left=max(float(np.abs(self.directions[0,:K]).max()),float(np.abs(mean@self.directions[0,K:]).max()))
        report=json.loads((self.folder/'response.json').read_bytes())
        rhs=np.asarray(report['cone']['N'])[:,1:K+1].T*np.asarray(report['units'])
        right=float(np.abs(self.directions[-1,K+1:]-rhs).max())
        return dict(maximum_scaled_interior_row=maximum,maximum_scaled_left_row=left,maximum_scaled_right_row=right)

    def set_slopes(self,slopes):self.slopes=slopes

    def dense(self,i):
        if i==self.dense_index:return self.dense_value
        b=self.bundle;h=b['grid'][i+1]-b['grid'][i];mats=self.load(i);d=self.d
        S=np.eye(2*d)
        for a in range(2):
            for c in range(2):S[a*d:(a+1)*d,c*d:(c+1)*d]-=h*self.A[a+1,c+1]*mats[c+2]
        D0=self.directions[i];D1=self.directions[i+1];F0=self.slopes[i];F1=self.slopes[i+1]
        rhs=np.vstack([D0+h*self.A[a+1,0]*F0+h*self.A[a+1,3]*F1 for a in range(2)])
        stages=lu_solve(lu_factor(S,check_finite=False),rhs,check_finite=False)
        if not np.isfinite(stages).all():raise ValueError('Nonfinite original stage direction')
        residual=float(np.abs(S@stages-rhs).max())
        def hermite(t):return (1-t)**2*(1+2*t)*D0+t*(1-t)**2*h*F0+t*t*(3-2*t)*D1+t*t*(t-1)*h*F1
        c1,c2=self.c[1:3]
        q1=(stages[:d]-hermite(c1))/(c1*c1*(1-c1)**2)
        q2=(stages[d:]-hermite(c2))/(c2*c2*(1-c2)**2)
        B1=(q2-q1)/(c2-c1);B0=q1-c1*B1
        packed=np.zeros((2,d,self.nvar+2));packed[:,:,0]=b['dense'][i];packed[0,:,1:-1]=B0;packed[1,:,1:-1]=B1
        self.dense_index=i;self.dense_value=packed
        self.checks[i]=dict(cell=i,scaled_stage_row=residual,bubble_direction_max=float(np.abs(packed[:,:,1:-1]).max()))
        if (i+1)%25==0 or i==len(self.checks)-1:
            temp=self.checkfile.with_suffix('.partial.json')
            temp.write_text(json.dumps(dict(field=b['identity']['field_sha256'],program=self.program,cells=self.checks))+'\n');temp.replace(self.checkfile)
        return packed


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


def evolve(bundle,directions,dslopes,initial,folder,program_sha,dense_provider):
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
        bubble=dense_provider(i)
        co+=fraction*fraction*(1-fraction)**2*(bubble[0]+fraction*bubble[1])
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
    local=LocalStageDirections(bundle,directions,folder,program)
    derivative_file=folder/'nodal-slope-directions.npz'
    if derivative_file.exists():
        with np.load(derivative_file) as prior:
            if str(prior['field_sha'])!=bundle['identity']['field_sha256']:raise ValueError('Foreign nodal slope checkpoint')
            dslopes=prior['directions']
    else:
        dslopes=local.nodal_slopes()
        np.savez_compressed(derivative_file,directions=dslopes,field_sha=bundle['identity']['field_sha256'])
    local.set_slopes(dslopes)
    global_check=local.global_check()
    print(json.dumps(dict(stage="original Lobatto global scaled equations",**global_check)),flush=True)
    initial=free_initial(bundle,directions)
    states,L=evolve(bundle,directions,dslopes,initial,folder,program,local.dense)
    if any(c is None for c in local.checks):raise ValueError("Incomplete local stage derivative checks")
    base,jac,dz,replay=endpoint(bundle,states,L,initial,port)
    result=folder/'cartesian-response.npz'
    np.savez_compressed(result,base=base,jacobian=jac,vertical_shift=dz,units=bundle['identity']['units'],
                        target=np.asarray(bundle['edge']['target']).transpose(1,0,2),u=bundle['u'])
    receipt=dict(identity=bundle['identity'],source=program,original_scaled_equations=global_check,
                 maximum_scaled_stage_row=max(c["scaled_stage_row"] for c in local.checks),stage_checks_sha256=sha(local.checkfile),
                 original_replay_maximum_by_jet=replay.tolist(),
                 original_base_peak_by_jet=np.linalg.norm(base,axis=2).max(axis=1).tolist(),
                 response_sha256=sha(result),format='base [jet,raw_ray,xyz], jacobian [jet,raw_ray,xyz,unit_column]',
                 meaning='all six actual Cartesian endpoint jets of the original Lobatto stage/dense field; raw label and unique vertical shift differentiated',
                 warning='finite analytic linear response, not a continuous or interval certificate')
    (folder/'cartesian-response.json').write_text(json.dumps(receipt,indent=2)+'\n')
    print(json.dumps(receipt),flush=True)


if __name__=='__main__':main()
