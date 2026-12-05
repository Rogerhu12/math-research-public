"""Sharper support enclosures for the held sections and the two genuine mirror axes."""
import numpy as np
from flint import arb,ctx
import r939_isolate_the_actual_center_support_jets_of_frozen_native_sections_and_both_true_mirrors_by_a_preconditioned_material_box as root
import r939_enclose_the_complete_signed_center_curvature_of_the_initial_wide_bridge_in_a_normalized_planar_section_frame as f
I=f.I;ar=f.ar


def intersect(a,b):
    l=np.maximum(a.l,b.l);h=np.minimum(a.h,b.h)
    if np.any(l>h):raise ArithmeticError('Two certified support enclosures do not agree')
    return I(l,h)


class Sharp:
    def __init__(self,old,frozen,ze,axes):
        self.old=old;self.frozen=frozen;self.edges=ze;self.axes=axes
    def __call__(self,z,cp,sp):
        covered=(z.l>=self.frozen.edges[0])&(z.h<=self.frozen.edges[-1])
        value=self.old(z,cp,sp)
        if np.any(covered):
            data=self.frozen(z[covered],cp[covered],sp[covered])
            hit=intersect(value[covered],data);value.l[covered]=hit.l;value.h[covered]=hit.h
        return value
    def tight_axis(self,z,axis):
        value=self.old.tight_axis(z,axis);ze=self.edges;bank=self.axes[axis]
        L=np.maximum(0,np.searchsorted(ze,z.l,side='left')-1);H=np.minimum(len(ze)-2,np.searchsorted(ze,z.h,side='right')-1)
        out=bank[L]
        for k in range(1,int((H-L).max())+1):out=f.hull(out,bank[np.minimum(L+k,H)])
        return intersect(value,out)


def make(model,old,wide,zedge,stop,upper,op):
    width=stop;z0=zedge+(-1 if upper else 1)*width/2
    fe=np.array([ar.DOWN(z0-1.e-10),ar.UP(z0+1.e-10)])
    nm=op['frozen_angles'];na=op['axis_boxes'];d=f.Angular(2*nm)
    ids=np.arange(nm);az=2*np.pi*(ids+.5)/nm
    nx=d.sectors.co[2*ids+1];ny=d.sectors.si[2*ids+1]
    angular=f.Angular(nm);cp,sp=angular.trig(ids)
    src=f.upper.ReceiverBounds(model,op['gauss_boxes']) if upper else root.Inverse(wide)
    nz=np.linspace(old.edges[0],old.edges[-1],na+1)
    stats={'accepted_frozen':0,'accepted_mirror':0,'accepted_edges':0}
    def read(z,phi,c,s,t,cv,sv,key):
        prior=old(z,cv,sv)
        if upper:
            a=src.section(z,cv,sv);ok=np.ones(z.l.shape,bool)
        else:a,ok=src.enclose(z,phi,c,s,t)
        if ok.any():
            k=intersect(a[ok],prior[ok]);prior.l[ok]=k.l;prior.h[ok]=k.h
        stats[key]+=int(ok.sum())
        return prior
    raw=[];batch=op['inverse_batch']
    for i in range(0,nm,batch):
        v=slice(i,i+batch);zz=np.full_like(az[v],fe[0])
        v0=read(I(zz,np.full_like(zz,fe[1])),az[v],nx[v],ny[v],np.full_like(zz,angular.dp.h),cp[v],sp[v],'accepted_frozen')
        raw.append(v0)
    U=I(np.concatenate([j.l for j in raw]),np.concatenate([j.h for j in raw]))
    frozen=f.Table(fe,U.l[None,:,:],U.h[None,:,:]);axes=[];edges=[]
    for a in (0,1):
        vals=[];p0=(np.pi/2)*a
        for i in range(0,na,batch):
            zz=I(nz[i:min(i+batch,na)],nz[i+1:min(i+batch,na)+1])
            c=I(np.full(zz.l.shape,1.-a));s=I(np.full(zz.l.shape,float(a)))
            vals.append(read(zz,np.full_like(zz.l,p0),c,s,np.zeros_like(zz.l),c,s,'accepted_mirror'))
        axes.append(I(np.concatenate([j.l for j in vals]),np.concatenate([j.h for j in vals])))
        z=I(np.array([zedge]));c=I(np.array([float(1-a)]));s=I(np.array([float(a)]))
        edges.append(read(z,np.array([p0]),c,s,np.array([0.]),c,s,'accepted_edges'))
    stats['widths_of_edge_intervals']=[(e.h-e.l)[0].tolist() for e in edges]
    return Sharp(old,frozen,nz,axes),edges,stats


def cap_transfer(edge0,edge1,z,curve,doc):
    # All entries are now physical height derivatives at two exact material
    # axes of the original lower/upper center cuts. Their discrepancy gives
    # a small correction for the genuine C2 log-width resealing.
    from fractions import Fraction as Q
    D=f.wrap(f.q(z[-1])-f.q(z[0]))
    by=[]
    for end,endpoint in enumerate((edge0,edge1)):
        cell=0 if not end else len(z)-2;ix=0 if not end else -1
        ds=f.wrap(f.q(z[cell+1])-f.q(z[cell]));fields=[]
        for axis in range(2):
            controls=I(curve['c'][:,cell,axis]);old=[]
            for k in range(3):
                old.append(controls[ix]);controls=(len(controls.l)-1)*(controls[1:]-controls[:-1])/ds
            new=[endpoint[axis][0,i] for i in (0,1,2)]
            def ln(y):
                a=ar.arbI(arb(float(y.l)).log());b=ar.arbI(arb(float(y.h)).log());return I(a.l,b.h)
            body=[ln(new[0])-ln(old[0]),D*(new[1]/new[0]-old[1]/old[0]),
                  D.sq()*(new[2]/new[0]-(new[1]/new[0]).sq()-old[2]/old[0]+(old[1]/old[0]).sq())]
            fields.append([float(w.absup()) for w in body])
        by.append(fields)
    vals=np.asarray(by).max(axis=0)
    factor=I(vals[:,0])+I(5)*I(vals[:,1])/16+I(vals[:,2])/32
    eta=float(factor.h.max());e=ar.arbI(arb(eta).exp())
    # Existing certificate on the complete movable center, followed by its
    # Euclidean exterior parallel of radius r0, and the original true hard body.
    center=ar.arbI(arb('1.18954280254'))*e
    diameter=2*(center+ar.arbI(arb('.30')))
    doc['initial_width_transfer']=dict(endpoint_defect_component_bounds=by,
         logarithmic_amplitude_upper=eta,diameter_upper=float(diameter.h),
         maximum_hard_origin_radius_already_paid=1.484061,
         weak_halfwidth_upper=float((ar.arbI(arb('.433037'))*e+ar.arbI(arb('.30'))).h))
