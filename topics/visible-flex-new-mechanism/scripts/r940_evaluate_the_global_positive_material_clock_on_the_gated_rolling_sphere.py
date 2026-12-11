"""All Cartesian positions and exact material derivatives of the physically gated roll."""
import json,sys
from pathlib import Path
import numpy as np
from r940_enclose_the_single_rotating_saddle_and_its_gated_connected_material_sector import load_single,ClosedCarrier
from r940_evaluate_a_genuinely_nonround_moving_material_rim_and_its_common_straight_side import BourStrip
from r940_build_an_asymmetric_flat_u_disk_with_a_true_open_center_and_two_signed_mark_certificates import step,primitive

def mul(a,b):return a[...,None]*b
def outer(a,b):return a[...,None]*b[...,None,:]
def unit(x):return x/np.linalg.norm(x,axis=-1)[...,None]
def sp(x):
    z=np.clip(x,0.,1.);return 30*z*z*(1-z)**2
def spin(a,x):
    c=np.cos(a);s=np.sin(a);return np.stack([c*x[:,0]-s*x[:,2],x[:,1],s*x[:,0]+c*x[:,2]],axis=-1)

class MaterialWorld:
    def __init__(self,w,pg,t):
        self.pg=pg;self.t=t;self.ph=t*pg['phase'];self.c=ClosedCarrier(w,pg,t);self.b=self.c.boundary
        self.bour=BourStrip(self.b,pg,mixed=True);self.cyl=BourStrip(self.b,pg,mixed=True);self.cyl.L=0.
    def lookup(self,v):
        c=self.c;k=c.section(v[:,[0,2]],parameter=True);good=(k>c.dl)&(k<c.L-c.dr)
        Y,T,_=c.contour(k);N=np.stack([T[:,1],np.zeros(len(T)),-T[:,0]],axis=-1)
        t=np.einsum('ij,ij->i',Y-c.C,N[:,[0,2]])/np.maximum(1e-24,np.einsum('ij,ij->i',v,N))
        m=np.stack([k+c.lo,t*v[:,1]],axis=-1);good&=np.linalg.norm(m,axis=1)<5.79
        return m,good,T,N,t
    def forward(self,m):
        c=self.c;P,T,k=c.base(m[:,0]);z=np.stack([P[:,0],m[:,1],P[:,1]],axis=-1)-c.C3;rr=np.linalg.norm(z,axis=1);v=z/rr[:,None]
        A=np.zeros((len(m),3,2));A[:,0,0]=T[:,0]/(1+c.r*k);A[:,2,0]=T[:,1]/(1+c.r*k);A[:,1,1]=1.
        return v,(np.eye(3)-outer(v,v))@A/rr[:,None,None]
    def graph(self,m):
        pg=self.pg;t=self.ph;f=np.zeros((len(m),3));A=np.zeros((len(m),3,2))
        for par,a,side in [(pg['rolling_dent'],np.pi-.43+.01,0),(pg['second_dent'],-.43,1)]:
            q=m-par['center_radius']*np.array([np.cos(a),np.sin(a)]);w=par['width'];h=par['height']
            k=np.maximum(0.,1-np.sum(q*q,axis=1)/w**2);n=np.array([0.,0.,-1.])
            if side:
                ang=self.b.curve._original(np.array([pg['l']]))[0];n=np.array([np.sin(ang),0.,-np.cos(ang)])
            f-=mul(h*k**4,n);A-=outer(n,mul(-8*h*k**3/w**2,q))
        R=np.linalg.norm(m,axis=1);a=np.arctan2(-m[:,1],-m[:,0]);b=(R-4.285)/.025
        ok=(abs(b)<1)&(a>-.924)&(a<.064)
        if np.any(ok):
            R=R[ok];a=a[ok];b=b[ok];p=(a+.924)/.004;l=(.064-a)/.004;z=1-b*b
            q0=1+(a+.43)**2/4;q=q0*step(p)*step(l);dq=(a+.43)/2*step(p)*step(l)+q0*(sp(p)*step(l)-step(p)*sp(l))/.004
            e=m[ok]/R[:,None];et=np.stack([-e[:,1],e[:,0]],axis=1);h=2.**-28
            f[ok,2]+=h*z**4*q;A[ok,2,:]+=mul(-8*h*z**3*b*q/.025,e)+mul(h*z**4*dq/R,et)
        idx=self.bour.i;E=self.b.E[idx];S=np.array([E[1],-E[0]]);length=self.b.length[idx]
        mid=self.b.P[idx]+pg['mixed_midpoint']*length*E;q=m-mid;sigma=q@S;eta=q@E;wb=.002*length
        ok=(sigma>0)&(sigma<.16)&(abs(eta)<.006*length)
        if np.any(ok):
            e=eta[ok];s=sigma[ok];v=(s-.12)/.02;ss=s-.02*primitive(v);ds=1-step(v)
            D=self.bour.at(e,ss,t);C=self.cyl.at(e,ss,t);br=.9995*self.b.at(np.array([self.bour.v0]),t)['T'][0,1]
            alpha=br*(s-ss);P=spin(alpha,D['X']-C['X']);Pe=spin(alpha,D['Fe']-C['Fe'])
            Ps=mul(ds,spin(alpha,D['Fs']-C['Fs']))+mul(br*(1-ds),np.stack([-P[:,2],np.zeros(len(e)),P[:,0]],axis=1))
            xe=(.006*length-abs(e))/wb;xs=(.16-s)/.02;ce=step(xe);cs=step(xs)
            f[ok]+=mul(ce*cs,P);A[ok]+=outer(mul(ce*cs,Pe)-mul(np.sign(e)*sp(xe)*cs/wb,P),E)+outer(mul(ce*cs,Ps)-mul(ce*sp(xs)/.02,P),S)
        return f,A
    def chart_factor(self,x):
        return 1+self.c.r*self.c.base(x)[2]
    def radial(self,v):
        return self.c.ray(v,differential=True)
    def at(self,v):
        v=unit(np.asarray(v,float));m,ok,T,n,t=self.lookup(v)
        target=v.copy();D=np.broadcast_to(np.eye(3),(len(v),3,3)).copy()
        if ok.any():
            M=m[ok];s=np.linalg.norm(M,axis=1);z=(5.79-s)/(5.79-4.32)
            av=self.ph*step(z);grad=mul(-self.ph*sp(z)/((5.79-4.32)*np.maximum(s,1e-14)),M)
            cs=np.cos(av);sn=np.sin(av);rot=np.stack([cs,-sn,sn,cs],axis=-1).reshape(-1,2,2)
            A=rot@(np.eye(2)+outer(np.stack([-M[:,1],M[:,0]],axis=-1),grad))
            now=(rot@M[:,:,None])[:,:,0];target[ok],V=self.forward(now)
            fac=self.chart_factor(M[:,0]);inv=np.zeros((len(M),2,3));inv[:,0,0]=T[ok,0]*fac;inv[:,0,2]=T[ok,1]*fac;inv[:,1,1]=1.
            vin=v[ok];N=n[ok];dm=inv@(t[ok,None,None]*(np.eye(3)-outer(vin,N)/np.einsum('ij,ij->i',vin,N)[:,None,None]))
            D[ok]=V@A@dm
        X,N,k,DX=self.radial(target);G=DX@D
        if ok.any():
            f,g=self.graph(m[ok]);X[ok]+=f;G[ok]+=g@dm
        return X,G
    def pull(self,v):
        v=unit(v);m,ok,*_=self.lookup(v);z=v.copy()
        if ok.any():
            a=-self.ph*step((5.79-np.linalg.norm(m[ok],axis=1))/(5.79-4.32));co=np.cos(a);si=np.sin(a);p=m[ok]
            z[ok]=self.forward(np.stack([co*p[:,0]-si*p[:,1],si*p[:,0]+co*p[:,1]],axis=1))[0]
        return z
    def seams(self):
        c=self.c;s=np.r_[np.linspace(0,c.period,151,endpoint=False),c.L+c.dr*np.linspace(-1,1,17),c.dl*np.linspace(-1,1,17)]
        P=c.contour(s)[0];y1=np.sqrt(np.maximum(c.S**2-np.sum((P-c.O[[0,2]])**2,axis=1),0));y2=c.clip['width']+c.clip['slope']*(P[:,0]-c.clip['gate_X'])
        rays=[]
        for y0 in (y1,-y1,y2,-y2):
            for e in (-.0001,0.,.0001):rays.append(self.pull(unit(np.stack([P[:,0],y0+e,P[:,1]],axis=1)-c.C3)))
        return np.vstack(rays)

def frames(v):
    aux=np.eye(3)[np.argmin(abs(v),axis=1)];a=unit(np.cross(aux,v));return np.stack([a,np.cross(v,a)],axis=2)

def main():
    data=json.loads(Path(sys.argv[1]).read_text())['waists'];pg=load_single(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(parents=True,exist_ok=True)
    ts=np.linspace(0,1,9);ws=[MaterialWorld(data[pg['waist']],pg,t) for t in ts]
    j=np.arange(3072);z=1-(2*j+1)/len(j);cs=np.sqrt(1-z*z);a=j*np.pi*(3-np.sqrt(5));v0=np.stack([cs*np.cos(a),z,cs*np.sin(a)],axis=1)
    u=np.linspace(-1,1,39)*4.35;x,y=np.meshgrid(u,u);m=np.stack([x.ravel(),y.ravel()],axis=1)
    s=np.linspace(-.923,.063,129);m=np.vstack([m]+[np.stack([-r*np.cos(s),-r*np.sin(s)],axis=1) for r in [3.66,4.259,4.265,4.285,4.30,4.31]])
    c=ws[0].b;E0=c.E[12];S=np.array([E0[1],-E0[0]]);mid=c.P[12]+pg['mixed_midpoint']*c.length[12]*E0
    for f in [-.005,-.003,0.,.003,.005]:m=np.vstack([m,mid+f*c.length[12]*E0+np.linspace(.003,.159,24)[:,None]*S])
    v=unit(np.vstack([v0,ws[0].forward(m)[0]]+[w.seams() for w in ws[::2]]));E=frames(v)
    V,initial=ws[0].at(v);Q,R=np.linalg.qr(initial@E);W=np.linalg.inv(R)
    xy,valid,*_=ws[0].lookup(v);P=np.asarray(pg['material_vertices_ccw']);inside=np.full(len(v),True)
    for i,pt in enumerate(P):
        e=P[(i+1)%len(P)]-pt;inside &= ((xy[:,1]-pt[1])*e[0]-(xy[:,0]-pt[0])*e[1]>.003*np.linalg.norm(e))
    radius=np.linalg.norm(xy,axis=1);angle=np.arctan2(-xy[:,1],-xy[:,0]);sector=(radius>=3.66)&(radius<=4.31)&(angle>=-.924)&(angle<=.064)
    eta=(xy-mid)@E0;sigma=(xy-mid)@S;inside|=(abs(eta)<.004*c.length[12])&(sigma>0)&(sigma<.12)
    hard=valid&(inside|sector);rows=[]
    for w in ws:
        x,M=w.at(v);rr=(M@E)@W;sv=np.linalg.svd(rr,compute_uv=False);ch=sv*sv;err=abs(ch-1).max(axis=1);i=int(np.argmax(err))
        row=dict(t=w.t,low=float(ch[:,1].min()),high=float(ch[:,0].max()),peak=float(err[i]),address=v[i].tolist(),conditioning=float(np.linalg.cond(R[i])),known_count=int(hard.sum()),known_error=float(err[hard].max()))
        du=E[:36,:,0];eps=3e-8
        fd=(w.at(unit(v[:36]+eps*du))[0]-w.at(unit(v[:36]-eps*du))[0])/(2*eps)
        actual=(M[:36]@du[:,:,None])[:,:,0];row['difference_check']=float(np.max(np.linalg.norm(fd-actual,axis=1)/np.maximum(1.,np.linalg.norm(actual,axis=1))))
        rows.append(row);print(json.dumps(row),flush=True)
    np.savez_compressed(out/'true-global-material-addresses.npz',directions=v,initial=V[:3072],times=ts)
    (out/'common-initial-metric.json').write_text(json.dumps(dict(total=len(v),rows=rows)))

if __name__=='__main__':main()
