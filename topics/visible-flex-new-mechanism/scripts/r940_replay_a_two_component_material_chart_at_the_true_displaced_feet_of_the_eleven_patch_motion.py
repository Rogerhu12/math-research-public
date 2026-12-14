"""Build a true material diffeomorphism from the coupled symbol and retest the original physical source at its displaced feet."""
from r940_solve_the_shared_cotangent_direction_and_recover_the_actual_tangent_and_normal_position_updates import *
from r940_evaluate_all_six_true_position_jets_on_an_arbitrary_material_waist_chart import paired_domain,paired_raw_jets
from r940_a_shared_material_metric_schur_complement_with_independent_mid_links_and_knot_controls import prepare,update
from r940_eliminate_all_posewise_normal_heights_and_realize_them_by_a_smooth_position_field import local_fit,coordinates


def original_at(D,plan,index,t):
    """The selected member of Domain.visit, with its two real original endpoints."""
    if index<43:
        Q=list(D.quarters(0))
        refs=[None]
        for segment,(speed,coef) in enumerate(D.f.links):
            refs.extend((segment,a,b) for a,b in zip(speed[1:],coef[1:]))
        def vertex(k):
            if k==0:
                return Q[0]+D.field(3,D.f.links[0][1][0])
            l,a,r=refs[k]
            return D.repair((1-a)*Q[l]+a*Q[l+1]+D.field(3,r),k)
        masks=prepare(D.f,D,plan)
        return (1.-t)*update(vertex(index),masks,index)+t*update(vertex(index+1),masks,index+1)
    intervals=sorted(range(1,8),key=lambda k:D.cfg['pairs'][k])
    j,i=divmod(index-43,4)
    section=intervals[j]
    Q=list(D.quarters(section))
    u,v=[D.field(2,k) for k in D.f.steps[section][i]]
    return (1-t)*Q[i]+t*Q[i+1]+4*t*(1-t)*(u+(2*t-1)*v)


def real_pose(setup,old,plan,table,records,v,theta,clock,batch=32):
    from r940_recover_all_eleven_quartic_footprints_and_enumerate_dominant_actual_material_pressure_directions import cylinders,blend
    k=min(70,int(np.floor(clock)));t=clock-k
    weights=np.asarray(blend(t))
    output=np.zeros((6,3,len(v)))
    for i in range(0,len(v),batch):
        sl=slice(i,min(i+batch,len(v)))
        D,ri,ai=paired_domain(setup,v[sl],theta[sl])
        F=original_at(D,plan,k,t)
        F+=basis(D,old,False).apply(weights@table[4*k:4*k+5])
        local=cylinders(D,records)
        for j,w in enumerate(weights):
            if w:
                for u,a,Z in local.get(4*k+j,[]):
                    F[:,:,u,a]+=w*Z
        lam=D.N.C*(1.-v[sl]);L=D.N.L
        factors=np.stack(np.broadcast_arrays(1.,L,lam,L**2,L*lam,lam**2))
        output[:,:,sl]=F[:,:,ri,ai]*factors[:,None,:]
    return output


class MaterialChart:
    def __init__(self,D,Y,cov,rs,az):
        sites=np.asarray(D.f.sites)
        self.knots=np.r_[[0.]*4,sites[1:-1:3][sites[1:-1:3]<.94],[1.]*4]
        self.spl=BSpline(self.knots,np.eye(len(self.knots)-4),3,extrapolate=False)
        self.modes=2*np.arange(32)
        coeff=[]
        for axis in (0,1):
            A=self.spl(D.N.v)
            J=np.eye(A.shape[1])[:,1:]
            if axis==0:
                dd=self.spl(0.,nu=2)
                J[2,0]=-dd[1]/dd[2];J[:,1]=0.
            else:J[0,0]=1.
            angle=np.outer(D.N.phi,self.modes)
            trig=np.cos(angle) if axis==0 else np.sin(angle)
            rw=np.sqrt(np.gradient(D.N.v));aw=np.sqrt(np.gradient(D.N.phi))
            rp=np.linalg.pinv(rw[:,None]*(A@J),rcond=1.e-7)*rw
            ap=np.linalg.pinv(aw[:,None]*trig,rcond=1.e-7)*aw
            co=[]
            for t,F in enumerate(Y):
                U,V=F[1]*rs,F[2]*az
                a=(U*U).sum(0);b=(U*V).sum(0);c=(V*V).sum(0)
                _,pu,pv=cov[t]
                z=(c*pu-b*pv)*(rs/D.N.L) if axis==0 else a*pv-b*pu
                z/=a*c-b*b
                z*=min(1.,(len(Y)-1-t)/4.)
                co.append(J@(rp@z@ap.T))
            coeff.append(co)
        self.co=np.asarray(coeff)
        # Convex hull bounds of the spline derivative times the exact trigonometric envelopes.
        bounds=[]
        for co in self.co:
            der=3*np.diff(co,axis=1)/(self.knots[4:-1]-self.knots[1:-4])[None,:,None]
            max_der=np.abs(der).sum(2).max()
            max_angle=(np.abs(co)*self.modes).sum(2).max()
            # |chi'|<=1.875/.18 on the transition interval.
            max_abs=np.abs(co).sum(2).max()
            bounds.append(max_der+1.875/.18*max_abs+max_angle)
        scale=min(1.,.4/max(bounds))
        self.co*=scale
        print('TRUE_CHART_BOUND',bounds,scale,flush=True)

    def jets(self,v,p,clock,step):
        raw=4*clock;k=min(int(np.floor(raw)),283);a=raw-k
        chi,cp=cutoff(v)
        base=self.spl(v);der=self.spl(v,nu=1)
        mat=chi[:,None]*base
        first=cp[:,None]*base+chi[:,None]*der
        angle=np.outer(p,self.modes)
        ret=[]
        for axis in (0,1):
            z=(1-a)*self.co[axis,k]+a*self.co[axis,k+1]
            trig=np.cos(angle) if axis==0 else np.sin(angle)
            dt=-np.sin(angle)*self.modes if axis==0 else np.cos(angle)*self.modes
            ret.append([step*np.sum((M@z)*T,axis=1) for M,T in ((mat,trig),(first,trig),(mat,dt))])
        r,g=ret
        return (v+r[0],p+g[0]),(1+r[1],r[2],g[1],1+g[2])


def screen(setup,old,plan,table,records,chart,points):
    vv,pp=np.array(points).T
    left=np.r_[vv,vv];angle=np.r_[pp,np.pi/2-pp]
    clocks=sorted(set([0.,1.,5.,12.,13.5,20.,21.+.411285846,26.5,35.,39.,43.,43.5,44.,
                       45.,46.75,47.75,49.,52.,55.,57.75,59.,68.,71.]))
    reference=real_pose(setup,old,plan,table,records,vv,pp,71.)
    U,V=reference[1:3]
    e=np.linalg.norm(U,axis=0);b=(U*V).sum(0)/e;d=np.sqrt((V*V).sum(0)-b*b)
    results=[]
    for step in (0.,.06,.25,.65,1.):
        values=[];minjac=1.;pair=[]
        for t in clocks:
            (v,p),(a,h,c,j)=chart.jets(left,angle,t,step)
            # Floating-point sine roundoff at the meridian endpoints.
            assert v.min()>-1.e-13 and p.min()>-1.e-13 and p.max()<np.pi/2+1.e-13
            v=np.maximum(0.,v);p=np.clip(p,0.,np.pi/2)
            minjac=min(minjac,(a*j-h*c).min())
            jets=real_pose(setup,old,plan,table,records,v,p,t)
            uu,vv0=jets[1],jets[2]
            rawU=uu*a+vv0*c;rawV=uu*h+vv0*j
            for side in (0,1):
                cut=slice(side*len(e),(side+1)*len(e))
                u=rawU[:,cut]/e;z=((1-2*side)*rawV[:,cut]-u*b)/d
                rows=coordinates((u*u).sum(0)-1.,(u*z).sum(0),(z*z).sum(0)-1.)/MU
                values.append(rows)
                if (side==0 and abs(t-21.411285846)<1.e-8) or (side==1 and t==0):
                    pair.append((rawU[:,cut][:,0],(1-2*side)*rawV[:,cut][:,0]))
        forms=np.array(values);prices=[]
        for l in range(len(e)):
            z=forms[:,l];target=(z.max(0)+z.min(0))/2
            _,_,hi,lo=local_fit(z,0.*z,np.zeros(len(z)),target)
            prices.append((lo,hi))
        g0=np.asarray(pair[0])@np.asarray(pair[0]).T;g1=np.asarray(pair[1])@np.asarray(pair[1]).T
        eig=eigvalsh(g1,g0);pairprice=1.e6*np.max(np.abs(eig-1)/(eig+1))
        row=dict(fraction=step,sites=len(e),poses=len(forms),jacobian=float(minjac),sharp_pair=pairprice,
                 sampled_price=np.max(prices,axis=0).tolist(),worst=int(np.argmax(np.array(prices)[:,1])))
        print('EXACT_FOOT_REPLAY',json.dumps(row),flush=True)
        results.append(row)
    return results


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
    sites=np.asarray(setup.sites)
    k=np.array([50,71,58,76]);j=np.array([6,96,106,108])
    v=.3*sites[k]+.7*sites[k+1];theta=(j+.35)*np.pi/480
    for clock in (0.,21.411285846,44.375,70.625):
        one=paired_raw_jets(setup,old,plan,x,v,theta,clock,records,batch=4)
        two=real_pose(setup,old,plan,x,records,v,theta,clock,batch=4)
        error=np.abs(one-two).max(axis=(1,2))
        print('DIRECT_TRUE_CLOCK',clock,error.tolist(),flush=True)
        assert np.max(error)<5.e-7
    D,Y=archive(setup,old,plan,x,128,2,6,'chart-native.npy',records,4)
    reference,metric,bending,rs,az=native_forms(D,Y)
    cov=local_solution(reference,metric,bending,D.N.v,(.6,.00012))
    chart=MaterialChart(D,Y,cov,rs,az)
    np.savez_compressed('whole-true-angular-radial-chart.npz',coefficients=chart.co,knots=chart.knots)
    del cov,metric,bending,Y
    Path('chart-native.npy').unlink()
    centers=[[6,50],[93,60],[30,50],[95,55],[99,60],[3,60],[96,55],[99,76],[96,92],[118,50],[97,92],[31,50],[41,58],[46,58],[93,92],[40,60],[94,60],[92,92],[111,58]]+[[103,59],[104,59],[46,22],[66,58]]
    points=[(sites[50]+.103048978*(sites[51]-sites[50]),(6+.5*(1-.306890212))*np.pi/480)]
    for j,k in centers:
        points.append((.5*sites[k]+.5*sites[k+1],(j+.5)*np.pi/480))
    result=screen(setup,old,plan,x,records,chart,points)
    Path('actual-chart-replay.json').write_text(json.dumps(result,default=float))

if __name__=='__main__':
    main()
