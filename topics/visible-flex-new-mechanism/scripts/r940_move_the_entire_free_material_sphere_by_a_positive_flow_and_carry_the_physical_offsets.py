"""A global spherical material flow matching the rolling hard patches and moving the free exterior."""
from pathlib import Path
import json,sys
import numpy as np
from r940_carry_the_true_free_exterior_displacements_in_the_two_rolling_material_frames import (AccurateSpatial,load_single,coordinate,frames,sp,step,gate_move,update,comoving)
from r940_evaluate_the_global_positive_material_clock_on_the_gated_rolling_sphere import outer,unit

def rotating(a):
    c,s=np.cos(a),np.sin(a)
    return np.array([[c,-s],[s,c]])

class GlobalFlow:
    def __init__(self,w,pg,degree,width,strength):
        self.src=AccurateSpatial(w,pg,0.);self.c=self.src.c;self.pg=pg;self.width=width;self.strength=strength;self.degree=degree
        self.s=np.linspace(-5.75,5.75,1409);G,B,_=coordinate(self.c,np.column_stack([self.s,0*self.s]))
        Z=G-self.c.C3;self.angle=np.unwrap(np.arctan2(Z[:,2],Z[:,0]));assert np.all(np.diff(self.angle)>0) and self.angle[-1]-self.angle[0]<2*np.pi
        P=np.array(pg['material_vertices_ccw']);pp=np.vstack([(1-t)*P+t*np.roll(P,-1,axis=0) for t in np.linspace(0,1,17,endpoint=False)])
        s=np.linspace(-.924,.064,90);pp=np.vstack([pp]+[np.column_stack([-r*np.cos(s),-r*np.sin(s)]) for r in [3.66,4.285,4.31]])
        pts=np.vstack([pp@rotating(t).T for t in np.linspace(0,.86,5)]);v,D=self.src.forward(pts);Jm=np.column_stack([-pts[:,1],pts[:,0]]);vel=(D@Jm[:,:,None])[:,:,0]
        basis,_=self.polynomial(v);B=np.vstack([basis,np.sqrt(len(v)*.003)*np.eye(basis.shape[1])]);W=np.vstack([vel,np.zeros((basis.shape[1],3))]);self.beta=np.linalg.lstsq(B,W,rcond=None)[0]
    def polynomial(self,v):
        a,b,c=v.T;n=len(v);one=np.ones(n);zero=0*one
        f=np.stack([one,a,b,c,a*a-c*c,a*b,b*c,a*c,3*b*b-one],axis=1)
        df=np.stack([np.column_stack(vv) for vv in [(zero,zero,zero),(one,zero,zero),(zero,one,zero),(zero,zero,one),(2*a,zero,-2*c),(b,a,zero),(zero,c,b),(c,zero,a),(zero,6*b,zero)]],axis=1)
        return f[:,:self.degree],df[:,:self.degree]
    def chart(self,v):
        n=len(v);a=self.angle[0]+np.remainder(np.arctan2(v[:,2],v[:,0])-self.angle[0],2*np.pi)
        s=np.interp(a,self.angle,self.s);good=(a>self.angle[0])&(a<self.angle[-1])&(np.linalg.norm(v[:,[0,2]],axis=1)>.001)
        for _ in range(2):
            G,B,k=coordinate(self.c,np.column_stack([s,0*s]));z=G-self.c.C3;Ang=np.arctan2(z[:,2],z[:,0]);da=np.arctan2(np.sin(Ang-a),np.cos(Ang-a));den=z[:,0]*B[:,2,0]-z[:,2]*B[:,0,0]
            s-=np.where(good,da*(z[:,0]**2+z[:,2]**2)/np.maximum(den,1e-8),0)
        G,B,k=coordinate(self.c,np.column_stack([s,0*s]));N=B[:,:,2];num=np.sum((G-self.c.C3)*N,axis=1);den=np.sum(v*N,axis=1);length=num/np.maximum(den,1e-8)
        m=np.column_stack([s,length*v[:,1]]);good &= (s>self.s[0])&(s<self.s[-1])&(np.linalg.norm(m,axis=1)<5.65)&(den>.01)
        dm=B[:,:,:2].transpose(0,2,1)@(length[:,None,None]*(np.eye(3)-outer(v,N)/np.maximum(den,1e-10)[:,None,None]))
        return m,dm,good,B,k,length
    def mask(self,m):
        pg=self.pg;P=np.array(pg['material_vertices_ccw']);e=np.roll(P,-1,axis=0)-P;inn=np.column_stack([-e[:,1],e[:,0]])/np.linalg.norm(e,axis=1)[:,None]
        def region(f,df):
            q=np.ones(len(m));g=np.zeros_like(m)
            for a,b in zip(f,df):
                z=1+a/self.width;g=step(z)[:,None]*g+(q*sp(z)/self.width)[:,None]*b;q*=step(z)
            return q,g
        pol=region([(m-v)@n for v,n in zip(P,inn)],inn)
        R=np.linalg.norm(m,axis=1);rad=m/np.maximum(R,1e-9)[:,None];a=np.arctan2(-m[:,1],-m[:,0]);ad=np.column_stack([-rad[:,1],rad[:,0]])/np.maximum(R,1e-9)[:,None]
        sec=region([R-3.66,4.31-R,3.66*(a+.924),3.66*(.064-a)],[rad,-rad,3.66*ad,-3.66*ad])
        dent=pg['second_dent'];ang=float(dent['material_angle']);q=m-dent['center_radius']*np.array([np.cos(ang),np.sin(ang)]);r=np.linalg.norm(q,axis=1)
        disk=region([dent['width']-r],[-q/np.maximum(1e-9,r)[:,None]])
        i=int(pg['bour_side_index']);E=e[i]/np.linalg.norm(e[i]);N=np.array([E[1],-E[0]]);mid=P[i]+pg['mixed_midpoint']*e[i]
        q=m-mid;length=np.linalg.norm(e[i]);finger=region([.006*length+q@E,.006*length-q@E,q@N,.16-q@N],[E,-E,N,-N])
        keep=np.ones(len(m));dg=np.zeros_like(m)
        for q,g in (pol,sec,disk,finger):dg=(1-q)[:,None]*dg-keep[:,None]*g;keep*=1-q
        # The virtual chart closes before either tip, making the spherical flow smooth globally.
        end=(5.61-R)/.48;mask=1-keep
        return mask*step(end),-dg*step(end)[:,None]-(mask*sp(end)/.48)[:,None]*rad
    def velocity(self,v,phi):
        basis,db=self.polynomial(v);z=basis@self.beta*self.strength;dz=np.einsum('ki,nkj->nij',self.beta,db)*self.strength
        Proj=np.eye(3)-outer(v,v);zv=np.sum(z*v,axis=1);free=(Proj@z[:,:,None])[:,:,0];Df=Proj@dz-zv[:,None,None]*np.eye(3)-outer(v,z)
        m,dm,good,B,k,L=self.chart(v)
        if not good.any():return free,Df
        ix=np.where(good)[0];m=m[ix];dm=dm[ix];B=B[ix];k=k[ix];l=L[ix];v=v[ix];proj=Proj[ix]
        Q=rotating(-phi);eta,g=self.mask(m@Q.T);gg=(g[:,None,:]@(Q@dm))[:,0]
        Jm=np.column_stack([-m[:,1],m[:,0]]);W=(B[:,:,:2]@Jm[:,:,None])[:,:,0]
        dW=-outer(B[:,:,0],dm[:,1])+outer(B[:,:,1]+(k*m[:,1])[:,None]*B[:,:,2],dm[:,0]);dr=(v[:,None,:]@(B[:,:,:2]@dm))[:,0]
        hard=(proj@W[:,:,None])[:,:,0]/l[:,None]
        Dh=(proj@dW-outer(v,W)-np.sum(v*W,axis=1)[:,None,None]*np.eye(3)-outer(hard,dr))/l[:,None,None]
        Df[ix]=(1-eta)[:,None,None]*Df[ix]+eta[:,None,None]*Dh+outer(hard-free[ix],gg);free[ix]+=eta[:,None]*(hard-free[ix])
        return free,Df
    def advance(self,v0,times,N):
        x=v0.copy();D=np.eye(3)-outer(x,x);t=0.;out=[]
        def rate(p,H,t):
            norm=np.linalg.norm(p,axis=1);v=p/norm[:,None];j=(np.eye(3)-outer(v,v))/norm[:,None,None]
            y,A=self.velocity(v,t);return y,A@j@H
        for target in times:
            goals=int(round((target*.86-t)/(.86/N)))
            h=0 if goals==0 else (target*.86-t)/goals
            for j in range(goals):
                k1,d1=rate(x,D,t);k2,d2=rate(x+.5*h*k1,D+.5*h*d1,t+.5*h);k3,d3=rate(x+.5*h*k2,D+.5*h*d2,t+.5*h);k4,d4=rate(x+h*k3,D+h*d3,t+h)
                p=x+h/6*(k1+2*k2+2*k3+k4);D+=h/6*(d1+2*d2+2*d3+d4);norm=np.linalg.norm(p,axis=1);x=p/norm[:,None];D=(np.eye(3)-outer(x,x))@D/norm[:,None,None];t+=h
            out.append((x.copy(),D.copy()))
        return out
def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());parent=Path(sys.argv[2]);data=json.loads(Path(sys.argv[3]).read_text())['waists'];pg=load_single(sys.argv[4]);w=data[pg['waist']];out=Path(sys.argv[5]);out.mkdir(parents=True,exist_ok=True)
    prior=json.loads((parent/'changed/entire-physical-correction.json').read_text());entries=[(np.array(d['center']),d['radius'],np.array(d['matrix']),np.array(d['shift'])) for d in prior['entries']]
    old=np.load(parent/'spatial/actual-spatial-material-movie.npz');v=old['v'];e=frames(v);times=np.array(cfg['phases']);rows=[]
    src=[AccurateSpatial(w,pg,t) for t in times]
    for spec in cfg['flows']:
        fl=GlobalFlow(w,pg,*spec);m,dm,ok,B,k,l=fl.chart(v);original=fl.mask(m)[0];primary=ok&(original>1-1e-13)
        history=fl.advance(v,times,cfg['steps']);states=[];jets=[];valid=[];jacmin=99.;err=0.
        for j,(z,J) in enumerate(history):
            ej=frames(z);jac=np.linalg.det(ej.transpose(0,2,1)@J@e);jacmin=min(jacmin,float(jac.min()))
            if primary.any():
                exact,_=fl.src.forward(m[primary]@rotating(.86*times[j]).T);err=max(err,float(np.linalg.norm(z[primary]-exact,axis=1).max()))
            ww=src[j];Y,n,kk,A=ww.radial(z);G=A@J
            f,g=ww.graph(m[ok]);Y[ok]+=f;G[ok]+=g@dm[ok]
            Y,G=gate_move(Y,G,times[j]);Y,G=update(Y,G,times[j],entries);states.append(Y);jets.append(G@e);valid.append(ww.last_res<1e-7)
        x=np.array(states);b=np.array(jets);good=np.array(valid).all(axis=0);_,R=np.linalg.qr(b[0,good]);inv=np.linalg.inv(R);kk=ok&(np.linalg.norm(m,axis=1)<5.74)&good
        y=x.copy();G=b.copy()
        for t in range(len(times)):
            dm0=(dm@e)[kk];delta,dJ=comoving(fl.c,m[kk],dm0,x[0,kk],b[0,kk],x[t,kk],b[t,kk],times[t],cfg['carried_radius'])
            rho=np.linalg.norm(m[kk],axis=1);z=(5.60-rho)/.28;grad=-sp(z)[:,None]*(m[kk,None,:]@dm0)[:,0]/(.28*np.maximum(rho,1e-12)[:,None]);y[t,kk]=step(z)[:,None]*delta;G[t,kk]=step(z)[:,None,None]*dJ+outer(delta,grad)
        for lam in cfg['physical']:
            Y=x.copy();A=b.copy();Y[:,kk]+=lam*y[:,kk];A[:,kk]+=lam*G[:,kk];sv=np.linalg.svd(A[:,good]@inv,compute_uv=False)**2;delta=abs(sv-1).max(axis=2)
            chord=np.linalg.norm(Y[:,0]-Y[:,1],axis=-1);N=unit(np.cross(A[...,0],A[...,1]));contact=0.
            for j in range(len(times)):
                eu=Y[j,good][None,:,:]-Y[j,good][:,None,:];d2=np.sum(eu*eu,axis=2);val=2*.88402*np.abs(np.einsum('ik,ijk->ij',N[j,good],eu))/np.where(d2>1e-8,d2,np.inf);contact=max(contact,float(val.max()))
            row=dict(flow=spec,physical=lam,checked=int(good.sum()),total=len(v),jac_sample=jacmin,hard_error=err,peak=float(delta.max()),log_peak=float(np.abs(np.log(sv)).max()),p95=float(np.quantile(delta,.95)),two_foot=contact,pair=chord.tolist(),move=float(np.linalg.norm(Y-x,axis=-1).max()))
            rows.append(row);print(json.dumps(row),flush=True)
            np.savez_compressed(out/('last-registered-%d.npz'%len(rows)),v=v,positions=Y,differentials=A,valid=good,times=times,initial_material=v,positive_sphere_flow=np.asarray([item[0] for item in history]),flow_differentials=np.asarray([item[1] for item in history]))
    (out/'actual-global-flows.json').write_text(json.dumps(rows,indent=2))
if __name__=='__main__':main()
