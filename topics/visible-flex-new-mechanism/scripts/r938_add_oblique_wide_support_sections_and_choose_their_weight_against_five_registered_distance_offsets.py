"""Fit oblique center sections against paths at five material offsets while protecting both physical mirror arcs."""
import numpy as np
import r938_lengthen_each_registered_wide_mirror_by_support_centers_in_its_own_spatial_plane as b
import r938_replace_a_true_round_polar_donor_by_an_explicit_nonround_isometric_spindle_on_the_same_complete_wide_assembly as morph
S=b.S;mix=b.mix

def oblique(sv,row,o):
    v=row['parameters'];s,H,cut=v['S'],v['H'],v['cut'];r=sv.r;slack=o['mirror_hard_room']
    cap=s-r;c=H-s;al=cut+o['polar_taper']/3;axis=[np.linspace(cut,t,166) for t in sv.boundary]
    axbase=[b.base_plane(sv,v,a,t) for a,t in enumerate(axis)]
    circ=np.arange(128)*np.pi/64
    origin=(o['origin_budget']-r-.013)*np.column_stack((np.cos(circ),np.sin(circ)));points=[]
    for beta in o['oblique_azimuths']:
        e=np.array([np.cos(beta),np.sin(beta)]);p=b.clip(origin,np.array([-1.,0.]),0)
        Hpl=np.column_stack((abs(sv.N[:,:2])@e,sv.N[:,2]))
        for normal,rhs in zip(Hpl,np.sum(sv.N*sv.C,axis=1)-slack):p=b.clip(p,normal,rhs)
        ts=np.linspace(0,al,67)
        for t in ts:
            p=b.clip(p,np.array([np.sin(t),np.cos(t)]),cap+c*np.cos(t)-slack-(o['origin_budget']+abs(c))*(ts[1]-ts[0])/2)
        for j,tt in enumerate(axis):
            for si,co,hs in zip(e[j]*np.sin(tt),np.cos(tt),axbase[j]):p=b.clip(p,np.array([si,co]),hs-slack)
        if not len(p):continue
        tt=np.linspace(cut,max(sv.boundary),181);dn=np.column_stack((np.sin(tt),np.cos(tt)));allp=dn@p.T
        for j in np.unique(np.argmax(allp,axis=1)[::15]):
            if p[j,0]>.001:points.append([p[j,0]*e[0],p[j,0]*e[1],p[j,1]])
    return np.array(points).reshape(-1,3)

def bank_field(points,N,width):
    # Merge the two x reflections and then the two y reflections of
    # each center, so every subsequent binary operation preserves both.
    a=[]
    for p in points:
        plus=[]
        for sy in (1.,-1.):
            q=[[S.Jet.scalar(np.full_like(N[0].val(),v)) for v in p*np.array([sx,sy,1.])] for sx in (1.,-1.)]
            plus.append(mix.mix(q[0],q[1],N,width)[0])
        a.append(mix.mix(plus[0],plus[1],N,width)[0])
    while len(a)>1:
        v=[mix.mix(a[j],a[j+1],N,width)[0] for j in range(0,len(a)-1,2)]
        if len(a)%2:v.append(a[-1])
        a=v
    return a[0]

class Whole(b.Joined):
    def __init__(self,base,points,weight,o):
        self.base=base;self.rims=base.rims;self.r=base.r;self.points=points;self.blend=weight
        self.inw=o['mirror_bank_width'];self.cross=o['mirror_outer_width'];self.info={};self.stats={}
    def block(self,x,a):
        Q,C,f=self.base.block(x,a)
        if not len(self.points) or self.blend==0:return Q,C,f
        N,_=self.normal(x,a);old=[p-self.r*n for p,n in zip(b.source.jets.vector_jet(f),N)]
        n=mix.vals(N);p=self.points;orbits=np.vstack([p*np.array([sx,sy,1.]) for sx in (1.,-1.) for sy in (1.,-1.)])
        hh=n@orbits.T;j=np.argmax(hh,axis=1);ids=np.arange(len(x));mx=hh[ids,j];hc=np.sum(n*mix.vals(old),axis=1)
        depth=2+int(np.ceil(np.log2(max(1,len(p)))));extra=depth*self.inw*35/256
        take=mx+extra>hc-self.cross
        if not take.any():return Q,C,f
        cut=lambda field,flag:[S.Jet({ij:np.broadcast_to(c,x.shape)[flag] for ij,c in v.c.items()}) for v in field]
        N1=cut(N,take);old1=cut(old,take);data=orbits[j[take]]
        pre=[S.Jet.scalar(v) for v in data.T]
        hh[ids,j]=-np.inf;amb=take&(mx-hh.max(1)<=self.inw+extra)
        if amb.any():
            exact=bank_field(p,cut(N,amb),self.inw)
            hit=amb[take]
            for l,fld in enumerate(exact):
                for ij,coeff in fld.c.items():
                    if ij not in pre[l].c:pre[l].c[ij]=np.zeros(take.sum())
                    pre[l].c[ij][hit]=coeff
        new,_=mix.mix(old1,pre,N1,self.cross)
        ff=f.copy()
        ff[:,take]=b.source.jets.arr([v+self.blend*(p-v)+self.r*n for v,p,n in zip(old1,new,N1)])
        norm,lo,hi=b.source.original.figure.combine(ff)
        qr=np.zeros((len(x),2,2))
        for j,k in enumerate((lo,hi)):
            good=abs(k)>1e-14;qr[:,j,j]=np.where(good,1/np.where(good,k,1)-self.r,np.nan)
        return qr,ff[0]-self.r*norm,ff

def select_paths(base,row,points,transform,hard,L,o):
    n=o['fan_registered_phases'];offsets=np.array([0,8,19,30,43]);ang=np.arange(n)*2*np.pi/n
    k,w=np.polynomial.legendre.leggauss(o['fan_gauss_order']);h=1/o['fan_cells']
    xx=(h*(np.arange(o['fan_cells'])[:,None]+(1+k)/2)).ravel();wx=np.tile(h*w/2,o['fan_cells'])
    # Each path uses a smooth marked angular endpoint lift plus a signed
    # interior bend. These are actual paths on the moving primary world.
    start=base.rims[0].lift(ang);end=base.rims[1].lift(ang[:,None]+2*np.pi*offsets/128)
    delta=(end-start[:,None]+np.pi)%(2*np.pi)-np.pi;curves=[]
    for bend in o['fan_bends']:
        phi=start[:,None,None]+delta[:,:,None]*xx+bend*np.sin(np.pi*xx)
        rate=delta[:,:,None]+bend*np.pi*np.cos(np.pi*xx)
        x=np.broadcast_to(xx,phi.shape).ravel()
        f0=base.geometry(x,phi.ravel())[2];maximum=Whole(base,points,1.,o)
        df=maximum.geometry(x,phi.ravel())[2]-f0
        curves.append((f0,df,rate.ravel()))
    ng=384;u=np.arange(ng)*2*np.pi/ng;f0=hard[0](np.zeros(ng),u)
    f1=transform.map(hard[1](np.ones(ng),u));N0=b.source.original.figure.combine(f0)[0];N1=b.source.original.figure.combine(f1)[0]
    cap=10/max(2*row['parameters']['H'],2*float(max(abs(f0[0,:,0]))))
    need=[]
    for off in offsets:
        _,c=b.port.turns(f0[0],np.roll(f1[0],-off*3,axis=0),N0,np.roll(N1,-off*3,axis=0),cap);need.append(float(max(c)))
    need=np.array(need);options=[]
    for k in o['oblique_weights']:
        lengths=[]
        for f0,df,rate in curves:
            v=transform.map(f0+k*df)
            speed=np.linalg.norm(v[1]+v[2]*rate[:,None],axis=1)
            lengths.append(np.min(speed.reshape(n,len(offsets),len(xx))@wx,axis=0))
        shortest=np.min(lengths,axis=0);errors=(need**2-shortest**2)/(need**2+shortest**2)
        options.append(dict(weight=k,lengths=shortest.tolist(),relative_offset_gaps=errors.tolist(),score=float(max(errors)+.16*np.mean(errors))))
    choose=min(options,key=lambda z:z['score'])
    return dict(options=options,selected=choose,hard_length_lower_estimates=need.tolist(),
        scope='The five path families are integrated on the moving primary support, including the nonround ambient deformation. Literal open-collar substitutions and shorter paths are checked on the independent final world.')
