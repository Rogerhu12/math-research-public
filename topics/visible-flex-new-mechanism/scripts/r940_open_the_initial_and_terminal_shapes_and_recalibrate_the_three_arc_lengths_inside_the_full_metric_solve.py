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



class PhysicalField:
    """Three compact Cartesian amplitudes with a zero two-jet on every mirror."""
    def __init__(self):
        self.knots=np.r_[[0.]*4,[.04,.105,.17,.225,.27,.33,.43,.59,.77],[1.]*4]
        self.spl=BSpline(self.knots,np.eye(len(self.knots)-4),3)
        self.az=12
        self.n=(len(self.knots)-4)*(self.az+1)

    @staticmethod
    def turn(x,width):
        t=np.clip(x/width,0.,1.)
        return (t**3*(10.-15*t+6*t*t),
                30*t*t*(1-t)**2/width,
                60*t*(1-t)*(1-2*t)/width**2)

    def rows(self,v,p):
        v=np.asarray(v);p=np.asarray(p)
        r=[self.spl(v,nu=i) for i in range(3)]
        rv=self.turn(v,.045);rx=self.turn(.97-v,.085)
        sw=[rv[0]*rx[0],rv[1]*rx[0]-rv[0]*rx[1],rv[2]*rx[0]-2*rv[1]*rx[1]+rv[0]*rx[2]]
        radial=[r[0]*sw[0][:,None],r[0]*sw[1][:,None]+r[1]*sw[0][:,None],
                r[0]*sw[2][:,None]+2*r[1]*sw[1][:,None]+r[2]*sw[0][:,None]]
        a,da=angle_basis(p,self.az,False);d2=np.zeros_like(a)
        x=2*self.az*p/np.pi
        for k in range(-2,self.az+3):
            d=abs(x-k)
            j=k%(2*self.az);j=min(j,2*self.az-j)
            d2[:,j]+=(np.maximum(2-d,0)-4*np.maximum(1-d,0))*(2*self.az/np.pi)**2
        l=self.turn(p,.032);h=self.turn(np.pi/2-p,.032)
        e=l[0]*h[0];de=l[1]*h[0]-l[0]*h[1];dde=l[2]*h[0]-2*l[1]*h[1]+l[0]*h[2]
        angular=[a*e[:,None],a*de[:,None]+da*e[:,None],a*dde[:,None]+2*da*de[:,None]+d2*e[:,None]]
        return radial,angular

    def set(self,co):
        co=co.T.reshape(-1,3,len(self.knots)-4,self.az+1)*MU
        limit=np.max(abs(co))
        scale=min(1.,.00040/max(limit,1e-30))
        self.co=co*scale
        print('ACTUAL_CARTESIAN_BUDGET',limit,scale,flush=True)

    def map(self,F,v,p,t,step):
        u=t*4;i=min(283,int(u));a=u-i
        co=((1-a)*self.co[i]+a*self.co[i+1])*step
        r,b=self.rows(v,p)
        vals=np.array([np.einsum('ij,cjk,ik->ci',r[k],co,b[l]) for k,l in ((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))])
        vals[0]+=1.
        X,U,V,uu,uv,vv=F
        z,dv,da,dvv,dva,daa=vals
        return np.array([X*z,U*z+X*dv,V*z+X*da,uu*z+2*U*dv+X*dvv,
                         uv*z+U*da+V*dv+X*dva,vv*z+2*V*da+X*daa])

    def operators(self,D):
        r,b=self.rows(D.N.v,D.N.phi)
        return [sparse.kron(sparse.csr_matrix(r[i]),sparse.csr_matrix(b[j]),format='csr')
                for i,j in ((0,0),(1,0),(0,1))]


def world_operator(F,C,Q,Z,Zr,Za):
    def row(weight,B):return B.multiply(weight[:,None]).tocsr()
    blocks=[]
    for f,c,d in zip(F,C,Q):
        top=row(2*c*c,Z)+row(2*c*f,Zr)
        mixed=row(2*c*d,Z)+row(d*f,Zr)+row(c*f,Za)
        bot=row(2*d*d,Z)+row(2*d*f,Za)
        blocks.append(sparse.vstack((top,ROOT2*mixed,bot),format='csr'))
    return sparse.hstack(blocks,format='csr')



from scipy.linalg import cho_factor,cho_solve


def gate(z):
    z=np.asarray(z)
    x=np.clip(z,0.,1.)
    u=np.maximum(0.,1.-x*x)
    return u**3,-6*x*u**2,(-6*u**2+24*x*x*u)


class AxialChange:
    """Cancel the meridional normal curvature at both physical axial feet."""
    eps=1.e-5
    half=.014
    width=.034

    def __init__(self,setup,old,plan,table,records):
        D,ir,ip=paired_domain(setup,[0.],[0.,np.pi/2])
        self.positions=[]
        for k,t,Y,Z in position_stream(D,basis(D,old,False),plan,table,records,4):
            self.positions.append([[Y[0,i,ir[0],ip[i]],Y[3,i,ir[0],ip[i]]*D.N.L**2] for i in range(2)])
        self.positions=np.array(self.positions)

    def ratio(self,t):
        link=min(70,int(t));x=t-link;z=np.arange(5)/4.
        w=np.array([np.prod([(x-a)/(b-a) for a in z if a!=b]) for b in z])
        X=np.einsum('i,ijk->jk',w,self.positions[4*link:4*link+5])
        return -X[:,1]/X[:,0]

    def profile(self,v):
        e,h=self.eps,self.half;H=2*h
        B=e*(h-e)/(H*(H-h));A=-(e+B*H)/h
        vals=np.zeros((3,len(v)))
        for radius,weight in zip((e,h,H),(1.,A,B)):
            x=v/radius;y=np.clip(x,0.,1.)
            i0=y-y**3+.6*y**5-y**7/7
            i1=y**2/2-.75*y**4+.5*y**6-y**8/8
            vals+=weight*np.stack((radius**2*(x*i0-i1),radius*i0,gate(x)[0]))
        vals/=1+A+B
        vals[:,v>=H]=0.
        return vals

    def map(self,F,v,p,t):
        v,p=np.asarray(v),np.asarray(p)
        z,d,dd=self.profile(v)
        vals=np.zeros_like(F)
        for a,(q,sign) in enumerate(((p,1.),(np.pi/2-p,-1.))):
            w,w1,w2=gate(q/self.width)
            w1*=sign/self.width;w2/=self.width**2
            vals[:,a]=self.ratio(t)[a]*np.stack((z*w,d*w,z*w1,dd*w,d*w1,z*w2))
        return multiply(F,vals)


def multiply(F,vals):
    X,U,V,uu,uv,vv=F
    z,dv,da,dvv,dva,daa=vals
    z=1+z
    return np.array([X*z,U*z+X*dv,V*z+X*da,uu*z+2*U*dv+X*dvv,
                     uv*z+U*da+V*dv+X*dva,vv*z+2*V*da+X*daa])


class FreeField(PhysicalField):
    def __init__(self):
        super().__init__()
        self.n=(len(self.knots)-6)*(self.az+1)

    def rows(self,v,p):
        v,p=np.asarray(v),np.asarray(p)
        R=[self.spl(v,nu=i) for i in range(3)]
        # The first three radial controls are equal, giving zero first and
        # second meridional derivatives at the waist. Axis values can move.
        for i,r in enumerate(R):
            R[i]=np.c_[r[:,:3].sum(1),r[:,3:]]
        c,d,dd=self.turn(.97-v,.085)
        radial=[R[0]*c[:,None],R[1]*c[:,None]-R[0]*d[:,None],
                R[2]*c[:,None]-2*R[1]*d[:,None]+R[0]*dd[:,None]]
        a,da=angle_basis(p,self.az,False);d2=np.zeros_like(a)
        x=2*self.az*p/np.pi
        for k in range(-2,self.az+3):
            q=abs(x-k);j=k%(2*self.az);j=min(j,2*self.az-j)
            d2[:,j]+=(np.maximum(2-q,0)-4*np.maximum(1-q,0))*(2*self.az/np.pi)**2
        return radial,[a,da,d2]

    def set(self,co):
        co=co.T.reshape(-1,3,len(self.knots)-6,self.az+1)*MU
        limit=np.max(abs(co));self.co=co*min(1.,.00040/max(limit,1e-30))
        print('OPEN_FIRST_FIELD',limit,self.co[0].min(),self.co[0].max(),flush=True)


def partition(setup,angular):
    a=AxialChange
    edges=(np.r_[np.linspace(0.,np.pi/2,241),a.width,np.pi/2-a.width]
           if angular else np.r_[setup.sites,a.eps,a.half,2*a.half])
    edges=np.unique(edges);r=np.diff(edges)/2.
    points,weights=np.polynomial.legendre.leggauss(7)
    sites=((edges[:-1]+edges[1:])[:,None]/2+r[:,None]*points).ravel()
    w=(r[:,None]*weights).ravel()
    if angular:
        D,_,i=paired_domain(setup,[0.],sites)
    else:
        D,i,_=paired_domain(setup,sites,[0.,np.pi/2])
    return D,i,sites,w


class OpenCalibration:
    def __init__(self,setup,old,plan,table,records,flat,field):
        self.raw=[[],[],[]];self.flat=flat;self.field=field
        mer,ir,v,wr=partition(setup,False)
        azi,ia,p,wa=partition(setup,True)
        self.sites=[(v,0*v),(v,0*v+np.pi/2),(0*p,p)]
        self.weights=(wr,wr,wa)
        self.basis=[]
        for i,(rv,phi) in enumerate(self.sites):
            r,b=field.rows(rv,phi)
            make=lambda a,b:np.einsum('ik,ij->ikj',a,b).reshape(len(a),-1)
            ri,ai=(1,0) if i<2 else (0,1)
            self.basis.append((make(r[0],b[0]),make(r[ri],b[ai])))
        fm=position_stream(mer,basis(mer,old,False),plan,table,records,4)
        fw=position_stream(azi,basis(azi,old,False),plan,table,records,4)
        for a,b in zip(fm,fw,strict=True):
            M=a[2][:,:,ir,:];W=b[2][:,:,0,ia]
            for i in (0,1):
                T=M[:2,:,:,i].copy();T[1]*=mer.N.L
                self.raw[i].append(T)
            T=W[[0,2]].copy();T[1]*=azi.N.C;self.raw[2].append(T)
        self.raw=[np.asarray(x) for x in self.raw]
        self.targets=np.array([2.286702,2.286702,1.534398])

    @lru_cache(maxsize=1024)
    def edge(self,t):
        link=min(70,int(t));x=t-link;z=np.arange(5)/4.
        w=np.array([np.prod([(x-a)/(b-a) for a in z if a!=b]) for b in z])
        result=[]
        for i,(v,p) in enumerate(self.sites):
            X,V=np.einsum('i,ijak->jak',w,self.raw[i][4*link:4*link+5])
            jet=np.zeros((6,3,len(v)));jet[0]=X;jet[1 if i<2 else 2]=V
            Y=self.flat.map(jet,v,p,t)
            result.append((Y[0],Y[1 if i<2 else 2]))
        return result

    def length(self,t,C,deriv=False):
        arcs=self.edge(t);tang=[];records=[]
        for i,((X,V),(B,D)) in enumerate(zip(arcs,self.basis)):
            O,E=C@B.T,C@D.T
            tangent=(1+O)*V+X*E
            tang.append(tangent)
        alpha=np.zeros(3)
        for iteration in range(8):
            L=[];J=[]
            for w,U in zip(self.weights,tang):
                T=np.exp(alpha[:,None])*U
                S=np.linalg.norm(T,axis=0)
                L.append(w@S);J.append((T*T/S)@w)
            J=np.asarray(J);err=self.targets-np.array(L)
            if abs(err).max()<2.e-15:break
            alpha+=np.linalg.solve(J,err)
        assert abs(err).max()<1.e-13
        if deriv:
            for w,(B,D),(X,V),U in zip(self.weights,self.basis,arcs,tang):
                T=U*np.exp(alpha[:,None]);S=np.linalg.norm(T,axis=0)
                p=T*np.exp(alpha[:,None])*w/S
                records.append(np.concatenate([(p[a]*V[a])@B+(p[a]*X[a])@D for a in range(3)]))
            return np.exp(alpha),-np.linalg.solve(J,np.asarray(records))
        return np.exp(alpha)

    @lru_cache(maxsize=1024)
    def base(self,t):
        return self.length(t,np.zeros((3,self.field.n)),True)

    @lru_cache(maxsize=1024)
    def actual(self,t,step):
        u=4*t;k=min(283,int(u));a=u-k
        C=step*((1-a)*self.field.co[k]+a*self.field.co[k+1]).reshape(3,-1)
        return self.length(t,C)


def solve_three(D,trace,chart,field,axis,flat):
    nr,na=len(D.N.v),len(D.N.phi);n=nr*na
    clocks=np.unique(np.r_[np.arange(0,285,8),4*np.array([1,5,12,13,20,21,26,35,38,39,43,44,45,46,47,49,52,55,57,59,68]),86,154,186,284]).astype(int)
    vv,pp=np.meshgrid(D.N.v,D.N.phi,indexing='ij')
    v,p=vv.ravel(),pp.ravel();L=D.N.L;C=(1-D.N.v[:,None])*D.N.C
    factors=np.stack(np.broadcast_arrays(1+0*C,L+0*C,C,L**2+0*C,L*C,C**2))
    def current(k):
        Y=(trace[k]*factors[:,None]).reshape(6,3,n)
        Y=flat.map(Y,v,p,k/4.)*axis.base(k/4.)[0][None,:,None]
        return Y
    mid=current(284).reshape(6,3,nr,na)/factors[:,None]
    A,e,b,d=prepare_operator(chart,D.N.v,D.N.phi,mid,D.N.L,D.N.C)
    Z,Zr,Za=field.operators(D)
    Zr=Zr.multiply((1/e)[:,None]).tocsr()
    Za=(Za-Zr.multiply(b[:,None])).multiply((1/d)[:,None]).tocsr()
    K=[];global_rows=[];recalibration=[];raw=np.empty((3*n,len(clocks)))
    for i,k in enumerate(clocks):
        Y=current(k);F=Y[0];P=Y[1]/e;Q=(Y[2]-P*b)/d
        E=np.vstack((2*P.T**2,2*ROOT2*(P*Q).T,2*Q.T**2))
        global_rows.append(E)
        recalibration.append(axis.base(k/4.)[1])
        raw[:,i]=np.r_[(P*P).sum(0)-1,ROOT2*(P*Q).sum(0),(Q*Q).sum(0)-1]/MU
        K.append(world_operator(F,P,Q,Z,Zr,Za).astype(np.float32))
    H=np.zeros((3*n,1))
    _,peak=spectral(raw-H,0.);base=peak.max();goal=base-30.
    W=np.zeros((A.shape[1],len(clocks)));world=np.zeros((field.n*3,len(clocks)))
    addition=0.*raw
    best=(base,W.copy(),world.copy())
    dual=np.zeros_like(raw);T,_=spectral(raw-H,goal)
    print('THREE_FIELD_START',base,goal,A.shape,K[0].shape,flush=True)
    for it in range(24):
        if it in (0,8,16):
            if it:
                H.fill(0.)
                dual.fill(0.);T,_=spectral(raw+A@W+addition-H,goal)
            _,peak=spectral(raw+A@W+addition-H,goal)
            w=1.+np.minimum(400.,(np.maximum(peak.max(1)-goal+5.,0.)/3.)**3)
            w=.5*(w.reshape(nr,na)+w.reshape(nr,na)[:,::-1]).ravel()
            ws=np.sqrt(np.tile(w,3))
            Aw=A.multiply(ws[:,None]).tocsr()
            M=(Aw.T@Aw).tocsc()
            fa=splu(M+sparse.diags(.000025*np.maximum(1.,M.diagonal()),format='csc'))
            fk=[]
            for B,E,S in zip(K,global_rows,recalibration):
                EW=E*(ws*ws)[:,None]
                cross=(B.T@EW)@S
                M=(B.T@B.multiply((ws*ws)[:,None])).toarray()
                M+=cross+cross.T+S.T@(E.T@EW)@S
                M.flat[::len(M)+1]+=.001*np.maximum(5.,M.diagonal())
                fk.append(cho_factor(M,lower=True))
        rhs=T-dual-raw+H
        for sweep in range(2):
            W=fa.solve(Aw.T@(ws[:,None]*(rhs-addition)))
            W[:,-1]=0.
            left=rhs-A@W
            # Bound the first real field by four ppm and pin the symmetric middle. Material coordinates
            # in the initial pose may still move, including parametrization of the arcs.
            for k in range(len(clocks)-1):
                rhs0=ws*ws*left[:,k]
                E=global_rows[k];S=recalibration[k]
                z=cho_solve(fk[k],K[k].T@rhs0+S.T@(E.T@rhs0))
                if k==0:
                    z=z*min(1.,4./max(1e-30,np.max(abs(z))))
                world[:,k]=z
                addition[:,k]=K[k]@z+E@(S@z)
        res=raw+A@W+addition-H
        T,_=spectral(res+dual,goal);dual+=res-T
        _,peak=spectral(res,goal);value=peak.max()
        if value<best[0]:best=(value,W.copy(),world.copy())
        print('FULL_SHAPE_AND_CHART',it,value,np.quantile(peak,.999),best[0],flush=True)
    for model,data in zip((chart,field),best[1:]):
        model.set(np.array([np.interp(np.arange(285),clocks,row) for row in data]))
    return best[0],clocks.tolist()


def curvature(jets):
    U,V,A,B,C=jets[1:]
    cross=np.cross(U.T,V.T).T
    weight=np.linalg.norm(cross,axis=0);N=cross/weight
    dot=lambda x,y:(x*y).sum(0)
    E,F,G=dot(U,U),dot(U,V),dot(V,V);a,b,c=dot(A,N),dot(B,N),dot(C,N)
    mean=(a*G+c*E-2*b*F)/(2*weight**2)
    return np.abs(mean)+np.sqrt(np.maximum(0.,mean*mean-(a*c-b*b)/weight**2))

def shape_screen(field,axis,flat,setup,old,plan,table,records,chart,points):
    vv,pp=np.array(points).T
    left=np.r_[vv,vv];angle=np.r_[pp,np.pi/2-pp]
    clocks=sorted(set([0.,1.,5.,12.,13.5,20.,21.+.411285846,26.5,35.,39.,43.,43.5,44.,
                       45.,46.75,47.75,49.,52.,55.,57.75,59.,68.,71.]))
    reference=flat.map(real_pose(setup,old,plan,table,records,vv,pp,71.),vv,pp,71.)*axis.base(71.)[0][None,:,None]
    U,V=reference[1:3]
    e=np.linalg.norm(U,axis=0);b=(U*V).sum(0)/e;d=np.sqrt((V*V).sum(0)-b*b)
    results=[]
    for step in (0.,.15,.5,1.):
        values=[];minjac=1.;pair=[];maxcurvature=0.
        for t in clocks:
            (v,p),(a,h,c,j)=chart.jets(left,angle,t,step)
            # Floating-point sine roundoff at the meridian endpoints.
            assert v.min()>-1.e-13 and p.min()>-1.e-13 and p.max()<np.pi/2+1.e-13
            v=np.maximum(0.,v);p=np.clip(p,0.,np.pi/2)
            minjac=min(minjac,(a*j-h*c).min())
            jets=flat.map(real_pose(setup,old,plan,table,records,v,p,t),v,p,t)
            jets=field.map(jets,v,p,t,step)*axis.actual(t,step)[None,:,None]
            maxcurvature=max(maxcurvature,float(curvature(jets).max()))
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
        fixed=np.abs(forms[:,:,0])+np.linalg.norm(forms[:,:,1:],axis=-1)
        li,lj=np.unravel_index(np.argmax(fixed),fixed.shape)
        print('FIXED_REAL_MIDDLE_RET',step,'ppm',float(fixed[li,lj]),'clock',clocks[li//2],
              'side',li%2,'site',int(lj),'v',float(points[lj][0]),'angle',float(points[lj][1]),flush=True)
        for l in range(len(e)):
            z=forms[:,l];target=(z.max(0)+z.min(0))/2
            _,_,hi,lo=local_fit(z,0.*z,np.zeros(len(z)),target)
            prices.append((lo,hi))
        g0=np.asarray(pair[0])@np.asarray(pair[0]).T;g1=np.asarray(pair[1])@np.asarray(pair[1]).T
        eig=eigvalsh(g1,g0);pairprice=1.e6*np.max(np.abs(eig-1)/(eig+1))
        row=dict(fixed_real_middle=float(fixed.max()),fraction=step,max_principal=maxcurvature,sites=len(e),poses=len(forms),jacobian=float(minjac),sharp_pair=pairprice,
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
    flat=AxialChange(setup,old,plan,x,records)
    field=FreeField()
    axis=OpenCalibration(setup,old,plan,x,records,flat,field)
    D,cells=training_domain(setup)
    trace=stored(D,old,plan,x,records,4,6,'two-coordinate-training.npy')
    chart=SmoothChart(np.array(setup.sites))
    best,clocks=solve_three(D,trace,chart,field,axis,flat)
    np.savez_compressed('full-chart-controls.npz',radial=chart.coefficients[0],angular=chart.coefficients[1],
                        knots=chart.knots,spans=chart.spans,world=field.co,world_knots=field.knots,world_az=field.az)
    del trace
    Path('two-coordinate-training.npy').unlink()
    sites=np.asarray(setup.sites)
    points=[(sites[50]+.103048978*(sites[51]-sites[50]),(6+.5*(1-.306890212))*np.pi/480)]
    for j,k in cells:
        points.append((.5*(sites[k]+sites[k+1]),(j+.5)*np.pi/480))
    for j,k in ((35,72),(45,46),(96,51),(5,51),(93,59),(111,75),(2,49),(7,50),(96,56)):
        points.append((.37*sites[k]+.63*sites[k+1],(j+.62)*np.pi/480))
    for v0 in (0.,flat.eps/2.,flat.eps,3*flat.eps,.005,flat.half,2*flat.half):
        for p0 in (0.,.5*flat.width,flat.width,.0610865238):points.append((v0,p0))
    feet=np.array([0.,np.pi/2]);ve=np.zeros(2)
    for clock in (0.,21.411285846,38.5,71.):
        Y=flat.map(real_pose(setup,old,plan,x,records,ve,feet,clock),ve,feet,clock)
        scale=axis.actual(clock,1.)
        Y=field.map(Y,ve,feet,clock,1.)*scale[None,:,None]
        U,V,A,B,C=Y[1:];normal=np.cross(U.T,V.T).T
        det=(normal*normal).sum(0)
        K=((normal*A).sum(0)*(normal*C).sum(0)-(normal*B).sum(0)**2)/det**2
        print('ACTUAL_TWO_AXIS_CURVATURES',clock,K.tolist(),'scale_ppm',((scale-1)*1e6).tolist(),flush=True)
    results=shape_screen(field,axis,flat,setup,old,plan,x,records,chart,points)
    Path('full-chart-price.json').write_text(json.dumps(dict(linear=best,clocks=clocks,actual=results),default=float))


if __name__=='__main__':
    main()
