"""Apply a third physical shape layer to the two changed, continuously re-routed endpoints."""
import json
import sys
from itertools import combinations
from pathlib import Path

import numpy as np
from scipy.optimize import linprog
from scipy.spatial import cKDTree
import r940_repair_the_changed_three_marked_spheres_and_relax_the_actual_material_nodes_of_every_competing_intrinsic_path as routes

fit=routes.two
bank=fit.bank
mover=fit.mover


def tr(a):
    return a.transpose(0,2,1)


def parallel_layer(old,field,coeff,sq):
    x,n,area,T,S=old
    y,J,N,den=field.raw(coeff,n)
    JT=J@T;g=tr(JT)@JT
    weight=(N@coeff.T)*field.value;delta=field.delta@T
    h=np.einsum('nk,nki,nkj->nij',weight,delta,delta,optimize=True)/field.sigma**4
    h-=weight.sum(axis=1)[:,None,None]*np.eye(2)/field.sigma**2
    b=S/den[:,None,None]-h
    DN=JT@np.linalg.solve(g,b)
    scale,q=sq
    tangent=scale*(JT+q*DN);metric=tr(tangent)@tangent
    B=tr(tangent)@DN
    C=np.linalg.inv(np.linalg.cholesky(metric))
    new_area=area*np.sqrt(np.linalg.det(metric))
    new_S=C@((B+tr(B))/2)@tr(C)
    return scale*(y+q*N),N,new_area,tangent@tr(C),new_S


class Parent:
    def __init__(self,model,first,last,scales):
        self.model=model;self.first=first;self.second=last
        c=last['coeff'];split=int(last['split'])
        self.c0=np.zeros_like(c);self.c1=np.zeros_like(c)
        self.c0[:split]=c[:split]*scales[0];self.c1[split:]=c[split:]*scales[1]
        self.center=last['centers'];self.width=float(last['width'])
        self.cached={}

    def normalizations(self,t,order):
        key=(float(t),order)
        if key in self.cached:return self.cached[key]
        d,w=bank.old.lat.loop.joint.quad(order)
        sq0=fit.prior_normalization(self.model,self.first,t,d,w)
        old=fit.prior_sample(self.model,self.first,t,d,w,sq0)
        F=mover.WorldFields(old[0],self.center,self.width)
        target=old[2].sum(),old[2]@np.trace(old[4],axis1=1,axis2=2)/2
        c=(1-t)*self.c0+t*self.c1
        sq1=mover.normalize_steiner(F.geometry(c,old),target)[:2]
        value=(sq0,sq1)
        self.cached[key]=value
        return value

    def sample(self,t,d,w,sq):
        old=fit.prior_sample(self.model,self.first,t,d,w,sq[0])
        F=mover.WorldFields(old[0],self.center,self.width)
        return parallel_layer(old,F,(1-t)*self.c0+t*self.c1,sq[1])

    def points(self,t,d,sq):
        old,n=fit.prior_points(self.model,self.first,t,d,sq[0])
        F=mover.WorldFields(old,self.center,self.width)
        y,_,N,_=F.raw((1-t)*self.c0+t*self.c1,n)
        return sq[1][0]*(y+sq[1][1]*N),N


def shape_response(sample,kern,c,targets):
    y,N,A,eig=kern.geometry(c,sample)
    s,q,*_=mover.normalize_steiner((y,N,A,eig),targets)
    k=eig/(s*(1+q*eig));support=s*(np.sum(y*N,axis=1)+q)
    return k,support,(s,q)


def material_price(old,field,c,sq):
    x,n=old
    y,_,N,_=field.raw(c,n)
    return sq[0]*(y+sq[1]*N),N


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True)
    get=lambda name:np.load(next(root.rglob(name)))
    first=get('physical-shortcut-and-chord-correction.npz')
    second=get('physical-corrections-of-both-ends-and-recomputed-initial-diameter.npz')
    route=get('two-physically-scaled-endpoints-and-all-six-relaxed-intrinsic-paths.npz')
    model=bank.old.Actual(root,cfg);parent=Parent(model,first,second,route['scales'])
    times=np.linspace(0,1,cfg['work_times']);d,w=bank.old.lat.loop.joint.quad(cfg['work_order'])
    r=float(route['diameter'])/10;marks=second['marks'].reshape(2,3,3);weights=second['weights']
    sample=[];target=[];hits=[]
    for it,t in enumerate(times):
        sq=parent.normalizations(t,cfg['normalization_order'])
        S=parent.sample(t,d,w,sq);sample.append(S)
        target.append((S[2].sum(),S[2]@np.trace(S[4],axis1=1,axis2=2)/2))
        vals=np.linalg.eigvalsh(S[4])*r
        for side in (0,1):
            signed=vals[:,side]*(2*side-1)
            for j in np.argsort(-signed)[:cfg['contacts_per_time']]:
                hits.append((float(signed[j]),it,int(j),side))
    selected=[]
    for value,it,j,side in sorted(hits,reverse=True):
        n=sample[it][1][j];x=sample[it][0][j];tt=times[it]
        if any(abs(tt-z[0])<cfg['time_separation'] and np.linalg.norm(x-z[1])<cfg['spatial_separation'] for z in selected):
            continue
        selected.append((tt,x,n,side,value))
        if len(selected)==cfg['fields']:break
    center=np.asarray([x[1] for x in selected]);direction=np.asarray([x[2] for x in selected])
    knots=np.asarray([x[0] for x in selected]);width=cfg['width'];tw=cfg['time_width']
    print('GENUINE CONTACT WORLD FIELDS',[(z[0],z[1].tolist(),z[3],z[4]) for z in selected],flush=True)
    def physical_coeff(t,h):
        return direction*(h*np.exp(-.5*((t-knots)/tw)**2))[:,None]
    field=[mover.WorldFields(S[0],center,width) for S in sample]
    # Store all six previously relaxed paths, including their actual three labels at each endpoint.
    nodes=[];paths=[]
    for i in range(2):
        dirs=[marks[i]]+[route['path_'+str(i)+'_'+str(e)] for e in range(3)]
        counts=[len(a) for a in dirs];u=np.concatenate(dirs);nodes.append(u)
        paths.append([np.arange(sum(counts[:k+1]),sum(counts[:k+2])) for k in range(3)])
    clouds=[parent.points(float(i),nodes[i],parent.normalizations(float(i),cfg['normalization_order'])) for i in range(2)]
    endfields=[mover.WorldFields(z[0],center,width) for z in clouds]
    fine=bank.old.lat.loop.joint.sphere(cfg['diameter_level'])[0]
    initcloud=parent.points(0.,fine,parent.normalizations(0.,cfg['normalization_order']))
    allfirst=mover.WorldFields(initcloud[0],center,width)
    def assess(h):
        curves=[];support=[];scales=[]
        for t,S,Q,F in zip(times,sample,target,field):
            v,P,sq=shape_response(S,F,physical_coeff(t,h),Q)
            curves.append(v);support.append(P);scales.append(sq)
        x,_=material_price(initcloud,allfirst,physical_coeff(0.,h),scales[0]);a,b=fit.farthest(x)
        D=np.linalg.norm(x[a]-x[b]);rr=D/10
        hull=[];ends=[]
        for i in range(2):
            xx,NN=material_price(clouds[i],endfields[i],physical_coeff(float(i),h),scales[0 if i==0 else -1])
            lo,up=fit.lower_upper(xx,NN,[0,1,2],rr,paths[i]);hull.append((lo,up));ends.append(xx[:3])
        amp=fit.procrustes(*ends,weights)
        good=np.r_[amp.min()-.3*D,fit.stretch*hull[1][1]-hull[0][0],fit.stretch*hull[0][1]-hull[1][0]]
        return np.abs(np.asarray(curves)).reshape(-1)*rr,np.asarray(support).reshape(-1)-rr,good,D,amp,scales
    h=np.zeros(len(center));orig=assess(h);cur=orig;history=[]
    for it in range(cfg['steps']):
        hi=np.argsort(-cur[0])[:cfg['active']];low=np.argsort(cur[1])[:12]
        raw=np.r_[cur[0][hi],-cur[1][low],-cur[2]]
        J=[]
        for j in range(len(h)):
            e=np.zeros_like(h);e[j]=cfg['difference']
            q=assess(h+e);v=np.r_[q[0][hi],-q[1][low],-q[2]]
            J.append((v-raw)/cfg['difference'])
        J=np.array(J).T
        K=len(hi);M=np.column_stack([J,np.r_[-np.ones(K),np.zeros(len(raw)-K)]])
        rhs=np.r_[np.zeros(K),-.04*np.ones(len(low)),-cfg['slack']*np.ones(len(cur[2]))]-raw
        lp=linprog(np.r_[np.zeros(len(h)),1],A_ub=M,b_ub=rhs,
                   bounds=[(max(-cfg['trust'],-cfg['total']-v),min(cfg['trust'],cfg['total']-v)) for v in h]+[(0,None)],method='highs')
        if not lp.success:
            print('INFEASIBLE FOCAL AND MARKED LINEARIZATION',lp.message,flush=True);break
        best=None
        for a in [1,.5,.25,.125,.0625]:
            z=h+a*lp.x[:-1];q=assess(z)
            if min(q[2])<cfg['slack'] or min(q[1])<.04:continue
            if q[0].max()<cur[0].max()-1e-6 and (best is None or q[0].max()<best[0]):best=(q[0].max(),z,q,a)
        if best is None:break
        _,h,cur,step=best;history.append([it,step,cur[0].max(),cur[1].min(),cur[2].min(),cur[3],cur[4].min()])
        print('ACTUAL FOCAL REPAIR',history[-1],flush=True)
        if cur[0].max()<cfg['goal']:break
    # independent time, angular and integration meshes for the complete new movie
    av,aw=bank.old.lat.loop.joint.quad(cfg['audit_order'])
    tt=np.linspace(0,1,cfg['audit_times']);profile=[];wb=[];diam=0.;hold=[]
    for k,t in enumerate(tt):
        ns=parent.normalizations(t,cfg['audit_order']);S=parent.sample(t,av,aw,ns)
        M=(S[2].sum(),S[2]@np.trace(S[4],axis1=1,axis2=2)/2)
        cc=physical_coeff(t,h);K,Q,sq=shape_response(S,mover.WorldFields(S[0],center,width),cc,M)
        if t==0 or t==1:
            i=int(t);dots=np.vstack([nodes[i],fine]);PC=parent.points(t,dots,ns)
            x,N=material_price(PC,mover.WorldFields(PC[0],center,width),cc,sq)
            ia,ib=fit.farthest(x)
            if i==0:diam=np.linalg.norm(x[ia]-x[ib]);r=diam/10
            lo,up=fit.lower_upper(x,N,[0,1,2],r,paths[i])
            # Admit every available fresh graph shortcut as well, preserving valid prior chains.
            pg=fit.path_graph(x,[0,1,2],r);_,gu=fit.lower_upper(x,N,[0,1,2],r,pg)
            hold.append((lo,np.minimum(up,gu),x[:3]))
        profile.append([t,K.min()*r,K.max()*r,Q.min()-r,*sq,*ns[0],*ns[1]])
        wb.append([av[np.unravel_index(np.argmax(abs(K)),K.shape)[0]].tolist(),float(r*np.max(abs(K)))])
    amp=fit.procrustes(hold[0][2],hold[1][2],weights)
    gaps=np.r_[amp.min()-.3*diam,fit.stretch*hold[1][1]-hold[0][0],fit.stretch*hold[0][1]-hold[1][0]]
    prof=np.asarray(profile)
    print('INDEPENDENT NEW FOCAL REPAIR TRUE ENDS AND SIX ROUTES',len(history),diam,amp,gaps,
          'signed focal extrema support',prof[:,1].min(),prof[:,2].max(),prof[:,3].min(),flush=True)
    np.savez_compressed(out/'time-local-focal-repair-on-the-two-changed-three-mark-endpoints.npz',
                       scalars=h,centers=center,directions=direction,time_centers=knots,width=width,time_width=tw,
                       history=np.asarray(history),profiles=prof,peak_rays=np.array([q[0] for q in wb]),gaps=gaps,
                       diameter=diam,amplitudes=amp,field_scales=route['scales'],marks=marks,weights=weights)
if __name__=='__main__':main()
