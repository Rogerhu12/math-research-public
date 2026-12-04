"""New rigid cap height on a full registered field and actual Gauss-curvature variations at fixed working labels."""
import numpy as np

import r938_check_the_two_material_spline_rows_on_every_angular_cell_and_keep_nonlocal_spatial_chord_witnesses_in_the_fit as guarded
import r938_vary_the_two_forward_material_labels_and_localized_cartesian_bends_of_the_full_half_shoulder_annulus_together as direct
import r938_continue_the_full_negative_cauchy_collar_of_the_signed_polar_metric_and_attach_one_integrated_spatial_field_to_the_whole_annulus as collar
forms=direct.forms


class Lowered:
    def __init__(self,body,change,window):
        self.body=body
        self.change=float(change)
        self.left,self.right=window
        if not 0<self.left<self.right<1:raise ValueError('The translation must be rigid on the two hard openings')

    def evaluate(self,x,u):
        W=self.body.evaluate(x,u).copy()
        v,d,dd=collar.blend_jet(x,self.left,self.right)
        W[0,:,2]+=self.change*v
        W[1,:,2]+=self.change*d
        W[3,:,2]+=self.change*dd
        return W


def target(model,x):
    """K and its one-sided derivative in the first material coordinate."""
    old=model.old
    t=np.asarray(x);i=np.clip(np.searchsorted(old.rk,t,side='right')-1,0,len(old.rk)-2)
    step=old.rk[i+1]-old.rk[i];z=(t-old.rk[i])/step
    b,b1,m=old.p(t);a,a1,am=model.hyp.p(t)
    dm=np.sum(old.poly[i,1:]*np.arange(1,6)*z[:,None]**np.arange(5),axis=1)/step
    width=model.return_at-model.xh
    u=np.clip((t-model.xh)/width,0.,1.)
    c,dc,dd=collar.blend_jet(t,model.xh,model.return_at)
    ddd=np.where((t>=model.xh)&(t<model.return_at),60*(1-6*u+6*u*u)/width**3,0.)
    # Pxxx = (1-c)Axxx + c Bxxx + 3c'(Bxx-Axx) + 3c''(Bx-Ax) + c'''(B-A).
    L=model.L
    dax=-model.hyp.q**2*L*a1
    dmu=(1-c)*dax+c*dm+3*dc*(m-am)-3*dd*(b1-a1)/L-ddd*(b-a)/L**2
    p,v,mu=model.p(t)
    return mu/p,dmu/p-mu*L*v/p**2


class Grid(guarded.Grid):
    def __init__(self,*args,gauss_weight,**kw):
        super().__init__(*args,**kw)
        self.gauss_weight=gauss_weight
        # Only the terminal connected positive component inherits the polar donor's outward sign.
        x=np.unique(np.r_[np.linspace(0,1,8193),self.world.reference.rk])
        k,_=target(self.world.reference,x)
        bad=np.where(k<=0)[0]
        self.positive_after=1. if len(bad)==0 and k[-1]<=0 else (x[min(bad[-1]+2,len(x)-1)] if len(bad) else 0.)

    def read(self,y):
        report,cache=super().read(y)
        q=self.world.labels(self.s,self.ph,y)[0][0]
        val,_=target(self.world.reference,q)
        k=cache[3];err=k.prod(axis=1)-val;i=np.argmax(abs(err))
        good=(q>self.positive_after)&(val>0.)
        report['gauss_difference']=float(abs(err[i]))
        report['gauss_rms']=float(np.sqrt(np.mean(err**2)))
        report['gauss_site']=[float(z[i]) for z in (self.s,self.ph,q,k[:,0],k[:,1],val)]
        report['polar_wrong_sign']=max(0.,float(-k[good,0].min())) if np.any(good) else 0.
        return report,cache

    def rows(self,y,cache):
        rows=super().rows(y,cache)
        w=self.world;r=self.r
        W,N,area,k,ray=cache[:5]
        q=w.labels(self.s,self.ph,y)[0][0]
        val,grad=target(w.reference,q)
        e=k.prod(axis=1)-val
        good=(q>self.positive_after)&(val>0.)
        ids=np.unique(np.r_[forms.sites(e,self.s,self.ph),forms.sites(-e,self.s,self.ph),
            forms.sites(np.where(good,-k[:,0],-1e30),self.s,self.ph)])
        s,u=self.s[ids],self.ph[ids];Z,V=w.physical(s,u,y,True)
        dN=forms.normal_columns(Z,V,N[ids],area[ids]);der=[]
        for j in range(2):
            a,b=ray[ids,:,j].T
            T=a[:,None]*Z[1]+b[:,None]*Z[2]
            dT=a[:,None,None]*V[1]+b[:,None,None]*V[2]
            h=a[:,None]**2*Z[3]+2*(a*b)[:,None]*Z[4]+b[:,None]**2*Z[5]
            dh=a[:,None,None]**2*V[3]+2*(a*b)[:,None,None]*V[4]+b[:,None,None]**2*V[5]
            der.append(-np.einsum('ni,nik->nk',h,dN)-np.einsum('ni,nik->nk',N[ids],dh)
                       -2*k[ids,j,None]*np.einsum('ni,nik->nk',T,dT))
        dd=k[ids,1,None]*der[0]+k[ids,0,None]*der[1]
        bx=w.fields(w.Bx,s,u,all_six=False)[0]
        D=np.concatenate((dd,-grad[ids,None]*bx,np.zeros((len(ids),w.nu))),axis=1)
        scale=r*r*self.gauss_weight
        for sign in (-1,1):rows.append((sign*scale*e[ids],sign*scale*D,1))
        ok=good[ids]
        if np.any(ok):
            g=np.pad(der[0][ok],((0,0),(0,w.nx+w.nu)))
            rows.append((-r*k[ids[ok],0],-r*g,1))
        return rows


def score(report,weights,r,unit,comparison,gw):
    ref=guarded.exchange.objective(report,weights,r,unit,comparison)
    previous=max(0.,report['shape_excess'])
    return ref+weights[1]*(max(previous,r*r*gw*report['gauss_difference'],r*report['polar_wrong_sign'])-previous)
