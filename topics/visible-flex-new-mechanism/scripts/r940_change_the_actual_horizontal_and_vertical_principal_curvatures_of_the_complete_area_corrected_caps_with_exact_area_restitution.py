"""An actual upper/lower world height change, with exact area restitution."""
import argparse
import json
import numpy as np
from scipy.interpolate import PchipInterpolator
from r940_evaluate_the_full_polar_area_map_at_the_true_moved_points_in_the_same_two_tangent_frames import PositiveCap, integral, quadrature, price
from r940_price_the_complete_nonhorizontal_material_shear_of_the_area_corrected_outer_caps import TMAX, TWOPI, step


def bump(z,width):
    q=np.maximum(0,1-z*z)
    return q**6,-12*z*q**5/width,(-12*q**5+120*z*z*q**4)/width**2


class RaisedCap(PositiveCap):
    def __init__(self,t,ns,nmer,mode,amp):
        super().__init__(t,ns,nmer)
        self.mode=mode;self.amp=amp
        self.Hbase=self.H2
        # The support is wholly inside the rounded turn, away from both
        # clock tapers. All quantities are evaluated on the physical disk.
        self.lt=.86*np.pi/2+.015
        self.lstart=self.Hbase+.4+.07*self.lt
        self.lend=self.Hbase+.4+.93*self.lt
        self.lc=(self.lstart+self.lend)/2
        self.width_b=(self.lend-self.lstart)/2
        l=np.linspace(self.lstart,self.lend,nmer+1)
        s=self.sdata
        pp=[];dd=[]
        for z in l:
            values=self.angular_density(s,np.full_like(s,z))
            delta,rdelta=values[-2:]
            # Positive baseline prefix s-u theta plus actual height change.
            pp.append(integral(delta,s));dd.append(integral(rdelta,s))
        self.ltab=l;self.tab=np.asarray(pp);self.dtab=np.asarray(dd)
        self.dm=self.tab[:,-1];self.dmp=self.dtab[:,-1]
        self.delta_areas=integral(self.dm,l)
        self.delta=float(self.delta_areas[-1])
        self.shift=-self.delta/self.P
        self.H2=self.Hbase+self.shift
        if self.H2<=0:raise ArithmeticError("actual world height used all available area")
        # The true longitudinal area outside the supported strip is
        # unchanged: its restitution P*shift cancels the new area delta.
        self.mass_to_lparent=self.l_from_mass
        old_m=self.l_from_mass.x
        base_l=self.l_from_mass(old_m)
        # Preserve original curve and raw depth labels. Replace the initial
        # straight cylinder by H2/Hbase and add only the new physical area.
        add=np.interp(base_l,l,self.delta_areas,left=0,right=self.delta)
        changed=np.where(base_l<=self.Hbase,old_m*self.H2/self.Hbase,
                         old_m+self.P*self.shift+add)
        self.l_from_mass=PchipInterpolator(changed,base_l)
        self.geometric_knots=np.unique(np.clip(np.r_[self.geometric_knots,
            changed[::max(1,len(changed)//35)]/self.E],0,1))

    def angular_density(self,s,l):
        ot=np.interp(s,self.sdata,self.omega[:,0])
        k=np.interp(s,self.sdata,self.omega[:,1])
        p=np.interp(s,self.sdata,self.omega[:,2])
        h=np.interp(s,self.sdata,self.omega[:,3])
        off=self.offset(l);us=self.sine(l)
        ys=np.sqrt(np.maximum(0,1-us*us))
        z=(l-self.lc)/self.width_b
        active=np.abs(z)<1
        # All nonzero height jets lie in the constant turning-rate portion.
        upp=np.where(active,ys/.86,0)
        ypp=np.where(active,-us/.86,0)
        a=1-off*k;ap=-us*k
        rho2=(h-off)**2+p*p
        arg=self.mode[0]*rho2/25+self.mode[1]
        psi_s=2*a*p/25
        psi_l=-2*us*(h-off)/25
        psi_sl=-2*us*k*p/25
        psi_ll=(-2*upp*(h-off)+2*us*us)/25
        co=np.cos(arg);si=np.sin(arg);freq=self.mode[0]
        f=co;fs=-si*freq*psi_s;fl=-si*freq*psi_l
        fsl=-co*freq**2*psi_s*psi_l-si*freq*psi_sl
        fll=-co*freq**2*psi_l**2-si*freq*psi_ll
        b,bp,bpp=bump(z,self.width_b);ep=self.amp
        ws=ep*b*fs
        wl=ep*(bp*f+b*fl)
        wsl=ep*(bp*fs+b*fsl)
        wll=ep*(bpp*f+2*bp*fl+b*fll)
        zl=ys+wl;zll=ypp+wll
        b2=us*us+zl*zl
        det=a*a*b2+us*us*ws*ws
        rho=np.sqrt(det)
        diff=np.where(active,(a*a*(2*ys*wl+wl*wl)+us*us*ws*ws)/(rho+a),0.)
        rp=(a*ap*b2+a*a*(us*upp+zl*zll)+us*upp*ws*ws+us*us*ws*wsl)/rho
        rdiff=np.where(active,rp-ap,0.)
        return a,us,ys,ws,wl,rho,diff,rdiff

    def prefix_correction(self,s,l,deriv=False):
        inside=(l>=self.lstart)&(l<=self.lend)
        out=np.zeros_like(s)
        if not inside.any():return out
        ss=s[inside];ll=l[inside]
        d=self.dtab if deriv else self.tab
        a=np.clip(np.searchsorted(self.sdata,ss,side="right")-1,0,len(self.sdata)-2)
        b=np.clip(np.searchsorted(self.ltab,ll,side="right")-1,0,len(self.ltab)-2)
        x=(ss-self.sdata[a])/(self.sdata[a+1]-self.sdata[a])
        y=(ll-self.ltab[b])/(self.ltab[b+1]-self.ltab[b])
        out[inside]=(1-y)*((1-x)*d[b,a]+x*d[b,a+1])+y*((1-x)*d[b+1,a]+x*d[b+1,a+1])
        return out

    def values(self,u,v):
        # Exterior polar part uses the exact same Minkowski support map.
        # For all meridian points replace the nominal jets and lookup.
        mask=v*self.E<=self.f0
        out=np.empty(u.shape+(3,));err=0.
        if (~mask).any():
            outside,err=super().values(u[~mask],v[~mask])
            out[~mask]=outside
        if not mask.any():return out,err
        U=u[mask]%1; ar=v[mask]*self.E
        l=self.l_from_mass(np.clip(ar,0,self.f0))
        off=self.offset(l);us=self.sine(l)
        dm=np.interp(l,self.ltab,self.dm,left=0,right=0)
        dmp=np.interp(l,self.ltab,self.dmp,left=0,right=0)
        m=self.P-TWOPI*off+dm
        mp=-TWOPI*us+dmp
        lo=np.zeros_like(U);hi=np.full_like(U,self.P)
        for _ in range(39):
            s=(lo+hi)/2
            th=np.interp(s,self.sdata,self.omega[:,0])
            cond=s-off*th+self.prefix_correction(s,l)<U*m
            lo=np.where(cond,s,lo);hi=np.where(cond,hi,s)
        s=(lo+hi)/2
        th=np.interp(s,self.sdata,self.omega[:,0])
        err=max(err,float(np.max(abs((s-off*th+self.prefix_correction(s,l))/m-U))))
        U_l=(-us*th+self.prefix_correction(s,l,True)-U*mp)/m
        a,us,ys,ws,wl,rho,_,_=self.angular_density(s,l)
        su=m/rho;lv=self.E/m;sv=-su*U_l*lv
        first1=a*su;first2=ws*su
        tt=a*sv;nn=-us*lv;yy=ws*sv+(ys+wl)*lv
        length=np.hypot(first1,first2)
        dot=(first1*tt+first2*yy)/length
        normal=np.sqrt(np.maximum(0,(first1*yy-first2*tt)**2/length**2+nn**2))
        out[mask]=np.stack((length,dot,normal),axis=-1)
        return out,err

def pair_delta(base,old,new,nz,nu):
    from r940_evaluate_the_full_polar_area_map_at_the_true_moved_points_in_the_same_two_tangent_frames import metric_defect
    # Outside the completed angular turn the restored cylinder and the
    # changed patch have exactly cancelling area changes. Both actual
    # polar positions, their material area charts and target remain
    # identical there. Use the unaltered total saved by the previous
    # whole-domain evaluation and integrate the true difference only.
    end=old.f0/old.E
    cuts=np.unique(np.clip(np.r_[np.linspace(0,end,nz+1),
        base.geometric_knots,old.geometric_knots,new.geometric_knots],0,end))
    cuts=cuts[np.r_[True,np.diff(cuts)>1e-10]]
    d=np.diff(cuts);c=(cuts[:-1]+cuts[1:])/2
    v=np.column_stack((c-d/(2*np.sqrt(3)),c+d/(2*np.sqrt(3)))).ravel()
    u,v=np.meshgrid((np.arange(nu)+.5)/nu,v)
    weights=np.repeat(d/2,2)[:,None]/nu
    N,_=base.values(u,v);F,_=old.values(u,v);G,err=new.values(u,v)
    _,p0=metric_defect(F,N);_,p1=metric_defect(G,N)
    return float(np.sum(weights*(p1-p0))),float(np.max(abs(G[...,0]*G[...,2]/new.E-1))),err


def main():
    cmd=argparse.ArgumentParser()
    cmd.add_argument("config");cmd.add_argument("earlier");cmd.add_argument("--out",required=True)
    a=cmd.parse_args()
    with open(a.config,encoding="utf8") as f:cfg=json.load(f)
    with open(a.earlier,encoding="utf8") as f:prior=json.load(f)
    ts=prior["phases"]
    modes=[(1,0),(2,np.pi/2),(3,0)]
    # Conservative whole-time global C2 envelope is proved in the note:
    # all later smooth phase convex combinations preserve |amp|<=4e-4.
    eps=.0004
    accepted=[]
    full=[]
    for si,cfg0 in enumerate(cfg["grids"]):
        ns,nmer,nu,nz=[cfg0[k] for k in ("ns","nmer","nu","nz")]
        ref=PositiveCap(ts[0],ns,nmer)
        stage=[]
        for j,t in enumerate(ts[1:]):
            old=PositiveCap(t,ns,nmer)
            if si==0:
                vals=[]
                for md in modes:
                    for sign in [-1,1]:
                        new=RaisedCap(t,ns,nmer,md,eps*sign)
                        delta,det,err=pair_delta(ref,old,new,nz,nu)
                        vals.append((delta,md,sign,det,err,new.delta,new.H2))
                best=min(vals,key=lambda v:v[0])
                accepted.append((best[1],best[2]) if best[0]<0 else None)
                row=dict(t=t,all_changes=vals,best=best)
            else:
                pick=accepted[j]
                if pick is None:
                    row=dict(t=t,accepted=False);stage.append(row);continue
                md,sign=pick
                new=RaisedCap(t,ns,nmer,md,eps*sign)
                delta,det,err=pair_delta(ref,old,new,nz,nu)
                prev=prior["full_stages"][-1][j+1]["initial"]["energy"]
                row=dict(t=t,accepted=delta<0,mode=md,amount=eps*sign,
                         earlier_full_energy=prev,paired_entire_integral_change=delta,
                         paired_new_full_energy=prev+delta,actual_area_change_restituted=new.delta,
                         actual_cylinder_length=new.H2,area_error=det,inverse_residual=err)
            stage.append(row)
            print("R940_TRUE_WORLD_CAP_HEIGHT",si,j,json.dumps(row),flush=True)
            with open(a.out,"w",encoding="utf8") as out:
                json.dump(dict(phases=ts,grids=cfg["grids"],full_stages=full,active=stage,picks=accepted),out)
        full.append(stage)
    with open(a.out,"w",encoding="utf8") as out:
        json.dump(dict(phases=ts,grids=cfg["grids"],full_stages=full,picks=accepted),out)


if __name__=="__main__":
    main()
