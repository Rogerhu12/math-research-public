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



from scipy.interpolate import CubicSpline, PchipInterpolator
from numpy.polynomial import Polynomial

class ArcRegistration:
    """Register all three mirror arc-length coordinates, including a regular polar chart."""
    def __init__(self,axis,sites):
        self.axis=axis
        self.edges=(np.asarray(sites),np.asarray(sites),np.linspace(0.,np.pi/2,241))
        order=7
        nodes,sw=np.polynomial.legendre.leggauss(order)
        self.fractions=np.arange(5)/4
        self.integration=[]
        for index,z in enumerate(nodes):
            others=np.delete(nodes,index)
            lag=Polynomial.fromroots(others)
            anti=(lag/lag(z)).integ()
            self.integration.append((anti(2*self.fractions-1)-anti(-1))/2)
        self.integration=np.array(self.integration)
        self.ref=self.lengths(71.)
        self.chiwidth=.5

    def lengths(self,t):
        link=min(70,int(t));x=t-link
        grid=np.arange(5)/4.
        coeff=np.array([np.prod([(x-y)/(z-y) for y in grid if y!=z]) for z in grid])
        scale=self.axis.at(t)
        curves=[]
        for edges,V in zip(self.edges,self.axis.tangents):
            tang=np.einsum('i,icp->cp',coeff,V[4*link:4*link+5])*scale[:,None]
            speed=np.linalg.norm(tang,axis=0).reshape(len(edges)-1,7)
            lengths=(speed@self.integration)*np.diff(edges)[:,None]
            base=np.r_[0,np.cumsum(lengths[:,-1])]
            coord=edges[:-1,None]+self.fractions*np.diff(edges)[:,None]
            loc=np.r_[coord[:,:-1].ravel(),edges[-1]]
            dist=np.r_[(base[:-1,None]+lengths)[:,:-1].ravel(),base[-1]]
            assert np.all(np.diff(dist)>0)
            curves.append((loc,dist/dist[-1]))
        return curves

    @lru_cache(maxsize=1024)
    def fit(self,t):
        out=[]
        for (x,src),(p,ref) in zip(self.lengths(t),self.ref):
            u=PchipInterpolator(src,x)(ref)-p
            u[0]=u[-1]=0.
            curve=CubicSpline(p,u,bc_type='natural')
            out.append(curve)
        # A global derivative bound on every cubic piece. Distances to both
        # ends vanish, so the displacement is at most this bound times the
        # distance to the nearer end.
        d=max(np.max(3*abs(c.c[0])*np.diff(c.x)**2+
                     2*abs(c.c[1])*np.diff(c.x)+abs(c.c[2])) for c in out)
        keep=min(1.,.0008/max(d,1e-16))
        return out,keep,d

    def jets(self,v,p,t,step):
        (cx,cy,cp),keep,d=self.fit(t)
        step*=keep
        def S(x):return x*x*x*(10+x*(-15+6*x))
        def dS(x):return 30*x*x*(1-x)**2
        # First register the equator. This angular change vanishes in a
        # full neighborhood of each material pole and is even at the waist.
        h=np.clip((v-.25)/.5,0.,1.)
        c=S(h);dc=dS(h)/.5
        ep=cp(p)*step
        phi=p+(1-c)*ep;phiv=-dc*ep;phip=1+(1-c)*step*cp(p,1)
        u,w=step*cx(v),step*cy(v)
        du,dw=step*cx(v,1),step*cy(v,1)
        sn,cs=np.sin(phi),np.cos(phi)
        vref=v+u*cs**2+w*sn**2
        rv=1+du*cs**2+dw*sn**2;rp=2*cs*sn*(w-u)
        r=1-v
        # Near the pole these are concentric ellipses with true positive
        # semiaxis slopes. Their limiting Cartesian derivative is diagonal.
        rx=r-u;ry=r-w
        xx=rx*cs;yy=ry*sn
        radius=np.hypot(xx,yy)
        assert radius.min()>0
        q=np.arctan2(yy,xx)
        xv=-(1+du)*cs;yv=-(1+dw)*sn
        xp=-rx*sn;yp=ry*cs
        vr=1-radius
        vrv=-(xx*xv+yy*yv)/radius
        vrp=-(xx*xp+yy*yp)/radius
        qv=(xx*yv-yy*xv)/radius**2
        qp=(xx*yp-yy*xp)/radius**2
        vnew=vref+c*(vr-vref);theta=phi+c*(q-phi)
        a=(1-c)*rv+c*vrv+dc*(vr-vref);b=(1-c)*rp+c*vrp
        f=c*qv+dc*(q-phi);e=1-c+c*qp
        return (vnew,theta),(a+b*phiv,b*phip,f+e*phiv,e*phip)


def real_screen(axis,setup,old,plan,table,records,chart,points):
    vv,pp=np.array(points).T
    left=np.r_[vv,vv];angle=np.r_[pp,np.pi/2-pp]
    clocks=sorted(set([0.,1.,5.,12.,13.5,20.,21.+.411285846,26.5,35.,39.,43.,43.5,44.,
                       45.,46.75,47.75,49.,52.,55.,57.75,59.,68.,71.]))
    reference=real_pose(setup,old,plan,table,records,vv,pp,71.)*axis.at(71.)[None,:,None]
    U,V=reference[1:3]
    e=np.linalg.norm(U,axis=0);b=(U*V).sum(0)/e;d=np.sqrt((V*V).sum(0)-b*b)
    results=[]
    for step in (0.,.25,.6,1.):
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




def test_mirror_tangents(axis,chart,setup,old,plan,table,records):
    row=[]
    for j,edges in enumerate(chart.edges):
        ref=[];prices=[]
        x=edges[:-1]+.43*np.diff(edges)
        v,p=(x,x*0+j*np.pi/2) if j<2 else (x*0,x)
        for clock in (71.,0.,5.5,21.411285846,38.5,45.3,67.75):
            (a,b),(ur,ua,pr,pa)=chart.jets(v,p,clock,1.)
            jets=real_pose(setup,old,plan,table,records,np.clip(a,0.,1.-1.e-13),np.clip(b,0.,np.pi/2),clock)
            U,V=jets[1:3]*axis.at(clock)[None,:,None]
            R=U*ur+V*pr;T=U*ua+V*pa
            tang,trans=(R,T) if j<2 else (T,R)
            values=np.array([(tang*tang).sum(0),(trans*trans).sum(0)])
            if clock==71.:ref=values
            prices.append(np.max(np.abs(values/ref-1),axis=1).tolist())
        row.append(prices)
        print('REGISTERED_MIRROR_TEST',j,np.max(prices,axis=0)*1e6,flush=True)
    return row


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
    chart=ArcRegistration(axis,setup.sites)
    _,cells=training_domain(setup)
    knots=np.arange(285)/4.
    widths=[chart.fit(t)[2] for t in knots]
    print('ARC_COORDINATE_DERIVATIVE_BOUND',max(widths),'clipped_clocks',sum(u>.0008 for u in widths),flush=True)
    sites=np.asarray(setup.sites)
    points=[(sites[50]+.103048978*(sites[51]-sites[50]),(6+.5*(1-.306890212))*np.pi/480)]
    for j,k in cells:
        points.append((.5*(sites[k]+sites[k+1]),(j+.5)*np.pi/480))
    for j,k in ((35,72),(45,46),(96,51),(5,51),(93,59),(111,75),(2,49),(7,50),(96,56)):
        points.append((.37*sites[k]+.63*sites[k+1],(j+.62)*np.pi/480))
    for v0 in (.01,.15,.25,.45,.68,.8,.94,.99):
        for p0 in np.linspace(0.,np.pi/4,5):points.append((v0,p0))
    mirror=test_mirror_tangents(axis,chart,setup,old,plan,x,records)
    results=real_screen(axis,setup,old,plan,x,records,chart,points)
    Path('registered-mirrors.json').write_text(json.dumps(dict(derivative=max(widths),mirror=mirror,actual=results),default=float))


if __name__=='__main__':
    main()
