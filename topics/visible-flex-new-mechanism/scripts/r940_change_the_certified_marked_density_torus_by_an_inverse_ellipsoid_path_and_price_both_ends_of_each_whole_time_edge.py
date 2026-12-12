"""Fit a harmonic (inverse-matrix) interpolation of physical ellipsoids to the complete proved anchored torus."""
from fractions import Fraction as F
from pathlib import Path
import hashlib,json,math
import numpy as np
from scipy import sparse
from scipy.optimize import linprog
from flint import arb,ctx
from anchored_complete_metric import OUT as BOUNDS
import actual_anchored_density_world as anchor
from selected_anchor_torus import ANCHOR_RUN,ANCHOR_ZIP

OUT='complete_edge_supporting_rays_and_inverse_physical_ellipsoids_on_the_proved_anchored_surface.json'
PAR='retained_inverse_ellipsoid_path_on_the_exact_marked_density_torus.npz'
UNIT=1<<24
AXES=np.asarray([[1,0,0],[0,1,0],[0,0,1],[1,1,0],[1,-1,0],[1,0,1],[1,0,-1],[0,1,1],[0,1,-1]],int)
FORMS=1.5*np.eye(3)-.5*AXES[:,:,None]*AXES[:,None,:]/np.sum(AXES**2,axis=1)[:,None,None]
law=anchor.law
EARLY=np.asarray([[(3+a)/97,(70+b)/101] for a,b in ((.749969482421875,.47113037109375),(.74993896484375,.45989990234375),(.843231201171875,.48040771484375),(.6800537109375,.2445068359375))])

def weights(nodes,k):
    j=int(np.clip(np.searchsorted(nodes,k,side='right')-1,0,len(nodes)-2));u=(k-nodes[j])/(nodes[j+1]-nodes[j])
    return [(i,w) for i,w in ((j,1-u),(j+1,u)) if w]
def matrices(s,b,nodes):
    B=np.eye(3)*s-np.einsum('jr,rab->jab',b,FORMS)
    return np.asarray([sum(w*B[j] for j,w in weights(nodes,k)) for k in range(436)])
def spectral(Z,Q):
    return np.linalg.eigh(Z@Q@Z.swapaxes(1,2))
def rank_forms(z):
    return np.einsum('i,sij,j->s',z,FORMS,z)
def support(y0,y1,A0,A1):
    # The minimum of y(u)^T A(u)^(-1)y(u) is attained where its monotone derivative changes sign.
    dy=y1-y0;DA=A1-A0
    f=lambda t:np.linalg.solve(A0+t*DA,y0+t*dy)
    slope=lambda z:2*float(z@dy)-float(z@DA@z)
    a=f(0.)
    if slope(a)>=0:return a,0.
    b=f(1.)
    if slope(b)<=0:return b,1.
    l=0.;r=1.
    for _ in range(24):
        u=(l+r)/2;z=f(u)
        if slope(z)<=0:l=u
        else:r=u
    u=(l+r)/2
    return f(u),u

def scan(T,A,q,times):
    Q=np.linalg.inv(A);lo=math.inf;hi=-math.inf;arg=[None,None];per=[]
    for k in range(435):
        m=math.inf;M=-math.inf
        for u in times:
            Z=(1-u)*T[k]+u*T[k+1];P=Q[k] if u==0 else Q[k+1] if u==1 else np.linalg.inv((1-u)*A[k]+u*A[k+1])
            ev=np.linalg.eigvalsh(Z@P@Z.swapaxes(1,2));i=int(ev[:,0].argmin());j=int(ev[:,1].argmax())
            if ev[i,0]<lo:lo=float(ev[i,0]);arg[0]=[k,float(u),q[i].tolist()]
            if ev[j,1]>hi:hi=float(ev[j,1]);arg[1]=[k,float(u),q[j].tolist()]
            m=min(m,float(ev[i,0]));M=max(M,float(ev[j,1]))
        per.append((m,M))
    return dict(lower=lo,upper=hi,peak=max(1-lo,hi-1),arg=arg),np.array(per)
def main():
    ctx.prec=205;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    due=json.loads((p/BOUNDS).read_text());raw=json.loads((p/anchor.OUT).read_text());j=raw['selected']
    if not due['finished'] or (due['physical_source'],due['archive'])!=(ANCHOR_RUN,ANCHOR_ZIP) or not due['strict_against_parent'] or due['scales']!=['1','1'] or due['grade_counts']!=[11404741,267180583,0,0] or j!=1:raise ValueError('wrong physical or static coverage')
    row=raw['trials'][j];tube=row['tube'];ep=row['endpoint']
    if not ep['valid'] or ep!=due['endpoint'] or set(tube['certified_slabs'])!=set(range(435)) or tube['remaining_box_counts']!=[0,0]:raise ValueError('different rolling family')
    with np.load(p/anchor.PAR,allow_pickle=False) as z:
        K=z['controls'];d=int(z['spatial_denominator']);ref=z['reference_controls'];rd=int(z['reference_spatial_denominator']);f=z['log_metric'];fd=int(z['log_metric_denominator']);pr=z['initial_product'];clock=z['clock']
        sha=hashlib.sha256(K.tobytes(order='C')).hexdigest()
        if int(z['choice'])!=j or sha!=str(z['world_sha256'].item()) or sha!=due['physical_control']:raise ValueError('different integer frame array')
    cap=F(*ep['D_rational']);limit=F(258686377,100000000);s_min=(cap/limit)**2
    w=F(int(pr[0]),8);c=F(int(pr[1]),int(pr[2]))
    def frames(q):
        W=anchor.previous.target(q,ref,rd,float(w),float(c),f,fd);B=law.Basis(q,*law.SH,1)
        return np.stack([W@B.jets(v/d)[:,1:3] for v in K])
    q=np.vstack([EARLY,law.grid((37,41),.213),law.grid((41,43),.725)])
    T=frames(q);I=np.repeat(np.eye(3)[None],436,axis=0)
    donor,per=scan(T,I,q,[0.,.5,1.])
    nodes=np.unique(np.r_[np.arange(0,436,12),0,1,2,4,6,9,12,281,282,283,284,285,367,368,369,392,393,394,429,430,431,432,434,435,
        np.argsort(per[:,0])[:14],np.argsort(-per[:,1])[:14]]).astype(int)
    last=len(nodes);ss=1.;bb=np.zeros((last,len(AXES)));size=1+last*len(AXES)+1
    A=I.copy();bank=[];hist=dict(finished=False,base=ANCHOR_RUN,archive=ANCHOR_ZIP,world_sha=sha,whole_domain_old=due['tests'],true_old_directed=due['own_rays'][1],
        spectrum=donor,nodes=nodes.tolist(),original_geometric_endpoint=ep,trials=[],selected=None)
    def save():(o/OUT).write_text(json.dumps(hist))
    save();rows=[];cols=[];vals=[];rhs=[]
    def line(terms,b):
        m=len(rhs)
        for k,v in terms:
            if v:rows.append(m);cols.append(int(k));vals.append(float(v))
        rhs.append(float(b))
    def cut(k,z,y,sg):
        # Both signs use the same Fenchel support; the lower cut uses one z at both ends.
        co=rank_forms(z);v=[(0,-sg*float(z@z)),(size-1,-1.)]
        for j,a in weights(nodes,k):
            v.extend((1+j*9+i,sg*a*t) for i,t in enumerate(co))
        line(v,sg*(1.-2*float(z@y)))
    for it,rad in enumerate((.004,.012,.025)):
        # Each lower support is local to its current ellipsoid path.
        rows.clear();cols.clear();vals.clear();rhs.clear()
        for n in range(last):line([(1+n*9+i,1.) for i in range(9)]+[(0,-.5)],0.)
        upper=np.linalg.inv(A);lower_tests=0;support_error=0.
        for k in range(436):
            ev,V=spectral(T[k],upper[k])
            for m in np.argsort(-ev[:,1])[:5]:
                y=V[m,:,1]@T[k,m];z=upper[k]@y;cut(k,z,y,1)
            if k==435:continue
            for u in (0.,.5,1.):
                Z=(1-u)*T[k]+u*T[k+1];Q=np.linalg.inv((1-u)*A[k]+u*A[k+1]);v,U=spectral(Z,Q)
                for m in np.argsort(v[:,0])[:3]:
                    ray=U[m,:,0];y0=ray@T[k,m];y1=ray@T[k+1,m];z,vstar=support(y0,y1,A[k],A[k+1])
                    a0=2*z@y0-z@A[k]@z;a1=2*z@y1-z@A[k+1]@z
                    yy=(1-vstar)*y0+vstar*y1
                    at=float(yy@np.linalg.solve((1-vstar)*A[k]+vstar*A[k+1],yy))
                    support_error=max(support_error,abs(at-min(a0,a1)))
                    cut(k,z,y0,-1);cut(k+1,z,y1,-1);lower_tests+=1
        if support_error>2.e-6:raise ArithmeticError(('whole-edge lower envelope identity',support_error))
        M=sparse.csr_matrix((vals,(rows,cols)),shape=(len(rhs),size))
        bounds=[(max(float(s_min),ss-rad),min(1.06,ss+rad))]
        for n,rowb in enumerate(bb):
            bounds.extend([(0.,0.) if n in (0,last-1) else (max(0.,z-rad),min(.08,z+rad)) for z in rowb])
        opt=linprog(np.r_[0.,np.full(9*last,1.e-9),1.],A_ub=M,b_ub=rhs,bounds=bounds+[(0.,1.)],method='highs')
        if not opt.success:continue
        S=opt.x[0];B=opt.x[1:-1].reshape(last,9)
        taken=[]
        for gain in (1.,.5,.25):
            su=max(math.ceil(s_min*UNIT),round((ss+gain*(S-ss))*UNIT));bu=np.rint((bb+gain*(B-bb))*UNIT).astype(np.int64)
            if not bu.any():continue
            if bu.min()<0 or bu[[0,-1]].any() or (2*bu.sum(1)>su).any() or F(su,UNIT)<s_min:raise ArithmeticError('exact inverse-matrix rolling cone failed')
            # Check the true registered path has an anisotropic interior section.
            coeff=np.einsum('ij,jkl->ikl',bu,FORMS)
            anis=max(np.ptp(np.linalg.eigvalsh(v)) for v in coeff)
            if anis<.25:continue
            v=matrices(su/UNIT,bu/UNIT,nodes);price,_=scan(T,v,q,[0.,.25,.5,.75,1.])
            j=len(hist['trials']);record=dict(iteration=it,gain=gain,inverse_scale=su,coeff=bu.tolist(),spectrum=price,lp=float(opt.fun),max_support_equality_error=support_error,
                true_full_edge_lower_supports=lower_tests,certified_rolling_intervals=435)
            hist['trials'].append(record);bank.append((j,su,bu));taken.append((price['peak'],su,bu))
            print('complete rolling inverse-ellipsoid trial',j,su,price,flush=True);save()
        if taken:
            _,s0,b0=min(taken,key=lambda x:x[0]);ss=s0/UNIT;bb=b0/UNIT;A=matrices(ss,bb,nodes)
    del T
    if bank:
        extra=np.vstack([EARLY,law.grid((71,73),.219),law.grid((53,59),.719),law.grid((47,43),.529),law.grid((37,41),.433)])
        # Work in material batches. The 436 real tangent arrays for one batch fit comfortably.
        allprice=[None]*(1+len(bank))
        for start in range(0,len(extra),1700):
            q0=extra[start:start+1700];V=frames(q0)
            for k,As in enumerate([I]+[matrices(su/UNIT,bu/UNIT,nodes) for _,su,bu in bank]):
                z,_=scan(V,As,q0,[0.,.25,.5,.75,.9998779296875,1.]);old=allprice[k]
                if old is None:allprice[k]=z;continue
                if z['lower']<old['lower']:old['lower']=z['lower'];old['arg'][0]=z['arg'][0]
                if z['upper']>old['upper']:old['upper']=z['upper'];old['arg'][1]=z['arg'][1]
                old['peak']=max(1-old['lower'],old['upper']-1)
        hist['fine_donor']=allprice[0];best=min(range(len(bank)),key=lambda j:allprice[j+1]['peak'])
        for i,(j,su,bu) in enumerate(bank):hist['trials'][j]['independent']=allprice[i+1]
        j,su,bu=bank[best]
        if allprice[best+1]['peak']<allprice[0]['peak']:
            s=F(su,UNIT);scale=(arb(s.denominator)/s.numerator).sqrt();dmax=arb(cap.numerator)/cap.denominator*scale
            hist.update(selected=j,initial_diameter_upper=str(dmax),rolling_radius_lower=str(dmax/10),signed=ep['signed'],unmarked=ep['image'])
            np.savez_compressed(o/PAR,inverse_scale=su,coeff=bu,nodes=nodes,unit=UNIT,clock=clock,base_control_sha=sha,choice=j,physical_axes=AXES)
        print('accepted actual inverse-ellipsoid movie and independent prices',hist['selected'],allprice[0],allprice[best+1],flush=True)
    hist['finished']=True;save()
if __name__=='__main__':main()
