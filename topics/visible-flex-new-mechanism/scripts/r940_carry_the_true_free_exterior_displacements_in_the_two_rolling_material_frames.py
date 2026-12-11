"""Carry the true free exterior offsets with the moving rolled frames, starting with the four physical corrections."""
from pathlib import Path
import json,sys
import numpy as np
from flint import arb,ctx
from r940_enclose_the_single_rotating_saddle_and_its_gated_connected_material_sector import load_single,Directed,Boundary,ar,sub,norm
from r940_evaluate_the_global_positive_material_clock_on_the_gated_rolling_sphere import frames,sp,step,outer
from r940_price_the_actual_world_rays_of_the_gated_roll_with_parallel_surface_continuation import SpatialWorld
from r940_change_the_free_gated_exterior_by_an_ambient_field_with_a_certified_global_tube_budget import gate_move,update

def second_marking_pair(d,steps):
    def center(s):
        g,a=d.at(s);a+=arb(0,ar('.000021'))
        return [g[0]-d.r*a.sin(),g[1]+d.r*a.cos()]
    O=list(map(ar,['.67','0','.91']));S=ar('3.52')
    tri=[center(-d.l),center(ar(0)),center(ar('1.9'))]
    P=[sum(p[0] for p in tri)/3,ar(0),sum(p[1] for p in tri)/3]
    dot=lambda a,b:sum(x*y for x,y in zip(a,b))
    triangle=[center(-d.l),center(ar('-2.17')),center(ar(0))]
    x0=[];x1=[]
    for xx,yy,Q,kx,ky,w in [('-2.14','4.56',['1.509','3.415','.901'],'.8396','3.4184','4.95'),('-2.10','4.59',['1.533','3.409','.901'],'.8639','3.41233','4.82')]:
        x=ar(xx);y=ar(yy);A,_=d.at(x);D=sub([A[0],y,A[1]],P);Q=list(map(ar,Q))
        # Push the point radially away from the fixed center to prove a strict
        # cylinder-gauge margin by three vertices of its exact convex cross-section.
        v=[P[i]+ar('1.0005')*(Q[i]-P[i]) for i in [0,2]]
        for i,a in enumerate(triangle):
            e=sub(triangle[(i+1)%3],a);q=sub(v,a);assert e[0]*q[1]-e[1]*q[0]>ar('.00010')
        assert norm(sub(Q,O))<S-ar('.002') and ar('.24')+4*(Q[0]+ar('2.795'))>Q[1]+ar('.001')
        e=sub(P,Q);A=dot(D,D);b=dot(D,e);lo=(-b+(b*b+A*(d.r*d.r-dot(e,e))).sqrt())/A
        s=[ar(kx),ar(ky),ar('-.01')];n=[s[0],s[1],s[2]-ar(w)]
        hi=(dot(s,O)+S*norm(s)-ar(w)*d.r+d.r*norm(n)-dot(n,P))/dot(n,D)
        assert lo>0 and hi.upper()-lo.lower()<ar('.0012')
        a=lo.union(hi)
        x0.append([P[i]+a*D[i] for i in range(3)])
        R=norm([x,y]);z=(ar('5.79')-R)/ar('1.47');phi=d.ph*z**3*(10+z*(-15+6*z))
        u=x*phi.cos()-y*phi.sin();v=x*phi.sin()+y*phi.cos()
        assert u<-d.l+8*d.w-ar('.001')
        C=[d.l+u,v,d.r];assert norm(sub(C,O))<S-ar('.01') and ar('.24')+4*(C[0]+ar('2.795'))>abs(v)+ar('.005')
        x1.append([C[0],C[1],ar(0)])
    c0=norm(sub(*x0));c1=norm(sub(*x1));charge=ar(0)
    for c,h,A,k in steps:
        charge+=ar(str(h))*(sum(ar(str(float(x)))**2 for x in A.flat)).sqrt()+(sum(ar(str(float(x)))**2 for x in k)).sqrt()
    # A strict common envelope also covers all binary coefficient roundings.
    assert charge<ar('.00006');c1-=ar('.00012')
    r=ar('.88402');L=2*r*(c0/(2*r)).asin()
    eps=(c1*c1-L*L)/(c1*c1+L*L)
    assert eps>ar('.78')
    return dict(initial=str(c0.upper()),terminal=str(c1.lower()),any_common_metric_lower=str(eps.lower()))

def coordinate(c,m):
    Y,T,k=c.base(m[:,0]);N=np.stack([T[:,1],np.zeros(len(T)),-T[:,0]],axis=1)
    Tx=np.stack([T[:,0],np.zeros(len(T)),T[:,1]],axis=1)
    Ey=np.zeros_like(Tx);Ey[:,1]=1
    G=np.stack([Y[:,0],m[:,1],Y[:,1]],axis=1)+c.r*N
    return G,np.stack([Tx,Ey,N],axis=2),k/(1+c.r*k)

def reference_lookup(w,v,E):
    m,ok,T,N,a=w.lookup(v)
    g=np.zeros((len(m),2,3));g[:,0,0]=T[:,0];g[:,0,2]=T[:,1];g[:,1,1]=1
    d=g@(a[:,None,None]*(np.eye(3)-outer(v,N)/np.maximum(1e-12,np.sum(v*N,axis=1))[:,None,None]))@E
    return m,d,ok

def comoving(c,m,dm,X0,A0,Y,A,t,rin):
    R=np.linalg.norm(m,axis=1);dR=(m[:,None,:]@dm)[:,0]/np.maximum(R,1e-14)[:,None]
    z=(5.79-R)/(5.79-rin);alpha=.86*t*step(z);da=(-.86*t*sp(z)/(5.79-rin))[:,None]*dR
    cs=np.cos(alpha);sn=np.sin(alpha);M=np.zeros((len(m),3,3));M[:,0,0]=M[:,1,1]=cs;M[:,0,1]=-sn;M[:,1,0]=sn;M[:,2,2]=1.
    rot=M[:,:2,:2];J=np.array([[0.,-1.],[1.,0.]])
    mp=(rot@m[:,:,None])[:,:,0];dp=rot@dm+outer(mp@J.T,da)
    G,B,k=coordinate(c,m);G1,B1,k1=coordinate(c,mp)
    offset=X0-G;u=(B.transpose(0,2,1)@offset[:,:,None])[:,:,0]
    D0=B[:,:,:2]@dm;D1=B1[:,:,:2]@dp
    du=B.transpose(0,2,1)@(A0-D0)
    du[:,0]-=(k*u[:,2])[:,None]*dm[:,0];du[:,2]+=(k*u[:,0])[:,None]*dm[:,0]
    h=(M@u[:,:,None])[:,:,0];dh=M@du;dh[:,:2]+=outer(h[:,:2]@J.T,da)
    C=G1+(B1@h[:,:,None])[:,:,0];DC=D1+B1@dh+outer(k1[:,None]*(h[:,2,None]*B1[:,:,0]-h[:,0,None]*B1[:,:,2]),dp[:,0])
    # Clamp to zero wherever the actual original physical corrections could be
    # compulsory. Use the OLD rotating foot of Y in defining its residual.
    z0=(5.79-R)/1.47;a=.86*t*step(z0);da0=(-.86*t*sp(z0)/1.47)[:,None]*dR
    cs=np.cos(a);sn=np.sin(a);Q=np.stack([cs,-sn,sn,cs],axis=1).reshape(-1,2,2)
    old=(Q@m[:,:,None])[:,:,0];do=Q@dm+outer(old@J.T,da0);G2,B2,_=coordinate(c,old);delta=Y-G2
    norm2=np.sum(offset*offset+delta*delta,axis=1)
    gn=2*((offset[:,None,:]@(A0-D0))[:,0]+(delta[:,None,:]@(A-B2[:,:,:2]@do))[:,0])
    zz=(norm2-.001)/.04;lo=(5.74-R)/.28
    wt=step(zz)*step(lo);dw=(sp(zz)*step(lo)/.04)[:,None]*gn-(step(zz)*sp(lo)/.28)[:,None]*dR
    return wt[:,None]*(C-Y),wt[:,None,None]*(DC-A)+outer(C-Y,dw)

class AccurateSpatial(SpatialWorld):
    def radial(self,v):
        X,N,k,D=super().radial(v);c=self.c
        from scipy.optimize import minimize
        for i in np.flatnonzero(self.last_res>2e-8):
            u=v[i];aa=np.vstack([np.eye(3),-np.eye(3)]);bb=aa@(c.O-c.C3)+c.S
            center=np.zeros(3);start=np.r_[center,0.]
            for j in range(64):
                def geom(p):
                    d=p[3]*u-p[:3];return c.r**2-d@d
                def dg(p):
                    d=p[3]*u-p[:3];return np.r_[2*d,-2*d@u]
                q=minimize(lambda p:-p[3],start,jac=lambda p:np.array([0.,0.,0.,-1.]),constraints=[dict(type='ineq',fun=lambda p:bb-aa@p[:3],jac=lambda p:np.column_stack([-aa,np.zeros(len(aa))])),dict(type='ineq',fun=geom,jac=dg)],method='SLSQP',options=dict(ftol=3e-13,maxiter=150))
                z=q.x[:3];length=q.x[3];B,nn,_=c.ray((z/np.linalg.norm(z))[None,:],parallel=0);B=B[0]-c.C3;nn=nn[0]
                n=length*u-z;n/=np.linalg.norm(n);H=c.C3+length*u
                if np.linalg.norm(z-B)<2e-10 and np.dot(n,nn)>.9999995:
                    X[i]=H;N[i]=n;D[i]=length*(np.eye(3)-np.outer(u,n)/(u@n));self.last_res[i]=np.linalg.norm(z-B);break
                aa=np.vstack([aa,nn]);bb=np.r_[bb,nn@B];start=q.x
        return X,N,k,D

def actual(w,pg,v,t,rin,scale,steps):
    e=np.broadcast_to(np.eye(3),(len(v),3,3)).copy();a=AccurateSpatial(w,pg,0.)
    m,dm,ok=reference_lookup(a,v,e)
    X,B=a.at(v);stable=a.last_res<1e-7
    x0,b0=gate_move(X,B,0.)
    if t:
        h=AccurateSpatial(w,pg,t);Y,D=h.at(v);stable &= h.last_res<1e-7
    else:Y,D=X,B
    Y,D=gate_move(Y,D,t);Y,D=update(Y,D,t,steps)
    choice=ok&(np.linalg.norm(m,axis=1)<5.74)
    subx,subd=comoving(a.c,m[choice],dm[choice],x0[choice],b0[choice],Y[choice],D[choice],t,rin)
    Y[choice]+=scale*subx;D[choice]+=scale*subd
    return Y,D,stable

def independent(w,pg,cfg,selected,entries,v0):
    count=cfg['independent'];j=np.arange(count);z=1-(2*j+1)/count;ang=j*np.pi*(3-np.sqrt(5))+.408
    v=np.vstack([v0,np.column_stack([np.sqrt(1-z*z)*np.cos(ang),z,np.sqrt(1-z*z)*np.sin(ang)])]);e=frames(v)
    eps=cfg['difference_width'];unit=lambda x:x/np.linalg.norm(x,axis=1)[:,None]
    vv=np.vstack([v]+[unit(v+sign*eps*e[:,:,i]) for i in range(2) for sign in (1.,-1.)])
    rows=[];count=len(v)
    for t in cfg['check_phases']:
        Y,D,ok=actual(w,pg,vv,t,selected['inner'],selected['scale'],entries)
        good=ok.reshape(5,count).all(axis=0);X=Y[:count][good];ev=e[good];T=D[:count][good]@ev
        N=unit(np.cross(T[:,:,0],T[:,:,1]));_,R=np.linalg.qr(T);inv=np.linalg.inv(R);II=np.empty((len(N),2,2))
        for j in (0,1):
            a=D[(1+2*j)*count:(2+2*j)*count][good];b=D[(2+2*j)*count:(3+2*j)*count][good];II[:,j]=((N[:,None,:]@(a-b))@ev)[:,0]/(2*eps)
        asym=float(abs(II[:,0,1]-II[:,1,0]).max());S=inv.transpose(0,2,1)@((II+II.transpose(0,2,1))/2)@inv
        spec=np.linalg.eigvalsh(S);dr=X[None,:,:]-X[:,None,:];d2=np.sum(dr*dr,axis=2)
        tube=2*.88402*np.abs(np.einsum('ik,ijk->ij',N,dr))/np.where(d2>1e-8,d2,np.inf)
        if t==0:
            reference=D[:count].copy();initial_ok=ok[:count].copy()
        both=good&initial_ok;_,r0=np.linalg.qr(reference[both]@e[both]);sv=np.linalg.svd(D[:count][both]@e[both]@np.linalg.inv(r0),compute_uv=False)
        row=dict(t=t,checked=len(N),total=count,lo=float((sv**2).min()),hi=float((sv**2).max()),focal=float(.88402*abs(spec).max()),two_foot=float(tube.max()),hessian_asymmetry=asym,diameter=float(d2.max()**.5))
        print('independent actual price',json.dumps(row),flush=True);rows.append(row)
    return rows

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);data=json.loads(Path(sys.argv[3]).read_text())['waists'];pg=load_single(sys.argv[4]);w=data[pg['waist']];out=Path(sys.argv[5]);out.mkdir(exist_ok=True,parents=True)
    physical=json.loads((root/'changed/entire-physical-correction.json').read_text())
    entries=[(np.array(d['center']),d['radius'],np.array(d['matrix']),np.array(d['shift'])) for d in physical['entries']]
    ctx.prec=160
    try:
        paired=second_marking_pair(Directed(Boundary(w,pg).waist),entries);print('directed spatial pair',json.dumps(paired),flush=True)
    except (AssertionError,ValueError) as e:
        import traceback
        paired={'unresolved':traceback.format_exc()};print(paired['unresolved'],flush=True)
    raw=np.load(root/'spatial/actual-spatial-material-movie.npz');keep=raw['ok'].all(axis=0);v=raw['v'][keep];E=frames(v);ts=raw['ts']
    c=SpatialWorld(w,pg,0.);m,dm,good=reference_lookup(c,v,E);X=[];A=[]
    for x,g,t in zip(raw['world'][:,keep],raw['derivative'][:,keep],ts):
        y,j=gate_move(x,g,t);y,j=update(y,j,t,entries);X.append(y);A.append(j@E)
    X=np.array(X);A=np.array(A);_,R=np.linalg.qr(A[0]);inv=np.linalg.inv(R);results=[];fields=[]
    def price(Y,B):
        g=B@inv;sv=np.linalg.svd(g,compute_uv=False);err=abs(sv**2-1);return [float(err.max()),float(np.quantile(err.max(axis=-1),.98)),float(sv.min()**2),float(sv.max()**2)]
    for rin in cfg['locked_radii']:
        delta=np.zeros_like(X);J=np.zeros_like(A)
        for j,t in enumerate(ts):
            choice=good&(np.linalg.norm(m,axis=1)<5.74)
            delta[j,choice],J[j,choice]=comoving(c.c,m[choice],dm[choice],X[0,choice],A[0,choice],X[j,choice],A[j,choice],t,rin)
        for scale in cfg['physical_amplitudes']:
            y=X+scale*delta;b=A+scale*J;pr=price(y,b);row=dict(inner=rin,scale=scale,peak=pr[0],p98=pr[1],lo=pr[2],hi=pr[3],change=float(np.linalg.norm(scale*delta,axis=-1).max()),pair=float(np.linalg.norm(y[-1,0]-y[-1,1])))
            results.append(row);print(json.dumps(row),flush=True)
            fields.append((y,b))
    ix=min(range(len(results)),key=lambda j:results[j]['peak'])
    y,b=fields[ix];np.savez_compressed(out/'true-corotating-shell-sample.npz',world=y,derivative=b,v=v,times=ts)
    chosen=results[ix]
    if chosen['scale']==0:chosen=min((r for r in results if r['scale']>0),key=lambda r:r['peak'])
    d=price(y,b);loss=(np.linalg.svd(b@inv,compute_uv=False)**2-1).__abs__().max(axis=(0,2));worst=np.argsort(-loss)[:12]
    checks=independent(w,pg,cfg,chosen,entries,np.vstack([v[:4],v[worst]]))
    (out/'corotating-shell.json').write_text(json.dumps(dict(pair=paired,addresses=len(v),rows=results,best=results[ix],actual_changed=chosen,independent=checks),indent=2))
if __name__=='__main__':main()
