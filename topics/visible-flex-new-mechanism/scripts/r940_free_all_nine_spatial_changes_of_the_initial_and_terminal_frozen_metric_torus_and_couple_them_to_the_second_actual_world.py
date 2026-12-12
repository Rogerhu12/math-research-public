"""Change all nine spatial derivatives, the true starting body and a second real torus load at every physical knot."""
from fractions import Fraction as F
from pathlib import Path
import hashlib,json,os
import numpy as np
from scipy import sparse
from scipy.optimize import linprog
from flint import ctx
from spatial_patch_blend import law,movie,active,target,focus
from actual_harmonic_shape_loads import clock,KNOT,audit
from actual_two_new_physical_tori import NEWREPORT,NEWPAR,NEWRUN,NEWZIP,REPORT,PARAMETERS,RUN,ZIP
OUT='nine_physical_matrix_entries_and_a_second_embedded_torus_field_on_the_early_and_terminal_metric_peaks.json'
PAR='accepted_anisotropic_initial_intermediate_and_final_cartesian_grids_on_the_original_material_tensor.npz'

def world(K,P,x):
    Y=K.copy()
    for k in range(len(K)):
        p=sum(a*x[j] for j,a in clock(k));C=K[k].mean((0,1))
        Y[k]+=np.rint((K[k]-C)@p[:9].reshape(3,3)+p[9]*(P[k]-K[k])).astype(np.int64)
    return Y

def rows_at(K,P,Y,d,B,q,W,t,r,x,L):
    k=min(len(K)-2,int(t));u=t-k
    X=B.jets(((1-u)*Y[k]+u*Y[k+1])/d);OX=B.jets(((1-u)*K[k]+u*K[k+1])/d)
    flip=[row for row in active(X,W,r) if row[0]!='gram'];T=X[:,1:3];ev,vec=np.linalg.eigh((W@T)@(W@T).swapaxes(1,2));grows=[]
    for side,sign in ((0,-1),(1,1)):
        err=sign*(ev[:,side]-1)
        for i in np.argsort(-err)[:23]:
            v=vec[i,:,side]@W[i];tv=v@T[i];qold=v@OX[i,1:3];old=sign*(qold@qold-1)
            hi=np.zeros((6,3));hi[1:3]=2*sign*v[:,None]*tv
            grows.append(('gram',float(err[i]),i,i,hi,np.zeros_like(hi),max(L,old)))
    rows=[(*z,1.) for z in flip]+grows;pts=np.unique([n for _,_,i,j,*_ in rows for n in (i,j)])
    small=law.Basis(q[pts],*law.SH,2);ix={n:i for i,n in enumerate(pts)};parts={}
    for a,wa in ((k,1-u),(k+1,u)):
        if not wa:continue
        v=small.jets(K[a]/d);v[:,0]-=K[a].mean((0,1))/d;delta=small.jets((P[a]-K[a])/d)
        for j,wj in clock(a):
            if j not in parts:parts[j]=[np.zeros_like(v),np.zeros_like(v)]
            parts[j][0]+=wa*wj*v;parts[j][1]+=wa*wj*delta
    for kind,val,i,j,hi,hj,lim in rows:
        row=np.zeros(x.size+1)
        for idx,(V,D) in parts.items():
            mat=V[ix[i]].T@hi+V[ix[j]].T@hj
            row[10*idx:10*idx+10]=np.r_[mat.ravel(),np.sum(D[ix[i]]*hi)+np.sum(D[ix[j]]*hj)]
        row[-1]=float(kind=='gram')
        yield row,lim-val+row[:-1]@x.ravel()

def main():
    ctx.prec=198;o=Path('world');p=Path('previous');o.mkdir(exist_ok=True)
    hist=[json.loads((p/z).read_text()) for z in (REPORT,NEWREPORT)];rr0=[h['trials'][h['selected']] for h in hist]
    if [h['selected'] for h in hist]!=[0,0] or not all(h['finished'] for h in hist):raise ValueError('both actual donors are required')
    if any(not q['endpoint']['valid'] or set(q['tube']['certified_slabs'])!=set(range(435)) or q['tube']['remaining_box_counts']!=[0,0] for q in rr0):raise ValueError('missing signed marks or rolling interval')
    with np.load(p/PARAMETERS,allow_pickle=False) as a,np.load(p/NEWPAR,allow_pickle=False) as b:
        for n in ('clock','reference_controls','spatial_denominator','reference_spatial_denominator','log_metric','log_metric_denominator','initial_product'):
            if not np.array_equal(a[n],b[n]):raise ValueError(('different fixed input',n))
        K=a['controls'];P=b['controls'];d=int(a['spatial_denominator']);rd=int(a['reference_spatial_denominator']);ref=a['reference_controls'];f=a['log_metric'];fd=int(a['log_metric_denominator']);prod=tuple(map(int,a['initial_product']));tau=a['clock']
        for z,Y,i in ((a,K,0),(b,P,0)):
            if int(z['choice'])!=i or hashlib.sha256(Y.tobytes(order='C')).hexdigest()!=str(z['world_sha256'].item()):raise ValueError('different Cartesian donor')
    cap=[F(*v['endpoint']['D_rational']) for v in rr0]
    raw=json.loads((p/law.parent.OUT).read_text());w=prod[0]/8;c=prod[1]/prod[2]
    law.DEN=d;cert=law.parent.certified;cert.DEN=d;cert.prepare();cover=law.parent.cover;cover.DEN=d
    base=np.vstack([law.grid((71,73),.219),law.grid((53,59),.719),law.grid((37,41),.433)])
    h=[base[i] for q in rr0 for _,_,i in q['independent']['arg'] if i<len(base)]
    # Both old independent sites outside the shared prefix are resolved in their actual original meshes.
    if rr0[0]['independent']['arg']!=[[0,0.0,11093],[12,0.0,4962]] or rr0[1]['independent']['arg']!=[[284,0.0,9847],[12,0.0,4962]]:raise ValueError('different actual accepted peak sites')
    h.extend([law.grid((47,43),.529)[11093-(len(base)+36+54)],(base[4006]+np.array([-.002,.002]))%1])
    ext=np.vstack([[(z+[a,b])%1 for a in (-.002,0,.002) for b in (-.002,0,.002)] for z in h])
    train=np.unique(np.vstack([law.grid((39,43),.331),law.grid((35,37),.749),ext]),axis=0)
    q=np.vstack([base,ext,law.grid((47,43),.529),law.grid((49,51),.563)]);B=law.Basis(train,*law.SH,2)
    bf=law.Basis(q,*law.SH,1);W=target(train,ref,rd,w,c,f,fd);wf=target(q,ref,rd,w,c,f,fd)
    baseline=[law.prices(Y,bf,wf) for Y in (K,P)];ts=np.unique(np.r_[KNOT,np.arange(0,436,8),np.arange(.5,435,13),[k+s for z in baseline for k,s,_ in z['arg']]])
    trial=[];rr=dict(finished=False,source=RUN,archive=ZIP,patch=NEWRUN,patch_archive=NEWZIP,baseline=baseline,trials=trial,selected=None)
    save=lambda:(o/OUT).write_text(json.dumps(rr));save()
    candidate=[];seen=set();x0=np.zeros((len(KNOT),10));r=float(cap[0]/10)
    targetL=baseline[0]['peak']-.004
    def linear(Y,x):
        rows=[];rhs=[]
        for t in ts:
            for line,lim in rows_at(K,P,Y,d,B,train,W,t,r,x,targetL):rows.append(line);rhs.append(lim)
        return sparse.csr_matrix(rows),np.array(rhs)
    A0,b0=linear(K,x0)
    for budget,blend in ((.009,.30),(.025,.7),(.055,1.3)):
        bound=np.tile(np.r_[np.full(9,budget),blend],len(KNOT));z=None;A=A0;rhs=b0
        for it in range(3):
            sol=linprog(np.r_[np.zeros(x0.size),-1.],A_ub=A,b_ub=rhs,bounds=list(zip(-bound,bound))+[(-.15,.15)],method='highs')
            if not sol.success:break
            z=sol.x[:-1].reshape(x0.shape)
            if it<2:
                a1,b1=linear(world(K,P,z),z);A=sparse.vstack([A,a1]).tocsr();rhs=np.r_[rhs,b1]
        if z is None:continue
        for gain in (1.,.5,.25,.125):
            x=np.rint(gain*z*2**27)/2**27;key=x.tobytes()
            if key in seen or not np.any(x):continue
            seen.add(key);Y=world(K,P,x);hi=cert.diameter(Y[0]);scale=1.
            if hi>cap[1]:
                scale=float(cap[1]/hi)*(1-3.e-7);Y=np.rint(scale*Y).astype(np.int64);hi=cert.diameter(Y[0])
            ep=law.endpoints(Y,raw,hi);score=law.prices(Y,bf,wf);j=len(trial)
            off=np.linalg.norm(x[:,:9].reshape(-1,3,3)[:,[0,0,1],[1,2,2]],axis=1)
            trial.append(dict(gain=gain,budget=budget,raw_relative_decrease=float(-sol.fun) if sol.success else None,parameters=x.tolist(),off_diagonal_max=float(off.max()),scale=scale,independent=score,endpoint=ep));save()
            print('two actual changed ends and common material spectral signs',j,score,ep['signed'],flush=True)
            if ep['valid'] and hi<=cap[1]*F(65001,65000) and score['peak']<baseline[0]['peak']-1.e-9:candidate.append((score['peak'],j,x,scale))
    stop=int(os.environ['BOUR_SCIENCE_START'])+307*60
    for _,j,x,scale in sorted(candidate,key=lambda z:z[0]):
        Y=np.rint(scale*world(K,P,x)).astype(np.int64);row=trial[j];ep=row['endpoint'];hi=F(*ep['D_rational'])
        inh={}
        for k in range(435):
            for n,Z in enumerate((K,P)):
                if hi<=cap[n] and np.array_equal(Y[k:k+2],Z[k:k+2]):inh[k]=n;break
        first=[int(v[0]) for v in row['independent']['arg']];bad=None
        for k in dict.fromkeys(first+list(range(435))):
            if k in inh:continue
            for u in (0.,.5,1.):
                X=B.jets(((1-u)*Y[k]+u*Y[k+1])/d);_,_,ev,dr=focus(X);i,a=np.unravel_index(np.abs(ev).argmax(),ev.shape)
                if float(hi/10)*abs(ev[i,a])>1 and cert.certify_overload(Y[k],Y[k+1],F(u),train[i],dr[i,a],hi/10):bad=[k,u,train[i].tolist(),dr[i,a].tolist()];break
            if bad is not None:break
        if bad is not None:row['focal_witness']=bad;save();continue
        cover_data=dict(inherited=inh);row['tube']=cover_data;save()
        if not movie.geometry(cover,Y,ep,inh,first,stop,cover_data,save,'true-initial-matrix-'+str(j)):continue
        row['intrinsic']=audit(Y,d,(53,59),.689,ref,rd,w,c,f,fd,KNOT)
        rr['selected']=j;np.savez_compressed(o/PAR,controls=Y,clock=tau,reference_controls=ref,spatial_denominator=d,reference_spatial_denominator=rd,log_metric=f,log_metric_denominator=fd,initial_product=prod,parameters=x,choice=j,world_sha256=hashlib.sha256(Y.tobytes(order='C')).hexdigest());save();break
    rr['finished']=True;save();print('selected genuinely changed early and terminal physical forms',rr['selected'],flush=True)
if __name__=='__main__':main()
