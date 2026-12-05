"""Measure the actual outer parallel of each center graph, including both physical ports and its native material metric."""
import argparse,hashlib,json,time
from pathlib import Path
import numpy as np
from scipy.spatial import cKDTree
import r939_fit_a_positive_horizontal_rolling_center_support_with_a_one_sided_acceleration_budget_and_two_original_spindle_ports as net
import r939_fit_one_induced_tensor_and_two_positive_material_maps_on_five_convex_horizontal_bridges_between_the_protected_wide_waist_and_spherical_disks as earlier
p=net.ports;w=p.world

def chart(body,x,u,r):
    l,lp,_=w.stopped(x,.004);dr,rp,_=w.stopped(1-x,.0016);rr=1-dr
    a=(x-l)/(rr-l);ap=(1-lp-a*(rp-lp))/(rr-l)
    WL=body.wide.raw(body.wide.ta+body.L*l,u+body.beta)
    WR=body.cap.upper(body.L*rr,u,body.L)
    L,LJ,la=p.from_jet(WL,r);R,RJ,ra=p.from_jet(WR,r)
    la=u+body.beta+np.angle(np.exp(1j*(la-u-body.beta)));ra=u+body.beta+np.angle(np.exp(1j*(ra-u-body.beta)))
    def mix(A,B,Ax,Bx,Au,Bu):
        return (1-a)*A+a*B,(1-a)*Ax*body.L*lp+a*Bx*body.L*rp+ap*(B-A),(1-a)*Au+a*Bu
    return np.array([mix(LJ[0],RJ[0],LJ[1],RJ[1],LJ[2],RJ[2]),mix(la,ra,LJ[3],RJ[3],LJ[4],RJ[4])])

def read(B,C,left,right,z,t,width):
    A=np.empty((6,len(z)));a=z<=B.z0;b=z>=B.z1;inside=~(a|b)
    if a.any():A[:,a]=left.section(z[a],t[a])
    if b.any():A[:,b]=right.section(z[b],t[b])
    if inside.any():A[:,inside]=B.evaluate(C,z[inside],t[inside])
    for sg,s,hard in ((1,B.z0,left),(-1,B.z1,right)):
        x=sg*(z-s)/width
        sub=(x>0)&(x<1)
        if not sub.any():continue
        # The donor is retained on the first eighth of the physical width.
        v=np.clip((x[sub]-.125)/.875,0,1);rate=sg/(width*.875)
        f=v**3*(10+v*(-15+6*v));d=30*v**2*(1-v)**2*rate;dd=60*v*(1-v)*(1-2*v)*rate**2
        orig=hard.section(z[sub],t[sub]);diff=A[:,sub]-orig
        V=orig+f*diff;V[1]+=d*diff[0];V[2]+=2*d*diff[1]+dd*diff[0];V[4]+=d*diff[3];A[:,sub]=V
    return A

def geom(A,z,t,r,J):
    h,v,k,g,b,rho=A;a=np.hypot(1.,v);q=v/a
    e=np.column_stack((-np.sin(t),np.cos(t),0*t));n=np.column_stack((np.cos(t),np.sin(t),0*t));vert=n*0;vert[:,2]=1.
    Y=h[:,None]*n+g[:,None]*e+z[:,None]*vert;N=(n-v[:,None]*vert)/a[:,None]
    normalized=-(v[:,None]*n+vert)/a[:,None]**3
    Nz=normalized*k[:,None];Nt=normalized*b[:,None]+e/a[:,None]
    dN=np.stack((Nz,Nt),axis=1);T=np.stack((v[:,None]*n+b[:,None]*e+vert,rho[:,None]*e),axis=1)+r*dN
    X=Y+r*N;I=T@T.transpose(0,2,1);II=T@dN.transpose(0,2,1)
    II=(II+II.transpose(0,2,1))/2
    L=np.linalg.inv(np.linalg.cholesky(I));kk=np.linalg.eigvalsh(L@II@L.transpose(0,2,1))
    U=J@T;G=U@U.transpose(0,2,1)
    return X,N,G,kk,T,Y,np.stack((rho,k/a**3,1-2*r*k/a**3),axis=1)

def balls(X,N,hard,r):
    X=np.vstack((X,hard[0]));N=np.vstack((N,hard[1]))
    reflect=np.array([1.,1.,-1.]);X=np.vstack((X,X*reflect));N=np.vstack((N,N*reflect))
    tr=cKDTree(X);rows=[]
    for sign in (-1,1):
        di,ii=tr.query(X+sign*r*N,k=4)
        valid=np.linalg.norm(X[:,None,:]-X[ii],axis=-1)>1e-9
        d=np.where(valid,di,np.inf).min(axis=1)
        ix=int(np.argmin(d));rows.append(dict(sign=sign,penetration=float(r-d[ix]),index=ix))
    ids=np.unique(np.r_[np.linspace(0,len(X)-1,min(300,len(X))).astype(int),np.argmax(abs(X),axis=0)])
    D=max(np.linalg.norm(X-X[i],axis=1).max() for i in ids)
    return rows,float(D),float(np.linalg.norm(X,axis=1).max()),float(abs(X[:,1]).max())

def main():
    ap=argparse.ArgumentParser()
    for k in ('config','input','out'):ap.add_argument('--'+k,type=Path,required=True)
    args=ap.parse_args();cfg=json.loads(args.config.read_bytes());o=cfg['horizontal_centers']
    args.out.mkdir(exist_ok=True);start=time.perf_counter_ns();doc=dict(status='measuring new complete inner center ports',worlds=[])
    def write():doc.update(elapsed_ns=time.perf_counter_ns()-start);(args.out/'summary.json').write_text(json.dumps(doc,allow_nan=False)+'\n')
    def save(name,**kw):
        f=args.out/name;np.savez_compressed(f,**kw);raw=f.read_bytes()
        return dict(name=name,bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest())
    try:
        doc['hard_cap']=p.cap_certificate();write()
        ref=cfg['native']['samples'];f=args.input/'native'/ref['name'];raw=f.read_bytes()
        assert len(raw)==ref['bytes'] and hashlib.sha256(raw).hexdigest()==ref['sha256']
        with np.load(f,allow_pickle=False) as s:data=dict(s)
        r=.2997;wide,lo,ring=p.source(data,cfg['shifted']['ring'],r);left=p.Donor(wide,False,r);initial={}
        doc.update(lower_center_cut=lo,center_ring_heights=ring,radius=r);write()
        for i,t in enumerate(cfg['velocity_motion']['times']):
            body=w.Body(wide,t,1.68);rgt=p.Donor(body.sp,True,r)
            hi=body.H-body.S*body.h+(body.S*body.h-r)*np.cos(body.q/body.h+.012)
            B=net.Basis(lo,hi,o['radial_spans'],o['angular_steps'])
            radius=1.4985+.16*w.previous.parent.smooth(t);slab=.740+.22*w.previous.parent.smooth(t)
            C,stats=net.fit(B,left,rgt,r,radius,slab,o['port_directions'])
            rec=dict(time=t,center_heights=[lo,hi],net=stats,layouts=[],controls=save(f'center-net-{i}.npz',C=C,knots=B.t,heights=[lo,hi]))
            doc['worlds'].append(rec);write()
            hx,hn=earlier.cloud(wide,body,data)
            hard_height=hx[:,2]-r*hn[:,2]
            retained=(hard_height<=lo)|(hard_height>=hi)
            hard=hx[retained],hn[retained]
            for il,(nx,nu) in enumerate(o['layouts']):
                x,u=np.meshgrid(np.unique(np.r_[np.linspace(0,1,nx),.0045,.012,.023,.043,.96,.978,.989,.997]),2*np.pi*(np.arange(nu)+.19+.12*il)/nu,indexing='ij')
                dims=x.shape;x=x.ravel();u=u.ravel()
                coords=chart(body,x,u,r);J=coords[:,1:].transpose(2,1,0);z,phi=coords[:,0]
                A=read(B,C,left,rgt,z,phi,o['width'])
                X,N,G,kk,T,Y,checks=geom(A,z,phi,r,J)
                if i==0:initial[il]=G.copy()
                L=np.linalg.inv(np.linalg.cholesky(initial[il]));ev=np.linalg.eigvalsh(L@G@L.transpose(0,2,1))
                pballs,D,R,sl=balls(X,N,hard,r)
                bad=int(np.argmax(abs(kk))//2)
                lr=dict(dims=dims,physical=save(f'outer-parallel-{i}-{il}.npz',X=X,N=N,G=G,principal=kk,z_center=z,normal_angle=phi,x=x,u=u,Y=Y,support=A,T=T),
                        eig=[float(ev.min()),float(ev.max())],curvature=float(abs(kk).max()),peak=[float(x[bad]),float(z[bad]),float(phi[bad])],
                        chart_jacobian=float(np.linalg.det(J).min()),center_minimum_radius=float(checks[:,0].min()),
                        center_maximum_normal_acceleration=float(checks[:,1].max()),minimum_outer_height_rack=float(checks[:,2].min()),
                        two_ball_tests=pballs,diameter_witness=D,origin_radius=R,halfwidth=sl)
                if i==0:lr['initial_induced_metric']=save(f'center-first-form-{il}.npz',G=G)
                rec['layouts'].append(lr);write()
        doc.update(status='complete',scope='Finite true center and outer normals, full first forms and principal curvatures on two original material grids at five times. The finite positive coefficient constraints are separate from the open donor grafts and the numerical regression to the original analytic shoulder.');write()
    except BaseException as e:doc.update(status='partial',issue=repr(e));write();raise

if __name__=='__main__':main()
