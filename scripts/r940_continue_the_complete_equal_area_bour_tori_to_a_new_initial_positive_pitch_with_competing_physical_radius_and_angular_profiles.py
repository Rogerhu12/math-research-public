"""Continue past the earlier initial pitch. Source coefficients and all motion below it stay fixed."""
from pathlib import Path
import json
import numpy as np
from scipy.interpolate import PchipInterpolator
import physical_area as pa
import reduce_initial as prev
import scalar_graph as g
from sections import local,log_metric,signed_witness

T=2*np.pi
def smooth(x):return x**3*(10+x*(-15+6*x))
def weighted(fields,alpha):
    use=np.flatnonzero(np.asarray(alpha)!=0)
    return sum(fields[j]*alpha[j] for j in use)
def physical_sample(model,alpha,target,nu=109,bins=31,order=5,nh=137,nt=155,with_ends=False):
    q,wq=pa.profile_angles(order,bins);_,W,L,aw=pa.sleeve(model,nu,q,wq)
    s=pa.Area(W,weighted(L,alpha),aw).solve(target)
    if s is None:return None
    us=(np.arange(nh)+.37)*T/nh
    qs=np.unique(np.r_[(np.arange(nt)+.42)*T/nt-np.pi,0.,np.geomspace(.000011,.8,23),-np.geomspace(.000011,.8,23),np.linspace(.00008,.00016,7),-np.linspace(.00008,.00016,7)])
    Z,ls=pa.load_field(model,us[:,None],qs[None,:]);Z+=s*weighted(ls,alpha)
    d=prev.diameter(Z,None,None,None,False);k=float(local(Z)[2].max())
    if not with_ends:return s,d,k
    return s,d,k,us,qs,Z
def material(model,s,alpha,nu=67,nq=73):
    u,q=np.meshgrid(np.arange(nu)*T/nu,np.unique(np.r_[np.arange(nq)*T/nq-np.pi,0.,1e-6,-1e-6]),indexing='ij')
    U,Q=g.J(u,1,0),g.J(q,0,1);A,V=g.material_map(model,U,Q)
    W,ls=pa.load_field(model,A.a[0],V.a[0]);W+=s*weighted(ls,alpha)
    tu=W[...,1,:]*A.a[1][...,None]+W[...,2,:]*V.a[1][...,None]
    tq=W[...,1,:]*A.a[2][...,None]+W[...,2,:]*V.a[2][...,None]
    g1=np.stack([(tu**2).sum(-1),(tu*tq).sum(-1),(tq**2).sum(-1)],-1)
    E=g.asarray(g.hard(model,U,g.W.scale*Q),u.shape);m=abs(q)<=1.1e-6
    return W[...,0,:].reshape(-1,3)[::5],g1,max(float(abs(x[m]-E[...,j,:][m]).max()) for j,x in enumerate([W[...,0,:],tu,tq]))
def path_data(states,path,base):
    nodes=[base]+[states[i][idx] for i,idx in enumerate(path)]
    vv=np.array([o['v'] for o in nodes]);rr=PchipInterpolator(vv,[o['R'] for o in nodes]);ids=[int(o['id']) for o in nodes];eye=np.eye(4)
    def at(v):
        k=int(np.clip(np.searchsorted(vv,v,side='right')-1,0,len(vv)-2));h=smooth(np.clip((v-vv[k])/(vv[k+1]-vv[k]),0,1))
        return float(rr(v)),(1-h)*eye[ids[k]]+h*eye[ids[k+1]]
    return nodes,at
def main():
    out=Path('world');out.mkdir(exist_ok=True);root=Path('previous')
    old=json.loads((root/'true-full-area-radius-continuation.json').read_text())
    z=dict(par=prev.P,side=1);rows=old['held'];target=rows[0]['actual_area']
    r0=rows[0]['radius'];v0=rows[0]['pitch'];eye=np.eye(4)
    base=dict(v=v0,R=r0,id=0,k=rows[0]['curvature'],D=rows[0]['diameter'])
    kk=max(a['curvature'] for a in rows);end=rows[-1];endmodel=pa.build(z,end['pitch'],end['radius'],4096)
    endx,_,_=material(endmodel,end['soft_bulge'],eye[0])
    nr=10;vp=[.319,.336,.353,.370,.387,.404,.421,.438,.455,.472]
    radii=np.array([.258,.262,.266,.270,.274,r0,.280,.284,.289,.295])
    q,dq=pa.profile_angles(3,21);uu=(np.arange(87)+.25)*T/87
    qq=np.unique(np.r_[(np.arange(101)+.32)*T/101-np.pi,0.,np.linspace(.00008,.00016,5),-np.linspace(.00008,.00016,5)])
    states=[];allpaths=[];old_dp=[(kk,[],base)]
    for i,v in enumerate(vp):
        nodes=[]
        for rd in radii:
            mat=pa.build(z,v,rd,2048);_,W,L,aw=pa.sleeve(mat,61,q,dq)
            F,LL=pa.load_field(mat,uu[:,None],qq[None,:])
            for ip in range(4):
                s=pa.Area(W,L[ip],aw).solve(target)
                if s is None:continue
                X=F+s*LL[ip];D=prev.diameter(X,None,None,None,False);k=float(local(X)[2].max())
                nodes.append(dict(v=v,R=float(rd),id=ip,s=s,D=D,k=k))
        dp=[]
        for j,row in enumerate(nodes):
            pathopts=[(max(c,row['k']),abs(last['R']-row['R']),int(last['id']!=row['id']),path) for c,path,last in old_dp if abs(last['R']-row['R'])<=.011]
            if not pathopts:continue
            # First minimize the maximum actual focal value. In exact ties prefer smoother radius/profile connections.
            val,_,_,seq=min(pathopts)
            newseq=seq+[j];dp.append((val,newseq,row));allpaths.append((row['D']*val/10,val,i,newseq,row))
        states.append(nodes);old_dp=dp
        print('positive continuation new pitch',v,len(nodes),'Dmin',min(a['D'] for a in nodes),'min shape cost',min(a['D']*c/10 for c,_,a in dp),flush=True)
    choices=sorted(allpaths,key=lambda p:p[0])
    record=dict(old_target=target,base=base,states=states,ranked=[])
    def save():(out/'positive-pitch-physical-area-branch.json').write_text(json.dumps(record,indent=1))
    selected=[]
    for cost,val,ip,path,row in choices:
        if any(abs(qr['R']-row['R'])<.0049 and abs(qr['v']-row['v'])<.02 and qr['id']==row['id'] for qr in selected):continue
        selected.append(row);mod=pa.build(z,row['v'],row['R'],4096)
        ss,D,k=physical_sample(mod,eye[row['id']],target)
        xx,_,hard=material(mod,ss,eye[row['id']])
        pro=[signed_witness(xx,endx,sign)['lower'] for sign in (1,-1)];mu=min(pro)/D
        record['ranked'].append(dict(work_score=cost,held_endpoint_score=D*max(val,k)/10,marked=mu,hard=hard,path=path,endpoint=row))
        save()
        if len(selected)>=18:break
    ranked=sorted(record['ranked'],key=lambda a:(a['marked']<.3005,a['held_endpoint_score']))
    win=ranked[0];nodes,calc=path_data(states,win['path'],base);record['nodes']=nodes
    extra=np.array([n['v'] for n in nodes]);stops=sorted(set(list(extra[1:])+list((extra[1:]+extra[:-1])/2)),reverse=True)
    # Below the old first station these are exactly the saved previous physical fields; no old profile search is rerun.
    slopes=PchipInterpolator([a['pitch'] for a in rows][::-1],[a['radius'] for a in rows][::-1])
    stamps=stops+[a['pitch'] for a in rows];held=[];grams=[];marks=[]
    for i,v in enumerate(stamps):
        R,beta=calc(v) if v>v0 else (float(slopes(v)),eye[0])
        mat=pa.build(z,v,R,4096);data=physical_sample(mat,beta,target,131,35,6,171,191,True)
        ss,D,k,us,qs,W=data
        if i==0:prev.RHO=D/10
        bs=prev.balls(W);qind,wind=pa.profile_angles(8,43);_,Wi,Li,awi=pa.sleeve(mat,157,qind,wind)
        area=pa.Area(Wi,weighted(Li,beta),awi).evaluate(ss)
        X,G,hard=material(mat,ss,beta);grams.append(G)
        if i in (0,len(stamps)-1):marks.append(X)
        held.append(dict(v=v,R=R,profile=beta.tolist(),soft=ss,D=D,k=k,rk=k*prev.RHO,balls=bs,area=area,hard=hard))
        record['held']=held;save()
        if i in (0,len(stamps)-1):np.savez_compressed(out/f'whole-new-equal-area-end-{i}.npz',u=us,q=qs,W=W.astype(np.float32),pitch=v,R=R,profile=beta,soft=ss)
        print('actual extended world',i,v,prev.RHO,k*prev.RHO,min(bs),area-target,flush=True)
    pro=[signed_witness(*marks,sg) for sg in (1,-1)]
    record.update(marked=min(a['lower'] for a in pro)/held[0]['D'],signed=pro,unmarked=abs(held[-1]['D']-held[0]['D'])/2,pair_log=max(float(log_metric(a,b).max()) for i,a in enumerate(grams) for b in grams[:i]))
    save();print('new complete extended equal area',len(held),held[0]['v'],held[0]['D'],max(a['rk'] for a in held),min(min(a['balls']) for a in held),record['marked'],record['unmarked'],record['pair_log'],flush=True)
if __name__=='__main__':main()
