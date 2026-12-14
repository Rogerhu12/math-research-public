"""Joint material-coordinate fit on the physically calibrated quartic closed surfaces."""
from r940_solve_two_material_coordinates_over_the_whole_cap_and_retest_each_actual_displaced_foot import *
from r940_measure_the_three_complete_mirror_arcs_and_calibrate_the_actual_eleven_patch_sphere import arc_domain


class AxisCalibration:
    def __init__(self,setup,old,plan,table,records):
        meridian,ir,wr=arc_domain(setup,7,False)
        waist,ia,wa=arc_domain(setup,7,True)
        fm=position_stream(meridian,basis(meridian,old,False),plan,table,records,4)
        fw=position_stream(waist,basis(waist,old,False),plan,table,records,4)
        arcs=[[],[],[]]
        for a,b in zip(fm,fw,strict=True):
            assert a[:2]==b[:2]
            M=a[2][1][:,ir,:]*meridian.N.L
            W=b[2][2][:,0,ia]*waist.N.C
            for data,V in zip(arcs,(M[:,:,0],M[:,:,-1],W)):
                data.append(V.copy())
        self.tangents=[np.asarray(v) for v in arcs]
        self.weights=(wr,wr,wa)
        self.target=np.array([2.286702,2.286702,1.534398])
        assert all(len(v)==285 for v in self.tangents)

    @lru_cache(maxsize=1024)
    def at(self,t):
        link=min(int(t),70)
        x=t-link
        # Interpolate the true Cartesian quartic, then form the squared tangent.
        grid=np.arange(5)/4.
        coeff=np.array([np.prod([(x-y)/(z-y) for y in grid if y!=z]) for z in grid])
        squares=[np.einsum('i,icp->cp',coeff,V[4*link:4*link+5])**2 for V in self.tangents]
        alpha=np.zeros(3)
        for iteration in range(8):
            rows=[];D=[]
            for S,w in zip(squares,self.weights):
                V=S*np.exp(2*alpha[:,None]);speed=np.sqrt(V.sum(0))
                rows.append(w@speed)
                D.append((V/speed)@w)
            err=self.target-np.asarray(rows)
            if np.max(abs(err))<2e-15:
                break
            alpha+=np.linalg.solve(D,err)
        assert abs(err).max()<1e-13
        return np.exp(alpha)


def site_centers(forms,nr,na):
    """Minimize the additive symmetric tensor radius at each exchange pair."""
    real=forms.reshape(3,nr,na,-1)
    both=np.concatenate((real,real[:,:,::-1]*np.array([1.,-1.,1.])[:,None,None,None]),axis=3)
    both=both.reshape(3,nr*na,-1)
    answer=np.empty((3,nr*na))
    for start in range(0,nr*na,160):
        sl=slice(start,start+160)
        a,b,c=both[:,sl]
        m=(a+c)/2;u=(a-c)/2;v=b/ROOT2
        X=(u.max(1)+u.min(1))/2
        Y=(v.max(1)+v.min(1))/2
        for temp in (3.,.7,.18,.045):
            for it in range(6):
                hx=X[:,None]-u;hy=Y[:,None]-v
                r=np.sqrt(hx*hx+hy*hy+(.08*temp)**2)
                gx=hx/r;gy=hy/r
                Hxx=np.zeros(len(X));Hyy=Hxx.copy();Hxy=Hxx.copy()
                dx=Hxx.copy();dy=Hxx.copy();obj=Hxx.copy()
                for val in (m+r,-m+r):
                    high=val.max(1);W=np.exp((val-high[:,None])/temp)
                    total=W.sum(1);W/=total[:,None]
                    obj+=high+temp*np.log(total)
                    h=(W*gx).sum(1);k=(W*gy).sum(1)
                    dx+=h;dy+=k
                    Hxx+=(W*(1-gx*gx)/r).sum(1)+((W*gx*gx).sum(1)-h*h)/temp
                    Hyy+=(W*(1-gy*gy)/r).sum(1)+((W*gy*gy).sum(1)-k*k)/temp
                    Hxy+=-(W*gx*gy/r).sum(1)+((W*gx*gy).sum(1)-h*k)/temp
                Hxx+=1e-4;Hyy+=1e-4
                det=np.maximum(Hxx*Hyy-Hxy*Hxy,1e-12)
                p=-(Hyy*dx-Hxy*dy)/det;q=-(Hxx*dy-Hxy*dx)/det
                step=np.minimum(1.,20./np.maximum(1.,np.hypot(p,q)))
                for backtrack in range(12):
                    r2=np.sqrt((hx+step[:,None]*p[:,None])**2+(hy+step[:,None]*q[:,None])**2+(.08*temp)**2)
                    val2=np.zeros(len(X))
                    for val in (m+r2,-m+r2):
                        high=val.max(1)
                        val2+=high+temp*np.log(np.exp((val-high[:,None])/temp).sum(1))
                    bad=val2>obj+1e-10
                    if not np.any(bad):break
                    step[bad]*=.5
                X+=step*p;Y+=step*q
        r=np.hypot(u-X[:,None],v-Y[:,None])
        mean=((m+r).max(1)+(m-r).min(1))/2
        answer[:,sl]=np.stack((mean+X,ROOT2*Y,mean-X))
    return symmetric(answer.reshape(-1,1),nr,na)


def solve_joint(D,trace,chart,axis):
    nr,na=len(D.N.v),len(D.N.phi);n=nr*na
    clocks=np.unique(np.r_[np.arange(0,285,6),4*np.array([1,5,12,13,20,21,26,35,38,39,43,44,45,46,47,49,52,55,57,59,68]),86,154,186,284]).astype(int)
    mid=trace[-1]*axis.at(71.)[None,:,None,None]
    A,e,b,d=prepare_operator(chart,D.N.v,D.N.phi,mid,D.N.L,D.N.C)
    raw=np.empty((3*n,len(clocks)))
    for i,k in enumerate(clocks):
        Y=trace[k];scale=axis.at(k/4.)[:,None]
        U=scale*Y[1].reshape(3,n)*D.N.L
        V=scale*(Y[2]*((1-D.N.v[:,None])*D.N.C)).reshape(3,n)
        P=U/e;Q=(V-P*b)/d
        raw[:,i]=np.r_[(P*P).sum(0)-1,ROOT2*(P*Q).sum(0),(Q*Q).sum(0)-1]/MU
    H=site_centers(raw,nr,na)
    _,peak=spectral(raw-H,0.)
    baseline=peak.max()
    goal=baseline-9.
    print('REAL_CALIBRATED_TRAINING',baseline,np.quantile(peak,.999),goal,flush=True)
    W=np.zeros((A.shape[1],len(clocks)))
    best=(baseline,W.copy())
    dual=np.zeros_like(raw)
    Z,_=spectral(raw-H,goal)
    for it in range(32):
        if it in (0,8,16,24):
            if it:
                H=site_centers(raw+A@W,nr,na)
                dual.fill(0.)
                Z,_=spectral(raw+A@W-H,goal)
            _,profile=spectral(raw+A@W-H,goal)
            site=np.maximum(profile.max(1)-(goal-6.),0.)
            weight=1.+np.minimum(900.,(site/2.5)**3)
            weight=.5*(weight.reshape(nr,na)+weight.reshape(nr,na)[:,::-1]).ravel()
            ws=np.sqrt(np.tile(weight,3))
            Aw=A.multiply(ws[:,None]).tocsr()
            M=(Aw.T@Aw).tocsc()
            diag=np.maximum(M.diagonal(),1.)
            fact=splu(M+sparse.diags(2e-5*diag,format='csc'))
        W=fact.solve(Aw.T@(ws[:,None]*(Z-dual-raw+H)))
        W[:,-1]=0.
        res=raw+A@W-H
        Z,_=spectral(res+dual,goal)
        _,peak=spectral(res,goal)
        dual+=res-Z
        price=peak.max()
        if price<best[0]:best=(price,W.copy())
        print('JOINT_MATERIAL',it,price,np.quantile(peak,.999),best[0],flush=True)
    table=np.array([np.interp(np.arange(285),clocks,row) for row in best[1]])
    chart.set(table)
    return best[0],clocks.tolist()

def real_screen(axis,setup,old,plan,table,records,chart,points):
    vv,pp=np.array(points).T
    left=np.r_[vv,vv];angle=np.r_[pp,np.pi/2-pp]
    clocks=sorted(set([0.,1.,5.,12.,13.5,20.,21.+.411285846,26.5,35.,39.,43.,43.5,44.,
                       45.,46.75,47.75,49.,52.,55.,57.75,59.,68.,71.]))
    reference=real_pose(setup,old,plan,table,records,vv,pp,71.)*axis.at(71.)[None,:,None]
    U,V=reference[1:3]
    e=np.linalg.norm(U,axis=0);b=(U*V).sum(0)/e;d=np.sqrt((V*V).sum(0)-b*b)
    results=[]
    for step in (0.,.15,.5,1.):
        values=[];minjac=1.;pair=[]
        for t in clocks:
            (v,p),(a,h,c,j)=chart.jets(left,angle,t,step)
            # Floating-point sine roundoff at the meridian endpoints.
            assert v.min()>-1.e-13 and p.min()>-1.e-13 and p.max()<np.pi/2+1.e-13
            v=np.maximum(0.,v);p=np.clip(p,0.,np.pi/2)
            minjac=min(minjac,(a*j-h*c).min())
            jets=real_pose(setup,old,plan,table,records,v,p,t)*axis.at(t)[None,:,None]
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
    axis=AxisCalibration(setup,old,plan,x,records)
    D,cells=training_domain(setup)
    trace=stored(D,old,plan,x,records,4,6,'two-coordinate-training.npy')
    chart=SmoothChart(np.array(setup.sites))
    best,clocks=solve_joint(D,trace,chart,axis)
    np.savez_compressed('full-chart-controls.npz',radial=chart.coefficients[0],angular=chart.coefficients[1],
                        knots=chart.knots,spans=chart.spans)
    del trace
    Path('two-coordinate-training.npy').unlink()
    sites=np.asarray(setup.sites)
    points=[(sites[50]+.103048978*(sites[51]-sites[50]),(6+.5*(1-.306890212))*np.pi/480)]
    for j,k in cells:
        points.append((.5*(sites[k]+sites[k+1]),(j+.5)*np.pi/480))
    for j,k in ((35,72),(45,46),(96,51),(5,51),(93,59),(111,75),(2,49),(7,50),(96,56)):
        points.append((.37*sites[k]+.63*sites[k+1],(j+.62)*np.pi/480))
    results=real_screen(axis,setup,old,plan,x,records,chart,points)
    Path('full-chart-price.json').write_text(json.dumps(dict(linear=best,clocks=clocks,actual=results),default=float))


if __name__=='__main__':
    main()
