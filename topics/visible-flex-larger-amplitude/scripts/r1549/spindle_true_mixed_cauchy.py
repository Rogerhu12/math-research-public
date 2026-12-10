"""Continue the actual R1547 spindle via radial-metric Gauss-Codazzi and its world frame.

The open smooth sign-changing collars and the complete two-end radial profiles
are distinct fixed inputs. Each report uses the independently differentiated
developed positions including all material angles.
"""
import json
from pathlib import Path
import numpy as np
from spindle_new_thick_receiver import base,rotation
from spindle_metric_angle_development import Model,WORDS

def stepjet(u):
    if u<=.0001:return np.array([0.,0.,0.])
    if u>=.9999:return np.array([1.,0.,0.])
    z=-1/u+1/(1-u)
    if z < -700:return np.array([0.,0.,0.])
    if z > 700:return np.array([1.,0.,0.])
    y=1/(1+np.exp(-z));v=1/u**2+1/(1-u)**2;w=-2/u**3+2/(1-u)**3
    return np.array([y,y*(1-y)*v,y*(1-y)*(w+(1-2*y)*v*v)])

def prod(a,b):
    return np.array([a[0]*b[0],a[1]*b[0]+a[0]*b[1],a[2]*b[0]+2*a[1]*b[1]+a[0]*b[2]])

def profile(s,L,R,rise):
    # Both end germs are genuine open neighborhoods: the starting spindle
    # and a flat terminal polar plane having radius R and outward derivative 1.
    d=5/3;e=np.arccos(.8);u=s/L
    a=np.array([d*np.sin(e+s/d),np.cos(e+s/d),-np.sin(e+s/d)/d])
    b=np.array([R+s-L,1.,0.])
    gate=stepjet((u-.06)/.88)*np.array([1,1/(.88*L),1/(.88*L)**2])
    pulse=prod(gate,np.array([1,0,0])-gate)
    w=a+prod(gate,b-a)+4*rise*pulse
    return w

def dtheta(z,order=1):
    n=len(z)
    k=np.fft.rfftfreq(n,1/n)*1j
    return np.fft.irfft((k**order).reshape((-1,)+(1,)*(z.ndim-1))*np.fft.rfft(z,axis=0),n=n,axis=0)

def dot(a,b):return np.sum(a*b,axis=-1)
def norm(a):return np.sqrt(dot(a,a))

def solve(kind,L,shape,Q,N):
    spec=WORDS[0];M=Model(spec,9,Q,2,2);wc=spec['par'];R,bs,bl,H,dx,tilt,D=wc
    q=M.q;n0=-np.exp(M.v0)/M.d;m0=n0*M.b0
    A=np.column_stack([np.ones(Q),.8*np.ones(Q),n0,m0,M.pos,M.U,M.T,M.Norm])
    def curvature(s,rr):
        if kind=='spindle':return .36
        if kind=='switch':
            h=stepjet((s/L-.12)/.58)[0]
            return .36*(1-h)-shape*h
        r,p,acc=profile(s,L,R,shape)
        return -acc/r if r>.035 else np.nan
    def rhs(s,y):
        r,p,n,m=y[:,:4].T
        if not np.all(np.isfinite(y)) or r.min()<.035 or n.max()>=-.012:raise ValueError('noncharacteristic/radius')
        K=curvature(s,r[0])
        ell=(K+m*m)/n
        if not np.all(np.isfinite(ell)) or max(abs(ell).max(),abs(n).max(),abs(m).max())>20:raise ValueError('curvature guard 20')
        U,T,Nn=[y[:,j:j+3] for j in [7,10,13]]
        return np.column_stack([p,-K*r,(dtheta(m)+p*(ell-n))/r,
             (dtheta(ell)-2*p*m)/r,U,ell[:,None]*Nn,m[:,None]*Nn,-ell[:,None]*U-m[:,None]*T])
    def read(s,y):
        r,p,n,m=y[:,:4].T
        x,U,T,Nn=[y[:,j:j+3] for j in [4,7,10,13]]
        V=dtheta(x);W=dtheta(V);Uq=dtheta(U)
        NN=np.cross(U,V);area=norm(NN);NN=NN/np.maximum(area[:,None],1.e-14)
        K=curvature(s,r[0]);ell=(K+m*m)/n
        E=dot(U,U);F=dot(U,V)/r;G=dot(V,V)/r**2;det=E*G-F*F
        aa=ell*dot(Nn,NN);bb=dot(Uq,NN)/r;cc=dot(W,NN)/r**2
        h=(aa*G+cc*E-2*bb*F)/(2*np.maximum(det,1.e-14))
        c=abs(h)+np.sqrt(np.maximum(0,h*h-(aa*cc-bb*bb)/np.maximum(det,1.e-14)))
        rad=np.column_stack([np.cos(q),np.sin(q),0*q]);tan=np.column_stack([-np.sin(q),np.cos(q),0*q])
        th=np.arctan2(dot(x,tan).sum(),dot(x,rad).sum());Z=np.array([[np.cos(th),-np.sin(th),0],[np.sin(th),np.cos(th),0],[0,0,1]])
        Uo=rad@Z.T;To=tan@Z.T
        cat=lambda v:float(norm(v).max())
        out=dict(s=s,r=float(r[0]),p=float(p[0]),K=K,nMin=float(np.min(-n)),E=float(np.max(abs(E-1))),
                 F=float(np.max(abs(F))),G=float(np.max(abs(G-1))),C=float(np.max(c)),
                 minArea=float(np.min(area)),frameResidual=cat(V-r[:,None]*T),
                 seam=[cat(x-[0,0,bs*(1+.05*np.pi/2)]-R*Uo),cat(U-Uo),cat(V-R*To),
                       cat(ell[:,None]*Nn),cat(Uq-To),cat(W+R*Uo)])
        if kind=='spindle':
            exact,Nx,_,_=base(np.full(Q,np.arccos(.8)+s/M.d),q,spec['b'])
            O=rotation(tilt);out['trueSpindle']=[cat(x-(exact@O.T+[dx,0,H])),cat(Nn-Nx@O.T)]
        if kind=='complete':
            z=profile(s,L,R,shape);out['metricEndpointDefect']=[float(r[0]-z[0]),float(p[0]-z[1])]
        return out
    h=L/N;status='complete';s=0.;samples=[read(0.,A)];maxes=dict.fromkeys(['E','F','G','C','frameResidual'],0.)
    for i in range(N):
        try:
            k1=rhs(s,A);k2=rhs(s+h/2,A+h*k1/2);k3=rhs(s+h/2,A+h*k2/2);k4=rhs(s+h,A+h*k3)
            new=A+h*(k1+2*k2+2*k3+k4)/6;rhs((i+1)*h,new)
        except ValueError as err:
            status=str(err);break
        A=new;s=(i+1)*h
        z=read(s,A)
        for a in maxes:maxes[a]=max(maxes[a],z[a])
        if (i+1)%max(1,N//20)==0:samples.append(z)
    end=read(s,A)
    out=dict(kind=kind,L=L,shape=shape,Q=Q,N=N,finished=s/L,status=status,peak=maxes,final=end)
    return out,dict(out,samples=samples,endState=A.tolist())

def main():
    words=[('spindle',v,0) for v in [.08,.35]]+[('switch',l,k) for l in [.04,.16,.40,.80] for k in [.04,.30]]
    words += [('complete',l,b) for l in [2.0,2.65,3.25] for b in [.20,.45]]
    total=[]
    for word in words:
        for q in [48,96]:
            n=max(96,int(np.ceil(word[1]*q*6)))
            row,a=solve(*word,q,n);total.append(a)
            print('R1547_FLOW '+json.dumps(row),flush=True)
    Path('full_mixed_cauchy.json').write_text(json.dumps(total))
if __name__=='__main__':main()
