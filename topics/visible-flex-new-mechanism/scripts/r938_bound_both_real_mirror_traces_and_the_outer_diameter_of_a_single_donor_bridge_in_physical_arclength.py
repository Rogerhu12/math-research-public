"""Bound the turning of physical meridian-plane sections and solve their transverse displacement."""
from math import comb
from functools import lru_cache
import numpy as np
from scipy.interpolate import CubicSpline,BSpline,BPoly,PchipInterpolator
from scipy.special import roots_legendre
from scipy.ndimage import gaussian_filter1d
from numpy.polynomial.legendre import leggauss
from r938_join_the_true_smyth_and_helical_mouths_by_a_tilted_regular_graph_at_every_physical_longitude import Graph,EndFunction,per,PER,sc,tables
from r938_construct_the_four_quadrant_smoothed_space_helix_and_its_true_flat_material_strip import dot,mag
from r938_connect_the_actual_translated_smyth_rim_to_a_nonplanar_flat_helical_waist_and_measure_the_full_world import quintic

@lru_cache(None)
def construction(n):
    inner=np.r_[.0025,.009,.023,np.linspace(.045,.955,n-8),.977,.991,.9975]
    knots=np.r_[np.zeros(4),inner,np.ones(4)]
    # n+2 internal design count is harmless; actual dimension follows the knot vector.
    m=len(knots)-4;g=np.array([np.mean(knots[k+1:k+4]) for k in range(m)])
    return BSpline(knots,np.eye(m),3),g,np.unique(knots)

def bern(t,n):
    return construction(n)[0](t)

def axis_values(f,i,n,r,arclength=False):
    c=f['c'][i];angle=f['axis'][i];d=f['d'][i];a=f['a'][i];b=f['b'][i]
    bs,g,knots=construction(n);t=np.unique(np.r_[np.linspace(0,1,57),knots])
    x=(t[1:,None]+t[:-1,None])/2+np.diff(t)[:,None]*roots_legendre(7)[0]/2
    w=np.diff(t)[:,None]*roots_legendre(7)[1]/2;v=bs(x)@c
    slope=v/np.sqrt(1-v*v);inc=np.sum(slope*w,axis=1)
    q=t[:,None]*a*d+d*np.r_[0.,np.cumsum(inc)][:,None]*b
    vv=bs(t)@c;T=np.sqrt(1-vv*vv)[:,None]*a+vv[:,None]*b
    N=np.stack((-T[:,1],T[:,0]),axis=-1)
    if arclength:
        length=d*np.r_[0.,np.cumsum(np.sum(w/np.sqrt(1-v*v),axis=1))]
        return q,N,length
    return q,N

def physical(tab,phi):
    old=tab['q'];q=old(phi);qp=old(phi,1);qpp=old(phi,2)
    w=tab['w'](phi);wp=tab['w'](phi,1);acc=tab['acc'](phi);R=np.exp(q[:,0])
    n=lambda v,z:np.column_stack((v,z))
    return dict(q=n(R,q[:,1]),qp=n(R*qp[:,0],qp[:,1]),qpp=n(R*(qpp[:,0]+qp[:,0]**2),qpp[:,1]),
                w=n(R*w[:,0],w[:,1]),wp=n(R*(wp[:,0]+w[:,0]*qp[:,0]),wp[:,1]),acc=n(R*(acc[:,0]+w[:,0]**2),acc[:,1]))

class ReceiverGate(ValueError):pass

@lru_cache(None)
def quadrule(order,n):
    bs,g,k=construction(n);x,w=roots_legendre(max(4,order//3))
    nodes=((k[1:]+k[:-1])[:,None]+np.diff(k)[:,None]*x)/2
    weights=np.diff(k)[:,None]*w/2
    return weights.ravel(),bs(nodes.ravel())

def spans(ends,angle,B,n,steer,order=26,cap=.9985):
    ww,basis=quadrule(order,n);bs,g,kn=construction(n)
    a=np.column_stack((np.cos(angle),np.sin(angle)));b=np.column_stack((-a[:,1],a[:,0]))
    D=ends[1]['q']-ends[0]['q'];d=dot(D,a);e=dot(D,b)
    ds=[];vs=[];ks=[]
    for end in ends:
        w,acc=end['w'],end['acc'];v=mag(w)
        ds.append(dot(w,a)/v);vs.append(dot(w,b)/v)
        ks.append((w[:,0]*acc[:,1]-w[:,1]*acc[:,0])/v**3)
    step=d*B
    v0,v1=vs;u0=v0+d*ks[0]*g[1];u1=v1-d*ks[1]*(1-g[-2])
    low=np.maximum.reduce([np.full((len(d),len(g)),-cap),u0[:,None]-(g-g[1])*step[:,None],u1[:,None]-(g[-2]-g)*step[:,None]])
    top=np.minimum.reduce([np.full_like(low,cap),u0[:,None]+(g-g[1])*step[:,None],u1[:,None]+(g[-2]-g)*step[:,None]])
    for ar in [low,top]:
        ar[:,0]=v0;ar[:,-1]=v1;ar[:,1]=u0;ar[:,-2]=u1
    # A bounded turning profile with separated low/high excursions changes arclength.
    amp,phase=[np.broadcast_to(z,d.shape) for z in steer]
    raw=np.cos(np.pi*((g[1:]+g[:-1])[None,:]/2-phase[:,None]))*np.diff(g)[None,:]
    preferred=(amp*step)[:,None]*np.concatenate((np.zeros((len(d),1)),np.cumsum(raw,axis=1)),axis=1)
    def ev(c):
        v=c@basis.T;w=np.sqrt(np.maximum(1-v*v,1.e-12))
        return d*((v/w)@ww),d*((1/w)@ww)
    vlow,_=ev(low);vhigh,_=ev(top)
    valid=(d>.002)&(np.minimum(*ds)>.004)&(np.max(abs(np.stack(ks)),axis=0)<B)&(np.min(top-low,axis=1)>-1e-10)&(np.max(abs(low),axis=1)<1.)&(np.max(abs(top),axis=1)<1.)&(e>=vlow-1e-11)&(e<=vhigh+1e-11)
    lo=-2.-np.max(preferred,axis=1);hi=2.-np.min(preferred,axis=1)
    for _ in range(43):
        h=(lo+hi)/2;c=np.maximum(low,np.minimum(top,preferred+h[:,None]))
        E,_=ev(c);up=E>e;lo=np.where(up,lo,h);hi=np.where(up,h,hi)
    c=np.maximum(low,np.minimum(top,preferred+((lo+hi)/2)[:,None]))
    E,L=ev(c)
    return dict(valid=valid,c=c,d=d,a=a,b=b,length=L,axis=angle,
          slack=np.minimum(e-vlow,vhigh-e),projection=np.minimum(*ds),
          minR=np.minimum(ends[0]['q'][:,0],ends[1]['q'][:,0]),displacement=E-e)

def angles(ends,grid):
    D=ends[1]['q']-ends[0]['q'];center=np.arctan2(D[:,1],D[:,0]);wrap=lambda t:(t+np.pi)%PER-np.pi
    offs=np.stack([wrap(np.arctan2(v[:,1],v[:,0])-center) for v in (D,ends[0]['w'],ends[1]['w'])])
    lo=np.max(offs,axis=0)-np.pi/2;hi=np.min(offs,axis=0)+np.pi/2
    return center+lo+(hi-lo)*grid

def axis_family(ends,B,n,constraints=None):
    ans=[]
    for a in np.linspace(.03,.97,15):
        ang=angles(ends,a)
        for amp,phase in [(-1.,-.20),(-1.,.25),(-.5,.5),(0.,0.),(.5,.5),(1.,.25),(1.,-.2)]:
            f=spans(ends,ang,B,n,(amp,phase),20)
            ok=f['valid'].copy();r=constraints['r'];guard=[]
            for i in range(2):
                if not ok[i]:
                    guard.append(None);continue
                q,N=axis_values(f,i,n,r);q=q+ends[0]['q'][i]
                C=q-r*N;point=np.column_stack((q[:,0],q[:,1]));cs=np.column_stack((C[:,0],C[:,1]))
                # Two reflected material meridians make these lower bounds actual.
                span=max(2*np.max(np.abs(q[:,0])),2*np.max(np.abs(C[:,0]))+2*r)
                lo=min(np.min(q[:,0]),np.min(C[:,0]))
                dh=constraints['hard'][i]
                for data,field,extra in ((q,'X',0.),(C,'C',2*r)):
                    hard=dh[field];r2=(data[:,None,0]+hard[None,:,0])**2+(data[:,None,1]-hard[None,:,1])**2+hard[None,:,2]**2
                    span=max(span,np.sqrt(np.max(r2))+extra)
                if span>constraints['D'] or np.min(q[:,0])<r:ok[i]=False
                guard.append([float(np.min(q[:,0])),float(span)])
            ans.append(dict(choice=(a,amp,phase),ok=ok,L=f['length'],slack=f['slack'],slope=f['projection'],guard=guard))
    def pick(axis):
        valid=[row for row in ans if row['ok'][axis]]
        return valid
    s,w=pick(0),pick(1)
    out=dict(counts=[len(s),len(w)],best_transverse=[max(x['slack'][i] for x in ans if x['slope'][i]>0) if any(x['slope'][i]>0 for x in ans) else None for i in range(2)])
    if s and w:
        pair=min(((p,q) for p in s for q in w),key=lambda v:abs(v[0]['L'][0]-v[1]['L'][1]))
        out.update(lengths=[float(pair[i]['L'][i]) for i in (0,1)],controls=[list(row['choice']) for row in pair],
              sampled_ranges=[[min(v['L'][i] for v in seq),max(v['L'][i] for v in seq)] for i,seq in enumerate((s,w))])
        groups=[]
        for i,seq in enumerate((s,w)):
            by={}
            for v in seq:by.setdefault(v['choice'][0],[]).append(v)
            groups.append([sorted(v,key=lambda row:row['L'][i]) for v in by.values()])
        common=[]
        for A in groups[0]:
            for C in groups[1]:
                lo=max(A[0]['L'][0],C[0]['L'][1]);hi=min(A[-1]['L'][0],C[-1]['L'][1])
                if hi>=lo:common.append((hi-lo,(lo+hi)/2,A,C))
        if common:
            width,target,A,C=max(common,key=lambda row:row[0])
            actual=[];root=[]
            for i,G in enumerate((A,C)):
                v0,v1=[q['choice'] for q in (G[0],G[-1])]
                vec=lambda v:v[1]*np.array([np.cos(np.pi*v[2]),np.sin(np.pi*v[2])])
                t0,t1=vec(v0),vec(v1);ang=angles(ends,v0[0]);lo=0.;hi=1.
                for _ in range(38):
                    t=(lo+hi)/2;v=(1-t)*t0+t*t1;steer=(np.linalg.norm(v),np.arctan2(v[1],v[0])/np.pi)
                    f=spans(ends,ang,B,n,steer,order=20)
                    if f['length'][i]<target:lo=t
                    else:hi=t
                root.append([v0[0],float(steer[0]),float(steer[1])]);actual.append(float(f['length'][i]))
            out.update(common_width=float(width),common_target=float(target),lengths=actual,controls=root)
    if 'controls' in out:
        from scipy.spatial.distance import cdist
        curves=[];norms=[];true_length=[]
        for i,v in enumerate(out['controls']):
            f=spans(ends,angles(ends,v[0]),B,n,v[1:],order=40)
            q,N,arc=axis_values(f,i,n,constraints['r'],arclength=True)
            q+=ends[0]['q'][i];grid=np.linspace(0,arc[-1],89)
            curves.append(np.stack([np.interp(grid,arc,q[:,j]) for j in range(2)],axis=1))
            normals=np.stack([np.interp(grid,arc,N[:,j]) for j in range(2)],axis=1)
            norms.append(normals/np.linalg.norm(normals,axis=1)[:,None]);true_length.append(arc[-1])
        world=[];normal=[]
        for i,sgn in [(0,1.),(1,1.),(0,-1.),(1,-1.)]:
            x=np.zeros((89,3));v=x.copy();x[:,i]=curves[i][:,0]*sgn;x[:,2]=curves[i][:,1]
            v[:,i]=norms[i][:,0]*sgn;v[:,2]=norms[i][:,1]
            world.append(x);normal.append(v)
        X=np.vstack(world);N=np.vstack(normal);Y=np.vstack(world[1:]+world[:1]);h,norm=constraints['wholehard']
        points=np.vstack((X,h));inward=np.vstack((X-r*N,h-r*norm))
        pairD=max(cdist(X,points).max(),constraints['hard_D']);pairC=max(cdist(X-r*N,inward).max()+2*r,constraints['hard_CD'])
        chord=cdist(X,X);to=cdist(Y,Y);ok=chord<2*r
        short=np.max(to[ok]-1.000002*2*r*np.arcsin(np.minimum(1,chord[ok]/(2*r))))
        gaps=[float(r-np.min(cdist(X+sg*r*N,points))) for sg in (-1.,1.)]
        back=[float(r-np.min(cdist(h+sg*r*norm,X))) for sg in (-1.,1.)]
        out['paired_actual']=dict(lengths=true_length,minimum_axis_radius=float(min(q[:,0].min() for q in curves)),
                   D_lower=float(pairD),center_required_D_lower=float(pairC),quarter_shortcut=float(short),two_sides=gaps,hard_sides=back)
    return out

class PhysicalGraph(Graph):
    def __init__(self,one,two,nangle,B,degree,controls,off_meridian=0.,angular_width=.055):
        self.one=tables(one);self.two=tables(two);self.degree=degree;self.B=B
        self.nodes,self.weights=leggauss(22);self.chart_width=None
        phi=PER*np.arange(nangle)/nangle
        ends=[physical(v,phi) for v in (self.one,self.two)]
        # Smooth controls chosen on the physical x/y mirrors; both reflections preserved.
        c,s=np.cos(phi)**2,np.sin(phi)**2
        choices=[c*v+s*w for v,w in zip(*controls)]
        first,last=controls
        cc=c*first[1]*np.cos(np.pi*first[2])+s*last[1]*np.cos(np.pi*last[2])
        ss=c*first[1]*np.sin(np.pi*first[2])+s*last[1]*np.sin(np.pi*last[2])
        choices[1]=np.hypot(cc,ss);choices[2]=np.arctan2(ss,cc)/np.pi
        ang=np.unwrap(angles(ends,choices[0]));self.psi=per(phi,ang)
        budget=B+off_meridian*np.sin(2*phi)**2
        ans=spans(ends,ang,budget,degree,choices[1:],order=32)
        good,slack=ans['valid'],ans['slack']
        self.diagnostics=dict(all_section_count=nangle,mirror_curvature=B,off_meridian_allowance=off_meridian,degree=degree,
              passing_sections=int(sum(good)),minimum_transverse_slack=float(min(slack)),worst_phi=float(phi[np.argmin(slack)]))
        if not np.all(good):raise ReceiverGate(str(self.diagnostics))
        c=ans['c']
        cs=gaussian_filter1d(c,angular_width*nangle/PER,axis=0,mode='wrap')
        cs+=np.cos(phi)[:,None]**12*(c[0]-cs[0])+np.sin(phi)[:,None]**12*(c[nangle//4]-cs[nangle//4])
        # Retain both meridian controls, while the full bank's low angular regularity is smoothed in the interior.
        hi=PER*np.arange(max(4096,nangle))/max(4096,nangle)
        HE=[physical(t,hi) for t in (self.one,self.two)];ha=self.psi(hi)
        av=np.column_stack((np.cos(ha),np.sin(ha)));bv=np.column_stack((-av[:,1],av[:,0]));hd=dot(HE[1]['q']-HE[0]['q'],av)
        g=construction(degree)[1];E=[]
        for z in HE:
            w=z['w'];v=mag(w);kap=(w[:,0]*z['acc'][:,1]-w[:,1]*z['acc'][:,0])/v**3
            E.append((dot(w,bv)/v,hd*kap))
        core=per(phi,cs)
        anchor=per(hi,np.stack((E[0][0],E[0][0]+g[1]*E[0][1],E[1][0]-(1-g[-2])*E[1][1],E[1][0]),axis=1))
        self.coeff_smooth=core;self.coeff_hard=anchor
        def final_coeff(u,nu=0):
            cc=core(u,nu);cc[...,[0,1,-2,-1]]=anchor(u,nu);return cc
        self.coef=final_coeff
        self.q0=EndFunction(hi,HE[0]['q'],HE[0]['qp'],HE[0]['qpp'])
        self.q1=EndFunction(hi,HE[1]['q'],HE[1]['qp'],HE[1]['qpp'])
        a=np.column_stack((np.cos(ang),np.sin(ang)));d=dot(ends[1]['q']-ends[0]['q'],a)
        self.endpoint=[(per(hi,dot(v['w'],av)/hd),per(hi,dot(v['acc'],av)/hd)) for v in HE]
        L=ans['length']
        self.diagnostics.update(plane_length_range=[float(L.min()),float(L.max())],
                               min_axis_projection=float(d.min()),control_max_abs=float(np.max(abs(c))))
    def xyz(self,x,phi):
        x,phi=np.broadcast_arrays(x,phi);shape=x.shape
        if x.size>1400:
            data=[self.xyz(xx,pp) for xx,pp in zip(np.array_split(x.ravel(),int(np.ceil(x.size/1400))),np.array_split(phi.ravel(),int(np.ceil(phi.size/4500))))]
            return tuple(np.concatenate([d[k] for d in data]).reshape((*shape,3)) for k in range(6))
        q=self.psi(phi);pq=self.psi(phi,1);pqq=self.psi(phi,2)
        a=np.stack((np.cos(q),np.sin(q)),axis=-1);b=np.stack((-a[...,1],a[...,0]),axis=-1)
        ap=sc(pq,b);bp=-sc(pq,a);app=sc(pqq,b)-sc(pq*pq,a);bpp=-sc(pqq,a)-sc(pq*pq,b)
        Q=[self.q0(phi,j) for j in range(3)];D=[self.q1(phi,j)-Q[j] for j in range(3)]
        def project(a,b,c):
            return dot(D[0],a),dot(D[1],a)+dot(D[0],b),dot(D[2],a)+2*dot(D[1],b)+dot(D[0],c)
        d,dp,dpp=project(a,ap,app);e,ep,epp=project(b,bp,bpp)
        coeff=[self.coef(phi,j) for j in range(3)];degree=self.degree
        def spec(t):
            z=bern(t,degree)
            v,vp,vpp=[dot(z,w) for w in coeff]
            if np.max(abs(v))>=1.:raise ValueError('Angular interpolation left the unit tangent disk')
            w=(1-v*v)**-.5;f=v*w;fp=w**3*vp;fpp=w**3*vpp+3*v*w**5*vp*vp
            return f,fp,fpp
        def primitive(v):
            res=[np.zeros_like(v) for j in range(3)]
            for lo,hi in zip(construction(degree)[2][:-1],construction(degree)[2][1:]):
                h=np.clip(v-lo,0.,hi-lo)
                if not np.any(h):continue
                for node,wt in zip(*roots_legendre(7)):
                    t,weight=(1+node)/2,wt/2
                    vals=spec(lo+t*h)
                    for j in range(3):res[j]+=vals[j]*h*weight
            return res
        I,Ip,Ipp=primitive(x);R,Rp,Rpp=primitive(np.ones_like(x))
        cr=e-d*R;crp=ep-dp*R-d*Rp;crpp=epp-dpp*R-2*dp*Rp-d*Rpp
        W,Wp,Wpp=quintic(x);f,fp,_=spec(x);v=dot(bern(x,degree),coeff[0])
        fx=dot(construction(degree)[0](x,nu=1),coeff[0])/(1-v*v)**1.5
        V=d*I+W*cr;Vx=d*f+Wp*cr;Vxx=d*fx+Wpp*cr
        Vp=dp*I+d*Ip+W*crp;Vpp=dpp*I+2*dp*Ip+d*Ipp+W*crpp;Vxp=dp*f+d*fp+Wp*crp
        Y=Q[0]+sc(x*d,a)+sc(V,b);Yx=sc(d,a)+sc(Vx,b);Yxx=sc(Vxx,b)
        Yp=Q[1]+sc(x*dp,a)+sc(x*d,ap)+sc(Vp,b)+sc(V,bp)
        Yxp=sc(dp,a)+sc(d,ap)+sc(Vxp,b)+sc(Vx,bp)
        Ypp=Q[2]+sc(x*dpp,a)+2*sc(x*dp,ap)+sc(x*d,app)+sc(Vpp,b)+2*sc(Vp,bp)+sc(V,bpp)
        er=np.stack([np.cos(phi),np.sin(phi),np.zeros_like(phi)],axis=-1)
        et=np.stack([-np.sin(phi),np.cos(phi),np.zeros_like(phi)],axis=-1);ez=np.zeros_like(er);ez[...,2]=1.
        def cart(r,t,z):return sc(r,er)+sc(t,et)+sc(z,ez)
        zero=np.zeros_like(x)
        if np.min(Y[...,0])<=0:raise ValueError('A physical section crossed the common polar axis')
        return (cart(Y[...,0],zero,Y[...,1]),cart(Yx[...,0],zero,Yx[...,1]),cart(Yp[...,0],Y[...,0],Yp[...,1]),
                cart(Yxx[...,0],zero,Yxx[...,1]),cart(Yxp[...,0],Yx[...,0],Yxp[...,1]),cart(Ypp[...,0]-Y[...,0],2*Yp[...,0],Ypp[...,1]))

class ArcPhysicalGraph(PhysicalGraph):
    """Along a physical meridian choose its normalized true arclength, then restore both registered end clocks."""
    def build_clock(self,L,nphi):
        phi=PER*np.arange(nphi)/nphi;cs=self.coef(phi);n=self.degree;bs,_,kn=construction(n)
        a=self.psi(phi);av=np.column_stack((np.cos(a),np.sin(a)));bv=np.column_stack((-av[:,1],av[:,0]))
        D=self.q1(phi)-self.q0(phi);d=dot(D,av);e=dot(D,bv)
        gx,gw=roots_legendre(8)
        def integrand(t):
            z=bs(t)@cs.T
            if np.max(abs(z))>=1:raise ReceiverGate('Smoothed angular bank leaves the unit tangent disk in the physical clock')
            return z/np.sqrt(1-z*z)
        xg=((kn[1:]+kn[:-1])[:,None]+np.diff(kn)[:,None]*gx)/2
        w=(np.diff(kn)[:,None]*gw)/2
        cr=e-d*np.sum(w[:,:,None]*integrand(xg.ravel()).reshape(*xg.shape,nphi),axis=(0,1))
        xx=np.unique(np.r_[np.linspace(0,1,513),kn])
        xg=((xx[1:]+xx[:-1])[:,None]+np.diff(xx)[:,None]*gx)/2
        wg=(np.diff(xx)[:,None]*gw)/2
        f=integrand(xg.ravel());S=np.hypot(d,d*f+quintic(xg.ravel())[1][:,None]*cr)
        arc=np.vstack((np.zeros(nphi),np.cumsum(np.sum(wg[:,:,None]*S.reshape(*xg.shape,nphi),axis=1),axis=0)))
        total=arc[-1];yy=np.unique(np.r_[np.linspace(0,1,97),.001,.003,.009,.018,.982,.991,.997,.999])
        v=np.column_stack([PchipInterpolator(arc[:,j]/total[j],xx)(yy) for j in range(nphi)])
        lam=[];lamx=[];yn=[]
        for j in range(nphi):
            t=v[:,j];z=bs(t)@cs[j];zp=bs(t,nu=1)@cs[j];w,wp,wpp=quintic(t)
            f=z/np.sqrt(1-z*z);fp=zp/(1-z*z)**1.5
            component=d[j]*f+wp*cr[j];der=d[j]*fp+wpp*cr[j]
            speed=np.hypot(d[j],component);ds=component*der/speed
            lam.append(speed);lamx.append(ds)
            yn.append(np.stack((t,total[j]/speed,-total[j]**2*ds/speed**3),axis=1))
        lam=np.array(lam);lamx=np.array(lamx)
        jets=np.array(yn).transpose(1,2,0)
        B=BPoly.from_derivatives(yy,jets)
        self.arc_table=per(phi,np.moveaxis(B.c,-1,0))
        self.arc_breaks=yy
        self.registered_end=self.endpoint
        self.arc_end=[]
        for id,(f0,f1) in enumerate(self.registered_end):
            j=0 if id==0 else -1
            A=f0(phi);V=f1(phi)
            self.arc_end.append((per(phi,lam[:,j]*A/total),per(phi,(lamx[:,j]*A*A+lam[:,j]*V)/total)))
        self.endpoint=self.arc_end;self.chart_width=None;super().choose_width(L);self.endpoint=self.registered_end
        self.diagnostics['actual_plane_arc_range']=[float(min(total)),float(max(total))]
        self.diagnostics['arc_inverse_spacing']=float(max(np.diff(yy)));self.diagnostics['arc_angle_nodes']=nphi
        return self.chart_width
    def transport(self,t,phi,L):
        self.endpoint=self.arc_end
        try:m=Graph.transport(self,t,phi,L)
        finally:self.endpoint=self.registered_end
        (y,yt),(yp,ytp),(ypp,_)=m
        i=np.clip(np.searchsorted(self.arc_breaks,y,side='right')-1,0,len(self.arc_breaks)-2)
        h=self.arc_breaks[i+1]-self.arc_breaks[i];v=np.clip((y-self.arc_breaks[i])/h,0.,1.)
        def value(p,q):
            A=self.arc_table(phi,p);g=np.take_along_axis(A[None,:,:,:],i[:,:,None,None],axis=3)[...,0]
            for _ in range(q):g=(g.shape[2]-1)*np.diff(g,axis=2)/h[...,None]
            degree=g.shape[2]-1;w=np.stack([comb(degree,k)*v**k*(1-v)**(degree-k) for k in range(degree+1)],axis=2)
            return np.sum(g*w,axis=2)
        x=value(0,0);xy=value(0,1);xyy=value(0,2);xp=value(1,0);xyp=value(1,1);xpp=value(2,0)
        return ((x,xy*yt),(xp+xy*yp,xyy*yp*yt+xyp*yt+xy*ytp),(xpp+2*xyp*yp+xyy*yp*yp+xy*ypp,np.zeros_like(x)))
