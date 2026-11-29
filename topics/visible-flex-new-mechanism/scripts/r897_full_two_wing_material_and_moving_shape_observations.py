"""Move every named physical cut through both free material maps and read the two wings in one fixed target."""
import numpy as np
from r885_complete_named_scientific_operands import sha,raw,aid
from r859_material_two_jets_with_variations import lift
from r892_three_component_latitude_metric import gram,average,score
from r896_complete_coaxial_world_and_two_ended_spatial_columns import WIDTH,OUTER,HALF,TOP,RIM
from r896_entire_closed_shell_contacts_and_stationary_return import frozen_rows,return_samples
from r897_shared_periodic_cone_development_and_port_angles import primitive_table,M,T0,A,B,C
from r897_two_unfilled_wings_and_shared_endpoint_material_jets import BridgeField,geometry_controls,LFT,RGT,END,E

def nums(z):
    x=np.clip(z,0,1)
    return x-x**4*(2.5+x*(-3+x)),.5*x*x-x**5*(2+x*(-2.5+6*x/7))

def layer(s,tl,l0,l1,tr,r0,r1,a,b):
    k=(tr-tl-E*(l0+r0)/2-E**2*(l1-r1)/7)/(b-a-E)
    x,m=nums((s-a)/E);y,n=nums((b-s)/E)
    return tl+k*(s-a)+(l0-k)*E*x+l1*E**2*m+(r0-k)*E*(.5-y)-r1*E**2*(1/7-n)

def cut_coordinates(F,angles,knots):
    t,z=np.meshgrid(knots,angles,indexing='ij')
    zz=lift(z)
    L,LD,LDD,_=F.chart.section(lift(LFT),zz);R,RD,RDD,_=F.chart.section(lift(RGT),zz)
    l,d,e=L.value,LD.value,LDD.value;r,f,g=R.value,RD.value,RDD.value
    left=t<=l;right=t>=r;band=~(left|right)
    def bisect(lo,hi,test):
        for _ in range(55):
            mid=(lo+hi)*.5;q=test(mid);lo=np.where(q,mid,lo);hi=np.where(q,hi,mid)
        return (lo+hi)*.5
    z0=np.zeros_like(t);ss=z0.copy()
    if left.any():
        mask=left;ll=l[mask];dd=d[mask];ee=e[mask]
        ss[mask]=bisect(z0[mask],z0[mask]+LFT,lambda v:layer(v,0,1,0,ll,dd,ee,0,LFT)<t[mask])
    if right.any():
        mask=right;rr=r[mask];ff=f[mask];gg=g[mask]
        ss[mask]=bisect(z0[mask]+RGT,z0[mask]+END,lambda v:layer(v,rr,ff,gg,WIDTH,1,0,RGT,END)<t[mask])
    if band.any():
        theta=zz.value[band];gamma,ax,bx=F.chart.components(lift(theta))
        lam=((t[band]-T0)/M+C)*np.sqrt((A-B*np.cos(theta))**2+(B*np.sin(theta))**2+M*M)
        ss[band]=np.hypot(lam+ax.value,bx.value)
    ss=np.where(t==0,0.,np.where(t==WIDTH,END,ss))
    # The radial free map may move the polynomial collar joins off the
    # ordinary material grid. Recover every reference-clock join at its
    # raw normal labels even when the spatial clock has different cuts.
    extras=np.array([0.,E/2,E,LFT-E,LFT-E/2,LFT,RGT,RGT+E/2,RGT+E,END-E,END-E/2,END])
    aa,az=np.meshgrid(extras,angles,indexing='ij')
    el=aa<LFT;er=aa>RGT;eb=~(el|er);et=np.zeros_like(aa)
    for nm,ms in [('left',el),('band',eb),('right',er)]:
        if ms.any():et[ms]=F.height(lift(aa[ms]),lift(az[ms]),nm).value
    t=np.vstack((t,et));z=np.vstack((z,az));ss=np.vstack((ss,aa))
    left=np.vstack((left,el));right=np.vstack((right,er));band=np.vstack((band,eb))
    s=ss.copy();phi=z.copy()
    for name,mask,a,b in [('left',left,0.,LFT),('band',band,LFT,RGT),('right',right,RGT,END)]:
        if not mask.any():continue
        v=ss[mask];az=F.reg_angle(v,z[mask],name,True)
        if name=='band':phi[mask]=az;continue
        x=(v-a)/(b-a)
        if F.terms.get((name,4)):
            def test(p):return p+.035*F.free(name,4,lift(x),lift(p)).value<az
            # At fixed x the signed offset is bounded independently of the lift.
            pad=1+sum(.035*abs(c) for i,j,c in F.terms[(name,4)])
            phi[mask]=bisect(az-pad,az+pad,test)
        else:phi[mask]=az
        if F.terms.get((name,3)):
            p=lift(phi[mask])
            sx=bisect(0*x,0*x+1.,lambda y:y+.035*F.free(name,3,lift(y),p).value<x)
            s[mask]=a+(b-a)*sx
    s=np.where(t==0,0.,np.where(t==WIDTH,END,s))
    return dict(s=s,phi=phi,base_s=ss,raw_theta=z,true_height=t)

class World:
    def __init__(self,book,clock,ident,opt,old_spatial):
        self.book=book;self.clock=clock;self.ident=ident;self.opt=opt
        self.last_cone=None;self.last_table=None
        from r896_complete_coaxial_world_and_two_ended_spatial_columns import Bridge
        self.old=Bridge(old_spatial,clock) if any(b for a,b in old_spatial) else None
    def tag(self,params):
        labs,q=params;return [self.ident,list(map(list,labs)),aid(q)]
    def instance(self,params):
        cc=geometry_controls(params);n=self.opt['periodic_cells']
        tag=sha(raw([cc,n]))
        if tag!=self.last_cone:
            self.last_table=self.book.unit('oblique_periodic_integrals_and_shared_endpoint_Hermite',
                                           [cc,n],lambda:primitive_table(cc,n))
            self.last_cone=tag
        return BridgeField(params,self.clock,self.last_table,self.old)
    def read(self,params,x,p,forced=None):
        u,v=np.broadcast_arrays(x,p);key=[self.tag(params),aid(u),aid(v),forced]
        F=self.instance(params)
        return self.book.unit('all_six_on_named_marked_left_band_and_right_wing',key,
                              lambda:F.sample(u,v,forced))
    def cuts(self,params,p):
        knots=np.unique(np.r_[self.clock.cuts(),T0+M*np.array([.371,.372,.442,.925,.995,.999])])
        key=[self.tag(params),aid(p),aid(knots)]
        F=self.instance(params)
        return self.book.unit('actual_height_and_cone_amplitude_cuts_in_final_material',key,
                              lambda:cut_coordinates(F,p,knots))
    def donor(self,params,x,frozen):
        x=np.asarray(x,float);N=self.opt['donors'];p=np.arange(N)*2*np.pi/N
        if frozen is not None:
            if (frozen['parent']!=self.ident or frozen['N']!=N or
                    sha(raw({k:v for k,v in frozen.items() if k!='identity'}))!=frozen['identity']):
                raise ValueError('frozen chart and metric identity mismatch')
            params=list(map(tuple,frozen['labels'])),np.asarray(frozen['q'])
        rate=self.instance(params).chart.q
        pieces=[]
        for i in range(0,len(x),32):
            a=x[i:i+32];U,P=np.meshgrid(a,p,indexing='ij')
            six=self.read(params,U,P)['six']
            def grouped():
                mean=average(gram(np.moveaxis(six,-2,1)),np.ones(N));zz=(a>=LFT)&(a<=RGT)
                if zz.any():
                    mean[zz]=np.column_stack((np.ones(np.count_nonzero(zz)),np.zeros(np.count_nonzero(zz)),
                                             (rate*a[zz])**2))
                return mean
            parts=self.book.unit('three_component_positive_angular_mean_and_exact_fixed_middle',
                                 [self.tag(params),N,aid(a)],grouped)
            pieces.append(parts)
        return np.concatenate(pieces)
    def freeze(self,params):
        z=dict(parent=self.ident,labels=list(map(list,params[0])),q=params[1].tolist(),N=self.opt['donors'],
               panels=self.opt['periodic_cells'],middle=[LFT,RGT],true_rate='Gamma/(2*pi)',
               rule='complete frozen world angular mean on each remaining wing with equal positive weights')
        z['identity']=sha(raw(z));return z

def band_debits(W,params,angles):
    out=[]
    for side,s in [('left',LFT),('right',RGT)]:
        on=np.full(angles.shape,s)
        a=W.read(params,on,angles,'band');b=W.read(params,on,angles,side)
        out.append(a['six']-b['six'])
    return np.asarray(out)

def read(W,params,x,p,frozen,ncuts,nreturn):
    U,P=np.meshgrid(x,p,indexing='ij')
    f=W.read(params,U,P);F=np.moveaxis(f['six'],-2,1)
    target=W.donor(params,x,frozen)
    ft=None if frozen is None else frozen['identity']
    key=[W.tag(params),aid(x),aid(p),ft,ncuts,nreturn]
    sc=W.book.unit('whole_three_gram_rows_in_both_unfilled_wings_and_true_middle',key,
                   lambda:score(gram(F),target))
    ph=2*np.pi*np.arange(ncuts)/ncuts;co=W.cuts(params,ph)
    ss=co['s'];pp=co['phi'];a,ix=np.unique(ss,return_inverse=True)
    cut=W.read(params,ss,pp);donor=W.donor(params,a,frozen)[ix.ravel()]
    def cutobs():
        h=cut['six'];z=score(gram(np.moveaxis(h,-2,1)).reshape(-1,1,3),donor)
        z.update(rows=z['rows'].reshape(ss.shape+(3,)),all_six=h,capacity_radius=ss,
                 actual_material_phi=pp,raw_theta=co['raw_theta'],true_height=co['true_height'],
                 physical_height_debit=float(np.max(abs(cut['height']-co['true_height']))))
        return z
    observed=W.book.unit('full_signed_moving_true_cut_rows_in_the_identical_global_material',key,cutobs)
    fixed=return_samples(W.book,p,nreturn)
    offsets=np.array([0.,.5,-.5,1.,-1.,2.,-2.])
    base=p[None,:]+np.pi*x[:,None]/END
    Phi=base[:,:,None]+np.sin(np.pi*x[:,None,None]/END)*offsets
    slope=(np.pi/END)*(1+np.cos(np.pi*x[:,None,None]/END)*offsets)
    S=np.broadcast_to(x[:,None,None],Phi.shape)
    curve=W.read(params,S,Phi)['six']
    def paths():
        speed=np.linalg.norm(curve[...,1,:]+slope[...,None]*curve[...,2,:],axis=-1)
        lengths=np.trapezoid(speed,x,axis=0)
        start=F[0,0];far=float(np.hypot(OUTER-np.linalg.norm(start[:,:2],axis=-1),WIDTH).max())
        return dict(lengths=lengths,far=far,signed=1-lengths/far,finite_quadrature=True)
    path=W.book.unit('admissible_named_paths_over_both_wings_and_common_middle',key,paths)
    seams=band_debits(W,params,p)
    return dict(six=F,m=sc,cut=observed,fixed=fixed,paths=path,seams=seams,
                material_inverse_error=f['inverse_error'])

def residual(v,g,mask,weights):
    p=v['paths']['signed'];use=p>0 if mask is None else mask
    def scaled(a):a=np.asarray(a);return a.ravel()/np.sqrt(a.size)
    geom=frozen_rows(v['six'],v['fixed'],g,v['cut'])
    return np.r_[scaled(v['m']['rows']),weights['geometry']*scaled(geom),
                 weights['paths']*scaled(p*use),weights['cut']*scaled(v['cut']['rows'])],use

def summary(v,g,weights):
    return dict(eta=v['m']['eta'],cut_eta=v['cut']['eta'],worst_eta=max(v['m']['eta'],v['cut']['eta']),
        rms=v['m']['rms'],geometry=g['max_violation'],fixed_angle_zero_modes=v['m']['rows'].mean(axis=1).tolist(),
        path_deficit=max(0.,float(v['paths']['signed'].max())),max_two_port_debit=float(np.max(abs(v['seams']))),
        outer_port_debit=float(np.max(abs(g['cut_debits']))),value=float(np.linalg.norm(residual(v,g,None,weights)[0])),
        physical_cut_inverse=v['cut']['physical_height_debit'],peak=v['m']['peak'],finite_only=True)
