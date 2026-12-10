"""Change the attained five-step world by a regular-disk extension of its actual new waist motion."""
import json,sys
from copy import copy
from pathlib import Path
import numpy as np
from r940_install_a_frame_compatible_terminal_turning_profile_with_no_loss_of_either_material_waist_witness_on_the_whole_attained_cap import (
    TurningWaist,TAU,TIMES,at,bank,raw,normalized,vector,Points,tensor,restore,Spliced,FullAudit,SameGraph)
from r940_cover_the_entire_registered_material_disk_with_two_independent_physical_spline_fields_against_both_finite_gram_pencils import disk_jets
from r940_install_the_equal_arclength_waist_frame_of_the_changed_initial_world_on_the_complete_registered_spatial_chord_movie import Paths
def apply(q,value,d1,d2):
    return np.stack((value,d1*q[:,1],d1*q[:,2],d1*q[:,3]+d2*q[:,1]**2,
                     d1*q[:,4]+d2*q[:,1]*q[:,2],d1*q[:,5]+d2*q[:,2]**2),axis=1)
def product(a,b):
    x,y=a[:,0],b[:,0]
    return np.stack((x*y,x*b[:,1]+y*a[:,1],x*b[:,2]+y*a[:,2],
                     x*b[:,3]+y*a[:,3]+2*a[:,1]*b[:,1],x*b[:,4]+y*a[:,4]+a[:,1]*b[:,2]+a[:,2]*b[:,1],
                     x*b[:,5]+y*a[:,5]+2*a[:,2]*b[:,2]),axis=1)
def evalpoly(q,c):
    k=np.arange(len(c));z=q[:,0];P=np.polynomial.polynomial.polyval
    return apply(q,P(z,c),P(z,k[1:]*c[1:]),P(z,k[2:]*(k[2:]-1)*c[2:]))
def block(q):
    return np.stack((q.real,q.imag,np.zeros_like(q.real)),axis=-1)
class Extension:
    def __init__(self,W,rim,coef,order=19,samples=449):
        self.W=W;self.rim=rim;self.turn=TurningWaist(rim,coef);self.order=order;self.samples=samples;self.coeff={};self.grid={}
    def fourier(self,t):
        t=float(t)
        if t not in self.coeff:
            u=np.arange(self.samples)*TAU/self.samples
            x=self.turn.position(u,t)
            F=np.fft.fft(x)/len(x);m=np.arange(self.order+1)
            self.coeff[t]=np.where(m%2,F[m],0.),np.where(m%2,F[-m],0.)
        return self.coeff[t]
    def coordinate(self,y,v):
        key=(y.tobytes(),v.tobytes())
        if key in self.grid:return self.grid[key]
        z=Points(self.W.F.W.p,y,TAU*v)
        D=np.stack(disk_jets(z,self.W.F.W.pair.d,slice(None)),axis=1)
        coord=D[:,:,0]+1j*D[:,:,1]
        yd=-product(coord,coord.conj()).real;yd[:,0]=y
        if len(self.grid)>20:self.grid.clear()
        self.grid[key]=coord,yd,z.w;return self.grid[key]
    def radius(self,coord,y,sigma):
        Y=y[:,0];C=1.+Y+Y**2+Y**3;U=(1.+2*Y+3*Y**2)/C
        g=.5*U-4*sigma*Y**3;gp=.5*((2.+6*Y)/C-U*U)-12*sigma*Y**2
        h=np.sqrt(C)*np.exp(-sigma*Y**4)
        return product(coord,apply(y,h,h*g,h*(g*g+gp)))
    def delta(self,t,y,v,sigma):
        if not t:return np.zeros((len(y),6,3))
        coord,yd,w=self.coordinate(y,v);z=self.radius(coord,yd,sigma);c,d=self.fourier(t)
        low=evalpoly(z,c)+evalpoly(z.conj(),d)
        ids=np.flatnonzero(y<.18)
        if len(ids):
            u,ix=np.unique(TAU*v[ids],return_inverse=True);g,tg,*_=self.turn.frames(u,t)
            dx=tg-g;D=dx[:,:,0]+1j*dx[:,:,1]
            k=np.arange(len(c));e=np.exp(1j*u)
            for j in range(3):
                D[:,j]-=np.polynomial.polynomial.polyval(e,c*(1j*k)**j)+np.polynomial.polynomial.polyval(e.conj(),d*(-1j*k)**j)
            D=D[ix];a=np.clip((y[ids]-.032)/.148,0.,1.);p=(1-a)**3*(1+3*a+6*a*a)
            py=-30*(a*(1-a))**2/.148;pyy=-60*a*(1-a)*(1-2*a)/.148**2
            R=np.stack((p*D[:,0],py*D[:,0],p*D[:,1],pyy*D[:,0],py*D[:,1],p*D[:,2]),axis=1)
            residue=normalized([v[ids] for v in w],block(R))
            Z=block(low);Z[ids]+=residue
            return Z
        return block(low)
    def pole(self,t,sigma):
        c,d=self.fourier(t);q=2*np.exp(-sigma)
        Z=np.zeros(6,dtype=complex);Z[1:3]=q*np.array([c[1]+d[1],1j*(c[1]-d[1])]);return block(Z)
class DiskWorld:
    def __init__(self,old,co,extension,sigma):
        self.base=old;self.F=old.F;self.c=old.c;self.s=old.s;self.co=co;self.ext=extension;self.sigma=sigma;self.cache={}
    def point(self,t,y,v,parent=None):
        q=copy(self.base.any(t,np.c_[y,v]) if parent is None else parent)
        q.z=q.eval(at(t,self.co))[0]+self.ext.delta(float(t),y,v,self.sigma)
        return q
    def any(self,t,xy):
        xy=np.asarray(xy);key=float(t),xy.tobytes()
        if key not in self.cache:
            if len(self.cache)>48:self.cache.clear()
            self.cache[key]=self.point(t,xy[:,0],xy[:,1])
        return self.cache[key]
class DiskAudit(FullAudit):
    def polar(self,t):
        parent=self.g.ref;old=parent.pole0+bank.POLE@at(t,self.W.F.parent)
        init=parent.pole0+bank.POLE@at(0.,self.W.F.parent);iv=np.linalg.inv(np.linalg.cholesky(init[1:3]@init[1:3].T))
        Z=old+self.W.ext.pole(t,self.W.sigma);T=iv@Z[1:3]
        return float(np.max(abs(np.linalg.eigvalsh(T@T.T)-1.))),float(bank.RNEW*np.max(abs(tensor(Z[None])[3])))
    def aggregate(self,c,tt,P,E,kept,ft,nsearch):
        r=super().aggregate(c,tt,P,E,kept,ft,nsearch)
        for row in r['rows']:
            t=row['t'];g,k=self.polar(t);z=self.model(t).values(at(t,c))
            row['gram']=max(z['gram'],g);row['focus']=max(z['focus'],k)
            row['actual_new_pole']=[g,k]
            if g>z['gram']:row['gram_site']=[1.,0.]
            if k>z['focus']:row['focal_site']=[1.,0.]
        g=max(v['gram'] for v in r['rows']+r['spots']);k=max(v['focus'] for v in r['rows']+r['spots'])
        r['score']+=g-r['gram']+3*(max(0.,k-.993)-max(0.,r['focus']-.993))
        r['gram']=g;r['focus']=k;r['worst_focal']=max(r['rows']+r['spots'],key=lambda v:v['focus'])
        return r

def verify(W,rim,E):
    y=np.array([.041,.102,.237,.687,.94]);u=np.array([.029,.411,1.127,2.109,3.017]);t=.763;s=.7
    def vals(y,u):
        return raw(Points(W.F.W.p,y,u).w,E.delta(t,y,u/TAU,s))
    base=vals(y,u);h=1.2e-6
    yp,ym=vals(y+h,u),vals(y-h,u);up,um=vals(y,u+h),vals(y,u-h)
    a=np.max(abs(np.stack((yp[:,0]-ym[:,0],up[:,0]-um[:,0]),axis=1)/(2*h)-base[:,1:3]))
    b=np.max(abs(np.stack((yp[:,1]-ym[:,1],up[:,1]-um[:,1],up[:,2]-um[:,2]),axis=1)/(2*h)-base[:,3:]))
    u=TAU*(np.arange(177)+.31)/177;y=np.zeros_like(u)
    edge=vals(y,u);p,q,*_=E.turn.frames(u,t)
    bd=max(np.max(abs(edge[:,[0,2,5]]-(q-p))),np.max(abs(edge[:,[1,3,4]])))
    h=1.1e-4;uv=np.array([0.,.25,.5,.75]);p0=E.delta(t,np.full(4,1.-h*h),uv,s)[:,0]
    tip=E.pole(t,s);pole=np.max(abs(np.stack(((p0[0]-p0[2])/(2*h),(p0[1]-p0[3])/(2*h)))-tip[1:3]))
    if a>3e-6 or b>3e-4 or bd>1e-8 or pole>3e-6:raise ArithmeticError(('finite harmonic waist or pole continuation',a,b,bd,pole))
    return [float(q) for q in (a,b,bd,pole)]
def main(root,aux,out):
    from r940_install_the_equal_arclength_waist_frame_of_the_changed_initial_world_on_the_complete_registered_spatial_chord_movie import scorefield
    W,rim,old,tab,five=restore(root,aux);r=bank.RNEW
    prev=json.loads(next(aux.rglob('true_integrated_curvature_profile_in_the_same_attained_registered_whole_cap.json')).read_text())
    out.mkdir(exist_ok=True);path=out/'whole_five_step_world_with_literal_disk_extension_of_its_new_waist_and_actual_three_component_corrections.json'
    if 'effective_curvature_controls' not in prev:
        raise ValueError('the earlier physical turning calculation did not attain a complete new waist')
    coef=np.array(prev['effective_curvature_controls'])
    if not np.any(coef):raise ValueError('same waist would duplicate the five-step world')
    from r940_enclose_the_two_true_curvature_radius_endpoints_of_a_material_turning_profile_on_the_changed_closed_equal_speed_waist import certify_turn
    from fractions import Fraction
    try:
        proof=certify_turn(root,aux,rim,coef,r)
    except (ArithmeticError,ValueError,StopIteration) as exc:
        proof={'geometry_certificate_unresolved':str(exc)}
    original_turn=coef.copy();mult=proof.get('largest_verified_multiplier')
    if mult is not None and Fraction(mult)>0:coef=coef*float(Fraction(mult))
    path.write_text(json.dumps({'original_boundary_controls':original_turn.tolist(),'actual_boundary_controls':coef.tolist(),'waist_enclosure':proof}))
    print('BOTH ENDPOINT RADIUS WINDOWS OF THE WHOLE-TIME TRUE TURNING PROFILE',proof,flush=True)
    yc=np.array([.0005,.003,.007,.012,.019,.027,.052,.105,.18,.27,.39,.54,.68,.79,.89,.97,.995,.999]);y,u=np.meshgrid(np.unique(np.r_[yc,(np.arange(43)+.37)/43]),(np.arange(113)+.29)/113,indexing='ij')
    y=y.ravel();u=u.ravel();tm=np.unique(np.r_[TIMES,np.linspace(0.,1.,17),tab['time']])
    from r940_release_the_whole_polar_patch_and_both_spatial_jets_through_the_registered_analytic_cap_movie_in_regular_cartesian_coordinates import initial_pole
    basepole=initial_pole(W.F.W);tip0=basepole+bank.POLE@at(0.,W.F.parent)
    tip_inv=np.linalg.inv(np.linalg.cholesky(tip0[1:3]@tip0[1:3].T))
    ext={m:Extension(W,rim,coef,m) for m in (13,27)}
    checks={str(m):verify(W,rim,v) for m,v in ext.items()};screen={}
    held={}
    for t,yh,vh in five['kept']:held.setdefault(float(t),set()).add((yh,vh))
    for t,yh,vh in prev.get('outer_contacts_and_true_hotspots',[]):held.setdefault(float(t),set()).add((yh,vh))
    zero=np.zeros_like(old)
    for t in tm:
        t=float(t);xy=np.c_[y,u]
        if t in held:xy=np.vstack((xy,np.array(sorted(held[t]))))
        src=W.any(t,xy);F=src.eval(at(t,old))[0]
        for m,E in ext.items():
            for s in (0.,.4,1.2,2.8):
                val=F+E.delta(t,xy[:,0],xy[:,1],s);g,k,mirror=scorefield(val,src.inv,r)
                pole=basepole+bank.POLE@at(t,W.F.parent)+E.pole(t,s);PT=tip_inv@pole[1:3]
                gp=float(np.max(abs(np.linalg.eigvalsh(PT@PT.T)-1.)));kp=float(r*np.max(abs(tensor(pole[None])[3])))
                a=screen.setdefault((m,s),[0.,0.,1.,0.,0.]);a[0]=max(a[0],g.max(),gp);a[1]=max(a[1],k.max(),kp);a[2]=min(a[2],mirror.min())
                if kp>=a[1]:a[3:]=[float(t),[1.,0.]]
                idx=np.argmax(k)
                if k[idx]>=a[1]:a[3:]=[float(t),xy[idx].tolist()]
        W.cache.clear();W.F.jet_cache.clear();W.F.any_cache.clear();W.F.O.fixed.clear()
    data=np.load(next(aux.rglob('genuine-initial-material-paths-common-planar-waist-skeleton-and-integer-vector-flows.npz')))
    (m,s),_=min(screen.items(),key=lambda q:q[1][0]+3*max(0.,q[1][1]-.993)+1.5*max(0.,-q[1][2]))
    V=DiskWorld(W,old,ext[m],s);P=Paths(V,data,20);E=bank.MatrixEnergy(V,19,47);B=DiskAudit(V,32,97,.25);H=DiskAudit(V,45,139,.49)
    c=zero.copy();prices=H.aggregate(c,tm,P,E,held,True,10)
    meta=dict(angular_controls=coef.tolist(),original_boundary_controls=original_turn.tolist(),waist_enclosure=proof,m=m,sigma=s,literal_residual_cutoff=[.032,.18],initial_unchanged=True,
              complete_original_five=five['independent'],prior_direct_transition=prev.get('independent'),derivative_and_pole_checks=checks,
              screens=[(list(k),a) for k,a in screen.items()],first=prices,steps=[],rejected=[],coeff=c.tolist())
    def save():
        meta['kept']=[[t,*p] for t,sites in held.items() for p in sorted(sites)];path.write_text(json.dumps(meta))
    save();print('LITERAL HARMONIC EXTENSION OF THE ATTAINED NEW WAIST ON THE FIVE-STEP PHYSICAL WORLD',m,s,checks,prices['gram'],prices['focus'],prices['contact'],prices['network_peak'],prices['energy_peak'],flush=True)
    trust=.016
    for it in range(6):
        d=zero.copy()
        for j,t in enumerate(TIMES[1:],1):
            t=float(t);views=[(B.model(t),c[j],1.)]
            for tm0,loc in held.items():
                k=int(np.clip(np.searchsorted(TIMES,tm0,'right')-1,0,len(TIMES)-2));a=(tm0-TIMES[k])/(TIMES[k+1]-TIMES[k]);sh=1-a if k==j else a if k+1==j else 0.
                if sh>1e-8 and loc:views.append((V.any(tm0,sorted(loc)),at(tm0,c),sh))
            d[j]=bank.conic(t,c[j],views,P,trust,E)
        if np.max(abs(d))<1e-11:break
        tries=[]
        for scale in (1.,.5,.25,.125,.0625):
            v=c+scale*d
            if max(np.max(abs(bank.DD@z.ravel())-bank.DB) for z in v)>3e-5:continue
            q=[B.model(float(t)).values(v[j]) for j,t in enumerate(TIMES)]
            sg=max(a['gram'] for a in q);sk=max(a['focus'] for a in q);tries.append((sg+3*max(0.,sk-.993),scale))
        accepted=False
        for merit,f in sorted(tries)[:3]:
            cc=c+f*d;new=H.aggregate(cc,tm,P,E,held,True,5)
            gp=prices['gram'];kp=prices['focus']
            for t,sites in held.items():
                if sites:
                    row=V.any(t,sorted(sites)).values(at(t,c));gp=max(gp,row['gram']);kp=max(kp,row['focus'])
            old_score=prices['score']+(gp-prices['gram'])+3*(max(0.,kp-.993)-max(0.,prices['focus']-.993))
            if new['score']<old_score-2e-6 and new['gram']<=gp+.00015 and new['focus']<=kp+.00015 and new['contact']<=prices['contact']+.00025:
                c=cc;prices=new;meta['coeff']=c.tolist();meta['steps'].append(dict(iteration=it,factor=f,coeff=c.tolist(),price=new));accepted=True;save()
                print('ACCEPTED REAL COMPLETE HARMONIC-WAIST WORLD REPAIR',it,f,new['gram'],new['focus'],new['contact'],new['score'],flush=True)
                break
            meta['rejected'].append([it,f,new['gram'],new['focus'],new['contact'],new['score'],new['worst_focal']])
        trust=min(.022,trust*1.2) if accepted else trust*.45;save()
    H.save.clear();B.save.clear();W.cache.clear();V.cache.clear();W.F.jet_cache.clear();W.F.any_cache.clear();W.F.O.fixed.clear()
    A=DiskAudit(V,66,197,.337);F=bank.MatrixEnergy(V,29,73)
    result=A.aggregate(c,np.unique(np.r_[TIMES,np.linspace(0.,1.,35),tab['time']]),P,F,held,True,23)
    meta['independent']=result;save()
    print('INDEPENDENT COMPLETE WORLD WITH THE NEW EXACT WAIST AND MOVING REGULAR POLE COFRAME',len(meta['steps']),result['gram'],result['focus'],result['contact'],result['network_peak'],result['energy_peak'],result['worst_focal'],flush=True)
if __name__=='__main__':main(*(Path(q) for q in sys.argv[1:4]))
