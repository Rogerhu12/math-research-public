"""Continue the attained whole cap with a material-dependent time and a vertical physical velocity."""
from pathlib import Path
import json
import sys
import numpy as np
from scipy.optimize import linprog
from r940_differentiate_the_complete_angular_and_depth_dependent_material_time_and_vertical_response_of_the_moving_macro_waist import AngularTime,independent_derivatives
from r940_repair_the_between_time_curvature_extremum_of_the_actual_forward_cap_with_compact_gauss_product_balanced_normal_hessians import Cycle,report,field,time_weight
from r940_correct_the_actual_extended_cap_in_both_finite_tangent_gram_cones_with_local_focal_loads_and_its_whole_area_response import price,curvature,inverse_frame

class Parent:
    def __init__(self,root,aux):
        self.c=Cycle(root,aux);self.S=self.c.Z.S;self.end=self.S.extended;self.gap=.003125
        self.data=report(aux,'actual-local-curvature-repair-of-the-registered-forward-cap.json')
        if not self.data['as_physical_parent'] or self.data['attained_end']!=self.end:
            raise ValueError('A physically admissible predecessor is required.')
        self.loads=self.data['loads']
    def value(self,site,t):
        X=site.at(t,*self.c.params)
        for h in self.loads:X+=time_weight(t,self.c.a,h['t'],h['fall'])*field(site,h)
        return X

class Sites:
    def __init__(self,P,y,u,outer):
        self.P=P;self.y=y;self.u=u
        self.patch=P.c.Z.sample(y,u);self.left=self.patch.Q.left
        self.tip=P.value(self.patch,P.end)
        self.trend=self.tip-P.value(self.patch,P.end-P.gap)
        self.inside=np.flatnonzero(y<outer)
        self.A=AngularTime(P.S,y[self.inside],u[self.inside],outer) if len(self.inside) else None
    def value(self,dt,C,carry,derivative=False):
        X=self.tip+carry*dt/self.P.gap*self.trend
        D=np.zeros((len(X),6,3,C.size)) if derivative else None
        if self.A is not None:
            a,cols=self.A.displacement(self.P.end+dt,C,carry,self.P.gap,derivative)
            X[self.inside]+=a
            if derivative:D[self.inside]=cols
        return X,D

class Grid:
    def __init__(self,P,y,u,outer):
        self.P=P;self.y=y;self.u=u;self.outer=outer
        self.blocks=[Sites(P,y[i:i+120],u[i:i+120],outer) for i in range(0,len(y),120)]
        self.left=np.concatenate([o.left for o in self.blocks])
        self.n=next(o.A.n for o in self.blocks if o.A is not None)
    def value(self,dt,C,carry):
        return np.concatenate([o.value(dt,C,carry)[0] for o in self.blocks])
    def price(self,dt,C,carry,balls=False):
        X=self.value(dt,C,carry)
        row,e,f=price(np.stack((self.left,X)),self.P.S.world.D/10,balls)
        return row,e,f[-1],X

def mesh(n,m,shift,peaks):
    y,u=np.meshgrid(np.unique(np.r_[0.,(np.arange(n)+shift)/n,np.arange(6,512,16)/512,1-3e-7]),
                      2*np.pi*(np.arange(m)+.47*shift)/m,indexing='ij')
    y=y.ravel();u=u.ravel()
    if len(peaks):
        h=np.asarray(peaks)
        y=np.r_[y,h[:,2],np.floor(512*h[:,2])/512,np.minimum(.9999997,np.ceil(512*h[:,2])/512)]
        u=np.r_[u,h[:,3],h[:,3],h[:,3]]
    return y,u

def active(x,m):
    return np.argsort(x)[-min(m,len(x)):]

def step(grid,dt,C,carry):
    constraints=[];rhs=[];nc=C.size
    for age in dt*np.array([.25,.58,.83,1.]):
        _,g,k,X=grid.price(age,C,carry)
        ids=np.unique(np.r_[active(g,20),active(k,26)])
        o=Sites(grid.P,grid.y[ids],grid.u[ids],grid.outer);_,D=o.value(age,C,carry,True)
        T=X[ids,1:3];L=inverse_frame(grid.left[ids,1:3])
        T=L@T;dT=np.einsum('nij,njkc->nikc',L,D[:,1:3])
        eig,vectors=np.linalg.eigh(T@T.swapaxes(1,2))
        for i in range(2):
            v=vectors[:,:,i];q=np.einsum('ni,nij->nj',v,T)
            grad=2*np.einsum('ni,nj,nijc->nc',v,q,dT)
            for sign in (-1,1):
                constraints.extend(np.column_stack((sign*grad,-np.ones(len(ids)),np.zeros(len(ids)))))
                rhs.extend(sign*(1-eig[:,i]))
        for j,q in enumerate(ids):
            B,b=curvature(X[q:q+1],np.eye(6)[None],grid.P.S.world.D/10)
            if len(b):
                H=B@D[j].reshape(18,nc)
                constraints.extend(np.column_stack((H,np.zeros(len(b)),-np.ones(len(b)))))
                rhs.extend(b+.008)
    bounds=[(max(-.45,-1-x),min(.45,1-x)) for x in C[0]]+[(max(-1.9,-6-x),min(1.9,6-x)) for x in C[1]]
    sol=linprog(np.r_[np.zeros(nc),1.,1.3],A_ub=np.asarray(constraints),b_ub=np.asarray(rhs),
                bounds=bounds+[(0,None),(0,None)],method='highs')
    return sol.x[:nc].reshape(C.shape) if sol.success else None

def summarize(grid,dt,C,carry,phases,balls):
    result=[];hot=[]
    for z in phases:
        row,e,k,_=grid.price(dt*z,C,carry,balls)
        j=int(k.argmax());hot.append([float(k[j]),float(grid.P.end+dt*z),float(grid.y[j]),float(grid.u[j])])
        result.append(row)
    geom=max(v[0] for v in hot)
    score=max(v['peak'] for v in result)
    if balls:
        ordmax=max(a[0] for v in result for a in v['held_ordinary_and_opposite'])
        opp=min(a[1] for v in result for a in v['held_ordinary_and_opposite'])
    else:ordmax=0.;opp=1.
    support=min(min(v['support']) for v in result)
    return dict(spectrum=float(score),focal=float(geom),ordinary=float(ordmax),opposite=float(opp),support=float(support),hot=hot)

def registered(grid,dt,C,carry,phases):
    P=grid.P;Z=P.c.Z
    y,u=mesh(23,37,.431,P.data['extrema'])
    coeff=P.c.chart_fraction*Z.coeff(P.end)
    costs=np.zeros(len(phases))
    for i in range(0,len(y),110):
        yy=y[i:i+110];uu=u[i:i+110];ch=Z.ch;old=P.S.patch(yy,uu)
        L=inverse_frame(old.disk(old.left)[1])
        z,B,g=ch.fields(yy,uu);v=B@coeff
        Y=np.maximum(yy-2*np.einsum('ni,ni->n',z,v)-np.einsum('ni,ni->n',v,v),0.)
        U=uu+np.arctan2(z[:,0]*v[:,1]-z[:,1]*v[:,0],np.einsum('ni,ni->n',z,z+v))
        o=Sites(P,Y,U,grid.outer);J=L@(np.eye(2)+g@coeff)
        for j,f in enumerate(phases):
            x=o.value(dt*f,C,carry)[0];T=J@o.patch.Q.disk(x)[1]
            costs[j]=max(costs[j],abs(np.linalg.eigvalsh(T@T.swapaxes(1,2))-1).max())
    pole0=Z.frame(0,*P.c.params,o.patch.ep);pend=Z.frame(P.end,*P.c.params,o.patch.ep)
    prev=Z.frame(P.end-P.gap,*P.c.params,o.patch.ep)
    for j,f in enumerate(phases):
        T=inverse_frame(pole0)@(np.eye(2)+Z.ch.d0@coeff)@(pend+carry*dt*f/P.gap*(pend-prev))
        costs[j]=max(costs[j],abs(np.linalg.eigvalsh(T@T.T)-1).max())
    return costs.tolist()

def search(P,outer,dt,C,carry,seed):
    val,t,y,u=seed
    for k in range(7):
        scale=.54**k
        ys=np.unique(np.clip(np.r_[y+.009*scale*np.arange(-1,2),np.floor(y*512)/512,np.ceil(y*512)/512],0,1-4e-7))
        us=(u+.06*scale*np.arange(-1,2))%(2*np.pi);Y,U=np.meshgrid(ys,us,indexing='ij')
        g=Sites(P,Y.ravel(),U.ravel(),outer)
        for time in np.unique(np.clip(t+dt*.10*scale*np.arange(-1,2),P.end,P.end+dt)):
            X=g.value(time-P.end,C,carry)[0]
            _,_,curv=price(np.stack((g.left,X)),P.S.world.D/10,False);i=int(curv[-1].argmax())
            if curv[-1,i]>val:val,t,y,u=float(curv[-1,i]),float(time),float(g.y[i]),float(g.u[i])
    return [val,t,y,u]

def main(root,aux,out):
    out.mkdir(exist_ok=True)
    P=Parent(root,aux);check=independent_derivatives(P.S)
    print('VERIFIED ANGULAR TIME AND VERTICAL PHYSICAL PARTIALS',check,flush=True)
    records=[];chosen=None
    for outer,carry in ((.76,.20),(.89,.43)):
        y,u=mesh(28,41,.37,P.data['extrema'])
        g=Grid(P,y,u,outer)
        for dt in (.012,.006,.003,.0015):
            C=np.zeros((2,g.n))
            def rank(v):return v['spectrum']+8*max(0,v['focal']-.996)
            cache=summarize(g,dt,C,carry,[.3,.58,.82,1],False)
            for j in range(4):
                d=step(g,dt,C,carry)
                if d is None:break
                rows=[]
                for alpha in (1.,.5,.25,.125):
                    x=C+alpha*d
                    r=summarize(g,dt,x,carry,[.3,.58,.82,1],False)
                    rows.append((rank(r),x,r))
                score,v,r=min(rows,key=lambda a:a[0])
                if score>=rank(cache)-1e-8:break
                C,cache=v,r
            probes={'outer':outer,'carry':carry,'dt':dt,'end':P.end+dt,'control':C.tolist(),'work':cache}
            records.append(probes);(out/'actual-angular-time-world-candidates.json').write_text(json.dumps(records))
            if cache['focal']>1.003:continue
            Y,U=mesh(52,77,.639,P.data['extrema']+cache['hot'])
            fine=Grid(P,Y,U,outer);ph=np.unique(np.r_[0.,np.linspace(.04,1.,17)])
            exam=summarize(fine,dt,C,carry,ph,True)
            seeds=sorted(exam['hot'],reverse=True)[:4]
            tests=[search(P,outer,dt,C,carry,z) for z in seeds]
            actual=max(exam['focal'],max(a[0] for a in tests))
            reg=registered(fine,dt,C,carry,ph)
            ok=actual<1 and exam['ordinary']<1.000003 and exam['opposite']>.999997 and exam['support']>=0
            probes.update(independent=exam,extrema=tests,registered=reg,geometric_gate=bool(ok))
            (out/'actual-angular-time-world-candidates.json').write_text(json.dumps(records))
            print('INDEPENDENT NEW WHOLE CAP TIME',dt,outer,carry,max(reg),actual,exam['ordinary'],exam['opposite'],ok,flush=True)
            if ok and (chosen is None or dt>records[chosen]['dt'] or (dt==records[chosen]['dt'] and max(reg)<max(records[chosen]['registered']))):
                chosen=len(records)-1
            if ok:break
        if chosen is not None and records[chosen]['dt']>=.012:break
    answer=dict(parent=P.end,initial_metric='unchanged actual 114 initial induced tensor',tests=check,
        selected=chosen,prior_unchanged=True,chart='unchanged until the actual parent end; frozen at its end afterwards')
    if chosen is not None:answer.update(attained=records[chosen]['end'],physical=records[chosen])
    (out/'actual-selected-angular-material-time-extension.json').write_text(json.dumps(answer))
    print('ANGULAR MATERIAL TIME RESULT',chosen,answer.get('attained'),flush=True)
if __name__=='__main__':main(Path(sys.argv[1]),Path(sys.argv[2]),Path(sys.argv[3]))
