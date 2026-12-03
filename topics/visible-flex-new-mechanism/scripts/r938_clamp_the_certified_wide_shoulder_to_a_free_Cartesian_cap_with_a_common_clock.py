"""A frozen physical wide shoulder and a free Cartesian polar cap.

The retained position is the actual fine single-moment definition. Its entire
native prefix and final complete material rim are read from its official
artifact; neither the old evolution nor either old fit is called. The exterior
starts with a fixed angular evaluation of the restored 188-variable shape
and a radial Hermite lift of the Fourier interpolants of the three physical
position traces. The continuum construction uses the true three traces;
we measure the finite seam discrepancies separately. Only new clamped spatial fields
and regular polar height/curvature fields are fitted.
"""
import argparse
import json
import time
import traceback
from pathlib import Path

import numpy as np
from scipy.interpolate import BSpline
from scipy.optimize import least_squares

import r938_fit_one_closed_wide_waist_in_a_unit_angular_tangent_chart as old
import r938_restore_the_fixed_whole_wide_position_and_read_every_quarter_phase as phase

RADIAL = (0.,.055,.115,.170,.229,.300,.405,.555,.745,.915,1.105,1.32)
AZ = (1,3,5,7,9)
HEIGHT = (0,2,4,6,8)
WIDTH = (.53,.32,.18)
DPLAN = 3.
NCLOCK = 48
NREF = 3840
DOT = old.dot
NORM = old.norm

def filecheck(path, item):
    if phase.meta(path)!=item:
        raise ValueError("Unexpected parent file or identity: "+str(path))
    return path

def retrieve(cfg, args):
    fs=cfg["fit_parent"];f=filecheck(args.fit/fs["frozen"]["name"],fs["frozen"])
    with np.load(f,allow_pickle=False) as d:
        c=d["controls"].copy()
        times=d["retained_clock"].copy();control=d["original_material_controls"].copy()
    if old.sha(args.material/"summary.json")!=cfg["material_parent"]["summary_sha256"]:
        raise ValueError("Material source summary differs")
    seed=old.Seed(args.material/"wide-retained-prefix-and-new-flat-collar-1.zip",1)
    if c.shape!=(188,) or not np.array_equal(times,seed.ts) or not np.array_equal(control,seed.controls):
        raise ValueError("188-state or its retained input changed")
    case=cfg["phase_parent"]
    if old.sha(args.phase/"summary.json")!=case["summary_sha256"]:
        raise ValueError("Changed zero-fit restoration")
    whole=filecheck(args.phase/case["last_map"]["name"],case["last_map"])
    with np.load(whole,allow_pickle=False) as a:
        if not np.array_equal(a["controls"],c):raise ValueError("Old measured and restored controls differ")
    p=cfg["moment_parent"]
    if old.sha(args.moment/"summary.json")!=p["summary_sha256"]:raise ValueError("Changed single-moment receipt")
    rec=json.loads((args.moment/"summary.json").read_bytes())["levels"][1]["candidates"]["physical_shape_moment"]
    df=filecheck(args.moment/rec["definition"]["name"],rec["definition"])
    if old.sha(df)!=p["definition_sha256"]:raise ValueError("Different protected physical map")
    with np.load(df,allow_pickle=False) as a:
        orig=a["t"].copy();mc=a["controls"].copy()
    # The signed potential producer's freeze() stores exactly controls[:2].
    # The complete original chart controls above remain bit-for-bit checked
    # against the unshortened 188-state parent. NegativeMaterial consumes
    # only (T, peak), which must also agree as the exact archived binary64s.
    native=np.asarray(seed.controls)
    if mc.shape!=(2,) or native.ndim!=1 or native.size<2 or not np.array_equal(mc,native[:2]):
        raise ValueError("Different physical (T,peak) in the original single-moment material: "
                         +repr((mc.shape,native.shape,mc.tolist(),native[:2].tolist())))
    last=rec["readings"][-1];shared=last["shared_native_cut_six_jets"]
    terminal=next(k["field"] for k in last["saved_physical_circles"] if k["index"]==len(orig)-1)
    with np.load(filecheck(args.moment/shared["name"],shared),allow_pickle=False) as a:
        pre={k:a[k].copy() for k in ("t","u","jets")}
    with np.load(filecheck(args.moment/terminal["name"],terminal),allow_pickle=False) as a:
        rim=a["jets"].copy();u=a["u"].copy();end=float(a["t"])
    if not np.array_equal(pre["t"],orig) or end!=orig[-1] or len(orig)!=75 or abs(end-.326517005228893)>1e-15:
        raise ValueError("The complete retained material is not the original, uncut fine prefix")
    stride=len(u)//len(pre["u"])
    if len(u)%len(pre["u"]) or np.max(abs(u[::stride]-pre["u"]))>3e-15 or not np.array_equal(rim[:,::stride],pre["jets"][-1]):
        raise ValueError("Full last rim disagrees with the saved common material")
    ids=dict(definition=rec["definition"],whole_prefix=shared,complete_terminal=terminal,old_whole=case["last_map"],
             restored=fs["frozen"],end=end,old_flat_B=seed.B)
    ids["material_input_identity"]=dict(signed_shape=list(mc.shape),original_shape=list(native.shape),
               signed_T_peak_binary64=[float(x).hex() for x in mc],
               full_input_T_peak_binary64=[float(x).hex() for x in native[:2]],
               unshortened_old_state_controls_match=True)
    ids["frozen_exterior_angular_order"]=NREF
    return seed,c,pre,rim,ids

def sample(values,u,order=0):
    """Periodic real interpolant in the stored material angle, including its even Nyquist."""
    n=len(values);k=np.arange(n//2+1)
    f=np.fft.rfft(values,axis=0)/n
    f[1:-1]*=2
    return np.real((np.exp(1j*u[:,None]*k)*(1j*k[None,:])**order)@f)

def frozen(seed,c,t,n,ids):
    if NREF%n:raise ValueError("Observation grid must divide the frozen angular representation")
    use=ids*(NREF//n);parts=[];profiles=[]
    # Define the old exterior once by the real trigonometric interpolants of
    # its Cartesian X at these 3840 labels, at EVERY continuous radial t.
    # The analytic radial derivatives commute with that fixed interpolation.
    # Chunking only bounds memory and does not choose a new spatial grid.
    for chunk in np.array_split(t,max(1,(len(t)+15)//16)):
        view=old.View(seed,chunk,NREF);d=view.values(c)
        X,T,TT=d["X"],d["T"],d["TT"]
        fields=(X,T,old.periodic(X,1),TT,old.periodic(T,1),old.periodic(X,2))
        parts.append(np.stack([a[:,use] for a in fields]));profiles.append(d["p"].copy())
    return np.concatenate(parts,axis=1),np.concatenate(profiles,axis=1)

def addjets(x,y):
    return [a+b for a,b in zip(x,y,strict=True)]

def rim_lift(seed,c,rim,end,t,n,idx):
    """For X,Xt,Xtt as three angle functions, lift their differences in radial time."""
    u=2*np.pi*idx/n
    s=t-end
    # Preserve the full primitive space when independently differentiating the
    # old terminal traces; angular thinning happens only after differentiation.
    original,p=frozen(seed,c,np.array([end]),NREF,np.arange(NREF))
    src=original[:,0]
    # Each physical angular frequency keeps its exact boundary two-jet;
    # its escape distance is shorter at high frequency. Thus a true high
    # angular mode of Xtt is not multiplied by a macroscopic distance squared.
    def lift_fields(fields, native):
        if native%len(idx):
            raise ValueError("The complete terminal labels must contain the observation grid")
        kval=np.arange(native//2+1)
        answer=np.zeros((6,len(t),len(idx),3))
        for k,ii in enumerate((0,1,3)):
            widths=np.minimum(WIDTH[k],(3.0+2*k)/(1.+kval))
            for b in range(3):
                # The only three boundary data are actual Cartesian positions
                # and their two radial derivatives. All angular derivatives
                # come from these very same three finite Fourier functions.
                f=np.fft.rfft(fields[ii],axis=0)*(1j*kval[:,None])**b
                if b%2:f[-1]=0.
                for row,(a,bb) in enumerate(((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))):
                    if bb!=b:continue
                    w=old.lift(s[:,None],widths[None,:],k,a)
                    vals=np.fft.irfft(w[:,:,None]*f[None,:,:],n=native,axis=1)
                    answer[row]+=vals[:,::native//len(idx)]
        return answer
    ans=lift_fields(rim,rim.shape[1])-lift_fields(src,NREF)
    # A positive common baseline radius and unit radial clock join the original
    # meridian to the old exterior at the level of its first two radius derivatives.
    target=seed.old.at(end)
    f=np.asarray(target)-p[:,0]
    return ans,np.array([sum(old.lift(s,WIDTH[k],k,a)*f[k] for k in range(3)) for a in range(3)])

def basis(t,end,total):
    s=t-end;z=np.r_[np.full(4,0.),RADIAL[1:],np.full(4,total-end)]
    b=BSpline(z,np.eye(len(z)-4),3)
    mask=old.product(old.smooth(s,.13),old.reverse(old.smooth(total-t,.24)))
    return old.product([x[:,None] for x in mask],[b(s,nu=j) for j in range(3)])

def angular(u,modes,cosine):
    k=np.asarray(modes);arg=u[:,None]*k;shift=0 if cosine else -np.pi/2
    return [np.cos(arg+shift+j*np.pi/2)*k**j for j in range(3)]
class Exterior:
    def __init__(self,seed,c,rim,end,t,n,nobs):
        self.t=np.asarray(t);self.end=end;self.total=seed.total
        if n%nobs or nobs%4 or rim.shape[1]%nobs or NREF%NCLOCK:
            raise ValueError("Angular evaluation, terminal and fixed material grids are incompatible")
        ids=old.pick_sites(n,nobs)
        self.u=2*np.pi*ids/n;self.nobs=nobs
        self.base,self.p=frozen(seed,c,self.t,n,ids)
        lift,pc= rim_lift(seed,c,rim,end,self.t,n,ids)
        self.base+=lift;self.p+=pc
        if np.min(self.p[0])<=0 or self.t[0]<end-1e-14:raise ValueError("Outside the free regular chart")
        self.b=basis(self.t,end,self.total);self.nb=self.b[0].shape[1]
        self.harm=[angular(self.u,AZ,True),angular(self.u,AZ,False),angular(self.u,HEIGHT,True)]
        self.nshape=self.nb*len(AZ)*3+3
        self.original_pole=float(c[-3]);self.original_shape=c[-2:].copy()
        self.rad=self.total-self.t
        sw=old.smooth(self.t-(self.total-.50),.33)
        rr=[self.rad**2,-2*self.rad,2*np.ones_like(self.rad)]
        self.polar=[sw,old.product(sw,rr),old.product(sw,rr)]
        self.angpolar=[angular(self.u,(k,),True) for k in (0,0,2)]
        self.mix=old.smooth(self.t-end,.14)[0]*old.smooth(self.rad,.18)[0]
        if self.nobs%NCLOCK:
            raise ValueError("The fixed common material quadrature must be nested")
        self.cids=np.arange(0,self.nobs,self.nobs//NCLOCK)
    def position(self,x):
        jj=self.base.copy()
        vals=x[:-3].reshape(3,self.nb,len(AZ))
        for row,(a,b) in enumerate(((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))):
            for i in range(3):
                jj[row,:,:,i]+=(self.b[a]@vals[i])@self.harm[i][b].T
            for i in range(3):
                jj[row,:,:,2]+=x[-3+i]*self.polar[i][a][:,None]*self.angpolar[i][b][:,0]
        return jj
    def physical(self,x):
        j=self.position(x);p=self.p[0,:,None,None]
        X,T,U,TT,TU,UU=j
        e=U/p
        E=DOT(T,T);F=DOT(T,e);G=DOT(e,e)
        ee=1+self.mix*(np.mean(E[:,self.cids],axis=1)-1)
        gg=1+self.mix*(np.mean(G[:,self.cids],axis=1)-1)
        if min(ee.min(),gg.min())<1e-10:raise ValueError("Singular chosen common material")
        g=(E/ee[:,None],F/np.sqrt(ee*gg)[:,None],G/gg[:,None])
        raw=np.cross(e,T);ar=NORM(raw);N=raw/np.maximum(ar,1e-12)[:,:,None]
        h=np.stack([DOT(N,TT),DOT(N,TU/p),DOT(N,UU/(p*p))])
        area=np.maximum(ar**2,1e-16)
        tr=(G*h[0]-2*F*h[1]+E*h[2])/area
        det=(h[0]*h[2]-h[1]**2)/area
        ka=np.abs(tr)/2+np.sqrt(np.maximum(0,tr**2/4-det))
        pole=np.array([0.,0.,self.original_pole+x[-3]])
        H,an=self.original_shape
        pk=np.array([-H-an+2*(x[-2]+x[-1]),-H+an+2*(x[-2]-x[-1])])
        return dict(j=j,X=X,T=T,e=e,N=N,ar=ar,k=ka,h=h,e0=E,f0=F,g0=G,
                    g=g,clock=ee,radius_squared=self.p[0]**2*gg,pole=pole,pk=pk)

def norms(g):
    e,f,h=g
    return (abs(e+h-2)+np.hypot(e-h,2*f))/2

def prefix_data(pre,seed):
    j=pre["jets"].transpose(1,0,2,3)
    t=pre["t"];p=np.array([seed.old.at(x)[0] for x in t])[:,None,None]
    X,T,U,TT,TU,UU=j;e=U/p;cr=np.cross(e,T);ar=NORM(cr);N=cr/ar[:,:,None]
    E=DOT(T,T);F=DOT(T,e);G=DOT(e,e)
    h0=DOT(N,TT);h1=DOT(N,TU/p);h2=DOT(N,UU/(p*p))
    tr=(G*h0-2*F*h1+E*h2)/ar**2;det=(h0*h2-h1**2)/ar**2
    k=abs(tr)/2+np.sqrt(np.maximum(0,tr**2/4-det))
    return dict(X=X,T=T,e=e,N=N,k=k,g=(E,F,G),p=p[:,0,0],t=t,u=pre["u"])

def cloud(prefix,d,nangles=32,nfree=22):
    def take(a,n):
        count=min(n,len(a))
        return np.unique(np.rint(np.linspace(0,len(a)-1,count)).astype(int))
    a=take(prefix["t"],17);b=take(d["X"],nfree)
    def ring(obj,i):
        n=obj["X"].shape[1]
        if n%4:raise ValueError("Unregistered query ring")
        j=np.rint(n*np.arange(nangles)/nangles).astype(int)%n
        ij=np.ix_(i,j)
        return obj["X"][ij].reshape(-1,3),obj["N"][ij].reshape(-1,3)
    # The terminal past rim is also the first exterior ring.
    x,n=ring(prefix,a[:-1]);y,m=ring(d,b);X=np.r_[x,y];N=np.r_[n,m]
    flip=np.array([1.,1.,-1.]);waist=prefix["X"][0].copy();waist[:,2]=0
    wn=np.cross(prefix["e"][0],np.array([0.,0.,1.]));wn/=NORM(wn)[:,None]
    ids=np.rint(len(waist)*np.arange(nangles)/nangles).astype(int)%len(waist)
    return (np.vstack([X,X*flip,waist[ids],d["pole"],d["pole"]*flip]),
            np.vstack([N,N*flip,wn[ids],[0.,0.,1.],[0.,0.,-1.]]))

def cone_defect(E,F,G,h,sign):
    K=10/DPLAN
    a=K*E+sign*h[0];b=K*F+sign*h[1];c=K*G+sign*h[2]
    return np.maximum(0.,np.hypot(a-c,2*b)/2-(a+c)/2)

class Goal:
    def __init__(self,view,prefix,x):
        self.v=view;self.pre=prefix;d=view.physical(x)
        self.ps=old.hard_pairs(*cloud(prefix,d),96)
        # Fix the peak material pairs for this stage; do not dynamically
        # reorder residual rows during a trust-region Jacobian evaluation.
        G=norms(d["g"])
        self.top=np.argsort(G.ravel())[-min(96,G.size):]
    def __call__(self,x):
        d=self.v.physical(x);e,f,g=d["g"]
        raw=np.stack([e-1,np.sqrt(2)*f,g-1])
        e0,f0,g0=d["e0"],d["f0"],d["g0"]
        gates=np.r_[cone_defect(e0,f0,g0,d["h"],1).ravel(),
                    cone_defect(e0,f0,g0,d["h"],-1).ravel()]
        pc,ns=cloud(self.pre,d);a,b=self.ps.T;delta=pc[b]-pc[a];dd=DOT(delta,delta)
        far=np.maximum(0,.2*DPLAN*abs(DOT(delta,ns[a]))/np.maximum(dd,1e-12)-1.)
        shape=np.maximum(0,abs(d["pk"])-10/DPLAN)
        return np.r_[raw.ravel(),2*raw.reshape(3,-1)[:,self.top].ravel(),
                     .85*gates,1.7*far,3.2*np.maximum(0,NORM(pc)-DPLAN/2),
                     2*np.maximum(0,.65-d["ar"]).ravel(),shape,.002*x]

def grid(end,total,rows):
    return np.unique(np.r_[end,end+np.array([.001,.006,.018,.038,.075,.11,.16,.20,.225,.230,.235,.27,.33,.42]),
                          np.linspace(end,total,rows+1)[:-1],total-np.array([.12,.04,.014,.004])])
def peaks(v,pre,x,full=False):
    d=v.physical(x);op=norms(d["g"]);ip,jp=np.unravel_index(op.argmax(),op.shape)
    ik,jk=np.unravel_index(d["k"].argmax(),d["k"].shape)
    oldk=float(pre["k"].max())
    D=2*max(float(NORM(pre["X"]).max()),float(NORM(d["X"]).max()),float(NORM(d["pole"])))
    pc,nn=cloud(pre,d,48 if full else 24,32 if full else 15)
    rr,pair,duplicate=old.pair_radius(pc,nn)
    k=max(float(d["k"].max()),oldk,float(abs(d["pk"]).max()))
    # All these readings concern real positions. The cap's angular profile
    # is allowed to change while its initial material labels remain fixed.
    return dict(common_metric=max(float(op.max()),float(norms(pre["g"]).max())),
         free_peak=[float(v.t[ip]),float(v.u[jp])],free_signed=[float(z[ip,jp]-a) for z,a in zip(d["g"],[1,0,1])],
         k=k,free_curvature_peak=[float(v.t[ik]),float(v.u[jk])],prefix_k=oldk,
         D_sample=D,diameter_plan=DPLAN,k_D_over_10=k*D/10,normal_radius=rr,
         radius_over_D=rr/D,normal_pair=pair,duplicate=duplicate,minimum_area=float(d["ar"].min()),
         clock_span=[float(d["clock"].min()),float(d["clock"].max())],pole=d["pole"].tolist(),
         pole_shape=d["pk"].tolist(),waist_half_chord=float(abs(NORM(pre["X"][0,0]-pre["X"][0,len(pre["u"])//2])-
             NORM(pre["X"][0,len(pre["u"])//4]-pre["X"][0,3*len(pre["u"])//4]))/2))

def select(v,pre,start,trial):
    ref=peaks(v,pre,start);cases=[]
    for frac in (1.,.5,.25,.125,.0625,0.):
        c=start+frac*(trial-start);a=peaks(v,pre,c)
        # If a gate already fails, permit improvement towards that gate only.
        ok=(a["D_sample"]<=max(DPLAN,ref["D_sample"])*(1+5e-10)
            and a["k_D_over_10"]<=max(1,ref["k_D_over_10"])*(1+5e-10)
            and a["radius_over_D"]+5e-10>=min(.1,ref["radius_over_D"])
            and not a["duplicate"] and a["common_metric"]<=ref["common_metric"]+5e-10)
        cases.append(dict(fraction=frac,admissible_relative_to_start=bool(ok),reading=a))
    feasible=[i for i,r in enumerate(cases) if r["admissible_relative_to_start"]]
    # A numerical duplicate is an actual diagnostic, never a reason to erase
    # the starting state or the failed line search from the receipt.
    best=min(feasible,key=lambda i:cases[i]["reading"]["common_metric"]) if feasible else len(cases)-1
    return start+cases[best]["fraction"]*(trial-start),cases,best

def store_map(out,name,t,u,j,p,clock,radsq,pole):
    return phase.atomic_npz(out/name,t=t,u=u,X=j[0],Xt=j[1],Xu=j[2],Xtt=j[3],Xtu=j[4],Xuu=j[5],
                            p=p[None,:],clock_squared=clock,radius_squared=radsq,pole=pole)

def independent(seed,c,rim,end,x,rows,up,nobs):
    t=np.asarray(rows);step=min(.00003,(seed.total-end)*1e-4)
    all_t=np.concatenate([t+j*step for j in (-2,-1,0,1,2)])
    vv=Exterior(seed,c,rim,end,all_t,up,up)
    J=vv.position(x).reshape(6,5,len(t),up,3);y=J[0]
    yd=(y[0]-8*y[1]+8*y[3]-y[4])/(12*step)
    ydd=(-y[0]+16*y[1]-30*y[2]+16*y[3]-y[4])/(12*step**2)
    # Differentiate the actual Cartesian field, including the mixed derivative
    # from the FIVE position layouts instead of reusing the transported Xt.
    mid=y[2];first=old.periodic(mid,1);second=old.periodic(mid,2)
    mixed=old.periodic(yd,1)
    h=2*np.pi/up
    def shift(d):return np.roll(mid,-d,axis=1)
    fd1=(shift(-2)-8*shift(-1)+8*shift(1)-shift(2))/(12*h)
    fd2=(-shift(-2)+16*shift(-1)-30*mid+16*shift(1)-shift(2))/(12*h*h)
    return dict(radial_step=step,angular_step=h,stations=t.tolist(),dXt=float(NORM(yd-J[1,2]).max()),
                dXtt=float(NORM(ydd-J[3,2]).max()),dXu=float(NORM(first-J[2,2]).max()),
                dXtu=float(NORM(mixed-J[4,2]).max()),dXuu=float(NORM(second-J[5,2]).max()),
                centered_angular_derivative_errors=[float(NORM(fd1-J[2,2]).max()),float(NORM(fd2-J[5,2]).max())],
                radial_check="five Cartesian position layouts; both angular derivatives and mixed derivative checked")


def run(args,cfg,out,doc,save):
    seed,c,pr,rim,identity=retrieve(cfg,args);pre=prefix_data(pr,seed);end=identity["end"]
    doc.update(source_identity=identity,prefix_sampled_max_Gram=float(norms(pre["g"]).max()),
               prefix_sampled_curvature=float(pre["k"].max()),prefix_true_sup_Gram_bound=7.711594597450042e-7,
               true_prefix_definition_including_all_intermediate_times=True,
               scientific_scope="the continuum certificate concerns that first form only; the new exterior is a finite fitting experiment")
    saved=store_map(out,"frozen-native-prefix.npz",pr["t"],pr["u"],pr["jets"].transpose(1,0,2,3),
             pre["p"],np.ones(len(pr["t"])),pre["p"]**2,np.array([0.,0.,c[-3]]))
    doc["prefix_native_fields"]=saved
    # phase_record uses pole only for a diameter diagnostic; here the prefix
    # has two boundaries. Its phase Gram values use just the original rings.
    doc["prefix_phase"]=phase.phase_record(out/saved["name"],out,990)
    doc["prefix_phase"]["standalone_closed_map"]=False
    save()
    x=None
    for ind,(nr,ng,nu,nfev) in enumerate(cfg["fit"]):
        t=grid(end,seed.total,nr);v=Exterior(seed,c,rim,end,t,ng,nu)
        if x is None:x=np.zeros(v.nshape)
        goal=Goal(v,pre,x);before=peaks(v,pre,x)
        stage=dict(layout=[nr,ng,nu],initial=before,trials=[])
        doc["fit"].append(stage);save()
        bounds=np.full(len(x),.23);bounds[-3:]=[.16,.22,.26]
        result=least_squares(goal,x,bounds=(-bounds,bounds),max_nfev=nfev,method="trf",tr_solver="lsmr",
                             x_scale=.06,ftol=1e-9,xtol=1e-9,gtol=1e-9)
        stage["raw_proposal"]=phase.atomic_npz(out/f"proposal-{ind}.npz",new=result.x,base188=c)
        stage["nfev"]=int(result.nfev);stage["cost"]=float(result.cost);save()
        oldx=x.copy();x,line,best=select(v,pre,x,result.x)
        stage.update(trials=line,accepted_index=best,parameter_change=float(NORM(x-oldx)))
        stage["stored"]=phase.atomic_npz(out/f"accepted-{ind}.npz",new=x,base188=c,knots=np.array(RADIAL))
        save()
    doc["frozen"]=phase.atomic_npz(out/"frozen-new-whole.npz",new=x,base188=c,waist=np.array([.31,.21,.15,.01]),
                         prefix_end=end,clock_order=NCLOCK,mode_odd=AZ,mode_even=HEIGHT,knots=RADIAL,
                         angular_reference_grid=NREF,lift_widths=WIDTH,diameter_design=DPLAN,prefix_definition=identity["definition"]["sha256"])
    save()
    for ind,(nr,ng,nu) in enumerate(cfg["held"]):
        t=grid(end,seed.total,nr);v=Exterior(seed,c,rim,end,t,ng,nu);d=v.physical(x)
        readings=peaks(v,pre,x,True)
        u=v.u;seam=[float(NORM(d["j"][k,0]-sample(rim[k],u)).max()) for k in range(6)]
        fname=store_map(out,f"held-exterior-{ind}.npz",t,u,d["j"],v.p[0],d["clock"],d["radius_squared"],d["pole"])
        item=dict(layout=[nr,ng,nu],whole=readings,free_data=fname,seam_six=seam,
                  seam_comparison="fixed finite Fourier continuation versus independently stored true physical jets; agreement at unsampled points remains uncertified")
        doc["held"].append(item);save()
        # Finite map mismatch at the cut is checked against the highest
        # material record, including both pure and the mixed second jets.
        item["phase"]=phase.phase_record(out/fname["name"],out,ind)
        item["whole_true_phase"]=max(item["phase"]["quarter_phase_max"],doc["prefix_phase"]["quarter_phase_max"])
        probe=[end+.022,end+.20,end+.230,seed.total-.18,seed.total-.015]
        item["independent"]=independent(seed,c,rim,end,x,probe,ng,nu)
        save()
    doc.update(status="completed the fixed-prefix Cartesian whole-map experiment",
               full_continuous_C2_seam_of_finite_interpolant_proved=False,
               continuous_whole_metric_proved=False,whole_reach_proved=False,shape_marks_applied=False)
    save()

def main():
    p=argparse.ArgumentParser()
    for tag in ("config","fit","material","phase","moment","out"):
        p.add_argument("--"+tag,type=Path,required=True)
    args=p.parse_args();cfg=json.loads(args.config.read_bytes());out=args.out;out.mkdir(parents=True,exist_ok=True)
    start=time.monotonic_ns()
    doc=dict(status="entered",repeated_fits=0,repeated_PDE=0,repeated_twelve_moment_reads=0,fit=[],held=[])
    def save():
        doc["contained_ns"]=time.monotonic_ns()-start;old.as_json(out/"summary.json",doc)
    save()
    try:run(args,cfg,out,doc,save)
    except Exception as err:
        doc.update(status="partial",error=repr(err),traceback=traceback.format_exc());save();raise

if __name__=="__main__":main()
