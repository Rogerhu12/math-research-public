"""Continue the actual centrally paired Hu caps with a global, invertible triangular change."""
import json
import sys
from pathlib import Path

import numpy as np
from scipy.optimize import least_squares
from scipy.spatial import cKDTree
from scipy.interpolate import PchipInterpolator

import r940_turn_the_actual_elliptic_hu_displacement_peak_toward_the_normal_allowed_by_the_common_metric_and_both_rims as world


def mul(a,b):
    return np.stack((a[0]*b[0],a[1]*b[0]+a[0]*b[1],a[2]*b[0]+a[0]*b[2],
        a[3]*b[0]+2*a[1]*b[1]+a[0]*b[3],a[4]*b[0]+a[1]*b[2]+a[2]*b[1]+a[0]*b[4],
        a[5]*b[0]+2*a[2]*b[2]+a[0]*b[5]))


def constant(a,c):
    q=a.copy();q[0]+=c
    return q


def unary(a,v,d,dd):
    return np.stack((v,d*a[1],d*a[2],d*a[3]+dd*a[1]**2,d*a[4]+dd*a[1]*a[2],d*a[5]+dd*a[2]**2))


def exponential(a):
    e=np.exp(a[0])
    return unary(a,e,e,e)


class Ambient:
    """The same Cartesian formula is used at every material point and on both caps."""
    radius=1.055
    def __init__(self,z,relative=None):
        self.relative=relative
        self.z=z;self.w=z[:,:,0]+1j*z[:,:,1]
        x=self.w.real/self.radius;y=self.w.imag/self.radius
        self.rho=mul(x,x)+mul(y,y)
        u=np.maximum(0.,1.-self.rho[0])
        self.chi=unary(self.rho,u**3,-3*u*u,6*u)
        asym=mul(x,x)-mul(y,y);cross=2*mul(x,y)
        self.scale=np.stack((self.chi,mul(self.chi,self.rho),mul(self.chi,asym),mul(self.chi,cross)))
        bx=mul(self.chi,self.w.real);by=mul(self.chi,self.w.imag)
        self.height=np.stack((bx,by,mul(bx,self.rho),mul(by,self.rho)))

    def apply(self,co):
        a=co[0]
        if not -1<a<49/32:raise ArithmeticError('disk radial derivative may change sign')
        factor=constant(a*self.chi,1.)
        angle=np.einsum('i,ijn->jn',co[1:3],self.scale[:2])
        h=mul(self.w,mul(factor,exponential(1j*angle)))
        scale=exponential(np.einsum('i,ijn->jn',co[3:7],self.scale))
        base=self.z[:,:,2] if self.relative is None or len(co)==11 else self.z[:,:,2]+np.einsum('i,ijn->jn',co[11:13],self.relative)
        v=mul(scale,base)+np.einsum('i,ijn->jn',co[7:11],self.height)
        return np.stack((h.real,h.imag,v),axis=-1)


def recover(report,root):
    if not report.get('attained'):
        older=json.loads(next(root.rglob('actual-turned-elliptic-patch-and-its-full-moving-chiral-hu-cap.json')).read_text())
        ctrl=older['selected']
        if len(older['worlds'])!=36 or len(older['audit'])!=10:raise ValueError('the attained normal-directed physical field is missing')
        def old_field(dep,z,t,pivot):
            q=ctrl['candidate'];eta=t*t*(3-2*t)*world.old.cutoff(dep,ctrl['left'],ctrl['right'])
            return world.apply(z,eta,pivot,np.asarray(q['translation']),np.asarray(ctrl['axis_angle']))
        return ctrl,old_field
    ctrl=report['attained'][-1]['control'];clock=report['frozen_physical_depth_clock']
    pp=PchipInterpolator(clock['r'],clock['speed']).antiderivative()
    length=clock['length']
    def arc(r):return float((pp(r)-pp(0.))/length)
    lo=arc(min(ctrl['candidate']['r']+.015,(ctrl['candidate']['r']+ctrl['low_ring'])/2))
    mid=arc(ctrl['low_ring']);hi=arc(1.053)
    def field(dep,z,t,pivot):
        s=arc(dep);sd=float(pp(dep,1)/length);sdd=float(pp(dep,2)/length)
        def chain(v):return np.r_[v[0],v[1]*sd,v[2]*sd**2+v[1]*sdd]
        w=chain(world.old.cutoff(s,lo,hi))
        if s<mid:
            h=-world.old.cutoff(s,lo,mid);h[0]+=1.
        else:h=world.old.cutoff(s,mid,hi)
        h=chain(h);v=np.r_[w[0]*(1-w[0]),w[1]*(1-2*w[0]),w[2]*(1-2*w[0])-2*w[1]**2]
        q=t*t*(3-2*t)
        Y=world.apply(z,q*w,pivot,np.zeros(3),np.asarray(ctrl['axis_angle']))
        Y[[0,1,3]]+=q*(w[:,None]*np.asarray(ctrl['candidate']['translation'])+
                        h[:,None]*np.asarray(ctrl['low_translation'])+v[:,None]*np.asarray(ctrl['bridge']))[:,None,:]
        return Y
    return ctrl,field


def geometry(Y,clock,shear,H0,tube,orient):
    # Raw longitude speed is allowed to change. Frame change uses the fixed reference, never a new material clock.
    e2=Y[2]/clock[:,None];e1=(Y[1]+shear[:,None]*e2)/np.sqrt(H0)[:,None]
    E=(e1*e1).sum(1);F=(e1*e2).sum(1);G=(e2*e2).sum(1)
    half=(E+G)/2;d=np.hypot((E-G)/2,F);upper=half+d-1;lower=1-half+d
    cross=np.cross(Y[1],Y[2]);jac=np.maximum(1e-14,np.linalg.norm(cross,axis=1));n=orient*cross/jac[:,None]
    g=(Y[1]*Y[1]).sum(1);f=(Y[1]*Y[2]).sum(1);e=(Y[2]*Y[2]).sum(1)
    b=(Y[3]*n).sum(1);m=(Y[4]*n).sum(1);l=(Y[5]*n).sum(1)
    tr=(e*b+g*l-2*f*m)/(2*jac**2);K=(b*l-m*m)/jac**2
    focus=tube*(abs(tr)+np.sqrt(np.maximum(0.,tr*tr-K)))
    return upper,lower,focus,n,jac/(clock*np.sqrt(H0))



def audit_cartesian_jet(world_data):
    ambient=world_data[0];z=ambient.z
    co=np.array([.22,-.31,.19,-.27,.13,.16,-.17, .39,-.23,.22,-.18])
    val=ambient.apply(co)
    inds=np.flatnonzero((np.linalg.norm(z[0,:,:2],axis=1)<.78*Ambient.radius)&(np.linalg.norm(z[2],axis=1)>.04))
    if not len(inds):raise ArithmeticError('no regular interior actual material point for the derivative check')
    i=inds[len(inds)//2];a=np.array([.79,-.36])
    x=z[0,i];v=a[0]*z[1,i]+a[1]*z[2,i];b=a[0]**2*z[3,i]+2*np.prod(a)*z[4,i]+a[1]**2*z[5,i]
    w=a[0]*val[1,i]+a[1]*val[2,i];d=a[0]**2*val[3,i]+2*np.prod(a)*val[4,i]+a[1]**2*val[5,i]
    def position(p):
        xy=complex(p[0],p[1]);X=p[0]/Ambient.radius;Y=p[1]/Ambient.radius;rr=X*X+Y*Y;chi=max(0.,1.-rr)**3
        q=xy*(1+co[0]*chi)*np.exp(1j*chi*(co[1]+co[2]*rr))
        sc=np.exp(chi*np.dot(co[3:7],[1.,rr,X*X-Y*Y,2*X*Y]))
        h=sc*p[2]+chi*((co[7]+co[9]*rr)*p[0]+(co[8]+co[10]*rr)*p[1])
        return np.array([q.real,q.imag,h])
    errors=[]
    for hh in (4e-4,1.8e-4):
        k=hh/(1+np.linalg.norm(v));plus=position(x+k*v+.5*k*k*b);minus=position(x-k*v+.5*k*k*b)
        e1=np.linalg.norm((plus-minus)/(2*k)-w)/max(1.,np.linalg.norm(w))
        e2=np.linalg.norm((plus+minus-2*position(x))/k**2-d)/max(1.,np.linalg.norm(d))
        errors.append([e1,e2])
    if errors[-1][0]>3e-6 or errors[-1][1]>8e-5:raise ArithmeticError('actual Cartesian jet disagrees with directional differences')
    return errors

def run(c,parent_path,continuation=None):
    last=json.loads(next(parent_path.rglob('distinct-material-macro-and-low-collar-on-the-centrally-opposite-hu-caps.json')).read_text())
    ctrl,field=recover(last,parent_path);report={'physical_parent':'separate macro and collar' if last.get('attained') else 'the selected pose of the 36 normal-directed cap pairs','construction':[],'independent':[]}
    out=c['out']/'triangular-world-map-of-the-actual-centrally-opposite-hu-sphere.json'
    def save():
        temp=out.with_suffix('.partial');temp.write_text(json.dumps(report,separators=(',',':')));temp.replace(out)
    def make(n,nu,rr,times):
        W,A=c['get'](n)
        if ctrl is not None:rr=np.unique(np.r_[rr,ctrl['candidate']['r'],ctrl.get('low_ring',ctrl['right'])])
        arr={};reference=None;rest0=c['build'](W,A,0.,rr,nu)
        b0=W.interp(0.,1)[2]
        for t in times:
            z=c['build'](W,A,t,rr,nu);bt=W.interp(t,1)[2]
            if ctrl is not None:
                q=ctrl['candidate'];pivot=z[q['r']][-1][0,q['j']*(nu//16)]
            raw=[];position=[];rowR=[];rowU=[];registered_ii=[[],[],[]];s=[];w=[];H=[];weight=[];legacy=[];local=[];local_mark=[]
            for k,(dep,(Z,clock,H0,wref,ang,std)) in enumerate(z.items()):
                Y=Z if field is None else field(dep,Z,t,pivot)
                raw.append(Y);position.append(c['Med'].at_angle(Y[0],ang))
                near=world.old.cutoff(dep,.085,.96);inner=world.old.cutoff(dep,.25,1.052);small=world.old.cutoff(dep,.25,.63)
                two=np.zeros((2,6));two[:,[0,1,3]]=np.stack((near,inner-small))
                local.append(np.broadcast_to(two[:,:,None],(2,6,Y.shape[1])))
                local_mark.append(np.broadcast_to(two[:,:,None],(2,6,len(ang))))
                Med=c['Med'];Z0=rest0[dep][0];speed,ell,qr=clock;B,B1,_=c['Tw'].frame_basis(c['F'],dep)
                if continuation is not None:
                    rowU.append(Med.at_angle(ell*Y[2]/speed[:,None],ang))
                    drift=(qr+ell*(B1@bt))/speed;speed_ratio=ell/speed
                    rowR.append(Med.at_angle(Y[1]+drift[:,None]*Y[2],ang))
                    # The omitted second derivatives of the longitude multiply Y_u. They are tangent,
                    # including after each subsequent genuine ambient map, and vanish against its normal.
                    registered_ii[0].append(Med.at_angle(Y[3]+2*drift[:,None]*Y[4]+drift[:,None]**2*Y[5],ang))
                    registered_ii[1].append(Med.at_angle(speed_ratio[:,None]*(Y[4]+drift[:,None]*Y[5]),ang))
                    registered_ii[2].append(Med.at_angle(speed_ratio[:,None]**2*Y[5],ang))
                    if c.get('capture_complete_material_jets',False):
                        base_ring=W.ring_base(dep);sr,srr,su=base_ring[2:5]
                        mean_r=np.mean(sr);mean_rr=np.mean(srr)
                        D,Dr,Drr=[Med.spec(v,-1) for v in (speed,sr,srr)]
                        D,Dr,Drr=D-D[0],Dr-Dr[0],Drr-Drr[0]
                        alpha_r=Dr/ell-D*mean_r/ell**2
                        alpha_rr=Drr/ell-2*Dr*mean_r/ell**2-D*mean_rr/ell**2+2*D*mean_r**2/ell**3
                        alpha_ru=sr/ell-speed*mean_r/ell**2;alpha_uu=su/ell
                        if np.max(abs(qr/ell+alpha_r))>2e-8:raise ArithmeticError('the material longitude and its radial drift disagree')
                        B2=c['Tw'].frame_basis(c['F'],dep)[2]
                        inv=ell/speed
                        drr=inv*(B2@bt-alpha_rr-2*alpha_ru*drift-alpha_uu*drift**2)
                        drth=-(alpha_ru+alpha_uu*drift)*inv**2
                        dthth=-alpha_uu*inv**3
                        for j,correction in enumerate((drr,drth,dthth)):
                            registered_ii[j][-1]+=Med.at_angle(Y[2]*correction[:,None],ang)
                if t==0.:
                    T0r=Z0[1];T0u=Z0[2]
                else:
                    primitive=Med.spec(speed,-1)
                    label=2*np.pi*np.arange(len(speed))/len(speed)+(primitive-primitive[0])/ell
                    old_angle=Med.inverse_circle(speed,label-t*c['phase']-B@(bt-b0))
                    speed0=Med.at_angle(speed,old_angle);q0=Med.at_angle(qr,old_angle)
                    du=(speed/speed0);dr0=(q0-qr-ell*(B1@(bt-b0)))/speed0
                    old_u=Med.at_angle(Z0[2],old_angle)
                    T0r=Med.at_angle(Z0[1],old_angle)+dr0[:,None]*old_u;T0u=du[:,None]*old_u
                refspeed=np.linalg.norm(T0u,axis=1);mixed=np.einsum('ni,ni->n',T0r,T0u)/refspeed
                refH=np.einsum('ni,ni->n',T0r,T0r)-mixed*mixed
                if np.any(refH<=0) or np.any(refspeed<=0):raise ArithmeticError('singular actual registered reference')
                s.extend(refspeed);w.extend(-mixed);H.extend(refH)
                S,V=c['Med'].quantities(Y,clock);d=V-wref;j=(S+d*d)/H0
                legacy.extend((abs(j-1)+np.sqrt((j-1)**2+4*d*d/H0))/2)
                dr=(rr[min(k+1,len(rr)-1)]-rr[max(0,k-1)])/2
                weight.extend(dr*refspeed*np.sqrt(refH))
            Y=np.concatenate(raw,axis=1);pts=np.vstack(position)
            sp=np.asarray(s);wt=np.asarray(w);h=np.asarray(H);weight=np.asarray(weight)
            p=np.zeros((6,len(pts),3));p[0]=pts
            if reference is None:reference=pts
            if continuation is not None:
                p[1]=np.vstack(rowR);p[2]=np.vstack(rowU)
                for k,v in enumerate(registered_ii,3):p[k]=np.vstack(v)
            world_data=(Ambient(Y,np.concatenate(local,axis=2)),Ambient(p,np.concatenate(local_mark,axis=2)),sp,wt,h,weight,reference)
            if continuation is not None:
                world_data[1].radii=rr;world_data[1].angular=nu
                if t==0.:initial_registered=p.copy()
                world_data[1].initial_registered=initial_registered
            upper,lower,*_=geometry(Y,sp,wt,h,c['tube'],c['flag'])
            mismatch=float(abs(np.maximum(upper,lower)-np.asarray(legacy)).max())
            print('OLD ARC CLOCK VERSUS FULL THREE GRAM',n,t,mismatch,flush=True)
            if t==0. and np.max(np.maximum(upper,lower))>1e-10:raise ArithmeticError('initial self comparison did not give identity')
            report.setdefault('frame_checks',[]).append(dict(t=t,angular=n,legacy_difference=mismatch))
            arr[t]=world_data
        return arr
    def all_values(t,bank,co):
        W,P,s,w,H,weight,initial=bank[t];clock=t*t*(3-2*t);v=clock*co
        Y=W.apply(v);pos=Y[0];upper,lower,focus,n,area=geometry(Y,s,w,H,c['tube'],c['flag'])
        radius=np.linalg.norm(pos,axis=1);centers=np.linalg.norm(pos+c['tube']*n,axis=1)
        tree=cKDTree(pos);r=c['tube'];near,idx=tree.query(-pos,k=5);ds=pos[:,None,:]+pos[idx];d2=(ds*ds).sum(2)
        opp=np.max(2*r*abs(np.einsum('nki,ni->nk',ds,n))/np.maximum(1e-14,d2),axis=1)
        _,idx=tree.query(pos,k=6);ds=pos[idx]-pos[:,None,:];d2=(ds*ds).sum(2)
        ordinary=np.max(np.divide(2*r*abs(np.einsum('nki,ni->nk',ds,n)),d2,out=np.zeros_like(d2),where=d2>1e-12),axis=1)
        fixed=c['fixed'];_,idx=tree.query(fixed,k=10);ds=pos[idx]-fixed[:,None,:];d2=(ds*ds).sum(2)
        rim=float(np.divide(2*r*abs(np.einsum('nki,nki->nk',ds,n[idx])),d2,out=np.zeros_like(d2),where=d2>1e-12).max())
        y=P.apply(v)[0];d=np.linalg.norm(y-initial,axis=1)
        def mark(b):
            alpha=2*np.arcsin(min(.999,b/2.70))
            def one(x):
                nx=np.linalg.norm(x,axis=1);ny=np.linalg.norm(y,axis=1)
                ang=np.arccos(np.clip((x*y).sum(1)/np.maximum(1e-15,nx*ny),-1.,1.))
                return nx*nx+ny*ny-2*nx*ny*np.cos(np.maximum(0.,ang-alpha))
            m=np.minimum(one(initial),one(initial*np.array([1,1,-1])))
            return float(np.sqrt(np.maximum(0.,m.max()))-b),int(m.argmax())
        mg,ix=mark(.3*2.70259)
        stat=dict(gram=float(np.maximum(upper,lower).max()),focal=float(focus.max()),opposite=float(opp.max()),
            ordinary=float(ordinary.max()),rim=rim,minimum_antipodal_chord=float(near.min()),minz=float(pos[:,2].min()),
            centered_radius=float(radius.min()),outward_center=float(centers.min()),area_ratio=float(weight@area/weight.sum()),
            largest_projection_above_rim=float(np.linalg.norm(pos[pos[:,2]>=.315,:2],axis=1).max(initial=0.)),
            lowest_horizontal_radius=float(np.linalg.norm(pos[np.argmin(pos[:,2]),:2])),
            radial_change=float(abs(np.linalg.norm(y,axis=1)-np.linalg.norm(initial,axis=1)).max()),signed_macro_gap=mg,
            material_index=ix,material_x=initial[ix].tolist(),material_y=y[ix].tolist(),max_displacement=float(d.max()))
        return (upper,lower,focus,opp,ordinary),stat
    rr=np.unique(np.r_[.002,np.linspace(.025,1.058,28),c['rad'].breaks,.06,.32,.63,.83,1.035])
    if continuation is not None:return continuation(c,parent_path,make,all_values,rr)
    basis=make(59,16,rr,(0.,.5,1.));nco=13
    report['cartesian_jet_errors']=audit_cartesian_jet(basis[1.]);save()
    print('ACTUAL TRIANGULAR CARTESIAN TWO-JET CHECK',report['cartesian_jet_errors'],flush=True)
    def residual(co):
        rows=[]
        for t in (.5,1.):
            v,stat=all_values(t,basis,co)
            for i,q in enumerate(v):
                x=np.maximum(0.,q if i<=1 else q-1)
                take=min(8,len(x));rows.extend(np.sort(np.partition(x,-take)[-take:])/np.sqrt(take))
            rows.extend([2.5*abs(stat['area_ratio']-1),7*max(0.,.270259-stat['centered_radius']),
                7*max(0.,.540518-stat['outward_center']),max(0.,stat['rim']-1)])
            if t==1.:rows.extend([16*max(0.,-stat['signed_macro_gap']),4*max(0.,stat['minz']-.269)])
        return np.r_[rows,.025*co]
    starts=[np.zeros(nco)]
    for sign in (1.,-1.):
        v=np.zeros(nco);v[[0,1,3,7,8,11,12]]=[.15,.35*sign,-.14,.70*sign,.45,.22,.08];starts.append(v)
    bounds=([-.88,-1.5,-2,-1.4,-1.8,-1.8,-1.8,-3.,-3.,-3.,-3.,-.7,-.7],[1.32,1.5,2,1.4,1.8,1.8,1.8,3.,3.,3.,3.,.7,.7])
    for k,co in enumerate(starts):
        fit=least_squares(residual,co,bounds=bounds,max_nfev=22,ftol=1e-5,xtol=1e-5,gtol=1e-6,diff_step=2e-5)
        norm=float(np.linalg.norm(residual(fit.x)));stat=all_values(1.,basis,fit.x)[1]
        report['construction'].append(dict(start=k,cost=norm,coefficients=fit.x.tolist(),terminal=stat));save()
        print('ACTUAL TRIANGULAR HU DISK AND HEIGHTS',k,norm,stat,flush=True)
    work=np.unique(np.r_[rr,np.linspace(.001,1.059,73),np.array(c['Plate'].SPANS).ravel()])
    bank=make(149,64,work,(0.,.13,.28,.415,.55,.68,.79,.89,.955,1.))
    for tag,co in [('restored',np.zeros(nco))]+[('construction-'+str(a['start']),np.asarray(a['coefficients'])) for a in report['construction']]:
        rows=[dict(t=t,**all_values(t,bank,co)[1]) for t in bank]
        report['independent'].append(dict(tag=tag,sections=rows));save()
        print('INDEPENDENT FULL TRIANGULAR HU WORLD',tag,{key:max(v[key] for v in rows) for key in
              ('gram','focal','opposite','ordinary','rim','radial_change')},rows[-1],flush=True)


if __name__=='__main__':
    parent=Path(sys.argv[-1])
    world.main(sys.argv[1:-1],experiment=lambda c:run(c,parent))
