"""Evaluate all six native physical jets at paired scattered material coordinates and compose a material map."""
from r940_replay_continuous_quartic_position_changes_at_the_original_sharp_two_pose_witness import *


def paired_domain(setup,radius,angle):
    radial,ir=np.unique(np.r_[0.,radius],return_inverse=True)
    angles,ia=np.unique(np.r_[0.,np.pi/2,angle],return_inverse=True)
    if len(radial)==1:
        radial=np.r_[radial,.5]
    original=geometry.Nodes.__init__
    body=textwrap.dedent(inspect.getsource(original))
    needle='self.phi=phi=np.linspace(0.,np.pi/2,st["az"]+1)'
    assert body.count(needle)==1
    context=dict(original.__globals__,scattered_angles=angles)
    exec(body.replace(needle,'self.phi=phi=scattered_angles.copy()'),context)
    geometry.Nodes.__init__=context['__init__']
    try:
        D=Domain(setup,np.r_[radial,1.],len(angles)-1,1)
    finally:
        geometry.Nodes.__init__=original
    assert np.array_equal(D.N.phi,angles) and np.allclose(D.N.v,radial,rtol=0.,atol=2.e-15)
    return D,ir[1:],ia[2:]


def paired_raw_jets(setup,old,plan,table,v,theta,clock=0.,records=None,batch=32):
    """Return position,Fv,Ftheta,Fvv,Fvtheta,Fthetatheta in unscaled native coordinates.

    The calculation covers the regular upper quarter chart, 0<=v<1, 0<=theta<=pi/2.
    A chart equal to identity near v=1 inherits the original regular polar two-jet.
    Time is in first-half physical link units. Use the actual symmetries on the other half.
    """
    v,theta=np.broadcast_arrays(v,theta)
    if np.any((v<0)|(v>=1)|(theta<0)|(theta>np.pi/2)) or not 0<=clock<=71:
        raise ValueError("query outside the regular upper quarter chart or the physical clock")
    shape=v.shape
    rv,ra=v.ravel(),theta.ravel()
    result=np.empty((6,3,len(rv)))
    raw=4*clock
    if abs(raw-round(raw))<1.e-14:
        ids=[int(round(raw))];weights=[1.]
    else:
        link=int(np.floor(clock))
        ids=list(range(4*link,4*link+5));moments=np.arange(5)/4;time=clock-link
        weights=[np.prod((time-np.delete(moments,k))/(moment-np.delete(moments,k))) for k,moment in enumerate(moments)]
    coefficients=dict(zip(ids,weights))
    for first in range(0,len(rv),batch):
        sl=slice(first,min(first+batch,len(rv)))
        D,ir,ia=paired_domain(setup,rv[sl],ra[sl])
        part=0.
        for index,(_,_,Y,_) in enumerate(position_stream(D,basis(D,old,False),plan,table,records,4)):
            if index in coefficients:
                part=part+coefficients[index]*Y[:,:,ir,ia]
            if index==ids[-1]:break
        else:raise RuntimeError("incomplete physical clock")
        ang=D.N.C*(1-rv[sl]);L=D.N.L
        scales=np.stack(np.broadcast_arrays(1.,L,ang,L**2,L*ang,ang**2))
        result[:,:,sl]=part*scales[:,None,:]
    return result.reshape((6,3)+shape)


def compose_physical_jets(raw,map_jac,map_hess):
    """The first map index is its target coordinate; Hessian columns are vv,vtheta,thetatheta."""
    y,u,v,uu,uv,vv=raw
    a,b=map_jac[0];c,d=map_jac[1]
    m,n,r=map_hess[0];p,q,s=map_hess[1]
    return np.stack((y,u*a+v*c,u*b+v*d,
                     uu*a*a+2*uv*a*c+vv*c*c+u*m+v*p,
                     uu*a*b+uv*(a*d+b*c)+vv*c*d+u*n+v*q,
                     uu*b*b+2*uv*b*d+vv*d*d+u*r+v*s))


def chart(v,p):
    # A compact waist coordinate change used only to test the reconstruction.
    # Smooth to order two at v=.24 and exactly identity beyond it.
    width=.24;z=np.maximum(0.,1-(v/width)**2)
    P=z**4;P1=-8*v*z**3/width**2
    P2=-8*z**3/width**2+48*v*v*z**2/width**4
    A=v*P;B=P+v*P1;C=2*P1+v*P2
    T=v*v*P;T1=2*v*P+v*v*P1;T2=2*P+4*v*P1+v*v*P2
    ca,sa=np.cos(4*p),np.sin(4*p)
    aa=.008;ba=.024
    target=(v+aa*A*ca,p+ba*T*sa)
    J=np.array([[1+aa*B*ca,-4*aa*A*sa],[ba*T1*sa,1+4*ba*T*ca]])
    H=np.array([[aa*C*ca,-4*aa*B*sa,-16*aa*A*ca],[ba*T2*sa,4*ba*T1*ca,-16*ba*T*sa]])
    return target,J,H


def principal(Y):
    U,V=Y[1:3]
    NN=np.cross(U,V,axisa=0,axisb=0,axisc=0)
    NN/=np.linalg.norm(NN,axis=0)
    dot=lambda a,b:np.sum(a*b,axis=0)
    E,F,G=dot(U,U),dot(U,V),dot(V,V)
    a,b,c=[dot(Q,NN) for Q in Y[3:]]
    den=E*G-F*F
    H=(a*G+c*E-2*b*F)/den;K=(a*c-b*b)/den
    disc=np.sqrt(np.maximum(0.,H*H-4*K))
    return np.stack(((H-disc)/2,(H+disc)/2))


def main():

    cfg,af = [json.loads(Path(p).read_text()) for p in sys.argv[1:3]]
    setup = Files(cfg,af); plan=[]
    for name in sys.argv[3:6]:plan.extend(json.loads(Path(name).read_text()))
    raw=np.load('lifted-pressure.npz',allow_pickle=False)['x']
    assert hashlib.sha256(raw.astype('<f8').tobytes()).hexdigest()=='5104762fbc49e079f61bc4bfadbf184415fd3d77f9badbbc4a0fc6083cfa0566'
    x=np.zeros((143,raw.shape[1])); x[::2]=raw; x[1::2]=.5*(raw[:-1]+raw[1:])
    ids=[0,4,9,14,19,25,32,39,44,49,53,57,61,65,69,73,76,77,79,82,85,87,90,92,95,97,99,101,102]
    ids=sorted(set(ids+[(i+j)//2 for i,j in zip(ids,ids[1:]) if j-i>2]))
    old=dict(knots=[setup.sites[i] for i in ids],angular=40)
    D=Domain(setup,setup.sites,64,2)
    first=next(position_stream(D,basis(D,old,False),plan,x,None,4))[2]
    ir=np.array([0,1,3,10,19,39,50,67,89,101,135,160,193,200])
    ia=np.array([0,64,14,33,63,41,29,2,18,16,37,48,53,11])
    v=D.N.v[ir];theta=D.N.phi[ia]
    raw=paired_raw_jets(setup,old,plan,x,v,theta,batch=5)
    lam=D.N.C*(1.-v);L=D.N.L
    factors=np.stack(np.broadcast_arrays(1.,L,lam,L**2,L*lam,lam**2))
    original=first[:,:,ir,ia]*factors[:,None,:]
    error=np.max(np.abs(original-raw),axis=(1,2))
    assert np.max(error)<3.e-8,error
    v=np.r_[0.,0.,np.linspace(.002,.23,31),.33,.75]
    theta=np.r_[0.,np.pi/2,.04+1.42*np.linspace(0.,1.,31),.33,.74]
    foot,J,H=chart(v,theta)
    raw=paired_raw_jets(setup,old,plan,x,*foot,batch=12)
    composed=compose_physical_jets(raw,J,H)
    det=J[0,0]*J[1,1]-J[0,1]*J[1,0]
    delta=np.abs(principal(composed)-principal(raw)).max()
    assert delta<1.e-9 and det.min()>.9
    # Independently differentiate the composed world positions from true nearby queries.
    v=v[4:23:4];theta=theta[4:23:4];step=3.e-6
    def world(vv,tt):
        foot,_,_=chart(vv,tt)
        return paired_raw_jets(setup,old,plan,x,*foot,batch=8)[0]
    coords=chart(v,theta)
    raw=paired_raw_jets(setup,old,plan,x,*coords[0],batch=8)
    exact=compose_physical_jets(raw,*coords[1:])
    r1=(world(v+step,theta)-world(v-step,theta))/(2*step)
    r2=(world(v,theta+step)-world(v,theta-step))/(2*step)
    first_diff=np.abs(exact[1:3]-np.stack((r1,r2))).max()
    assert first_diff<1.e-4
    output=dict(source='original-40-span initial physical pose',grid_error=error.tolist(),
                minimum_jacobian=float(det.min()),curvature_disagreement=float(delta),
                off_grid_first_jet_check=float(first_diff))
    print('SCATTERED_REAL_JETS',json.dumps(output),flush=True)
    Path('scattered-native-check.json').write_text(json.dumps(output))

if __name__=='__main__':
    main()
