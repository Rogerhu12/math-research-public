"""Compute local Fourier corrections in true tangent and normal directions on the whole moving cap."""
from r940_include_the_nineteen_dominant_cells_and_the_new_held_out_contact_in_a_true_normal_position_update import *


def native_forms(D,archive):
    nt=len(archive);nr=len(D.N.v);na=len(D.N.phi)
    ds=1./nr;dv=np.gradient(D.N.v,ds,edge_order=2)
    rscale=dv[:,None]*D.N.L
    ascale=(1.-D.N.v[:,None])*D.N.C
    g=np.empty((2*nt,3,nr,na),dtype='float64')
    h=np.empty_like(g)
    for t,Y in enumerate(archive):
        U,V,UU,UV,VV=Y[1:6]
        N=np.cross(U,V,axisa=0,axisb=0,axisc=0)
        N/=np.linalg.norm(N,axis=0)
        g[t]=[(U*U).sum(0)*rscale*rscale,(U*V).sum(0)*rscale*ascale,(V*V).sum(0)*ascale*ascale]
        # The coordinate change in the second radial derivative has a tangential remainder.
        h[t]=[(N*UU).sum(0)*rscale*rscale,(N*UV).sum(0)*rscale*ascale,(N*VV).sum(0)*ascale*ascale]
    sign=np.array([1.,-1.,1.])[None,:,None,None]
    g[nt:]=sign*g[:nt,:,:,::-1]
    h[nt:]=sign*h[:nt,:,:,::-1]
    reference=g.mean(0)
    g-=reference
    return reference,g,h,rscale,ascale


def reflected_window(center,length,end):
    raw=np.arange(center-length//2,center+length//2)
    phase=raw%(2*end)
    return raw,np.minimum(phase,2*end-phase),np.where(phase>end,-1.,1.)


def whiten(raw,e,b,d,sign):
    a=raw[:,0]/(e*e)
    c=(raw[:,1]*sign/e-b*a)/d
    z=(raw[:,2]-b*b*a-2*b*d*c)/(d*d)
    return a,c,z


def local_solution(reference,metric,bending,vgrid,tune):
    nt,_,nr,na=metric.shape
    sr,sa=16,24
    wr=np.hanning(sr+2)[1:-1];wa=np.hanning(sa+2)[1:-1]
    window=wr[:,None]*wa[None,:]
    dangle=np.pi/(2*(na-1))
    raw_r=2*np.pi*np.fft.fftfreq(sr,d=1./nr)[:,None]
    raw_a=2*np.pi*np.fft.rfftfreq(sa,d=dangle)[None,:]
    acc=np.zeros((nt,3,nr,na));weight=np.zeros((nr,na))
    for ir in range(0,nr,sr//2):
        if vgrid[ir]>.93:
            break
        rs,ri,rsgn=reflected_window(ir,sr,nr-1)
        for ia in range(0,na+sa//2,sa//2):
            ia=min(ia,na-1)
            az,ai,asgn=reflected_window(ia,sa,na-1)
            sign=rsgn[:,None]*asgn[None,:]
            A,B,C=reference[:,ir,ia]
            e=np.sqrt(A);b=B/e;d=np.sqrt(C-b*b)
            qx=raw_r/e
            qy=(raw_a-b*qx)/d
            q=np.hypot(qx,qy)
            qsafe=np.maximum(q,1.e-15)
            x=qx/qsafe;y=qy/qsafe
            # The unit perpendicular vector (-y,x) annihilates the Fourier covector.
            block=metric[:,:,ri[:,None],ai[None,:]]
            m0,m1,m2=[np.fft.rfft2(window*field,axes=(-2,-1))
                       for field in whiten(block,e,b,d,sign)]
            a,c,z=whiten(bending[:,:,ir,ia],e,b,d,1.)
            a=a[:,None,None];c=c[:,None,None];z=z[:,None,None]
            gcc=x*x*m0+2*x*y*m1+y*y*m2
            gck=x*y*(m2-m0)+(x*x-y*y)*m1
            gkk=y*y*m0-2*x*y*m1+x*x*m2
            bcc=x*x*a+2*x*y*c+y*y*z
            bck=x*y*(z-a)+(x*x-y*y)*c
            bkk=y*y*a-2*x*y*c+x*x*z
            penalty=tune[0]+tune[1]*q*q
            inv=1./(bkk*bkk+penalty*penalty)
            shared=(gkk*inv).sum(0)/inv.sum(0)
            normal=.5*(gkk-shared)*bkk*inv
            # A positive normal height changes G by -2 times the oriented second form.
            parallel=(-gcc+2*normal*bcc)/(2j*qsafe)
            transverse=(-gck+2*normal*bck)/(1j*qsafe)
            gain=q*q/(q*q+5.**2)
            normal*=gain;parallel*=gain;transverse*=gain
            p=parallel*x-transverse*y
            t=parallel*y+transverse*x
            modes=(normal,e*p,b*p+d*t)
            rv=(rs>=0)&(rs<nr);av=(az>=0)&(az<na)
            r0,r1=rs[rv][[0,-1]];a0,a1=az[av][[0,-1]]
            weights=window[rv][:,av]
            for k,frequency in enumerate(modes):
                real=np.fft.irfft2(frequency,s=(sr,sa),axes=(-2,-1))
                acc[:,k,r0:r1+1,a0:a1+1]+=weights*real[:,rv][:,:,av]
            weight[r0:r1+1,a0:a1+1]+=weights*weights
    acc/=np.maximum(weight,1.e-20)
    ft=nt//2
    return .5*(acc[:ft]+np.array([1.,1.,-1.])[None,:,None,None]*acc[ft:,:,:,::-1])


class CartesianPatch:
    """Project the actual three displacement components once, then reuse their two-jets."""
    matrices=NormalAtlas.matrices

    def __init__(self,D,base,contravariant,rscale,ascale):
        sites=np.asarray(D.f.sites)
        self.knots=np.r_[[0.]*4,sites[1:-1:2][sites[1:-1:2]<.96],[1.]*4]
        self.modes=48
        self.spline=BSpline(self.knots,np.eye(len(self.knots)-4),3,extrapolate=False)
        self.material={}
        radial,angular=self.matrices(D)
        rW=np.sqrt(np.gradient(D.N.v))
        aW=np.sqrt(np.gradient(D.N.phi))
        rfit=[np.linalg.pinv(rW[:,None]*r[0],rcond=1.e-8)*rW for r in radial]
        afit=[np.linalg.pinv(aW[:,None]*a[0],rcond=1.e-8)*aW for a in angular]
        self.coeff=[]
        maxmove=0.;maxfirst=0.
        for i,Y in enumerate(base):
            U=Y[1]*rscale;V=Y[2]*ascale
            A=(U*U).sum(0);B=(U*V).sum(0);C=(V*V).sum(0);det=A*C-B*B
            N=np.cross(U,V,axisa=0,axisb=0,axisc=0)/np.sqrt(det)
            height,pu,pv=contravariant[i]
            W=N*height+U*((C*pu-B*pv)/det)+V*((A*pv-B*pu)/det)
            # The two halves glue exactly at their common middle position.
            W*=min(1.,(len(base)-1-i)/4.)
            amount=np.linalg.norm(W,axis=0).max()
            maxmove=max(maxmove,amount)
            if i==0:maxfirst=amount
            self.coeff.append([rfit[k]@W[k]@afit[k].T for k in range(3)])
        self.coeff=np.asarray(self.coeff)
        scale=min(1.,.000070/max(maxfirst,1.e-20),.0004/max(maxmove,1.e-20))
        self.coeff*=scale
        print('FOURIER_DISPLACEMENT',maxfirst,maxmove,scale,flush=True)

    def change(self,D,k,knots,poly):
        radial,angular=self.matrices(D)
        ch,cp=cutoff(D.N.v)
        z=np.clip((D.N.v-.74)/.18,0.,1.)
        cpp=-60*z*(1-z)*(1-2*z)/.18**2
        lam=D.N.C*(1.-D.N.v[:,None])
        out=[]
        for i,j in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2)):
            fields=[]
            for axis in range(3):
                m=ch[:,None]*radial[axis][i]
                if i>=1:m=m+i*cp[:,None]*radial[axis][i-1]
                if i==2:m=m+cpp[:,None]*radial[axis][0]
                fields.append((m@self.coeff[k,axis]@angular[axis][j].T)/(D.N.L**i*lam**j))
            out.append(fields)
        return np.asarray(out)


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
    records=None
    if Path('belt-quartic.npz').is_file():
        from r940_recover_all_eleven_quartic_footprints_and_enumerate_dominant_actual_material_pressure_directions import restore
        x=np.load('belt-quartic.npz',allow_pickle=False)['x']
        assert x.shape==(285,5649)
        assert hashlib.sha256(x.astype('<f8').tobytes()).hexdigest()=='214acae57f4ed950b02fa58f86b5bc578573c91ce4bbfd79df39c1a2a85adafe'
        records=restore()
        assert len(records)==11 and sum(map(len,records.values()))==68
    D,base=archive(setup,old,plan,x,128,2,6,'fourier-physical-input.npy',records,4)
    reference,metric,bending,rs,az=native_forms(D,base)
    result={}
    for index,tune in enumerate(((.18,.000025),(.6,.00012))):
        coeff=local_solution(reference,metric,bending,D.N.v,tune)
        field=CartesianPatch(D,base,coeff,rs,az)
        del coeff
        np.savez_compressed('actual-fourier-field-'+str(index)+'.npz',knots=field.knots,coefficients=field.coeff)
        target,i,j,_=extended_grid(setup,True)
        sharp=stored(target,old,plan,x,records,4,6,'fourier-sharp.npy')
        pol=np.zeros(285);knots=np.array([0.,1.])
        result['pair_'+str(index)]=sharp_pair(target,sharp,knots,pol,i,j,field=field.change)
        for a in (.03,.15,.50):
            result['near_'+str(index)+'_'+str(a)]=entire(setup,old,plan,x,target,sharp,knots,pol,a,records,field=field.change)
        del sharp,target
        Path('fourier-sharp.npy').unlink()
        held,Y=archive(setup,old,plan,x,170,4,6,'fourier-held.npy',records,4)
        for a in (.03,.15,.50):
            result['held_'+str(index)+'_'+str(a)]=entire(setup,old,plan,x,held,Y,knots,pol,a,records,field=field.change)
        del Y,held
        Path('fourier-held.npy').unlink()
        Path('fourier-physical-results.json').write_text(json.dumps(result,default=float))


if __name__=='__main__':
    main()
