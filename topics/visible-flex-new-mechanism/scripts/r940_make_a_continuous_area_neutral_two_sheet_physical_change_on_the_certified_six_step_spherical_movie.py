"""Move two interior sheets over an actual time strip, with a common area-neutral support."""
from fractions import Fraction
from pathlib import Path
import json,sys
import numpy as np
from flint import arb,ctx
from scipy.spatial.transform import Rotation
import r940_enclose_explicit_stereographic_gauss_inverses_and_the_finite_area_capacity_of_two_true_physical_sheets as cap
import r940_enclose_the_real_first_variation_integrals_and_second_time_derivatives_of_the_quartic_spherical_steiner_offsets as real
from r940_certify_the_complete_normal_tube_of_the_nine_profile_hersch_world_with_exact_degree_eight_time_controls import combine
prev,paired,dy,unit,vec,frame,dot=cap.prev,cap.paired,cap.dy,cap.unit,cap.vec,cap.frame,cap.dot
exact,core,joint,free=prev.exact,prev.core,prev.joint,prev.free

def moment_box(F,t):
    weights=real.fractions_controls(len(F),0,t)[0][-1]
    X,err=combine(F,weights)
    low,W,A=exact.initial.price.m.limits(X,96);g=low-6*err;w=W+6*err;hp=A+6*err
    assert g>.09 and w<1.6 and hp<4.1
    lip=max(np.sqrt(3)/g**3+3*w/g**4,(2+w*w/g**2)/g**2+(2+w*w/g**2)*hp/g**3+
            2*np.sqrt(3)*hp*(w/g**4+w**3/g**6))
    rad=4*arb.pi()*dy(2*err*(1+lip));(a,m),_,_=exact.initial.price.true_moments(X)
    m+=arb(0,rad);a+=arb(0,rad);return m,m*m-4*arb.pi()*a

def physical_windows(F,P,t0,M0,E0,offset,n):
    low,high=moment_box(F,t0),moment_box(F,1)
    second,_=real.real_bounds(F,t0,1,n)
    m,e=[a.union(b)+arb(0,(dy(1-t0)**2)*d/8) for a,b,d in zip(low,high,second)]
    scale=(E0/e).sqrt();off=offset+(M0-scale*m)/(4*arb.pi())
    W=real.fractions_controls(len(F),t0,1)[0];cs=[]
    for co in P.T:
        vals=[sum((arb(x.numerator)/x.denominator)*dy(y) for x,y in zip(row,co)) for row in W]
        z=vals[0]
        for q in vals[1:]:z=z.union(q)
        cs.append(z)
    return np.asarray(cs,dtype=object),scale,off

class Hull:
    """Every normal cone has a single actual anchor dominating all its corner normals."""
    def __init__(self,rays,xyz,axes,co,scale,off,n):
        assert n&(n-1)==0
        self.known=[];self.anchor_cache={};self.groups=[]
        dim=np.linspace(-1,1,n+1)
        uv=np.array([(a,b) for a in dim for b in dim]).reshape(n+1,n+1,2)
        normal_sets=[]
        for k in range(3):
            for sign in (-1,1):
                C=np.zeros((n+1,n+1,3));C[:,:,k]=sign
                C[:,:,(k+1)%3]=uv[:,:,0];C[:,:,(k+2)%3]=uv[:,:,1]
                cells=np.stack((C[:-1,:-1],C[1:,:-1],C[:-1,1:],C[1:,1:]),axis=2)
                mid=cells.mean(axis=2).reshape(-1,3)
                owners=np.concatenate([np.argmax(block@xyz.T,axis=1) for block in np.array_split(mid,max(1,len(mid)//512))])
                normal_sets.append((C,cells,owners.reshape(n,n)))
        for k in np.unique(np.concatenate([w[2].ravel() for w in normal_sets])):
            true=prev.position(unit(vec(rays[k])),axes,co,scale,off)
            mid=np.array([float(v.mid()) for v in true]);assert np.max(np.abs(mid))<16
            err=max(float(abs(v-dy(x)).upper()) for x,v in zip(mid,true))+1e-11
            self.anchor_cache[k]=(mid,err)
        for C,cells,owner in normal_sets:
            av=np.array([self.anchor_cache[k][0] for k in owner.ravel()]).reshape(n,n,3)
            er=np.array([self.anchor_cache[k][1] for k in owner.ravel()]).reshape(n,n)
            cc=np.einsum('ijuv,ijv->iju',cells,av)-3*er[:,:,None]-1e-11
            levels=np.full((n+1,n+1),np.inf)
            for m,(i,j) in enumerate(((0,0),(1,0),(0,1),(1,1))):
                dst=levels[i:i+n,j:j+n];np.minimum(dst,cc[:,:,m],out=dst)
            self.groups.append((C.reshape(-1,3),levels.ravel(),np.linalg.norm(C.reshape(-1,3),axis=1)*(1+1e-12)))
    def lower(self,X):
        mid=np.array([float(q.mid()) for q in X]);assert np.max(abs(mid))<16
        spread=3*max(float(abs(q-dy(x)).upper()) for x,q in zip(mid,X))+1e-10
        best=-1.
        for c,room in self.known:
            best=max(best,room-(1+1e-12)*np.linalg.norm(mid-c)-spread)
        if best>.005:return dy(best-1e-10)
        room=min(float(np.min(np.minimum(levels-C@mid-1e-10,(levels-C@mid-1e-10)/length)))
                 for C,levels,length in self.groups)
        if room<=spread:raise ArithmeticError('hull clearance')
        self.known.append((mid,room-1e-10))
        return dy(room-spread-1e-10)

def prove_pair(cfg,n0,seed,sc,axes,ar,co,scale,off,hull,out):
    T=frame(n0);center=np.array([float(q.mid()) for q in n0]);ET=np.array([[float(q.mid()) for q in row] for row in T])
    roots=[paired.invert(sc,axes,center,v,center[None])[0][0] for v in seed]
    sheets=[cap.Stereo(v,ar,co) for v in roots]
    rows=[]
    for delta in cfg['normal_halfwidths']:
        for n in cfg['subdivisions']:
            dim=np.linspace(-delta,delta,n+1);uv=np.array([(a,b) for a in dim for b in dim]);nn=core.normalize(center+uv@ET.T)
            try:
                knots=[]
                for sh,rt in zip(sheets,roots):
                    g,_,_,_=paired.invert(sc,axes,center,rt,nn);knots.append(sh.chart(g).reshape(n+1,n+1,2))
                lo=hi=None;rr=ss=dd=arb(100);rp=arb(0);max_k=0
                for i in range(n):
                    for j in range(n):
                        v=[dy(float(dim[k])).union(dy(float(dim[k+1]))) for k in (i,j)]
                        traces=[]
                        for expected,sh,kn in zip((-1,1),sheets,knots):
                            b,k=cap.enclosure(sh,n0,T,kn[i:i+2,j:j+2].reshape(4,2),v)
                            if not dot(n0,sh.field(b))>0:raise ArithmeticError('normal orientation')
                            X,s,tr,rad,sign=sh.geom(b,scale,off)
                            if sign!=expected:raise ArithmeticError('shape sign')
                            rr=min(rr,rad);ss=min(ss,s.lower());dd=min(dd,hull.lower(X));max_k=max(k,max_k)
                            if sign==1:rp=max(rp,abs(tr).upper())
                            traces.append(tr)
                        w=traces[1]-traces[0]
                        lo=w.lower() if lo is None else min(lo,w.lower());hi=w.upper() if hi is None else max(hi,w.upper())
                R=dy(cfg['requested_radius']);omega=lo.union(hi);d=dy(delta)
                if omega.contains(0) or min(rr,ss)<=R:raise ArithmeticError('capacity margin')
                wm=abs(omega).lower();wp=abs(omega).upper()
                ratio_lo=1+wm/(7*wp*(1+d*d)**arb('1.5'))
                ratio_hi=8*wp*(1+d*d)**arb('1.5')/(7*wm)
                def bounds(n):
                    return (1+2*n*(1+d*d)/d,1+2*n*(1+d*d)**2/d**2+4*n*(1+d*d))
                f6,c6=bounds(6);f7,c7=bounds(7);B1=f6+ratio_hi*f7;B2=c6+ratio_hi*c7
                amp=min((rr-R)/B2,(ss-R)/(1+ratio_hi),dd/B1,arb('.001')/B1).lower()/2
                assert amp>0
                exponent=int(np.floor(np.log2(float(amp.lower()))))-1
                amp=arb(2)**exponent
                disp=amp*(ratio_lo-1);gram=3*amp/(d*d*rp)
                area=wm*arb.pi()*d*d/(7*(1+d*d)**arb('1.5'))
                donor=min((rr-R)/c6,ss-R,dd/f6).lower()*area/2
                row=dict(delta=delta,n=n,contraction_upper=max_k,radius_lower=str(rr),support_lower=str(ss),
                         hull_clearance=str(dd),amplitude=str(amp),exact_amplitude_power_of_two=exponent,ratio_lower=str(ratio_lo),ratio_upper=str(ratio_hi),
                         nonzero_displacement_lower=str(disp),relative_positive_sheet_strain_lower=str(gram),
                         endpoint_marked_debit_upper=str(amp*B1),single_sign_area_capacity=str(donor))
                print('CONTINUOUS TWO-SHEET PHYSICAL CHANGE',json.dumps(row),flush=True);rows.append(row);break
            except (ArithmeticError,ValueError,np.linalg.LinAlgError) as e:
                print('UNRESOLVED CONTINUOUS PATCH',delta,n,str(e),flush=True)
        (out/'current-entire-time-strip-patch.json').write_text(json.dumps(rows))
    return rows

def evaluate_new_section(t,t0,delta,power,positive,negative,n0,axes,section,coeff,quad_angles):
    """Recover the implemented sphere and its induced two-metric at actual inverse-sheet feet."""
    sc=section(coeff)
    def integrate(order):
        n,w=paired.disk(n0,float(np.arctan(delta)),order,quad_angles)
        tail=1-np.maximum(0,((1/(n@n0)**2)-1)/delta**2)
        vals=[paired.invert(sc,axes,n0,v,n) for v in (negative,positive)]
        om=np.trace(vals[1][2]-vals[0][2],axis1=1,axis2=2)
        return w@(om*tail**6),w@(om*tail**7)
    a,b=integrate(12);ah,bh=integrate(22);ratio=ah/bh
    clock=(t-t0)/(1-t0);on=clock**3*(10-15*clock+6*clock*clock)
    amp=2.**power*on
    h=amp*(1-ratio);q=amp*((1-ratio)+(14*ratio-12)/delta**2)
    rows=[]
    for seed in (negative,positive):
        ray,X,R,_=paired.invert(sc,axes,n0,seed,n0[None])
        I=np.eye(2);G0=R[0]@R[0];G1=(R[0]+q*I)@(R[0]+q*I)
        spectrum=np.linalg.eigvalsh(np.linalg.inv(R[0])@G1@np.linalg.inv(R[0]))
        rows.append(dict(ray=ray[0].tolist(),original=X[0].tolist(),changed=(X[0]+h*n0).tolist(),
                         original_first_form=G0.tolist(),actual_first_form=G1.tolist(),generalized_spectrum=spectrum.tolist()))
    return dict(t=t,ratio=ratio,ratio_check=abs(a/b-ratio),quadrature_area_error=amp*(ah-ratio*bh),
                independent_area_error=amp*(a-ratio*b),support_height=h,physical_radius_increment=q,feet=rows)
def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(parents=True,exist_ok=True)
    get=lambda n:np.load(next(root.rglob(n)))
    seed=get('actual-higher-angular-and-physical-sphere-from-the-saved-eight-power-updates.npz')
    old=get('complete-three-integral-contact-corrected-spherical-motion.npz')
    bal=get('actual-balanced-three-integral-sphere-with-new-positive-registration.npz')
    saved=get('continuous-contact-candidates-and-real-parallel-repair-of-the-full-tensor-sphere.npz')
    axes=seed['axes'];P=seed['physical'].copy();rawfield=seed['field'];mat=seed['material']
    L=int(np.sqrt(rawfield.shape[1]))-1
    model=joint.Model(6);model.centers=list(np.split(axes,np.cumsum([2*k+1 for k in range(6)])))
    pts,ws=joint.quad(cfg['quad']);tab=model.tab(pts);raw=free.first.last.RawGeometry(axes,pts)
    ref=raw.B@old['coeff'][0];don=old['donor']
    _,_,A0,M0,_=free.geo.moments(ref,np.zeros_like(ref),raw.B@don,ws,0.,0.,True)
    off=float(bal['offset'])+float(saved['offset'])
    def section(c,numeric_offset=off):return free.prev.Section(model,c,numeric_offset,tab,ws,don,[M0,M0*M0-4*np.pi*A0])
    ctx.prec=192
    rec=get('actual-opposite-unexposed-gauss-sheets-and-the-linear-area-rows.npz')['domains']
    S=exact.mass.build_samples(axes,np.vstack((P,old['coeff'][[0]])));F=np.moveaxis(S[:,:,:len(P)],2,0)
    (aref,mref),_,_=exact.initial.price.true_moments(S[:,:,-1]);eref=mref*mref-4*arb.pi()*aref
    fixed=dy(float(bal['offset']))+dy(float(saved['offset']))
    sc=section(P[1]);ar=np.asarray([vec(v) for v in axes])
    hullray=joint.sphere(4)[0]@Rotation.from_rotvec([-.018,.035,-.043]).as_matrix()
    anchors=paired.jets(sc,axes,hullray)[0];allrows=[]
    for t0 in cfg['starts']:
        co,scale,d=physical_windows(F,P,t0,mref,eref,fixed,cfg['moment_grid'])
        hull=Hull(hullray,anchors,ar,co,scale,d,cfg['normal_fan'])
        for i,record in enumerate(rec[rec[:,0]==1]):
            n0=unit(vec(record[2:5]));seed=[record[5:8],record[8:11]]
            print('TEST TRUE TIME STRIP',t0,i,flush=True)
            res=prove_pair(cfg,n0,seed,sc,axes,ar,co,scale,d,hull,out)
            for row in res:
                tt=[t0,(t0+1)/2,1.]
                row['actual_sections']=[evaluate_new_section(t,t0,row['delta'],row['exact_amplitude_power_of_two'],
                    seed[1],seed[0],record[2:5]/np.linalg.norm(record[2:5]),axes,section,prev.clock(t)@P,40) for t in tt]
                print('TRUE SUPPORT CHANGES IN THE MATERIAL WORLD',i,t0,row['delta'],[(s['t'],s['support_height'],s['feet'][1]['generalized_spectrum']) for s in row['actual_sections']],flush=True)
            allrows.append(dict(start=t0,pair=i,rows=res));(out/'certified-continuous-area-neutral-physical-modification.json').write_text(json.dumps(allrows))
if __name__=='__main__':main()
