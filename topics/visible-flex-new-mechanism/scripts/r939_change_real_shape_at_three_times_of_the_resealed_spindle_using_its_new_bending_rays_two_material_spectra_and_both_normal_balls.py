"""Move three actual time slices of the joined-jet movie using both full spatial layouts."""
import json,sys,time,hashlib
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
from scipy.spatial import cKDTree
import r939_replay_every_accepted_ordered_energy_change_on_the_entire_spindle_together_with_both_true_interior_time_deformations as physical
from r939_move_true_intermediate_spindle_frames_with_cap_fixed_tangential_stretch_fields_and_focal_corrections_that_vanish_at_both_endpoint_times import choose,Strain,bend

def load_frame(P):
    with np.load(P) as z:d={k:z[k] for k in z}
    f=physical.base.prev.base.base.from_w(d['W'])
    for k in ('N','II','K','G'):
        if k in d:f[k]=d[k]
    return d,f

def pairs(F,H,r,count):
    l=len(F['X']);x=np.vstack((F['X'],H[0]));n=np.vstack((F['N'],H[1]))
    flip=np.array([1.,1.,-1.]);y=np.vstack((x,x*flip));no=np.vstack((n,n*flip));t=cKDTree(y);rect=[]
    for sg in (-1,1):
        c=y+sg*r*no;dist,ix=t.query(c,24)
        dist=np.where(np.linalg.norm(y[:,None]-y[ix],axis=2)>.055,dist,np.inf)
        win=np.argmin(dist,axis=1);d=dist[np.arange(len(y)),win]
        ids=np.argsort(d)[:count];j=ix[ids,win[ids]]
        rect.append((r-d[ids],ids,j,sg,(c[ids]-y[j])/d[ids,None]))
    return x,n,rect

def frame_rows(F,G0,H,fields,op):
    G=F['G'];T=F['T'];N=F['N'];A=F['acc']
    L0=np.linalg.inv(np.linalg.cholesky(G0));L=np.linalg.inv(np.linalg.cholesky(G))
    h=L0@G@L0.transpose(0,2,1);mu,U=np.linalg.eigh(h);K,V=np.linalg.eigh(L@F['II']@L.transpose(0,2,1))
    U=L0.transpose(0,2,1)@U;V=L.transpose(0,2,1)@V
    keep=lambda v,c:np.unique(np.r_[np.argsort(-v)[:c],np.arange(0,len(v),max(1,len(v)//80))])
    im=keep(abs(mu-1).max(axis=1),op['metric_sites']);ik=keep(abs(K).max(axis=1),op['bend_sites'])
    qm=U[im].transpose(0,2,1);qk=V[ik].transpose(0,2,1)
    tm=qm@T[im];tk=qk@T[ik];acc=np.einsum('nhi,nhj,nijd->nhd',qk,qk,A[ik])
    X,n,contacts=pairs(F,H,op['r'],op['ball_sites']);ns=len(X);flip=np.array([1.,1.,-1.])
    indices=np.unique(np.concatenate([q[1:3] for q in contacts],axis=1).ravel()%ns)
    metric=[];curv=[];ball=[]
    for f in fields:
        _,g,_=f.linear(F['X'][im],1);g=g[:,0];e=f.e
        metric.append(2*(tm@e)*np.einsum('nij,nj->ni',tm,g))
        _,g,W=f.linear(F['X'][ik],2);g=g[:,0];W=W[:,0]
        ne=N[ik]@e;ng=np.einsum('nd,nd->n',N[ik],g)
        dn=-ne[:,None]*(g-N[ik]*ng[:,None]);tg=np.einsum('nij,nj->ni',tk,g)
        total=np.einsum('nhd,nd->nh',acc,g)+np.einsum('nhi,nij,nhj->nh',tk,W,tk)
        dk=-np.einsum('nhd,nd->nh',acc,dn)-ne[:,None]*total-2*K[ik]*(tk@e)*tg
        curv.append(dk*np.sign(K[ik]))
        v,g,_=f.linear(X[indices],1);g=g[:,0];n0=n[indices];dx=v[:,0,None]*e
        dn=-(n0@e)[:,None]*(g-np.einsum('nd,nd->n',n0,g)[:,None]*n0)
        bv=[]
        for _,i,j,sg,ray in contacts:
            si=np.searchsorted(indices,i%ns);sj=np.searchsorted(indices,j%ns)
            dv=(dx[si]+sg*op['r']*dn[si])*np.where((i>=ns)[:,None],flip,1.)-dx[sj]*np.where((j>=ns)[:,None],flip,1.)
            bv.extend(-np.einsum('nd,nd->n',dv,ray))
        ball.append(bv)
    return [np.moveaxis(np.array(metric),0,-1).reshape(-1,len(fields)),
            np.moveaxis(np.array(curv),0,-1).reshape(-1,len(fields)),np.array(ball).T],[(mu[im]-1).ravel(),abs(K[ik]).ravel(),np.concatenate([q[0] for q in contacts])]

def measurements(frames,refs,hard,r):
    out=[]
    for F,G in zip(frames,refs):
        L=np.linalg.inv(np.linalg.cholesky(G));g=float(np.max(abs(np.linalg.eigvalsh(L@F['G']@L.transpose(0,2,1))-1)))
        rect=pairs(F,hard,r,1)[-1];out.append([g,float(abs(F['K']).max()),float(rect[0][0][0]),float(rect[1][0][0])])
    return np.asarray(out)

def model(frames,refs,H,fields,counts,op):
    n=len(fields);rows=[];rhs=[]
    def add(D,Y,k,scale):
        v=np.zeros((len(Y),n+3));v[:,:n]=D*scale;v[:,n+k]=-1
        rows.append(v);rhs.extend(-scale*Y)
    for F,G in zip(frames,refs):
        ds,z=frame_rows(F,G,H,fields,op)
        add(ds[0],z[0],0,1);add(-ds[0],-z[0],0,1)
        add(ds[1],z[1]-1/op['r'],1,1);add(ds[2],z[2],2,100)
    bounds=[(-op['bend_bound'],op['bend_bound'])]*counts[0]+[(-op['strain_bound'],op['strain_bound'])]*counts[1]+[(0,None)]*3
    A=np.vstack(rows);b=np.asarray(rhs);obj=np.r_[np.zeros(n),op['objective']]
    sol=linprog(obj,A_ub=A,b_ub=b,bounds=bounds,method='highs-ds')
    if not sol.success:raise ArithmeticError(('New finite physical model',sol.message))
    return sol.x[:n],dict(objective=float(sol.fun),epigraph=sol.x[-3:].tolist(),max_violation=float((A@sol.x-b).max()),linear_inequalities=len(b))

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());folder,out=map(Path,sys.argv[2:4]);start=time.perf_counter();book=[]
    M=physical.Movie(cfg,folder);op=cfg['shared_shape'];ts=cfg['shared_read']['times']
    def emit(kind,**data):
        v=dict(kind=kind,seconds=time.perf_counter()-start,**data);book.append(v);(out/'summary.json').write_text(json.dumps(book,allow_nan=False))
        print('REGISTERED_NEW_PHYSICAL',kind,json.dumps(v,allow_nan=False),flush=True)
    for idx in op['active_times']:
        cap=M.cap(ts[idx]);contexts=[load_frame(folder/f'shared-actual-{idx}-{k}.npz') for k in (0,1)]
        data,frames=map(list,zip(*contexts));refs=[x['reference_G'] for x in data]
        with np.load(folder/f'shared-hard-{idx}.npz') as d:hard=(d['X'],d['N'])
        last=measurements(frames,refs,hard,op['r']);accepted=[]
        emit('start',index=idx,time=ts[idx],physical_measures=last.tolist())
        for it in range(op['steps']):
            # Each cut is rebuilt from the retained starting surface of this actual finite step.
            b,bs=bend.select(frames,cap,op);s,ss=choose(frames,data,cap,op);fields=b+s
            if not fields:emit('empty',time_index=idx,iteration=it);break
            c,rep=model(frames,refs,hard,fields,(len(b),len(s)),op);emit('model',time_index=idx,iteration=it,**rep)
            taken=False
            for rate in op['rates']:
                coeff=rate*c
                for f,a in zip(s,coeff[len(b):]):f.steps=max(1,int(np.floor(f.bound(np.array([a]))[1]/.80))+1)
                actions=[(f,np.array([a])) for f,a in zip(fields,coeff)]
                nextF=[physical.base.compose(F,actions) for F in frames]
                H=physical.base.compose(physical.base.prev.base.hard_frame(*hard),actions)
                herror=float(max(abs(H['X']-hard[0]).max(),abs(H['N']-hard[1]).max()))
                vals=measurements(nextF,refs,(H['X'],H['N']),op['r'])
                before=last.max(axis=0);after=vals.max(axis=0)
                ktarget=1/op['r'];oldmerit=before[0]+op['objective'][1]*max(0.,before[1]-ktarget)+100*op['objective'][2]*max(0.,max(before[2:]))
                newmerit=after[0]+op['objective'][1]*max(0.,after[1]-ktarget)+100*op['objective'][2]*max(0.,max(after[2:]))
                ok=herror<=op['hard_tolerance'] and newmerit<oldmerit-2e-6 and after[0]<=before[0]+.001 and after[1]<=before[1]+.0002 and np.all(after[2:]<=np.maximum(before[2:],0)+1.5e-5)
                emit('trial',time_index=idx,iteration=it,amplitude=rate,accepted=bool(ok),hard_displacement_or_normal=herror,
                     true_measures=vals.tolist(),merit=[float(oldmerit),float(newmerit)])
                if not ok:continue
                np.savez_compressed(out/f'joined-spindle-real-shape-{idx}-{it}.npz',iteration=it,anchor=ts[idx],left=(ts[idx-1]+ts[idx])/2,right=(ts[min(idx+1,len(ts)-1)]+ts[idx])/2,
                    coeff=coeff,centers=[p.center for p in b],normals=[p.e for p in b],tangents=[p.v for p in b],radii=[p.rad for p in b],
                    strain_center=[p.center for p in s],strain_axis=[p.e for p in s],strain_radius=[p.rad for p in s],strain_steps=[p.steps for p in s],op_json=json.dumps(op))
                frames=nextF;hard=(H['X'],H['N']);last=vals;accepted.append(rate);taken=True;break
            if not taken:break
        for k,(d,F) in enumerate(zip(data,frames)):
            np.savez_compressed(out/f'joined-physical-{idx}-{k}.npz',x=d['x'],u=d['u'],W=physical.base.prev.base.base.jets(F),reference_G=refs[k])
        np.savez_compressed(out/f'joined-hard-{idx}.npz',X=hard[0],N=hard[1])
        emit('physical_return',time_index=idx,accepted=accepted,measures=last.tolist())
    files=[]
    for p in sorted(out.glob('joined-spindle-real-shape-*.npz')):
        with p.open('rb') as h:files.append(dict(name=p.name,bytes=p.stat().st_size,sha256=hashlib.file_digest(h,'sha256').hexdigest()))
    (out/'retained-physical-definitions.json').write_text(json.dumps(files));emit('complete',accepted_fields=files)
if __name__=='__main__':main()
