"""Change the spatial maps at time corners using chords to two neighboring poses."""
from r940_move_true_radial_material_maps_against_the_active_signed_stresses_on_the_whole_cap import *


def neighbors(j):
    before=j-2 if j>=2 else j+4
    after=j+2 if j<=140 else j-4
    return before,after


def archive_jets(setup,grid,plan,x,az,rad,name):
    D=Domain(setup,setup.sites,az,rad);S=basis(D,grid,False)
    data=np.lib.format.open_memmap(name,mode='w+',dtype='float64',
             shape=(143,6,3,len(D.N.v),len(D.N.phi)))
    for i,(_,_,Y,_) in enumerate(corrected(D,S,plan,x,2)):data[i]=Y
    assert i==142
    data.flush();return D,data


def projected_velocity_factors(D,base,scale):
    zero_co=np.zeros((285,12))
    knots,rs,active,nm,T,spatial,raw,_=make_model(D,base,zero_co)
    ix=np.arange(0,len(D.N.v),3);ia=np.arange(0,len(D.N.phi),2)
    v=D.N.v[ix];lam=D.N.C*(1.-v)[:,None];L=D.N.L
    view=lambda Q:np.moveaxis(Q,1,-1)[:,ix][:,:,ia]
    inner=lambda a,b:np.sum(a*b,axis=-1)
    _,U,V=view(base[142,:3])
    e=np.sqrt(inner(U,U));b=inner(U,V)/e;d=np.sqrt(inner(V,V)-b*b)
    factors=[]
    for j in range(143):
        P,U,V=view(base[j,:3])
        count=[]
        for k,z in enumerate(neighbors(j)):
            # The secant to either neighboring pose remains twice differentiable in space.
            H,Hu,Hv=(view(base[z,:3])-view(base[j,:3]))*scale[j,k]
            count.extend([normalized(2*inner(U,Hu),inner(Hu,V)+inner(U,Hv),2*inner(V,Hv),e,b,d),
                          normalized(2*inner(U,H)/L,inner(V,H)/L,0*d,e,b,d),
                          normalized(0*d,inner(U,H)/lam,2*inner(V,H)/lam,e,b,d)])
        factors.append(count)
    empty=sparse.csr_matrix(spatial[0].shape)
    combined=[sparse.hstack((op,empty),format='csr') for op in spatial]+[sparse.hstack((empty,op),format='csr') for op in spatial]
    coeff,best=solve_common_contacts(raw,np.array(factors),T,combined)
    coeff=(T@coeff).reshape(143,2,len(active),nm)*MU
    out=np.zeros((143,2,4,len(knots)-1,nm))
    for k in range(4):
        values=rs(knots[:-1],nu=k)[:,active]/math.factorial(k)
        out[:,:,3-k]=np.einsum('ri,thim->thrm',values,coeff)
    return knots,out,best


def scalar_jets(knots,poly,v,phi):
    k=np.clip(np.searchsorted(knots,v,side='right')-1,0,len(knots)-2)
    off=(v-knots[k])[:,None];a,b,c,d=poly[:,k]
    H=d+off*(c+off*(b+off*a));R=c+off*(2*b+3*off*a);RR=2*b+6*off*a
    chi,first=cutoff(v);z=np.clip((v-.74)/.18,0,1)
    second=-60*z*(1-z)*(1-2*z)/.18**2
    chi=chi[:,None];first=first[:,None];second=second[:,None]
    modes=2*np.arange(H.shape[-1]);arg=modes[:,None]*phi[None,:]
    C=np.cos(arg);S=-modes[:,None]*np.sin(arg);C2=-(modes[:,None]**2)*C
    P=H*chi;U=H*first+R*chi;UU=H*second+2*R*first+RR*chi
    return [P@C,U@C,P@S,UU@C,U@S,P@C2]


def adjustment(j,D,base,knots,poly,scale):
    corr=np.zeros_like(base[j]);L=D.N.L
    lam=D.N.C*(1.-D.N.v)[:,None]
    for k,z in enumerate(neighbors(j)):
        f,u,v,uu,uv,vv=scalar_jets(knots,poly[j,k],D.N.v,D.N.phi)
        u=u/L;v=v/lam;uu=uu/L**2;uv=uv/(L*lam);vv=vv/lam**2
        H=(base[z]-base[j])*scale[j,k]
        corr[0]+=f*H[0]
        corr[1]+=f*H[1]+u*H[0];corr[2]+=f*H[2]+v*H[0]
        corr[3]+=f*H[3]+2*u*H[1]+uu*H[0]
        corr[4]+=f*H[4]+u*H[2]+v*H[1]+uv*H[0]
        corr[5]+=f*H[5]+2*v*H[2]+vv*H[0]
    return corr


def curvature(Y):
    P,U,V,UU,UV,VV=Y;inner=lambda x,y:np.sum(x*y,axis=0)
    normal=np.cross(U,V,axisa=0,axisb=0,axisc=0)
    norm=np.sqrt(inner(normal,normal));normal/=norm
    E=inner(U,U);F=inner(U,V);G=inner(V,V)
    A=inner(UU,normal);B=inner(UV,normal);C=inner(VV,normal)
    tr=(G*A-2*F*B+E*C)/norm**2
    det=(A*C-B*B)/norm**2
    return float((abs(tr)/2+np.sqrt(np.maximum(0.,tr*tr/4-det))).max())


def half_retest(D,base,knots,poly,scale,amounts):
    ga=[];n=len(D.N.phi)//2+1
    u0,v0=[np.moveaxis(base[142,k,:,:,:n],0,-1) for k in (1,2)]
    e=np.sqrt(np.sum(u0*u0,axis=-1));b=np.sum(u0*v0,axis=-1)/e
    d=np.sqrt(np.sum(v0*v0,axis=-1)-b*b)
    banks=[np.lib.format.open_memmap('vel-'+str(i)+'.npy',mode='w+',dtype='float32',
             shape=(286,3,len(D.N.v),n)) for i in range(len(amounts))]
    cur=np.zeros(len(amounts));exc=np.zeros(len(amounts))
    for j in range(143):
        tilt=adjustment(j,D,base,knots,poly,scale)
        for k,amount in enumerate(amounts):
            Y=base[j]+amount*tilt
            U,V=[np.moveaxis(Y[l],0,-1) for l in (1,2)]
            for side in (0,1):banks[k][2*j+side]=whitened(U,V,e,b,d,side,n)
            cur[k]=max(cur[k],.29866*curvature(Y))
            exc[k]=max(exc[k],amount*np.max(np.sqrt(np.sum(tilt[0]**2,axis=0))))
    angles,W=stress_matrix(16);results={}
    for k,s in enumerate(amounts):
        banks[k].flush();price=all_tangent_price(banks[k],angles,W,.004)
        results[str(s)]=dict(price=price['minimax_ppm'],point=price['point'],focal=cur[k],maxmove=exc[k])
        print('REAL_CORNER_POSITION_TEST',s,results[str(s)],flush=True)
    del banks
    for i in range(len(amounts)):Path('vel-'+str(i)+'.npy').unlink()
    return results


def full_time(setup,old,plan,xx,D,base,knots,poly,scales,amount):
    n=len(D.N.phi)//2+1
    corr=np.lib.format.open_memmap('paired-secants.npy',mode='w+',dtype='float64',shape=base.shape)
    for j in range(143):corr[j]=amount*adjustment(j,D,base,knots,poly,scales)
    mid=np.moveaxis(base[142],1,-1);u0=mid[1,:,:n];v0=mid[2,:,:n]
    e=np.sqrt(np.sum(u0*u0,axis=-1));b=np.sum(u0*v0,axis=-1)/e;g=np.sqrt(np.sum(v0*v0,axis=-1)-b*b)
    t=np.arange(4)/3;BT=np.array([[comb(3,j)*v**j*(1-v)**(3-j) for j in range(4)] for v in t])
    inv=np.linalg.inv(BT);buffer=[];half=0;focus=0.
    bank=np.lib.format.open_memmap('corner-clock.npy',mode='w+',dtype='float32',
                                  shape=(284,7,3,len(D.N.v),n))
    for _,_,Y,_ in corrected(D,basis(D,old,False),plan,xx,6):
        buffer.append(Y)
        if len(buffer)!=4:continue
        controls=[]
        for i,s in enumerate(t):
            Z=buffer[i]+(1-s)*corr[half]+s*corr[half+1]
            focus=max(focus,.29866*curvature(Z))
            controls.append(np.moveaxis(Z[1:3],1,-1))
        y=np.einsum('ij,jkrac->ikrac',inv,np.asarray(controls))
        for side,k in enumerate((slice(0,n),slice(-1,-n-1,-1))):
            U=y[:,0,:,k,:]/e[None,:,:,None]
            V=((1-2*side)*y[:,1,:,k,:]-U*b[None,:,:,None])/g[None,:,:,None]
            field=np.stack((U,V),axis=-2).transpose(1,2,0,3,4)
            gram,_=original_controls(field)
            bank[2*half+side]=gram.transpose(2,3,0,1)
        half+=1;buffer=buffer[-1:]
    assert half==142
    angles,W=stress_matrix(16)
    ans=entire_scaled_price(bank,angles,W)
    ans['sampled_focus_on_six_clocks_per_original_link']=focus
    del bank,corr
    Path('corner-clock.npy').unlink();Path('paired-secants.npy').unlink()
    return ans


def main():
    cfg,af=[json.loads(Path(p).read_text()) for p in sys.argv[1:3]]
    setup=Files(cfg,af);plan=[]
    for filename in sys.argv[3:6]:plan.extend(json.loads(Path(filename).read_text()))
    raw=np.load('lifted-pressure.npz',allow_pickle=False)['x']
    assert hashlib.sha256(raw.astype('<f8').tobytes()).hexdigest()=='5104762fbc49e079f61bc4bfadbf184415fd3d77f9badbbc4a0fc6083cfa0566'
    x=np.zeros((143,raw.shape[1]));x[::2]=raw;x[1::2]=.5*(raw[1:]+raw[:-1])
    ids=[0,4,9,14,19,25,32,39,44,49,53,57,61,65,69,73,76,77,79,82,85,87,90,92,95,97,99,101,102]
    fine=sorted(set(ids+[int((i+j)//2) for i,j in zip(ids,ids[1:]) if j-i>2]))
    old=dict(knots=[setup.sites[i] for i in fine],angular=40)
    D,base=archive_jets(setup,old,plan,x,120,6,'corner-jets.npy')
    scales=np.zeros((143,2))
    for j in range(143):
        for k,z in enumerate(neighbors(j)):
            change=base[z,0]-base[j,0]
            scales[j,k]=1./max(.003,float(np.max(np.sqrt(np.sum(change*change,axis=0)))))
    knots,poly,best=projected_velocity_factors(D,base,scales)
    np.savez_compressed('velocity-position-field.npz',knots=knots,coefficients=poly,normalization=scales)
    del base;Path('corner-jets.npy').unlink()
    D,base=archive_jets(setup,old,plan,x,170,4,'held-jets.npy')
    amounts=[0.,.2,.5,1.];held=half_retest(D,base,knots,poly,scales,amounts)
    stable=[s for s in amounts if s>0 and held[str(s)]['focal']<1. and held[str(s)]['maxmove']<.00005]
    selection=min(stable,key=lambda s:held[str(s)]['price'][1]) if stable else None
    result=dict(half=held,selected=selection,estimated_fit=best)
    if selection is not None:
        result['full_clock']=full_time(setup,old,plan,x,D,base,knots,poly,scales,selection)
        print('REAL_CORNER_FULL_CLOCK',json.dumps(result['full_clock']),flush=True)
    Path('velocity-position-check.json').write_text(json.dumps(result))
if __name__=='__main__':main()
