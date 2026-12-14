"""Restore both components of the waist metric on the moving, calibrated shape and extend them across its full material disk."""
from scipy.fft import dst, dct
from scipy.interpolate import CubicHermiteSpline
from r940_open_the_initial_and_terminal_shapes_and_recalibrate_the_three_arc_lengths_inside_the_full_metric_solve import *


class WaistRegistration:
    def __init__(self, setup, old, plan, table, records, chart, flat, field, axis):
        self.chart, self.flat, self.field, self.axis = chart, flat, field, axis
        self.n = 960
        self.nodes = np.linspace(0., np.pi/2, self.n+1)
        D, rv, ap = paired_domain(setup, [0.], self.nodes)
        self.trace = []
        factors = np.array([1., D.N.L, D.N.C, D.N.L**2, D.N.L*D.N.C, D.N.C**2])
        for k, t, F, Z in position_stream(D,basis(D,old,False),plan,table,records,4):
            self.trace.append(F[:,:,rv[0],ap]*factors[:,None,None])
        self.trace = np.asarray(self.trace)
        assert self.trace.shape == (285,6,3,len(self.nodes))
        self.reference = self.edge(71.)
        self.checks = []
        self.min_gain = 1.

    @lru_cache(maxsize=384)
    def edge(self, time):
        k = min(70,int(time))
        x = time-k
        grid = np.arange(5)/4.
        weights = np.array([np.prod([(x-z)/(j-z) for z in grid if z!=j]) for j in grid])
        Y = np.einsum('i,ijak->jak',weights,self.trace[4*k:4*k+5])
        v, p = 0*self.nodes, self.nodes
        Y = self.field.map(self.flat.map(Y,v,p,time),v,p,time,1.)*self.axis.actual(time,1.)[None,:,None]
        U,V = Y[1:3]
        speed = np.linalg.norm(V,axis=0)
        radial = np.linalg.norm(U,axis=0)
        def positive_hermite(values,slopes):
            # The four cubic Bernstein controls on each interval stay positive.
            allowance = .4*values.min()
            movement = np.max(abs(slopes))*np.diff(p).max()/3.
            return CubicHermiteSpline(p,values,slopes*min(1.,allowance/max(movement,1.e-30)))

        angle_speed = positive_hermite(speed,np.sum(V*Y[5],axis=0)/speed)
        radial_speed = positive_hermite(radial,np.sum(U*Y[4],axis=0)/radial)
        arc = angle_speed.antiderivative()
        assert speed.min() > .3 and radial.min() > .3
        return arc, radial_speed, float(np.max(abs(np.sum(U*V,axis=0)/speed/radial)))

    @lru_cache(maxsize=384)
    def coefficients(self,t):
        nodes,n = self.nodes,self.n
        A,R,cross = self.edge(t)
        A0,R0,_ = self.reference
        target = A0(nodes)*A(nodes[-1])/A0(nodes[-1])
        samples = A(nodes)
        assert np.min(np.diff(samples)) > 0.
        indices = np.clip(np.searchsorted(samples,target)-1,0,n-1)
        a,b = nodes[indices],nodes[indices+1]
        root = a+(target-samples[indices])*(b-a)/(samples[indices+1]-samples[indices])
        for i in range(4):
            root = np.clip(root-(A(root)-target)/A(root,nu=1),a,b)
        root[0],root[-1] = nodes[0],nodes[-1]
        assert abs(A(root)-target).max()<2.e-14
        factor = R0(nodes)/R(root)
        (_,angles),(dv,dp,av,ap) = self.chart.jets(0*nodes,nodes,t,1.)
        delta = root-angles
        coeff_ang = np.r_[0.,dst(delta[1:-1],type=1)/n,0.]
        coeff_rad = dct(factor-dv,type=1)/n
        coeff_rad[[0,-1]] *= .5
        modes = 2*np.arange(n+1)
        true_prime = (A0(nodes,nu=1)/A(root,nu=1))*(A(nodes[-1])/A0(nodes[-1]))
        recovered = ap+np.cos(np.outer(nodes,modes))@(modes*coeff_ang)
        self.checks.append([t,float(abs(A(nodes[-1])-A0(nodes[-1]))),
                            float(abs(recovered-true_prime).max()),float(cross)])
        return modes, coeff_ang, coeff_rad

    def jets(self,v,p,t,rate,strength):
        v,p=np.asarray(v),np.asarray(p)
        (rv,pa),(rr,rp,ar,ap) = self.chart.jets(v,p,t,1.)
        if strength==0:
            return (rv,pa),(rr,rp,ar,ap)
        modes,angular,radial = self.coefficients(t)
        lam = np.hypot(3.,rate*modes)
        # This bound on each row of d(new chart)-d(old chart) holds on the
        # full disk. Adaptive scaling makes every time a diffeomorphism.
        cutoff_slope = 1.875/.23
        radial_row = np.sum(abs(radial)*(1.2+1.3*(cutoff_slope+modes)/lam))
        angular_row = np.sum(abs(angular)*(modes+lam/np.e+cutoff_slope))
        gain = min(1.,.2/max(radial_row,angular_row,1.e-30))
        strength *= gain
        self.min_gain = min(self.min_gain,gain)
        u = v[:,None]*lam[None,:]
        exp = np.exp(-u)
        kernel = (1+u)*exp
        derivative = -u*lam[None,:]*exp
        chi,cp,cpp = self.field.turn((.86-v)/.23,1.)
        cp = -cp/.23
        K = chi[:,None]*kernel
        Kv = cp[:,None]*kernel+chi[:,None]*derivative
        sine,cosine = np.sin(np.outer(p,modes)),np.cos(np.outer(p,modes))
        m = (K*cosine)@radial
        mp = -(K*sine)@(modes*radial)
        mv = (Kv*cosine)@radial
        a = (K*sine)@angular
        da = (K*cosine)@(modes*angular)
        av = (Kv*sine)@angular
        return (rv+strength*v*m,pa+strength*a), (rr+strength*(m+v*mv),rp+strength*v*mp,
                                                  ar+strength*av,ap+strength*da)


def audit(setup,old,plan,table,records,flat,field,axis,chart,gauge):
    sites = np.asarray(setup.sites)
    v_coarse = [0.,flat.eps/2,flat.eps,.0007,.002,.005,.012,.024,.048,.085,.14,.21,.29,.45,.64,.84,.954]
    angles = [.0,.008,.019,.035,.052,.06108652,.083,.131,.25,.384,.56,.785]
    points = [(v,p) for v in v_coarse for p in angles]
    for j,k in [(6,50),(93,59),(96,51),(45,46),(111,75),(5,51),(167,66),(107,51),(236,57)]:
        points.append((.63*sites[k]+.37*sites[k+1],(j+.52)*np.pi/480))
    v0,p0 = np.asarray(points).T
    # The two reflected poses describe the original and exchanged time halves.
    v,p = np.r_[v0,v0],np.r_[p0,np.pi/2-p0]
    fac = np.r_[np.ones(len(v0)),-np.ones(len(v0))]
    tlist = [0.,1.,5.,12.,13.5,20.,21.411285846,26.5,35.,39.,43.,43.5,44.,
             45.,46.75,47.75,49.,52.,55.,57.75,59.,68.,71.]
    Yref = flat.map(real_pose(setup,old,plan,table,records,v0,p0,71.),v0,p0,71.)
    Yref *= axis.actual(71.,1.)[None,:,None]
    U,V = Yref[1:3]
    e = np.tile(np.linalg.norm(U,axis=0),2)
    b = np.tile(np.sum(U*V,axis=0)/e[:len(v0)],2)
    d = np.tile(np.sqrt(np.sum(V*V,axis=0)-b[:len(v0)]**2),2)
    cases = [(1.,0.),(.6,1.),(1.35,1.),(3.,1.),(1.35,.45)]
    result = []
    for rate,strength in cases:
        maxima = np.full((3,),-1.); details = [None]*3
        jac = 1.; upper_curvature=0.; spectra=[]
        for t in tlist:
            (vr,pr),(rr,rp,ar,ap)=gauge.jets(v,p,t,rate,strength)
            assert vr.min()>-1.e-12 and pr.min()>-1.e-12 and pr.max()<np.pi/2+1.e-12
            vr=np.maximum(vr,0.);pr=np.clip(pr,0.,np.pi/2)
            jac=min(jac,float(np.min(rr*ap-rp*ar)))
            Y=real_pose(setup,old,plan,table,records,vr,pr,t)
            Y=field.map(flat.map(Y,vr,pr,t),vr,pr,t,1.)*axis.actual(t,1.)[None,:,None]
            upper_curvature=max(upper_curvature,float(curvature(Y).max()))
            u=(Y[1]*rr+Y[2]*ar)/e
            z=(fac*(Y[1]*rp+Y[2]*ap)-u*b)/d
            c=(u*u).sum(0)-1.;f=(u*z).sum(0);g=(z*z).sum(0)-1.
            forms=coordinates(c,f,g)/MU
            spectra.extend(np.split(forms,2))
            cost=(np.abs(c+g)+np.hypot(c-g,2*f))/(2*MU)
            for i,mask in enumerate((v==0,(v>0)&(v<=.05),v>.05)):
                mid=np.flatnonzero(mask);k=mid[np.argmax(cost[mid])]
                if cost[k]>maxima[i]:
                    maxima[i]=cost[k];details[i]=(t,int(k>=len(v0)),float(v[k]),float(p[k]))
        fits=[]
        for k in range(len(v0)):
            forms=np.array([row[k] for row in spectra]);center=(forms.max(0)+forms.min(0))/2
            a,beta,hi,lo=local_fit(forms,0.*forms,np.zeros(len(forms)),center)
            fits.append((lo,hi))
        arg=int(np.argmax(np.array(fits)[:,1]))
        row=dict(rate=rate,strength=strength,sites=len(v0),poses=len(tlist)*2,waist=details[0],inner=details[1],
                 outer=details[2],fixed= maxima.tolist(),free=np.max(fits,axis=0).tolist(),free_site=points[arg],
                 jacobian=jac, sample_curvature=upper_curvature)
        result.append(row)
        print('TRUE_WAIST_AND_FULL_DISK',json.dumps(row),flush=True)
    print('ARC_INVERSE_INTERPOLATION_RETEST',np.max(np.asarray(gauge.checks)[:,1:],axis=0).tolist(),'gain',gauge.min_gain,flush=True)
    return result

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
    flat=AxialChange(setup,old,plan,x,records)
    field=FreeField()
    axis=OpenCalibration(setup,old,plan,x,records,flat,field)
    saved=np.load('full-chart-controls.npz',allow_pickle=False)
    field.co=saved['world']
    chart=SmoothChart(np.array(setup.sites))
    chart.coefficients=[saved['radial'],saved['angular']]
    assert np.array_equal(chart.knots,saved['knots']) and np.array_equal(field.knots,saved['world_knots'])
    gauge=WaistRegistration(setup,old,plan,x,records,chart,flat,field,axis)
    out=audit(setup,old,plan,x,records,flat,field,axis,chart,gauge)
    Path('true-waist-and-disk.json').write_text(json.dumps(out))
if __name__=='__main__':
    main()
