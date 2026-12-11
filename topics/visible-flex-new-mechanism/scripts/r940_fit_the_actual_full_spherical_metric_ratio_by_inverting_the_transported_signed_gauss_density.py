"""Signed-curvature Green potential and its full physical derivative in the centered spherical chart."""
import sys,json
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from scipy.sparse import csr_matrix
from numpy.polynomial.legendre import Legendre
import r940_change_the_physical_spheres_on_the_connected_path_using_their_hersch_centered_area_moments as hersch
import r940_connect_the_actual_spherical_curvature_regions_before_selecting_the_entire_physical_time_path as geo
last,actual,prev,joint,pair=geo.last,geo.actual,geo.prev,geo.joint,geo.pair

def signed_field(B,c,derivatives):
    U,g,h,a,b,d=B@c;q=U*U+g*g+h*h;w=np.sqrt(q);dt=a*d-b*b
    k=U*dt/(w*q)
    if not derivatives:return k,None
    dk=(B[0]*dt[:,None]+U[:,None]*(B[3]*d[:,None]+B[5]*a[:,None]-2*B[4]*b[:,None]))/(w*q)[:,None]
    dk-=3*(k/q)[:,None]*(U[:,None]*B[0]+g[:,None]*B[1]+h[:,None]*B[2])
    return k,dk

class PhysicalChart:
    def __init__(self,axes,levels,v,w,tab_basis,order):
        self.qbasis=tab_basis;self.v=v;self.w=w;self.mesh={}
        self.kernel=Legendre([0.]+[(2*l+1)/(2*np.pi*l*(l+1)) for l in range(1,order+1)])
        self.kernel1=self.kernel.deriv()
        for level in levels:
            n,f=joint.sphere(level)[:2];f=np.asarray(f,int);a,b,c=n[f].transpose(1,0,2)
            omega=2*np.arctan2(np.linalg.det(n[f]),1+np.sum(a*b+b*c+c*a,axis=1))
            assert np.min(omega)>0 and abs(omega.sum()-4*np.pi)<1e-10
            weights=np.bincount(f.ravel(),weights=np.repeat(omega/3,3),minlength=len(n))
            self.mesh[level]=n,f,weights,last.RawGeometry(axes,n).B
    def section(self,sc,level,der):
        n,f,omega,B=self.mesh[level];xx=[];dxx=[]
        for ring in np.array_split(n,max(1,len(n)//220)):
            q=sc.metric(ring,der);xx.append(q[1])
            if der:dxx.append(q[-1])
        x=np.vstack(xx);dx=np.concatenate(dxx) if der else np.empty((len(n),0,3))
        y,dy,area,_,meta=hersch.chart(n,f,x,dx);val,J=signed_field(B,sc.c,der)
        mu=omega*val;total=mu.sum();meta+=[total]
        if der:
            k,j=signed_field(self.qbasis,sc.c,True);gp=(self.w*(k>0))@j;gv=gp@self.v;assert gv<-.025
            jc=J[:,1:]-(J@self.v)[:,None]*(gp[1:]/gv)[None,:]
            dmu=omega[:,None]*jc
            dmu=(dmu-mu[:,None]*dmu.sum(axis=0)/total)*(4*np.pi/total)
        else:dmu=np.empty((len(n),0))
        return y,dy,area,mu*(4*np.pi/total),dmu,meta

    def potential(self,data,rays,der=True):
        y,dy,w,mu,dmu,meta=data;rows=[];cols=[];rots=[]
        for x in np.array_split(rays,max(1,len(rays)//220)):
            dot=np.clip(x@y.T,-1,1);K=self.kernel(dot);P=K@mu;rows.append(P)
            if der:
                D=self.kernel1(dot);gradient=D@(mu[:,None]*y);rots.append(np.cross(x,gradient))
                J=K@dmu
                for a in range(3):J+=x[:,a,None]*(D@(mu[:,None]*dy[:,:,a]))
                cols.append(J)
        return np.concatenate(rows),np.concatenate(cols) if der else None,np.vstack(rots) if der else None

def relative_potential(model,sec,level,base,Q,der):
    y0,w0,phi0=base;data=model.section(sec,level,der)
    p,J,rot=model.potential(data,y0@Q.T,der);dif=p-phi0;mx=max(dif);ex=w0*np.exp(dif-mx);total=ex.sum();dif=dif-(mx+np.log(total))
    if der:
        J-=((ex/total)@J)[None,:];rot-=((ex/total)@rot)[None,:]
    return dif,J,rot,data[-1]

def rotation(v):
    a=np.linalg.norm(v)
    if a<1e-15:return np.eye(3)
    x,y,z=v/a;K=np.array([[0.,-z,y],[z,0.,-x],[-y,x,0.]])
    return np.eye(3)+np.sin(a)*K+(1-np.cos(a))*(K@K)


class ConnectedCorrection:
    def __init__(self,B,G,w,v,target,ref,delta):
        self.Q=B;self.G=G;self.w=w;self.Qv=B@v;self.Gv=G@v;self.target=target;self.ref=ref;self.delta=delta
    def schedule(self,times,fields,D0,levels):
        # Price edges on the two-parameter physical family, including their central points.
        # The zero-amplitude path is a genuine available candidate, including its previous end registration.
        times=np.unique(times);full=np.empty(2*len(times)-1);full[::2]=times;full[1::2]=(times[:-1]+times[1:])/2
        radius=np.full((len(full),2*levels+1),-np.inf);amp=np.arange(2*levels+1)/(2*levels)
        for i,t in enumerate(full):
            c,d=fields(t);F=(self.Q@c,self.Q@d,self.G@c,self.G@d);b=0.
            for k,s in enumerate(amp):
                val=geo.Surface.eval(self,F,s,b)
                if val is not None:radius[i,k]=min(val[:3]);b=val[3]
        floor=min(.1*D0+.004,float(np.min(radius[:,0]))-1e-7)
        assert floor>0
        score=np.full(levels+1,-np.inf);score[levels]=0.;score[0]=-1e-12;pred=np.full((len(times),levels+1),-1,int)
        for i in range(1,len(times)):
            nxt=np.full(levels+1,-np.inf);dt=times[i]-times[i-1]
            for j in range(levels+1):
                for k in range(max(0,j-1),min(levels,j+1)+1):
                    margin=min(radius[2*i-2,2*k],radius[2*i-1,j+k],radius[2*i,2*j])
                    if margin<floor:continue
                    val=score[k]+dt*((j+k)/(2*levels)-.03*abs(j-k)/levels)
                    if val>nxt[j]:nxt[j]=val;pred[i,j]=k
            score=nxt
        j=levels if np.isfinite(score[levels]) else 0;assert np.isfinite(score[j])
        seq=[j]
        for i in range(len(times)-1,0,-1):
            j=pred[i,j];assert j>=0;seq.append(j)
        seq=np.asarray(seq[::-1])/levels;sr=np.empty_like(full);sr[::2]=seq;sr[1::2]=(seq[:-1]+seq[1:])/2
        measured=radius[np.arange(len(full)),np.rint(sr*2*levels).astype(int)]
        print('TIME-CONNECTED ACTUAL CORRECTION',len(times),floor,np.min(measured),np.min(radius[:,-1]),np.min(seq),np.trapezoid(seq,times),seq[0],seq[-1],flush=True)
        return times,seq,radius,measured

def main():
    q=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(parents=True,exist_ok=True)
    get=lambda s:np.load(next(root.rglob(s)));path=get('actual-time-dependent-physical-coefficient-bridge.npz');parent=get('whole-time-spherical-shapes-with-physical-area-moment-directions.npz')
    pdata=get('whole-spherical-movie-after-the-conformal-area-correction-check.npz');route=get('whole-sphere-motion-along-the-geometrically-connected-physical-level-set.npz')['records']
    material=get('changed-complete-registered-three-integral-movie.npz');cur=get('complete-three-integral-contact-corrected-spherical-motion.npz');bal=get('actual-balanced-three-integral-sphere-with-new-positive-registration.npz')
    old=get('complete-sampled-physical-bridge-and-new-material-layers.npz');end=get('new-terminal-physical-sphere-and-registered-clock.npz')
    axes=get('analytic-reciprocal-sphere-6-0.npz')['axes'];m=joint.Model(6);m.centers=list(np.split(axes,np.cumsum([2*j+1 for j in range(6)])))
    v=path['donor'];target=float(path['target']);ref=path['reference'];delta=float(path['delta']);ang,w=joint.quad(q['quadrature']);tab=m.tab(ang)
    def section(c):return prev.Section(m,prev.fit_mass(c,v,tab,w,target)[0],delta,tab,w,v,ref)
    def raw_fields(ss):
        t,a,b=[np.interp(ss,route[:,0],route[:,j]) for j in (1,2,6)];kn=parent['stations'];i=min(len(kn)-2,max(0,np.searchsorted(kn,ss,'right')-1));s=(ss-kn[i])/(kn[i+1]-kn[i])
        c=(1-a)*last.mix(t,path['base'])+a*(last.mix(t,path['old'])+last.late(t)*path['end_correction'])+b*v
        d=(1-s)*parent['corrections'][i]+s*parent['corrections'][i+1]
        return t,i,s,c,d
    original=section(raw_fields(0.)[3]);D0=actual.diameter(m,original.c,ang)[0]*original.s+2*original.d
    Rgeom=last.RawGeometry(axes,joint.sphere(q['guard'])[0]);Qgeom=last.RawGeometry(axes,ang);conn=ConnectedCorrection(Qgeom.B,Rgeom.B,w,v,target,ref,delta)
    preT,preA,preRad,preR=conn.schedule(np.r_[route[::2,0],route[-1,0],parent['stations'],np.linspace(0,1,129)],lambda ss:raw_fields(ss)[3:],D0,q['amplitude_levels'])
    def base(ss):
        t,i,s,c,d=raw_fields(ss);return t,i,s,c+np.interp(ss,preT,preA)*d

    def maps(n,t,i,s):
        p,J=pair.maps(material,cur,bal,n,t);j=min(31,int(t*32));f=32*t-j
        p,J=joint.fixed_layers(p,J,old['centers'],old['layer_'+str(j)],1-f);p,J=joint.fixed_layers(p,J,old['centers'],old['layer_'+str(j+1)],f)
        p,J=joint.fixed_layers(p,J,end['centers'],end['steps'],last.late(t));kn=parent['stations'];ss=(1-s)*kn[i]+s*kn[i+1];al=np.interp(ss,preT,preA)
        p,J=joint.fixed_layers(p,J,parent['centers'],parent['layer_'+str(i)],al*(1-s))
        return joint.fixed_layers(p,J,parent['centers'],parent['layer_'+str(i+1)],al*s)
    model=PhysicalChart(axes,q['levels'],v,w,last.RawGeometry(axes,ang).B,q['order']);initial=section(base(0)[3]);reference={}
    for lev in q['levels']:
        data=model.section(initial,lev,False);reference[lev]=(data[0],data[2],model.potential(data,data[0],False)[0])
    def gauge(sc,lev,t,i,s):
        u,f,_,_=model.mesh[lev];data=model.section(sc,lev,False);p=maps(u,t,i,s)[0];yy,_=hersch.triangle_map(u,f,data[0],p)
        A,H,B=np.linalg.svd(yy.T@reference[lev][0]);return A@np.diag([1.,1.,np.linalg.det(A@B)])@B
    mask=np.flatnonzero(pdata['weights'].max(axis=0)>1e-8);nn=joint.sphere(q['work'])[0];n=np.vstack((nn,pdata['material'][mask]));ww=np.zeros((2,len(n)));ww[:,len(nn):]=pdata['weights'][:,mask];ww/=ww.sum(axis=1)[:,None]
    g0,x0,_=initial.metric(n);L=np.linalg.inv(np.linalg.cholesky(g0));C=joint.sphere(q['maps'])[0];joint.measures=prev.marked
    D0=actual.diameter(m,initial.c,ang)[0]*initial.s+2*initial.d;R=.1*D0+q['reserve'];goalM=.3*D0+q['macro_pad']
    guard=joint.sphere(q['guard'])[0];gt=m.tab(guard);raw=last.RawGeometry(axes,guard);level=q['levels'][0];k=len(v)-1;nk=k+2*len(C)+3
    record=[];cor=[];frames=[];layers=[];stations=parent['stations'];tried=0
    for idx,ss in enumerate(stations):
        t,i,s,cc=base(ss);sc=section(cc);orig=sc.c.copy();Q=gauge(sc,level,t,i,s);p,J=maps(n,t,i,s);st=[];hist=[]
        for it in range(q['steps'] if ss>1e-5 else 0):
            rr=joint.evaluate(sc,p,J,L,x0,ww,C,True);P,PP,PR,mt=relative_potential(model,sc,level,reference[level],Q,True)
            JP=np.c_[PP,np.zeros((len(P),2*len(C))),PR];JG=np.pad(rr['J'],((0,0),(0,3)))
            if not tried:
                dr=np.cos(np.arange(k)*.71);dr/=np.linalg.norm(dr);rot=np.array([.2,-.3,.1]);eps=1e-6;ds=sc.c.copy();ds[1:]+=eps*dr
                y=relative_potential(model,section(ds),level,reference[level],rotation(eps*rot)@Q,False)[0];ds[1:]-=2*eps*dr
                z=relative_potential(model,section(ds),level,reference[level],rotation(-eps*rot)@Q,False)[0]
                err=np.max(np.abs((y-z)/(2*eps)-PP@dr-PR@rot))
                print('SIGNED CURVATURE GREEN WORLD AND GAUGE DIFFERENTIAL',err,mt,flush=True);assert err<.02;tried+=1
            H=actual.guards(sc,gt,R);ix=np.unique(np.argpartition(H,28,axis=0)[:28].ravel());a,da=actual.guards(sc,m.tab(guard[ix]),R,True)
            da=np.pad(da.reshape(-1,k),((0,0),(0,nk-k)));mk=rr['mag'];dm=np.pad(rr['mJ'],((0,0),(0,3)))
            if ss<1-1e-8:mk=np.full(2,goalM+10);dm*=0
            def block(X,j):
                S=np.zeros((len(X),4));S[:,j]=-1;return np.c_[X,-X,S]
            A=np.vstack([block(JG,0),block(-JG,0),block(JP,1),block(-JP,1),block(-da,2),block(-dm,3),np.r_[np.ones(2*nk),0.,0.,0.,0.][None]])
            bb=np.r_[-rr['res'],rr['res'],-P,P,a.ravel(),mk-goalM,q['trust']]
            bd=[(0,q['shape_step'])]*k+[(0,q['map_step'])]*(2*len(C))+[(0,q['rotate'])]*3
            lp=linprog(np.r_[np.full(2*nk,.0008),1.,q['weight'],160.,90.],A_ub=csr_matrix(A),b_ub=bb,bounds=bd+bd+[(0,None)]*4,method='highs')
            if not lp.success:break
            step=lp.x[:nk]-lp.x[nk:2*nk];mkmin=lambda m:min(m) if ss>=1-1e-8 else goalM+10.
            merit=lambda z,res,geo,mag:z+q['weight']*max(abs(res))+160*max(0.,-np.min(geo))+90*max(0.,goalM-mkmin(mag))
            start=merit(rr['peak'],P,H,rr['mag']);ok=False
            for frac in .5**np.arange(11):
                z=sc.c.copy();z[1:]+=frac*step[:k]
                try:ns=section(z)
                except (ValueError,AssertionError):continue
                if min(raw.budget(ns))<min(R,min(raw.budget(sc)))-2e-5:continue
                rn=rotation(frac*step[-3:])@Q;pp,jj=joint.compose(p,J,C,frac*step[k:-3]);v0=joint.evaluate(ns,pp,jj,L,x0,ww,C)
                if mkmin(v0['mag'])<min(goalM,mkmin(rr['mag']))-1e-7:continue
                newres,_,_,meta=relative_potential(model,ns,level,reference[level],rn,False);ng=actual.guards(ns,gt,R)
                if merit(v0['peak'],newres,ng,v0['mag'])>=start-2e-6:continue
                st.append(frac*step[k:-3]);Q=rn;p,J=pp,jj;sc=ns;hist.append([frac,v0['peak'],max(abs(newres)),*raw.budget(ns),*v0['mag'],*meta]);ok=True;break
            if not ok:break
        cor.append(sc.c-orig);frames.append(Q);layers.append(np.asarray(st).reshape(-1,2*len(C)));print('ACTUAL GREEN SPHERE SECTION',ss,len(st),hist[-1:] if hist else [],flush=True)
        np.savez_compressed(out/'signed-curvature-green-sphere-{:02d}.npz'.format(idx),coeff=sc.c,Q=Q,steps=layers[-1],history=hist)
    def next_fields(ss):
        t,i,s,c=base(ss)
        return c,(1-s)*cor[i]+s*cor[i+1]
    postT,postA,postRad,postR=conn.schedule(preT,next_fields,D0,q['amplitude_levels'])
    np.savez_compressed(out/'connected-physical-amplitudes-before-and-after-the-signed-curvature-update.npz',parent_times=preT,parent_amplitudes=preA,parent_radii=preRad,parent_selected=preR,new_times=postT,new_amplitudes=postA,new_radii=postRad,new_selected=postR)
    np.savez_compressed(out/'transported-signed-curvature-green-physical-motion.npz',stations=stations,corrections=cor,rotations=frames,centers=C,**{'layer_'+str(i):v for i,v in enumerate(layers)})
    n=joint.sphere(q['validation'])[0];g0,x0,_=initial.metric(n);L=np.linalg.inv(np.linalg.cholesky(g0));rg=last.RawGeometry(axes,joint.sphere(q['guard']+1)[0]);metrics=[];phis=[]
    fine_times=np.unique(np.r_[stations,np.linspace(0,1,q['times']),preT[::4],preT[np.where(np.diff(postA)!=0)[0]]]);
    for ss in fine_times:
        t,i,s,cc=base(ss);amp=np.interp(ss,postT,postA);sc=section(cc+amp*((1-s)*cor[i]+s*cor[i+1]));p,J=maps(n,t,i,s)
        p,J=joint.fixed_layers(p,J,C,layers[i],amp*(1-s));p,J=joint.fixed_layers(p,J,C,layers[i+1],amp*s)
        H,Y,_=sc.metric(p);B=joint.gram(joint.local_frame(p),J)@L.transpose(0,2,1);eig=np.linalg.eigvalsh(joint.gram(B,H@B));metrics.append([ss,t,eig.min(),eig.max(),*rg.budget(sc)])
        if min(abs(ss-z) for z in [0,.25,.5,.75,1])<1e-10:
            U,S,VH=np.linalg.svd((1-s)*frames[i]+s*frames[i+1]);Q=U@np.diag([1.,1.,np.linalg.det(U@VH)])@VH
            for lev in q['levels']:
                f,_,_,meta=relative_potential(model,sc,lev,reference[lev],Q,False);phis.append([ss,lev,f.min(),f.max(),*meta])
    wt,mag=actual.measures(x0,Y,240);xs=np.array(metrics);print('WHOLE SPHERICAL GREEN POTENTIAL RESPONSE',json.dumps(dict(steps=sum(map(len,layers)),initial_diameter=D0,final_diameter=actual.diameter(m,sc.c,ang)[0]*sc.s+2*sc.d,spectrum=[xs[:,2].min(),xs[:,3].max()],radii=xs[:,4:7].min(axis=0).tolist(),marks=mag.tolist(),potential=phis)),flush=True)
    np.savez_compressed(out/'actual-signed-potential-and-metric-on-the-reconstructed-spherical-motion.npz',metric=xs,potential=phis,weights=wt,material=n)
if __name__=='__main__':main()
