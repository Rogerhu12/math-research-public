"""Physical spherical-band scalar controls, with intrinsic derivatives independent of material-coordinate scale."""
import numpy as np
import r938_scalar_support_jets_and_periodic_curve_tools as J
import r938_change_the_actual_spherical_radius_with_a_fixed_world_angular_velocity as R

def rim_graphs(path):
    with np.load(path,allow_pickle=False) as a:
        curves=[a['left_X'].copy(),a['right_X'].copy()]
    graphs=[];records=[]
    for X in curves:
        n=X/np.linalg.norm(X,axis=1)[:,None]
        phi=np.unwrap(np.arctan2(n[:,1],n[:,0]));dphi=np.diff(np.r_[phi,phi[0]+2*np.pi])
        if dphi.min()<=0:raise ArithmeticError('The physical rim longitude is not monotone')
        graphs.append(J.interp(phi,n[:,2]))
        records.append(dict(points=len(phi),minimum_longitude_increment=float(dphi.min()),
                            vertical_direction_range=[float(n[:,2].min()),float(n[:,2].max())]))
    return graphs,records

def jet_columns(n,graphs,cfg):
    z=n[:,2];phi=np.arctan2(n[:,1],n[:,0])
    def rim(q):return J.Jet({(0,j):q(phi,nu=j)/(1 if j<2 else 2 if j==2 else 6) for j in range(4)})
    low,high=(rim(q) for q in graphs)
    gap=high.val()-low.val()
    if gap.min()<=0:raise ArithmeticError('The two physical spherical rim graphs cross')
    zz=J.Jet({(0,0):z,(1,0):np.ones_like(z)})
    t=(zz-low)*(high-low)**-1
    e=cfg['spherical_collar'];q=(t-e)*(1/(1-2*e));inside=(q.val()>0)&(q.val()<1)
    q=J.Jet({key:np.where(inside,value,np.clip(value,0,1) if key==(0,0) else 0)
             for key,value in q.c.items()})
    envelope=256*q**4*(1-q)**4;T=[J.Jet.scalar(np.ones_like(z))]
    if cfg['radial_basis']>1:T.append(2*q-1)
    for j in range(2,cfg['radial_basis']):T.append(2*(2*q-1)*T[-1]-T[-2])
    angular=[J.Jet.scalar(np.ones_like(z))]
    for m in range(1,cfg['angular_degree']+1):angular.extend((J.trig_jet(phi,m),J.trig_jet(phi,m,True)))
    fields=[]
    for tr in T:
        for a in angular:
            f=envelope*tr*a
            fields.append(np.stack([np.broadcast_to(f.val(i,j),z.shape) for i,j in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))],axis=1))
    F=np.stack(fields,axis=2)
    return F,dict(spherical_band_fraction_range=[float(t.val().min()),float(t.val().max())],
                   minimum_vertical_direction_gap=float(gap.min()),changed_points=int(inside.sum()))

def physical_partials(S,F):
    n,ns,nu,nss,nsu,nuu=S['nine'];z=n[:,2];a=n[:,0]**2+n[:,1]**2
    gradphi=np.column_stack((-n[:,1]/a,n[:,0]/a,np.zeros_like(a)))
    Hphi=np.zeros((len(a),3,3));Hphi[:,0,0]=2*n[:,0]*n[:,1]/a**2
    Hphi[:,1,1]=-Hphi[:,0,0];Hphi[:,0,1]=Hphi[:,1,0]=(n[:,1]**2-n[:,0]**2)/a**2
    ps=R.dot(gradphi,ns);pu=R.dot(gradphi,nu)
    pss=R.dot(gradphi,nss)+np.einsum('ni,nij,nj->n',ns,Hphi,ns)
    psu=R.dot(gradphi,nsu)+np.einsum('ni,nij,nj->n',ns,Hphi,nu)
    puu=R.dot(gradphi,nuu)+np.einsum('ni,nij,nj->n',nu,Hphi,nu)
    f,fz,fp,fzz,fzp,fpp=(F[:,i] for i in range(6));zs,zu=ns[:,2,None],nu[:,2,None]
    ps,pu=ps[:,None],pu[:,None]
    material=np.stack((f,fz*zs+fp*ps,fz*zu+fp*pu,
        fzz*zs*zs+2*fzp*zs*ps+fpp*ps*ps+fz*nss[:,2,None]+fp*pss[:,None],
        fzz*zs*zu+fzp*(zs*pu+zu*ps)+fpp*ps*pu+fz*nsu[:,2,None]+fp*psu[:,None],
        fzz*zu*zu+2*fzp*zu*pu+fpp*pu*pu+fz*nuu[:,2,None]+fp*puu[:,None]),axis=1)
    sq=np.sqrt(a);phi=np.arctan2(n[:,1],n[:,0])
    Ez=(np.array([0.,0.,1.])[None]-z[:,None]*n)/sq[:,None]
    Ep=np.column_stack((-np.sin(phi),np.cos(phi),np.zeros_like(phi)))
    physical=np.stack((Ez,Ep),axis=1)
    rotation=np.einsum('nai,nbi->nab',S['orth'],physical)
    gg=np.stack((sq[:,None]*fz,fp/sq[:,None]),axis=1)
    hh=np.stack((a[:,None]*fzz-z[:,None]*fz+f,
        fzp+(z/a)[:,None]*fp,fpp/a[:,None]-z[:,None]*fz+f),axis=1)
    gm=np.einsum('nab,nbk->nak',rotation,gg)
    hm=R.matrix(hh.transpose(0,2,1))
    rotated=np.einsum('nai,nkij,nbj->nakb',rotation,hm,rotation)
    # The preceding output has axes point, first, column, second.
    hm=np.stack((rotated[:,0,:,0],rotated[:,0,:,1],rotated[:,1,:,1]),axis=1)
    return material,gm,hm

def prepare(W,B,Bs,Bu,graphs,cfg):
    S=R.spherical_geometry(W);V=R.world_velocity_fields(S,B,Bs,Bu)
    FF,record=jet_columns(S['n'],graphs,cfg);Z,g,H=physical_partials(S,FF)
    F=np.concatenate((S['k'][:,:,None],Z),axis=2)
    k0,g0,H0=R.scalar_forms(S,S['k'][:,:,None])
    k=np.concatenate((k0,Z[:,0]),axis=1);g=np.concatenate((g0,g),axis=2);H=np.concatenate((H0,H),axis=2)
    beta=V['beta'];aa=V['A'];tangent=V['tangent']
    C=np.stack((k*aa[:,0,None]-g[:,0]*beta[:,0,None],
        k*aa[:,1,None]-.5*(g[:,0]*beta[:,1,None]+g[:,1]*beta[:,0,None]),
        k*aa[:,2,None]-g[:,1]*beta[:,1,None]),axis=1)
    D=k*V['normal'][:,None]+g[:,0]*tangent[:,0,None]+g[:,1]*tangent[:,1,None]
    A=dict(k=k,grad=g,H=H,C=C,D=D)
    check=R.strain_forms(S,V,F)
    record.update(maximum_physical_control_gradient=float(np.max(np.linalg.norm(g[:,:,1:],axis=1))),
        maximum_physical_control_hessian_plus_value=float(np.max(abs(np.linalg.eigvalsh(R.matrix(H[:,:,1:].transpose(0,2,1)))))),
        material_chain_rule_agreement={key:float(np.max(abs(A[key]-check[key]))) for key in A})
    if record['maximum_physical_control_hessian_plus_value']>cfg['maximum_control_hessian']:
        raise ArithmeticError('The new physical spherical controls exceed their registered derivative ceiling')
    if max(record['material_chain_rule_agreement'].values())>cfg['chain_rule_tolerance']:
        raise ArithmeticError('Physical and material derivatives of the same new scalar disagree')
    return dict(S=S,V=V,A=A,F=F,record=record)
