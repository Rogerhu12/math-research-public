"""Complete the mixed ear walls by a moving evaluation height and integrate the genuine rolling cap areas."""
import json,sys,time
from pathlib import Path
import numpy as np
from scipy.spatial import cKDTree
import r940_roll_the_complete_inner_parallel_of_the_shortened_longitude_against_a_convex_dome_and_measure_its_two_sided_normal_caps_and_marked_path as crown
m=crown.m;g=m.g;r=crown.rad;ey=m.ey
schedule=np.array([[3.987,3.987,3.987,2.9563],[4.864,3.987,4.665,3.61694],[5.603,3,4.665,3.50477],[6.131,3,4.665,3.16837],[6.519,3,4.665,2.76433],[6.799,3,4.665,2.30903],[6.987,3,4.665,1.85420],[8.461,3,4.665,1.49029],[8.511,3,4.665,1.10011]])
def axes(lam):
    u=np.clip((1-lam)/.1225,0,8);k=min(int(u),7);w=u-k
    sx,sy,sz,c=(1-w)*schedule[k]+w*schedule[k+1]
    gam=1+.25*max(0,min(1,16*u,16*(1-u))) if k==0 else 1.
    return np.array([sx,sy,sz])*gam,c
def curvature_prime(body,l):
    u=l-g.LC;rev=u>g.L;s=np.where(rev,g.L-u,u);x=g.CUT+np.minimum(s,0)
    h,chi,t=g.parent.native.clip_parameter(x,g.E);p=np.tanh(.99*h);dp=.99*(1-p*p)*chi
    v=np.where(t<=.5,2*t,2*t-1);dchi=np.where(t<=.5,-1.5,.5)*12*v*(1-v)*np.sign(x)/.02
    ddp=.99*(1-p*p)*dchi-1.98*p*dp*chi;a=np.sqrt(1-(body.lam*p)**2)
    return np.where((l<g.LH)&(s<0),np.where(rev,-1.,1.)*(body.lam*ddp/a+body.lam**3*p*dp**2/a**3),0.)
def height(body,l,ax,c):
    C,T,U,k,Q=crown.profile(body,l)
    b,G,B,P,n=crown.roof(Q[:,[0,2]],ax,c)
    dQ=(1-r*k)[:,None]*T[:,[0,2]]
    ddQ=((1-r*k)*k)[:,None]*U[:,[0,2]]-(r*curvature_prime(body,l))[:,None]*T[:,[0,2]]
    return C,T,U,k,b,(G*dQ).sum(axis=1),np.einsum('ni,nij,nj->n',dQ,B,dQ)+(G*ddQ).sum(axis=1)
def wall(body,l,y,ax,c,shift=0.):
    # The cap lift changes only the pure top segment. Its cutoff is defined on the unshifted base.
    C,T,U,k,b,bl,bll=height(body,l,ax,c);w,wl,wll=g.rim_width(l);d=w+.006
    a=.054+.40*(w-.46);al=.4*wl;all_=.4*wll
    t=(y-d)/a;tl=(-wl-t*al)/a;ty=1/a
    tll=(-wll-t*all_-2*tl*al)/a;tly=-al/a**2
    v=np.clip(t,0,1);s,ds,dds=m.sm(t)
    j=np.where(t<0,t,np.where(t>1,.5,v-(2.5*v**4-3*v**5+v**6)))
    jp=1-s;jpp=-ds
    h=d+a*j
    hl=wl+al*j+a*jp*tl;hy=jp
    hll=wll+all_*j+2*al*jp*tl+a*(jpp*tl**2+jp*tll)
    hly=al*jp*ty+a*(jpp*tl*ty+jp*tly);hyy=a*jpp*ty**2
    D=m.raw(l,h,body);D[0]-=C+h[:,None]*ey;D[1]-=T;D[2]-=ey;D[3]-=k[:,None]*U
    V=D.copy();V[1]=D[1]+hl[:,None]*D[2];V[2]=hy[:,None]*D[2]
    V[3]=D[3]+2*hl[:,None]*D[4]+(hl**2)[:,None]*D[5]+hll[:,None]*D[2]
    V[4]=hy[:,None]*D[4]+(hl*hy)[:,None]*D[5]+hly[:,None]*D[2]
    V[5]=(hy**2)[:,None]*D[5]+hyy[:,None]*D[2]
    z=.83*(b-d);zl=.83*(bl-wl);zll=.83*(bll-wll);t=(y-d)/z;tl=(-wl-t*zl)/z;ty=1/z
    s,first,second=m.sm(t);f=1-s;fl=-first*tl;fy=-first*ty
    fll=-second*tl**2+first*(wll+t*zll+2*tl*zl)/z;fly=-second*tl*ty+first*zl/z**2;fyy=-second*ty**2
    X=V*f[None,:,None];X[0]+=C+y[:,None]*ey;X[1]+=T+fl[:,None]*V[0];X[2]+=ey+fy[:,None]*V[0]
    X[3]+=k[:,None]*U+2*fl[:,None]*V[1]+fll[:,None]*V[0]
    X[4]+=fl[:,None]*V[2]+fy[:,None]*V[1]+fly[:,None]*V[0]
    X[5]+=2*fy[:,None]*V[2]+fyy[:,None]*V[0]
    return X
def breaks(body,n):
    o=[0,g.PERIOD,g.LH/2,g.LH,g.LC,g.LC+g.L,g.LH+g.H,.9,g.LH-.9]
    for lo,x,t,V in body.records:
        for h in [0]+([t.length*g.EDGE,t.length*(1-g.EDGE),t.length] if t else []):
            a=lo+h;o.extend([g.LH+a,g.PERIOD-a])
    for s in [-1,1]:
        for v in [g.E,g.E+.01,g.E+.02]:
            a=g.END+s*v
            if 0<=a<=g.LC:o.extend([a,g.LH-a])
    return np.unique(np.r_[o,np.linspace(0,g.PERIOD,n+1)])
def gauss_edges(edges,n):
    h,w=np.polynomial.legendre.leggauss(n);lo=edges[:-1,None];d=np.diff(edges)[:,None]/2
    return (lo+d*(1+h)).ravel(),(d*w).ravel()
def curvature(X):
    _,T,N,B=m.fromW(X);G=T@np.swapaxes(T,1,2);L=np.linalg.cholesky(G);A=np.linalg.solve(L,B);A=np.linalg.solve(L,A.swapaxes(1,2)).swapaxes(1,2)
    return -N,-np.linalg.eigvalsh(A)[:,::-1],np.linalg.norm(np.cross(T[:,0],T[:,1]),axis=1)
def top_jac(xz,ax,c):
    b,G,B,P,n=crown.roof(xz,ax,c);v=np.sqrt(1+(G*G).sum(axis=1));L=np.linalg.cholesky(np.eye(2)[None]+G[:,:,None]*G[:,None,:])
    shape=np.linalg.solve(L,-B/v[:,None,None]);shape=np.linalg.solve(L,shape.swapaxes(1,2)).swapaxes(1,2)
    return v*np.linalg.det(np.eye(2)[None]+r*shape)
def sample_phase(body,n,order,save):
    ax,c=axes(body.lam);ll,wl=gauss_edges(breaks(body,n),order)
    st,z=crown.instantaneous(body,ll,ax,c);C,T,U,k,Q,b,G,B,P,n0,n1,v,phi,p,q=z;w,wp,wpp=g.rim_width(ll)
    speed=(1-r*k)*np.sqrt(1+np.sum(G*T[:,[0,2]],axis=1)**2)
    canal=wl@(r*speed*(phi-r*(p*np.sin(phi)+q*(1-np.cos(phi)))))
    # Green's formula on the real wound inner curve, integrating the parallel ellipsoid area density.
    t,wt=np.polynomial.legendre.leggauss(3*order);t=(t+1)/2;wt=wt/2
    xx=Q[:,0,None]*t;zgrid=np.broadcast_to(Q[:,2,None],xx.shape)
    J=top_jac(np.stack([xx.ravel(),zgrid.ravel()],axis=1),ax,c).reshape(xx.shape)
    roof=wl@((1-r*k)*T[:,2]*Q[:,0]*(J@wt))
    t,wt=np.polynomial.legendre.leggauss(order);t=(t+1)/2;wt=wt/2
    start=w;area=0.;lo=np.inf;hi=-np.inf;peak=None;maxrad=0.;positions=[];normals=[];params=[];eig=[]
    d=w+.006;a=.054+.4*(w-.46);mix_end=d+.83*(b-d)
    intervals=np.sort(np.stack([w,d,np.clip(.5,w,b),np.minimum(d+a,b),mix_end,b],axis=1),axis=1)
    for lower,upper in zip(intervals.T[:-1],intervals.T[1:]):
        y=lower[:,None]+(upper-lower)[:,None]*t;u=np.broadcast_to(ll[:,None],y.shape).ravel();y=y.ravel()
        X=wall(body,u,y,ax,c);N,ev,ar=curvature(X);area+=wl@((upper-lower)*(ar.reshape(len(ll),-1)@wt))
        idx=np.unravel_index(np.argmax(abs(ev)),ev.shape)
        if peak is None or abs(ev[idx])>abs(peak['value']):
            i=idx[0];peak=dict(value=float(ev[idx]),l=float(u[i]),y=float(y[i]),X=X[0,i].tolist(),N=N[i].tolist())
        lo=min(lo,float(ev.min()));hi=max(hi,float(ev.max()));maxrad=max(maxrad,np.linalg.norm(X[0]-[0,0,c],axis=1).max())
        if save:
            positions.append(X[0]);normals.append(N);params.append(np.column_stack((u,y)));eig.append(ev)
    rim=wall(body,ll,w,ax,c);raw=m.raw(ll,w,body);seam=float(np.max(abs(rim-raw)))
    top=wall(body,ll,b,ax,c);test=body.eval(ll,ll*0);test[0]+=b[:,None]*ey
    collar=float(np.max(abs(top-test)))
    total=area+canal+roof
    rec=dict(lam=body.lam,full_wall_area=float(area),canal_area=float(canal),roof_area=float(roof),cap_area=float(total),min_available_upper_pure_height=float(np.min(b-mix_end)),curvature=[lo,hi],peak=peak,wall_max_radius=float(maxrad),rim_order_two_error=seam,upper_pure_order_two_error=collar,phase_axes=ax.tolist(),phase_center=c)
    if save:
        save(dict(X=np.vstack(positions),N=np.vstack(normals),ly=np.vstack(params),kappa=np.vstack(eig)))
    return rec
def main(out):
    start=time.perf_counter();records=[]
    for j,lam in enumerate([1.,.983,.95,.8775,.755,.6325,.51,.3875,.265,.1425,.02]):
        body=g.Body(lam)
        def save(data):np.savez_compressed(out/('mixed-walls-%02d.npz'%j),**data)
        a=sample_phase(body,18,4,None);b=sample_phase(body,26,7,save);records.append([a,b])
        for h,ref in zip([a,b],records[0]):
            h['required_constant_upper_translation']=(ref['cap_area']-h['cap_area'])/g.PERIOD
            h['remaining_pure_height_after_translation']=h['min_available_upper_pure_height']+h['required_constant_upper_translation']
        (out/'mixed-ear-complete-physical-cap-rows.json').write_text(json.dumps(records)+'\n')
        print('MIXED_WALL_CAP',json.dumps(b),flush=True)
    rec=dict(rows=records,scientific_seconds=time.perf_counter()-start)
    (out/'summary.json').write_text(json.dumps(rec)+'\n')
    print('FULL_REAL_EAR_WALL_AREA_RETURN',json.dumps([[v['lam'],v['cap_area'],v['required_constant_upper_translation'],v['remaining_pure_height_after_translation'],v['curvature'],v['rim_order_two_error'],v['upper_pure_order_two_error']] for _,v in records]),flush=True)
if __name__=='__main__':main(Path(sys.argv[3]))
