"""Couple a true Cartesian control displacement to a globally shared spatial conformal factor on the two already rolling worlds."""
from fractions import Fraction as F
from pathlib import Path
import hashlib,json,os
import numpy as np
from flint import arb,ctx
from scipy import sparse
from scipy.optimize import linprog
from spatial_patch_blend import law,movie,focus,active,target,KNOTS,clock
from actual_two_new_physical_tori import NEWRUN,NEWZIP,NEWREPORT,NEWPAR,RUN,ZIP,REPORT,PARAMETERS
import material_conformal_refinement as metric
OUT='true_cartesian_factor_and_spatially_refined_common_metric_on_the_two_accepted_full_torus_repairs.json'
PAR='returned_physical_torus_and_single_refined_static_curvature_controlled_log_metric.npz'

def center(K):
    return np.rint(K.mean(axis=(0,1))).astype(np.int64)
def move(K,delta,U,h,x):
    # Real coordinates of the modified body are exactly the rounded integer control net.
    a=np.expm1(.5*(U@h)).reshape(law.SH)
    out=K.copy()
    for t in range(len(K)):
        m=center(K[t]);v=sum(z*x[j] for j,z in clock(t))
        out[t]+=np.rint(a[:,:,None]*(K[t]-m)+v*delta[t]).astype(np.int64)
    return out
def guards(shape):
    # Neighbor differences are part of the proposal basis and never a final geometric test.
    n=shape[0]*shape[1];i=np.arange(n);j=i.reshape(shape)
    return sparse.vstack([sparse.csr_matrix((np.ones(n),(i,i)),shape=(n,n))-sparse.csr_matrix((np.ones(n),(i,np.roll(j,-1,axis=d).ravel())),shape=(n,n)) for d in (0,1)]).tocsr()
def linear(K,D,den,q,W,U,S,frames,r):
    root=law.Basis(q,*law.SH,2);rows=[];right=[];nh=U.shape[1];nt=len(KNOTS)
    for t in frames:
        k=min(int(t),len(K)-2);u=t-k;world=((1-u)*K[k]+u*K[k+1])/den
        anchor=((1-u)*center(K[k])+u*center(K[k+1]))/den
        X=root.jets(world);rr=active(X,W,r);idx=np.unique([p for _,_,i,j,*rest in rr for p in (i,j)]);at={z:j for j,z in enumerate(idx)}
        b=law.Basis(q[idx],*law.SH,2);M=world.reshape(-1,3)-anchor
        f=np.empty((len(idx),6,3,nh))
        for j in range(6):
            for a in range(3):f[:,j,a,:]=.5*(b.b[j].multiply(M[:,a])@U).toarray()
        d0=b.jets(D[k]/den);d1=b.jets(D[k+1]/den)
        for kind,v,i,j,A,B in rr:
            h=np.einsum('ij,ijk->k',A,f[at[i]])+np.einsum('ij,ijk->k',B,f[at[j]])
            # An isotropic change of target multiplies each relative eigenvalue by exp(-h).
            if kind=='gram':h-=float(np.sum(A*X[i]))*.5*S[i:i+1].toarray().ravel()
            if not rows and kind=='gram':
                # Direct centered test of the joint world and metric derivative on a true spectral foot.
                alpha=np.cos(np.arange(nh)*.731);coef=(U@alpha).reshape(law.SH);hsite=float((S[i:i+1]@alpha)[0])
                T=W[i]@X[i,1:3];sgn=np.sign(np.sum(A*X[i]));eigvec=np.linalg.eigh(T@T.T)[1][:,int(sgn>0)];unit=1.e-6
                def test(z):
                    net=world+(world-anchor)*np.expm1(.5*z*coef)[:,:,None]
                    E=(eigvec@W[i])@root.jets(net)[i,1:3]
                    return sgn*np.exp(-z*hsite)*(E@E)
                err=abs((test(unit)-test(-unit))/(2*unit)-h@alpha)
                if not np.isfinite(err) or err>2.e-6:raise ArithmeticError(('physical and static-log differential failed',err))
                print('independent derivative of the real coupled metric and frame',err,flush=True)
            tx=np.zeros(nt)
            for z,w,dz in ((k,1-u,d0),(k+1,u,d1)):
                if w:
                    value=np.sum(A*dz[at[i]])+np.sum(B*dz[at[j]])
                    for a,ww in clock(z):tx[a]+=w*ww*value
            rows.append(sparse.csr_matrix(np.r_[h,tx,-float(kind=='gram')]))
            right.append(float((0. if kind=='gram' else 1.)-v))
    return sparse.vstack(rows).tocsr(),np.array(right)
def donor_data(p):
    a=json.loads((p/REPORT).read_text());b=json.loads((p/NEWREPORT).read_text());raw=json.loads((p/law.parent.OUT).read_text())
    if not a['finished'] or not b['finished'] or (a['selected'],b['selected'])!=(0,0):raise ValueError('the two actual selected bodies are required')
    rows=[record['trials'][record['selected']] for record in (a,b)]
    if any(not row['endpoint']['valid'] or set(row['tube']['certified_slabs'])!=set(range(435)) or row['tube']['remaining_box_counts']!=[0,0] for row in rows):raise ValueError('incomplete donor geometry')
    with np.load(p/PARAMETERS,allow_pickle=False) as A,np.load(p/NEWPAR,allow_pickle=False) as B:
        for n in ('clock','reference_controls','spatial_denominator','reference_spatial_denominator','log_metric','log_metric_denominator','initial_product'):
            if not np.array_equal(A[n],B[n]):raise ValueError(('conflicting material data',n))
        K=A['controls'];P=B['controls'];d=int(A['spatial_denominator']);rd=int(A['reference_spatial_denominator']);ref=A['reference_controls'];f=A['log_metric'];fd=int(A['log_metric_denominator']);prod=tuple(map(int,A['initial_product']));tau=A['clock']
        for Z,Y,i in ((A,K,0),(B,P,0)):
            if int(Z['choice'])!=i or hashlib.sha256(Y.tobytes(order='C')).hexdigest()!=str(Z['world_sha256'].item()):raise ValueError('different physical control net')
    return raw,rows,K,P,d,rd,ref,f,fd,prod,tau

def main():
    ctx.prec=194;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    raw,rows,K,P,d,rd,ref,f,fd,prod,tau=donor_data(p);delta=P-K
    ff,fd=metric.refine(f,fd)
    cap=[F(*rr['endpoint']['D_rational']) for rr in rows];r=float(cap[0]/10)
    law.DEN=d;cert=law.parent.certified;cert.DEN=d;cert.prepare();cover=law.parent.cover;cover.DEN=d
    w=prod[0]/8;c=prod[1]/prod[2]
    dense=np.vstack([law.grid((71,73),.219),law.grid((53,59),.719),law.grid((37,41),.433)])
    hot=[np.array([.07113659381866455,.0384242981672287]),np.array([.5542705804109573,.3491900861263275])]
    for row in rows:
        hot.extend(dense[i] for _,_,i in row['independent']['arg'] if i<len(dense))
    # Include a genuine whole-domain early adverse foot from the predecessor patch world
    # and the two peak sites on the independently retained spatial and knot-gain worlds.
    hbox=np.array([(3+.6800537109375)/97,(70+.2445068359375)/101])
    hot.extend([hbox,law.grid((47,43),.529)[11093-(len(dense)+36+54)],(dense[4006]+np.array([-.002,.002]))%1])
    off=np.vstack([[(z+[a,b])%1 for a in (-.002,0,.002) for b in (-.002,0,.002)] for z in hot])
    train=np.unique(np.vstack([law.grid((41,47),.327),law.grid((37,39),.811),off]),axis=0)
    fine=np.vstack([dense,off,law.grid((43,47),.491)]);Bf=law.Basis(fine,*law.SH,1)
    U=law.Basis(law.grid(law.SH,0),*ff.shape,0).b[0]
    gc=law.grid((97,101),.5);K0,L,M,area=metric.operator(gc,ref,rd,w,c,ff.shape)
    checkpoint=os.environ.get('BOUR_COUPLED_CHECKPOINT');candidates=[]
    if checkpoint:
        rr=json.loads((p/checkpoint).read_text())
        if rr['finished'] or rr['selected'] is not None or len(rr['trials'])!=9 or rr['metric_shape']!=list(ff.shape):raise ValueError('incorrect nine-candidate checkpoint')
        if (rr['source'],rr['archive'],rr['patch'],rr['patch_archive'])!=(RUN,ZIP,NEWRUN,NEWZIP):raise ValueError('wrong physical donor pair')
        baseline=rr['old_target'];save=lambda:(o/OUT).write_text(json.dumps(rr));save()
        for j,row in enumerate(rr['trials']):
            if 'tube' in row:
                if row['tube'].get('remaining_box_counts')!=[27579,0] or len(set(row['tube']['certified_slabs']))!=428:raise ValueError(('incomplete prior focal record',j))
                print('original seven unresolved slabs recorded, all prior geometry preserved',j,flush=True);continue
            if 'focal_witness' in row or not row['endpoint']['valid']:continue
            hh=np.array(row['hs'],dtype=np.int64);x=np.array(row['physical_clock'])
            if hh.shape!=(ff.size,) or x.shape!=(len(KNOTS),) or not np.array_equal(x,np.rint(2**24*x)/2**24):raise ValueError('changed retained coefficients')
            scores=[*row['donors_on_new_static_metric'],row['independent']]
            if scores[-1]['peak']>=max(baseline[0]['peak'],scores[0]['peak'])-1.e-9:continue
            hi=F(*row['endpoint']['D_rational']);candidates.append((scores[-1]['peak'],j,hh,x,hi))
    else:
        W0=target(fine,ref,rd,w,c,ff,fd)
        baseline=[law.prices(Y,Bf,W0) for Y in (K,P)]
        S=law.Basis(train,*ff.shape,0).b[0];W=target(train,ref,rd,w,c,ff,fd)
        frames=np.unique(np.r_[KNOTS,np.arange(0,436,9),np.arange(.5,435,13),[k+t for row in baseline for k,t,_ in row['arg']]])
        A,bv=linear(K,delta,d,train,W,U,S,frames,r)
        h0=ff.ravel()/fd;oldlog=M@h0;oldK=r*r*(K0-.5*(L@h0));u=np.exp(oldlog)
        pts=K0>0;weights=pts*area/len(gc);oldflux=float(weights@(K0-.5*(L@h0)))
        eta=.9992;T=sparse.vstack([-r*r*L*.5-eta*sparse.diags(u)@M,r*r*L*.5-eta*sparse.diags(u)@M,sparse.csr_matrix(.5*weights@L)]).tocsr()
        # Both curvature signs use exp(h)>=1+h at the frozen donor. The flux uses a single oriented region.
        boundary=np.r_[eta*u-oldK,eta*u+oldK,oldflux-4*np.pi-.15]
        H=guards(ff.shape);T=sparse.vstack([T,H,-H]).tocsr();Z=sparse.hstack([T,sparse.csr_matrix((T.shape[0],len(KNOTS)+1))]).tocsr()
        J=sparse.vstack([A,Z]).tocsr();candidates=[];seen=set()
        rr=dict(finished=False,source=RUN,archive=ZIP,patch=NEWRUN,patch_archive=NEWZIP,old_target=baseline,metric_shape=list(ff.shape),trials=[],selected=None)
        save=lambda:(o/OUT).write_text(json.dumps(rr));save()
        nh=ff.size
        for width,span in ((.012,.25),(.035,.55),(.075,1.)):
            rhs=np.r_[bv,boundary,np.full(2*H.shape[0],width*.6)]
            sol=linprog(np.r_[np.zeros(nh+len(KNOTS)),1.],A_ub=J,b_ub=rhs,bounds=[(-width,width)]*nh+[(-span,span)]*len(KNOTS)+[(0,2)],method='highs')
            if not sol.success:continue
            for gain in (1.,.5,.25):
                hh=np.rint(gain*sol.x[:nh]*fd).astype(np.int64);x=np.rint(gain*sol.x[nh:-1]*2**24)/2**24;key=(hh.tobytes(),x.tobytes())
                if key in seen:continue
                seen.add(key);Y=move(K,delta,U,hh/fd,x)
                if np.array_equal(Y,K):continue
                Fnew=ff+hh.reshape(ff.shape);hi=cert.diameter(Y[0]) if not np.array_equal(Y[0],K[0]) else cap[0]
                ep=law.endpoints(Y,raw,hi);WF=target(fine,ref,rd,w,c,Fnew,fd);scores=[law.prices(Z,Bf,WF) for Z in (K,P,Y)]
                j=len(rr['trials']);row=dict(gain=gain,trust=width,model=float(sol.fun),hs=hh.tolist(),physical_clock=x.tolist(),independent=scores[-1],donors_on_new_static_metric=scores[:2],endpoint=ep);rr['trials'].append(row);save()
                print('true coupled conformal body, both old bodies on same target',j,[v['peak'] for v in scores],hi,ep['signed'],flush=True)
                if ep['valid'] and scores[-1]['peak']<max(baseline[0]['peak'],scores[0]['peak'])-1.e-9:candidates.append((scores[-1]['peak'],j,hh,x,hi))
    stop=int(os.environ['BOUR_SCIENCE_START'])+307*60;metric.prepare_curvature();bb=law.Basis(train,*law.SH,2)
    for _,j,hh,x,hi in sorted(candidates,key=lambda q:q[0]):
        Y=move(K,delta,U,hh/fd,x);Fnew=ff+hh.reshape(ff.shape);row=rr['trials'][j]
        if checkpoint:
            actual=cert.diameter(Y[0]) if not np.array_equal(Y[0],K[0]) else cap[0]
            if actual!=hi or law.endpoints(Y,raw,hi)['signed']!=row['endpoint']['signed']:raise ValueError(('changed endpoint or protected marks',j))
            WF=target(fine,ref,rd,w,c,Fnew,fd);score=law.prices(Y,Bf,WF)
            if abs(score['peak']-row['independent']['peak'])>2.e-12:raise ValueError(('changed physical price',j))
            print('reconstructed saved physical candidate',j,actual,score['peak'],flush=True)
        if 'target_curvature' not in row:
            row['target_curvature']=metric.directed_curvature(ref,rd,prod,K0,Fnew,fd,hi/10);save()
        proof=row['target_curvature']
        if proof['remaining'] or not (arb(proof['mass'][0])>4*arb.pi()):continue
        inh={}
        for k in range(435):
            for n,Z in enumerate((K,P)):
                if hi<=cap[n] and np.array_equal(Y[k:k+2],Z[k:k+2]):inh[k]=n;break
        first=[min(len(Y)-2,int(v[0])) for v in row['independent']['arg']];bad=None
        for k in dict.fromkeys(first+list(range(435))):
            if k in inh:continue
            for v in (0.,.5,1.):
                jet=bb.jets(((1-v)*Y[k]+v*Y[k+1])/d);_,_,ev,dr=focus(jet);i,a=np.unravel_index(np.abs(ev).argmax(),ev.shape)
                if float(hi/10)*abs(ev[i,a])>1 and cert.certify_overload(Y[k],Y[k+1],F(v),train[i],dr[i,a],hi/10):bad=[k,v,train[i].tolist(),dr[i,a].tolist()];break
            if bad is not None:break
        if bad is not None:row['focal_witness']=bad;save();continue
        tube=dict(inherited=inh);row['tube']=tube;save()
        if not movie.geometry(cover,Y,row['endpoint'],inh,first,stop,tube,save,'coupled-material-scale-'+str(j)):continue
        rr['selected']=j;np.savez_compressed(o/PAR,controls=Y,clock=tau,reference_controls=ref,reference_spatial_denominator=rd,spatial_denominator=d,log_metric=Fnew,log_metric_denominator=fd,initial_product=prod,log_increment=hh,physical_clock=x,world_sha256=hashlib.sha256(Y.tobytes(order='C')).hexdigest(),choice=j);save();break
    rr['finished']=True;save();print('accepted refined static metric and distinct physical torus movie',rr['selected'],flush=True)
if __name__=='__main__':main()
