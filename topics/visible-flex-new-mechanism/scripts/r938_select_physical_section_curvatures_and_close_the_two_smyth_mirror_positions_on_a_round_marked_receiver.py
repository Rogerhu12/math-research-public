"""Bound the turning of physical meridian-plane sections and solve their transverse displacement."""
from math import comb
import numpy as np
from scipy.interpolate import CubicSpline
from scipy.ndimage import gaussian_filter1d
from numpy.polynomial.legendre import leggauss
from r938_join_the_true_smyth_and_helical_mouths_by_a_tilted_regular_graph_at_every_physical_longitude import Graph,EndFunction,per,PER,sc,tables
from r938_construct_the_four_quadrant_smoothed_space_helix_and_its_true_flat_material_strip import dot,mag
from r938_connect_the_actual_translated_smyth_rim_to_a_nonplanar_flat_helical_waist_and_measure_the_full_world import quintic

def bern(t,n):
    return np.stack([comb(n,j)*t**j*(1-t)**(n-j) for j in range(n+1)],axis=-1)

def physical(tab,phi):
    old=tab['q'];q=old(phi);qp=old(phi,1);qpp=old(phi,2)
    w=tab['w'](phi);wp=tab['w'](phi,1);acc=tab['acc'](phi);R=np.exp(q[:,0])
    n=lambda v,z:np.column_stack((v,z))
    return dict(q=n(R,q[:,1]),qp=n(R*qp[:,0],qp[:,1]),qpp=n(R*(qpp[:,0]+qp[:,0]**2),qpp[:,1]),
                w=n(R*w[:,0],w[:,1]),wp=n(R*(wp[:,0]+w[:,0]*qp[:,0]),wp[:,1]),acc=n(R*(acc[:,0]+w[:,0]**2),acc[:,1]))

class ReceiverGate(ValueError):pass

def spans(ends,angle,B,n,steer,order=26,cap=.99997):
    nodes,ww=leggauss(order);x=(1+nodes)/2;ww=ww/2;basis=bern(x,n)
    a=np.column_stack((np.cos(angle),np.sin(angle)));b=np.column_stack((-a[:,1],a[:,0]))
    D=ends[1]['q']-ends[0]['q'];d=dot(D,a);e=dot(D,b)
    ds=[];vs=[];ks=[]
    for end in ends:
        w,acc=end['w'],end['acc'];v=mag(w)
        ds.append(dot(w,a)/v);vs.append(dot(w,b)/v)
        ks.append((w[:,0]*acc[:,1]-w[:,1]*acc[:,0])/v**3)
    step=d*B/n
    v0,v1=vs;u0=v0+d*ks[0]/n;u1=v1-d*ks[1]/n
    j=np.arange(n+1)[None,:]
    low=np.maximum.reduce([np.full((len(d),n+1),-cap),u0[:,None]-(j-1)*step[:,None],u1[:,None]-(n-1-j)*step[:,None]])
    top=np.minimum.reduce([np.full_like(low,cap),u0[:,None]+(j-1)*step[:,None],u1[:,None]+(n-1-j)*step[:,None]])
    for ar in [low,top]:
        ar[:,0]=v0;ar[:,-1]=v1;ar[:,1]=u0;ar[:,-2]=u1
    # A bounded turning profile with separated low/high excursions changes arclength.
    phase=steer[1]
    raw=np.cos(np.pi*(np.arange(n)/n-phase))
    preferred=steer[0]*step[:,None]*np.concatenate(([0.],np.cumsum(raw)))[None,:]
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

def axis_family(ends,B,n):
    ans=[]
    for a in np.linspace(.03,.97,15):
        ang=angles(ends,a)
        for amp,phase in [(-1.,-.20),(-1.,.25),(-.5,.5),(0.,0.),(.5,.5),(1.,.25),(1.,-.2)]:
            f=spans(ends,ang,B,n,(amp,phase),20)
            ans.append(dict(choice=(a,amp,phase),ok=f['valid'],L=f['length'],slack=f['slack'],slope=f['projection']))
    def pick(axis):
        valid=[row for row in ans if row['ok'][axis]]
        return valid
    s,w=pick(0),pick(1)
    out=dict(counts=[len(s),len(w)],best_transverse=[max(x['slack'][i] for x in ans if x['slope'][i]>0) if any(x['slope'][i]>0 for x in ans) else None for i in range(2)])
    if s and w:
        pair=min(((p,q) for p in s for q in w),key=lambda v:abs(v[0]['L'][0]-v[1]['L'][1]))
        out.update(lengths=[float(pair[i]['L'][i]) for i in (0,1)],controls=[list(row['choice']) for row in pair],
              sampled_ranges=[[min(v['L'][i] for v in seq),max(v['L'][i] for v in seq)] for i,seq in enumerate((s,w))])
    return out

class PhysicalGraph(Graph):
    def __init__(self,one,two,nangle,B,degree,controls):
        self.one=tables(one);self.two=tables(two);self.degree=degree;self.B=B
        self.nodes,self.weights=leggauss(22);self.chart_width=None
        phi=PER*np.arange(nangle)/nangle
        ends=[physical(v,phi) for v in (self.one,self.two)]
        # Smooth controls chosen on the physical x/y mirrors; both reflections preserved.
        c,s=np.cos(phi)**2,np.sin(phi)**2
        choices=[c*v+s*w for v,w in zip(*controls)]
        ang=np.unwrap(angles(ends,choices[0]));self.psi=per(phi,ang)
        pick=spans(ends,ang,B,degree,(choices[1][:,None] if False else 0.,0.))
        # The steering is angularly variable, so solve each angle with its actual steering.
        ans=[]
        for i in range(nangle):
            e=[{k:v[i:i+1] for k,v in z.items()} for z in ends]
            ans.append(spans(e,ang[i:i+1],B,degree,(choices[1][i],choices[2][i])))
        good=np.array([z['valid'][0] for z in ans]);slack=np.array([z['slack'][0] for z in ans])
        self.diagnostics=dict(all_section_count=nangle,bounded_physical_curvature=B,degree=degree,
              passing_sections=int(sum(good)),minimum_transverse_slack=float(min(slack)),worst_phi=float(phi[np.argmin(slack)]))
        if not np.all(good):raise ReceiverGate(str(self.diagnostics))
        c=np.vstack([q['c'] for q in ans])
        self.coef=per(phi,c);self.q0=EndFunction(phi,ends[0]['q'],ends[0]['qp'],ends[0]['qpp'])
        self.q1=EndFunction(phi,ends[1]['q'],ends[1]['qp'],ends[1]['qpp'])
        a=np.column_stack((np.cos(ang),np.sin(ang)));d=dot(ends[1]['q']-ends[0]['q'],a)
        self.endpoint=[(per(phi,dot(v['w'],a)/d),per(phi,dot(v['acc'],a)/d)) for v in ends]
        L=np.array([q['length'][0] for q in ans])
        self.diagnostics.update(plane_length_range=[float(L.min()),float(L.max())],
                               min_axis_projection=float(d.min()),control_max_abs=float(np.max(abs(c))))
    def xyz(self,x,phi):
        x,phi=np.broadcast_arrays(x,phi);shape=x.shape
        if x.size>4500:
            data=[self.xyz(xx,pp) for xx,pp in zip(np.array_split(x.ravel(),int(np.ceil(x.size/4500))),np.array_split(phi.ravel(),int(np.ceil(phi.size/4500))))]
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
            for t,weight in zip((1+self.nodes)/2,self.weights/2):
                vals=spec(t*v)
                for j in range(3):res[j]+=vals[j]*v*weight
            return res
        I,Ip,Ipp=primitive(x);R,Rp,Rpp=primitive(np.ones_like(x))
        cr=e-d*R;crp=ep-dp*R-d*Rp;crpp=epp-dpp*R-2*dp*Rp-d*Rpp
        W,Wp,Wpp=quintic(x);f,fp,_=spec(x);v=dot(bern(x,degree),coeff[0])
        fx=dot(bern(x,degree-1),degree*np.diff(coeff[0],axis=-1))/(1-v*v)**1.5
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
