"""Give independently variable amplitudes to the recovered normal/label directions, with real geometric cuts."""
import json,sys
from pathlib import Path
import numpy as np
from scipy.optimize import linprog
import r939_couple_two_material_coordinates_to_normal_displacements_of_the_actual_capped_spindle_with_one_unchanged_induced_metric as source

five=source.five;cap=source.cap;prev=source.prev;driver=source.driver
tr=cap.transpose


def split_fields(raw,plan):
    nt,n,_=raw.shape;na=plan['angular'];nr=n//na
    angles=np.tile(np.arange(na)*2*np.pi/na,nr)
    radial=np.repeat(np.linspace(-1,1,nr),na)
    # Partition of the actual spline control values, so all new fields remain integrable and C2.
    centers=np.linspace(-1,1,5)
    rs=np.maximum(0.,1-abs(radial[None]-centers[:,None])/.5)
    labels=[];out=[]
    for k,location in enumerate(centers):
        for m in range(4):
            az=np.maximum(0.,1-np.abs(np.angle(np.exp(1j*(angles-m*np.pi/2))))/(np.pi/2))
            for lo,hi in [(0,1),(1,2),(2,5)]:
                w=np.zeros_like(raw);w[:,:,lo:hi]=raw[:,:,lo:hi]*(rs[k]*az)[None,:,None]
                if abs(w).max()>1e-14:
                    out.append(w);labels.append((k,m,lo,hi))
    modes=np.stack(out)
    if np.max(np.abs(modes.sum(axis=0)-raw))>2e-13:raise ValueError('coefficient partition')
    return modes,np.array(labels)


def features(B,coeff,ids,orders=(0,1,2,3,4,5)):
    n,field,m=coeff.shape
    return [np.asarray(B.fields[j][ids]@coeff.reshape(n,field*m)).reshape(len(ids),field,m) for j in orders]


def node_data(z,it,B,mode,plan):
    t=float(z['times'][it]);J=z['world'][it];G=z['reference'];C=tr(np.linalg.inv(np.linalg.cholesky(G)))
    coeff=np.einsum('t,mtnj->njm',five.time_coefficients(t,plan),mode)
    P=cap.tangent(J);ev=abs(np.linalg.eigvalsh(tr(P@C)@(P@C))-1)
    ids=np.unique(np.r_[np.argsort(ev[:,0])[-55:],np.argsort(ev[:,1])[-55:],
                        np.arange(0,len(P),max(1,len(P)//75))])
    v,ds,du=features(B,coeff,ids,(0,1,2))
    def direction(q,i,j):
        return (q[:,2:]+J[1,ids,:,None]*q[:,0,None]+J[2,ids,:,None]*q[:,1,None]+
                J[i,ids,:,None]*v[:,0,None]+J[j,ids,:,None]*v[:,1,None])
    D=np.stack([direction(ds,3,4),direction(du,4,5)],axis=-2).transpose(3,0,1,2)
    return (J,B,coeff,z['poles'][it],z['pole_normals'][it]),(P[ids]@C[ids],D@C[None,ids])


def nonlinear_geo(record,x,r,limit):
    J,B,co,poles,pn=record
    coef=np.einsum('njm,m->nj',co,x)[:,2:]
    fj=J+np.stack([q@coef for q in B.fields])
    k,V,P,g,n=prev.shape.principal(fj)
    ax=[];bounds=[];m=len(x)
    for side,sg in ((0,-1),(1,1)):
        ids=np.argsort(sg*k[:,side])[-10:]
        v=V[ids,:,side];Y=(P[ids]@v[:,:,None])[:,:,0]
        vv=np.stack((v[:,0]**2,2*v[:,0]*v[:,1],v[:,1]**2),axis=1)
        acc=np.einsum('kin,ik->in',fj[3:,ids],vv)
        gamma=np.linalg.solve(g[ids],tr(P[ids])@acc[:,:,None])[:,:,0]
        ds,du,ss,su,uu=features(B,co[:,2:],ids,(1,2,3,4,5))
        dv=ds*v[:,0,None,None]+du*v[:,1,None,None]
        cov=(ss*vv[:,0,None,None]+su*vv[:,1,None,None]+uu*vv[:,2,None,None]-
             ds*gamma[:,0,None,None]-du*gamma[:,1,None,None])
        grad=sg*(np.einsum('icm,ic->im',cov,n[ids])-2*k[ids,side,None]*np.einsum('icm,ic->im',dv,Y))
        ax.append(grad);bounds.append(limit-sg*k[ids,side]+grad@x)
    balls=prev.prev.elastic.balls;aug,X,N=balls.frame(fj,poles,pn)
    gap,pair=balls.pairs(X,N,r,12);i,j=pair.T
    base=X[i]-X[j]+r*(N[i]+N[j]);dist=np.linalg.norm(base,axis=1);unit=base/dist[:,None]
    def term(ids,sg):
        arr=np.zeros((len(ids),m));inside=ids<len(J[0]);ip=ids[inside]
        if len(ip):
            Z,Zs,Zu=features(B,co[:,2:],ip,(0,1,2))
            tang=np.linalg.solve(g[ip],tr(P[ip])@unit[inside,:,None])[:,:,0]
            DN=-np.einsum('imc,im->ic',Zs*tang[:,0,None,None]+Zu*tang[:,1,None,None],n[ip])
            arr[inside]=sg*np.einsum('icm,ic->im',Z,unit[inside])+r*DN
        return arr
    grad=-(term(i,1.)+term(j,-1.))
    ax.append(grad);bounds.append(dist-2*r+grad@x)
    return np.vstack(ax),np.concatenate(bounds),float(abs(k).max()),float(gap)


def solve(X,zs,modes,plan,cfg):
    nr=len(modes);records=[];metrics=[]
    for z in zs:
        B=five.outer_basis(X,z['s'],z['u'],plan);nt=len(z['times'])
        for it in np.unique(np.r_[np.arange(0,nt,cfg['frame_stride']),nt-1]):
            if z['times'][it]==.5:continue
            node,metric=node_data(z,it,B,modes,plan);records.append(node);metrics.append(metric)
    G=[];b=[];sr=[];su=[];x=np.zeros(nr);history=[];winners=[]
    # The rejected old direction is only a probe for new active constraints, never the returned iterate.
    for sample in (x.copy(),np.full(nr,.20)):
        for rec in records:
            rows,values,_,_=nonlinear_geo(rec,sample,cfg['target_reach'],cfg['bend_design'])
            G.append(rows);b.append(values)
    for turn in range(cfg['exchanges']):
        peak=0.
        for V,W in metrics:
            D=np.einsum('m,mnij->nij',x,W);Y=V+D
            H=tr(Y)@Y
            for sg,mat in ((1,H),(-1,H-tr(D)@D)):
                ev,U=np.linalg.eigh(mat);side=int(sg>0);er=sg*(ev[:,side]-1);peak=max(peak,float(er.max()))
                ids=np.argsort(er)[-9:];v=U[ids,:,side];ray=np.einsum('nij,nj->ni',(Y if sg>0 else V)[ids],v)
                row=2*sg*np.einsum('mnij,nj,ni->nm',W[:,ids],v,ray)
                sr.append(row);su.append(row@x-er[ids])
        M=np.vstack(G);R=np.vstack(sr)
        A=np.vstack((np.column_stack([M,np.zeros(len(M))]),np.column_stack([R,-np.ones(len(R))])))
        rhs=np.r_[np.concatenate(b),np.concatenate(su)]
        fit=linprog(np.r_[np.zeros(nr),1.],A_ub=A,b_ub=rhs,
                    bounds=[(-.15,.9)]*nr+[(0,None)],method='highs',options=dict(time_limit=65.))
        line=dict(iteration=turn,actual_surrogate=peak,status=fit.status,cuts=[len(M),len(R)])
        if not fit.success:history.append(line);break
        x=.80*fit.x[:-1]+.20*x
        ks=[];gs=[]
        for rec in records:
            rows,values,k,gap=nonlinear_geo(rec,x,cfg['target_reach'],cfg['bend_design'])
            ks.append(k);gs.append(gap);G.append(rows);b.append(values)
        line.update(obj=fit.fun,raw_bend=max(ks),raw_opposed=max(gs));history.append(line)
        winners.append(x.copy());print('POLARIZED_EXCHANGE',turn,json.dumps(line),flush=True)
    return winners,history


def run(cfg,out):
    prev.mod.native.fit.f.wide.setup(.048);X=cap.base.Movie.load('input/movie-0.npz')
    zz=[prev.loadz(f'part/final-six-{i}.npz') for i in range(4)]
    raw=prev.loadz('normal/proposed-quadratic.npz')['coefficients']
    plan=cfg['normal_plan'];modes,layout=split_fields(raw,plan);old=source.restore(X,cfg)
    report=dict(source=cfg['source_run'],unknowns=len(modes),accepted=None,trials=[])
    def save():(out/'summary.json').write_text(json.dumps(report,indent=2,default=lambda x:x.item())+'\n')
    save();np.savez_compressed(out/'partition-directions.npz',labels=layout,fields=modes)
    winners,report['exchange']=solve(X,zz,modes,plan,cfg);save()
    idx=[np.unique(np.r_[np.arange(0,len(z['times']),cfg['trial_stride']),len(z['times'])-1]) for z in zz[:2]]
    baseline=max(float(abs(cap.metric_info(z['world'][i],z['reference'])[0]-1).max()) for z,ii in zip(zz[:2],idx) for i in ii)
    best=baseline;keep=None;report['baseline']=best
    tests=sorted(set([len(winners)//2,len(winners)-1])) if winners else []
    for iteration in tests:
        weights=winners[iteration]
        for amp in cfg['scales']:
            d=amp*np.einsum('m,mtnj->tnj',weights,modes);gate=prev.label.guarded(d[:,:,:2],plan,X)
            if max(gate['max_radial_derivative'],gate['max_angular_derivative'])>=.85:continue
            val=[driver.read_field(old,X,z,plan,d,ii,cfg['target_reach'])[0] for z,ii in zip(zz[:2],idx)]
            e,k,gap=np.max(val,axis=0);report['trials'].append([iteration,amp,val,gate,driver.changes(d,plan)])
            if e<best-1e-7 and k<cfg['bend_accept'] and gap<2e-8:
                keep=d.copy();best=e;report['accepted']=[iteration,amp];np.savez_compressed(out/'accepted-controls.npz',coefficients=keep)
            print('SPLIT_FIELDS_TRIAL',iteration,amp,val,flush=True);save()
    report['final']=[]
    for i,z in enumerate(zz):
        if keep is not None:
            _,jets,_=driver.read_field(old,X,z,plan,keep,range(len(z['times'])),cfg['target_reach'])
            z['world']=np.stack(jets)
        block=prev.prev.field.Block(z,cfg,1)
        data=block.evaluate((z['world'],z['poles'],z['pole_normals']),.5)
        data['opposed']=float(prev.prev.all_gaps((z['world'],z['poles'],z['pole_normals']),cfg['target_reach']))
        report['final'].append(data);np.savez_compressed(out/f'final-six-{i}.npz',**z);save()
        print('SPLIT_FIELDS_FINAL',i,json.dumps(data),flush=True)


if __name__=='__main__':
    run(json.loads(Path(sys.argv[1]).read_text()),Path(sys.argv[2]))
