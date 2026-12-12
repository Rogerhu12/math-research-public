"""Release the terminal image and every interior positive ellipsoid on the accepted common-chart torus."""
from fractions import Fraction as F
from pathlib import Path
import hashlib, json
import numpy as np
from scipy import sparse
from scipy.optimize import linprog
from flint import ctx
import physical_ellipsoid_material_chart as old
import terminal_signed_procrustes as signed
from selected_ellipsoid_movie import SELECTED_RUN,SELECTED_ZIP,MOVE_REPORT,MOVE_PARAMETERS
from actual_two_new_physical_tori import RUN,ZIP,REPORT,PARAMETERS
from halfdensity_shape_loads import law,target
from independent_pinned_disk_fields import small_witnesses

OUT='physical_release_of_the_terminal_ellipsoid_on_the_saved_complete_material_chart_torus.json'
PAR='actual_released_terminal_ellipsoid_and_new_all_time_spatial_matrices_with_its_saved_full_material_chart.npz'
UNIT=1<<28
NODE=np.unique(np.r_[old.NODES,[1,2,4,8,23,79,167,222,256,314,385,426,433,434]])
IJ=((0,0),(1,1),(2,2),(0,1),(0,2),(1,2))
EARLY=np.array([[(3+x)/97,(70+y)/101] for x,y in [( .843231201171875,.48040771484375),(.74993896484375,.45989990234375),(.651397705078125,.24993896484375),(.6800537109375,.2445068359375)]])
def weights(nodes,t):
    j=int(np.clip(np.searchsorted(nodes,t,side='right')-1,0,len(nodes)-2))
    a=(t-nodes[j])/(nodes[j+1]-nodes[j])
    return [(k,w) for k,w in ((j,1-a),(j+1,a)) if w]
def unflatten(h):
    M=np.zeros((3,3),dtype=h.dtype)
    for k,(i,j) in enumerate(IJ):M[i,j]=M[j,i]=h[k]
    return M
def quadratic_rows(y):
    return np.stack([(1 if i==j else 2)*y[...,i]*y[...,j] for i,j in IJ],axis=-1)
def psd(M):
    return all(M[i,i]>=0 for i in range(3)) and all(M[i,i]*M[j,j]>=M[i,j]**2 for i,j in IJ if i!=j) and signed.determinant(M)>=0
def quantize(raw):
    z=np.rint(raw*UNIT).astype(np.int64);z[0]=0
    for j,row in enumerate(z):
        b=unflatten(row[:6].astype(object));u=int(row[6]);I=np.eye(3,dtype=np.int64).astype(object)
        extra=0
        while not (u+2*extra>=0 and psd(b+(extra-u)*I) and psd((2*u+extra)*I-b)):
            extra=1 if extra==0 else 2*extra
            if extra>UNIT//2:raise ArithmeticError('inconsistent affine cone')
        row[:3]+=3*extra;row[6]+=2*extra
    return z
def vector_ray(y):
    v=np.r_[quadratic_rows(y),0.]
    return v
class RowSet:
    def __init__(self):
        self.rows=[];self.cols=[];self.values=[];self.rhs=[];self.width=7*len(NODE)+1
    def add(self,ts,v,epigraph,rhs):
        m=len(self.rhs)
        for j,a in ts:
            for i,z in enumerate(v):
                if z:
                    self.rows.append(m);self.cols.append(7*j+i);self.values.append(float(a*z))
        if epigraph:self.rows.append(m);self.cols.append(self.width-1);self.values.append(-1.)
        self.rhs.append(float(rhs))
    def matrix(self):
        return sparse.csr_matrix((self.values,(self.rows,self.cols)),shape=(len(self.rhs),self.width)),np.asarray(self.rhs)

def center_world(t,field):
    row=sum(b*field[j] for j,b in weights(old.NODES,t))/old.UNIT
    return np.einsum('s,sij->ij',row[old.NX:],old.FORMS)
def build_frames(K,d,field,q,W,times):
    B=law.Basis(q,*old.SHAPE,1)
    for t in times:
        row=sum(b*field[j] for j,b in weights(old.NODES,t))/old.UNIT
        u=B.jets(row[:old.NX].reshape(*old.SHAPE,2))
        k=min(int(t),434);s=t-k
        raw=((1-s)*K[k]+s*K[k+1])/d
        X=law.Basis((q+u[:,0])%1,*law.SH,1).jets(raw)
        yield float(t),W@(np.eye(2)+u[:,1:3])@X[:,1:3]
def accum(frames,coeff,q,rows=None,nray=12):
    lo=np.inf;hi=-np.inf;site=[None,None]
    for t,T in frames:
        tw=weights(NODE,t);b=sum(a*coeff[j] for j,a in tw);P=np.eye(3)+unflatten(b[:6])
        ev,V=np.linalg.eigh(T@P@T.swapaxes(-1,-2))
        i=int(np.argmin(ev[:,0]));j=int(np.argmax(ev[:,1]))
        if ev[i,0]<lo:lo=float(ev[i,0]);site[0]=[t,q[i].tolist()]
        if ev[j,1]>hi:hi=float(ev[j,1]);site[1]=[t,q[j].tolist()]
        if rows is not None:
            for a,sg in ((0,-1),(1,1)):
                ix=np.argsort(-sg*(ev[:,a]-1))[:nray]
                y=np.einsum('bi,bij->bj',V[ix,:,a],T[ix])
                for h in y:
                    rows.add(tw,sg*vector_ray(h),True,sg*(1-np.dot(h,h)))
    return dict(lower=lo,upper=hi,peak=max(1-lo,hi-1),arg=site)

def cone_rows(S,coeff):
    deficit=0.
    for k,x in enumerate(coeff):
        B=unflatten(x[:6]);u=x[6]
        for sign,off in ((-1,1),(1,-2)):
            val,v=np.linalg.eigh(sign*B+off*u*np.eye(3))
            deficit=max(deficit,float(val[-1]))
            S.add([(k,1.)],np.r_[sign*quadratic_rows(v[:,-1]),off],False,0.)
    return deficit

def endpoint_rows(S,data,cap):
    # For P>=I the reflected correction 4*sigma_min(AH) never decreases.
    # Two signed actual evaluations below still use exact rational quantities.
    for sign,(C0,C1,H) in zip((1,-1),data[0]):
        C0,C1,H=map(lambda v:np.asarray(v,float),(C0,C1,H));U,sv,_=np.linalg.svd(H)
        V=C1-(U*sv)@U.T
        e=np.trace(C0)+np.trace(C1)-2*sv.sum()+4*(sign*np.linalg.det(H)<0)*sv[-1]
        v=np.array([-(1 if i==j else 2)*V[i,j] for i,j in IJ]+[0.])
        S.add([(len(NODE)-1,1.)],v,False,e-(.3*float(cap))**2-1.e-12)
def exact_ep(data,cap,x):
    q=unflatten(np.array([F(int(i),UNIT) for i in x[-1,:6]],dtype=object))
    return signed.endpoint_window(data,q+np.eye(3,dtype=int).astype(object),cap)
def marked_periods(Traw, P, shape):
    from harm_world import Periods
    val,V=np.linalg.eigh(P)
    if min(val)<=0:raise ValueError('nonpositive terminal spatial form')
    A=(V*np.sqrt(val))@V.T;T=Traw@A
    ph=Periods(T.reshape(*shape,2,3))
    H=ph.H;det=np.sqrt(np.linalg.det(H));rho=ph.density;area=rho.mean()
    value=np.array([np.log(H[0,0]/det),H[0,1]/det,np.log(area)])
    a=np.diag([1/H[0,0],0.])-.5*np.linalg.inv(H)
    b=np.array([[0.,.5],[.5,0.]])/det-.5*value[1]*np.linalg.inv(H)
    loads=[]
    for c in (a,b):
        m=ph.D@c@ph.D.swapaxes(-1,-2)
        loads.append(.5*np.einsum('...ij,...ij->...',m,ph.C)[...,None,None]*ph.inverse-rho[...,None,None]*(ph.inverse@m@ph.inverse))
    loads.append(.5*(rho/area)[...,None,None]*ph.inverse)
    traw=Traw.reshape(*shape,2,3);jac=[]
    for L in loads:
        m=(traw.swapaxes(-1,-2)@L@traw).mean(axis=(0,1))
        jac.append([(1 if i==j else 2)*m[i,j] for i,j in IJ])
    return value,np.array(jac),float(max(ph.stats))

def period_choice(M,b,bounds,peak,coeff,target,raw,shape):
    base,jac,_=marked_periods(raw,np.eye(3)+unflatten(coeff[-1,:6]),shape)
    rows=[];rhs=[]
    for a in range(3):
        for sign in (-1,1):
            z=np.zeros(M.shape[1]+1);z[-9:-3]=sign*jac[a];z[-1]=-1.
            rows.append(z);rhs.append(sign*(-base[a]+target[a]+jac[a]@coeff[-1,:6]))
    block=sparse.vstack([sparse.hstack([M,sparse.csr_matrix((M.shape[0],1))]),sparse.csr_matrix(rows)],format='csr')
    obj=np.r_[np.zeros(M.shape[1]),1.]
    sol=linprog(obj,A_ub=block,b_ub=np.r_[b,rhs],bounds=bounds+[(0.,peak+1.e-6),(0.,2.)],method='highs')
    return sol.x[:-2].reshape(coeff.shape) if sol.success else None

def main():
    ctx.prec=196;signed.check_algebra();p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    oldrec=json.loads((p/REPORT).read_text());selected=json.loads((p/MOVE_REPORT).read_text());row=oldrec['trials'][oldrec['selected']]
    if oldrec['selected']!=0 or not oldrec['finished'] or selected['selected'] is None or not selected['finished'] or (selected['parent'],selected['archive'])!=(RUN,ZIP) or row['tube']['remaining_box_counts']!=[0,0] or set(row['tube']['certified_slabs'])!=set(range(435)):raise ValueError('the selected physical donor does not have a complete rolling tube')
    with np.load(p/PARAMETERS,allow_pickle=False) as base,np.load(p/MOVE_PARAMETERS,allow_pickle=False) as new:
        K=base['controls'];d=int(base['spatial_denominator']);ref=base['reference_controls'];rd=int(base['reference_spatial_denominator']);f=base['log_metric'];fd=int(base['log_metric_denominator']);pr=base['initial_product'];tau=base['clock'];field=new['coefficients'];sha=hashlib.sha256(K.tobytes(order='C')).hexdigest()
        if (str(base['world_sha256'].item()),selected['physical_control_sha'],str(new['base_control_sha'].item()))!=(sha,)*3 or int(base['choice'])!=0 or int(new['choice'])!=selected['selected'] or int(new['base_run'])!=RUN or str(new['base_zip'].item())!=ZIP:raise ValueError('different underlying Cartesian surface')
        if not np.array_equal(new['nodes'],old.NODES) or not np.array_equal(new['physical_axes'],old.AXES) or not np.array_equal(new['material_shape'],old.SHAPE) or not np.array_equal(new['clock'],tau) or int(new['unit'])!=old.UNIT or field.shape!=(19,121) or field.dtype.kind!='i':raise ValueError('different common-endpoint material chart')
    chart_lip=old.proof(field)
    if [chart_lip,old.UNIT]!=selected['positive_chart_exact'] or chart_lip>=old.UNIT:raise ValueError('noncertified material registration')
    print('actual fine-grid donor and accepted physical chart',selected['fine_donor'],selected['accepted'][selected['selected']],selected['image_anisotropy_on_knots'],flush=True)
    cap=F(*row['endpoint']['D_rational']);law.parent.certified.DEN=d;law.DEN=d
    orig=json.loads((p/law.parent.OUT).read_text());marks,wit=small_witnesses(K,cap,orig)
    data=signed.marked_endpoint_data(law.parent.certified,K[0],K[-1],wit)
    x=np.zeros((len(NODE),7))
    for j,t in enumerate(NODE):
        B=center_world(t,field)
        x[j,:6]=[B[a,b] for a,b in IJ];x[j,6]=np.linalg.eigvalsh(B)[-1]/2
    def W(q):return target(q,ref,rd,pr[0]/8,pr[1]/pr[2],f,fd)
    intrinsic_shape=(47,53);pq=law.grid(intrinsic_shape,.293)
    rawT=law.Basis(pq,*law.SH,1).jets(K[-1]/d)[:,1:3]
    frame_target=np.linalg.inv(W(pq));flatT=np.concatenate([frame_target,np.zeros((len(pq),2,1))],axis=2)
    target_periods=marked_periods(flatT,np.eye(3),intrinsic_shape)[0]
    base_h,der,_=marked_periods(rawT,np.eye(3),intrinsic_shape)
    direction=np.array([.7,-.4,.2,.3,-.6,.45]);dh=2.e-5
    hp=marked_periods(rawT,np.eye(3)+dh*unflatten(direction),intrinsic_shape)[0]
    hm=marked_periods(rawT,np.eye(3)-dh*unflatten(direction),intrinsic_shape)[0]
    fd_error=float(np.max(abs((hp-hm)/(2*dh)-der@direction)))
    if fd_error>3.e-6:raise ArithmeticError(('marked periodic energy and area derivative',fd_error))
    sites=np.asarray([a[2] for a in selected['accepted'][selected['selected']]['fine']['arg']])
    train=np.vstack([EARLY,sites,law.grid((41,43),.319),law.grid((37,41),.547)])
    check=np.vstack([train,law.grid((61,67),.911)])
    times=np.unique(np.r_[NODE,[a[0] for a in selected['accepted'][selected['selected']]['fine']['arg']],np.arange(0,436,6),np.arange(.5,435,13),.9998779296875])
    tc=np.unique(np.r_[times,np.arange(0,436,3),np.arange(.5,435,7)])
    T=list(build_frames(K,d,field,train,W(train),times));C=list(build_frames(K,d,field,check,W(check),tc))
    base=accum(C,x,check);held=x.copy();current=base['peak'];S=RowSet();endpoint_rows(S,data,cap);cone_rows(S,x)
    report=dict(finished=False,parent=SELECTED_RUN,archive=SELECTED_ZIP,source_control=sha,chart_lip=[chart_lip,old.UNIT],witness=wit,initial=base,terminal_period_target=target_periods.tolist(),terminal_initial_periods=base_h.tolist(),period_directional_error=fd_error,steps=[],accepted=[],selected=None)
    def save():(o/OUT).write_text(json.dumps(report))
    save();accepted=[]
    for it,trust in enumerate((.025,.045,.065,.09,.11,.15)):
        accum(T,x,train,S)
        accum(C,x,check,S,nray=1)
        bounds=[]
        for j in range(len(NODE)):
            if j==0:bounds.extend([(0,0)]*7);continue
            bounds.extend([(v-trust,v+trust) for v in x[j,:6]])
            bounds.append((0,max(.21,x[j,6]+trust)))
        obj=np.r_[np.zeros(x.size),1.]
        proposal=None
        for turn in range(12):
            M,b=S.matrix();fit=linprog(obj,A_ub=M,b_ub=b,bounds=bounds+[(0.,1.)],method='highs')
            if not fit.success:break
            proposal=fit.x[:-1].reshape(x.shape);gap=cone_rows(S,proposal)
            if gap<2.e-10:break
        if proposal is None:continue
        # If the minmax optimum has a free terminal face, move on that face as a second objective.
        M,b=S.matrix();terminal=np.zeros(x.size+1);terminal[-8:-5]=[-1.,-.7,-.4]
        alt=linprog(terminal,A_ub=M,b_ub=b,bounds=bounds+[(0.,float(fit.fun)+1.e-6)],method='highs') if fit.success else None
        hp=period_choice(M,b,bounds,float(fit.fun),x,target_periods,rawT,intrinsic_shape) if fit.success else None
        bank=[proposal]+([alt.x[:-1].reshape(x.shape)] if alt is not None and alt.success else [])+([hp] if hp is not None else [])
        chosen=None
        for mode,v in enumerate(bank):
            for gain in (1.,.5,.25):
                z=quantize(x+gain*(v-x))
                if not np.any(z[-1,:6]):continue
                ep=exact_ep(data,cap,z)
                if not ep['valid']:continue
                val=accum(C,z/UNIT,check)
                rec=dict(iteration=it,mode=mode,gain=gain,spectral=val,endpoint=ep,terminal=z[-1].tolist())
                actual_h,_,residual=marked_periods(rawT,np.eye(3)+unflatten(z[-1,:6]/UNIT),intrinsic_shape)
                rec.update(terminal_periods=actual_h.tolist(),terminal_period_error=float(np.max(abs(actual_h-target_periods))),poisson_residual=residual)
                report['steps'].append(rec);save()
                if val['peak']<current-1.e-9 and (chosen is None or val['peak']<chosen[0]):chosen=(val['peak'],z,val,ep)
        if chosen is None:continue
        current,z,val,ep=chosen;x=z/UNIT;accepted.append(z.copy());report['accepted'].append(dict(iteration=it,spectral=val,endpoint=ep,terminal_periods=marked_periods(rawT,np.eye(3)+unflatten(z[-1,:6]/UNIT),intrinsic_shape)[0].tolist()));save()
        print('independently changed terminal image, exact motion brackets and full sampled spectrum',it,current,ep,flush=True)
    if accepted:
        q=np.vstack([check,law.grid((71,73),.219),law.grid((49,51),.561)])
        tt=np.unique(np.r_[np.arange(0,435.01,.5),.9998779296875]);w=W(q)
        # Stream all frames once. No per-candidate Cartesian recomputation.
        states=[held]+[v/UNIT for v in accepted];out=[dict(lower=2.,upper=0.,arg=[None,None]) for _ in states]
        for tm,T0 in build_frames(K,d,field,q,w,tt):
            for j,z in enumerate(states):
                r=accum([(tm,T0)],z,q);o0=out[j]
                if r['lower']<o0['lower']:o0['lower']=r['lower'];o0['arg'][0]=r['arg'][0]
                if r['upper']>o0['upper']:o0['upper']=r['upper'];o0['arg'][1]=r['arg'][1]
        for a in out:a['peak']=max(1-a['lower'],a['upper']-1)
        report['fine_donor']=out[0]
        for i,a in enumerate(out[1:]):report['accepted'][i]['fine']=a
        pf=(71,79);pq=law.grid(pf,.691);rawf=law.Basis(pq,*law.SH,1).jets(K[-1]/d)[:,1:3]
        nf=np.linalg.inv(W(pq));ft=marked_periods(np.concatenate((nf,np.zeros((len(pq),2,1))),axis=2),np.eye(3),pf)[0]
        report['fine_terminal_period_target']=ft.tolist();report['fine_terminal_donor']=marked_periods(rawf,np.eye(3),pf)[0].tolist()
        for i,z in enumerate(accepted):
            val,_,pres=marked_periods(rawf,np.eye(3)+unflatten(z[-1,:6]/UNIT),pf)
            report['accepted'][i]['fine_terminal_periods']=val.tolist();report['accepted'][i]['fine_terminal_period_residual']=pres
        i=min(range(len(accepted)),key=lambda i:out[i+1]['peak'])
        if out[i+1]['peak']<out[0]['peak']-1.e-9:
            z=accepted[i];report['selected']=i
            np.savez_compressed(o/PAR,coefficients=z,unit=UNIT,nodes=NODE,material_field=field[:,:old.NX],material_nodes=old.NODES,material_unit=old.UNIT,clock=tau,base_sha=sha,choice=i)
    report['finished']=True;save();print('retained changed terminal ellipsoid',report['selected'],report.get('fine_donor'),flush=True)
if __name__=='__main__':main()
