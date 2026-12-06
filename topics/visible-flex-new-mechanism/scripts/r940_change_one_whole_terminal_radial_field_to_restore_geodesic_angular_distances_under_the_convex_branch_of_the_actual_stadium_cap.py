"""Change the full terminal radial field using true hard-to-hard angular paths.

All length loads use actual parameter curves through the complete return and
cap. The same scalar controls the newly imposed convex branch on the upper cap.
"""
from collections import defaultdict
from pathlib import Path
import json
import numpy as np
import cvxpy as cp
from scipy import sparse as sp
import regional
from nested import h,surf,dot,radial,RHO
import focus

class Paths:
    def __init__(self,ref,basis):
        self.ref=ref
        self.ops=basis
        self.n=len(ref.s);self.nr=len(ref.y)
        self.off=self.n*self.nr
        self.N=len(ref.table)
        J=np.zeros((self.N,2,3))
        J[:self.off]=ref.raw[...,1:3,:].reshape(-1,2,3)
        J[ref.labels==1]=ref.capjet[...,1:3,:].reshape(-1,2,3)
        tr=np.load('cap/cut-cap-0-actual-transitions.npz')
        J[ref.labels==2]=tr['jets'][:,1:3]
        frame=ref.table[:,3:9].reshape(-1,2,3)
        self.dir=np.einsum('ndj,nij->dni',J,frame)
        self.speed=np.sum(J*J,axis=2).T
        self.tr=defaultdict(list)
        for idx,alpha,s in zip(np.flatnonzero(ref.labels==2),tr['alpha'],tr['s']):
            col=round(s*self.n/surf.cap.PERIOD)%self.n
            k=np.searchsorted(ref.alpha,alpha,side='right')-1
            if 0<=k<len(ref.alpha)-1:self.tr[k,col].append((alpha,idx))
        self.weights=[];self.end=[];self.titles=[]
    def point(self,i,j):
        return i*self.n+j if i<self.nr else self.off+(i-self.nr+1)*self.n+j
    def add(self,route,shift,title):
        n=self.n;ds=surf.cap.PERIOD/n
        rt=np.array(route,copy=True);rt[:,1]=(rt[:,1]+shift)%n
        row=[defaultdict(float),defaultdict(float)]
        def segment(axis,l,ids):
            for p,q,i,j in zip(l[:-1],l[1:],ids[:-1],ids[1:]):
                row[axis][int(i)]+=(q-p)/2;row[axis][int(j)]+=(q-p)/2
        for (i,j),(k,m) in zip(rt[:-1],rt[1:]):
            if i==k:
                diff=(m-j+n//2)%n-n//2
                slots=(j+np.sign(diff)*np.arange(abs(diff)+1))%n
                segment(1,np.arange(len(slots))*ds,[self.point(i,u) for u in slots])
            elif j==m:
                for u in range(min(i,k),max(i,k)):
                    if u<self.nr-1:
                        segment(0,self.ref.y[u:u+2],[self.point(u,j),self.point(u+1,j)])
                    else:
                        a=u-self.nr+1;nodes=[(self.ref.alpha[a],self.off+a*n+j)]
                        nodes+=sorted(self.tr.get((a,j),[]))
                        nodes.append((self.ref.alpha[a+1],self.off+(a+1)*n+j))
                        segment(0,[v[0] for v in nodes],[v[1] for v in nodes])
            else:raise ValueError('a material path edge changed both coordinates')
        if rt[0,0]!=0 or rt[-1,0]!=0:raise ValueError('endpoints must be original fixed hard labels')
        hard=self.ref.hard.j
        ids=(rt[[0,-1],1]*len(hard))//n
        if np.any(ids*n!=rt[[0,-1],1]*len(hard)):raise ValueError('hard labels not exactly shared')
        x=hard[ids,0];x=x/np.linalg.norm(x,axis=1)[:,None]
        self.end.append(float(regional.gamma_distance(x[0],x[1])))
        self.weights.append(row);self.titles.append(title)
    def assemble(self):
        self.M=[]
        for d in range(2):
            rows=[];cols=[];vals=[]
            for k,row in enumerate(self.weights):
                inds=list(row[d]);rows.extend([k]*len(inds));cols.extend(inds);vals.extend(row[d].values())
            self.M.append(sp.csr_matrix((vals,(rows,cols)),shape=(len(self.weights),self.N)))
    def price(self,F,jac=False):
        cost=np.zeros(len(self.weights))
        if jac:deriv=np.zeros((len(self.weights),self.ops[0].shape[1]))
        v=2*F[:,0]
        for i in range(2):
            G=(1+regional.EPS)*self.speed[i]
            p=dot(F[:,1:3],self.dir[i])
            q=np.sqrt(np.maximum(v*G-p*p,0));safe=np.maximum(q,1.e-15)
            M=self.M[i];cost+=M@(q/v)
            if jac:
                dual=[G/(v*safe)-2*q/v**2,-p*self.dir[i,:,0]/(v*safe),-p*self.dir[i,:,1]/(v*safe)]
                for z,V in zip(dual,self.ops[:3]):
                    deriv+=(M@V.multiply(z[:,None])).toarray()
        return (np.array(self.end)-cost,-deriv) if jac else np.array(self.end)-cost

def based(ref,refj,xi,r0,seed,bd):
    mask,_=bd.lifts(xi,[],True);basis=h.Basis(xi,mask,.115,bd)
    X,Y,Z=refj.transpose(2,0,1)
    chi=h.smoother(Y,.37,1.34)
    f0=h.mul(r0,r0)/2
    fields=[h.mul(chi,f0-seed),chi,h.mul(chi,X),h.mul(chi,Y),h.mul(chi,Z)]
    for i in range(6):
        lift=np.stack([v[:,i] for v in fields],axis=1)
        basis.op[i]=sp.hstack((basis.op[i],sp.csr_matrix(lift)),format='csr')
    basis.dim+=len(fields)
    return basis

def diagnostics(F,ref,weights,r0,target,offset):
    w2=2*F[:,0]-np.sum(F[:,1:3]**2,axis=1)
    w=np.sqrt(np.maximum(w2,1.e-20))
    tr=(F[:,3]+F[:,5]-2)/2;dev=np.hypot((F[:,3]-F[:,5])/2,F[:,4])
    plus=(tr+dev)/w
    peak=(abs(tr)+dev)/w
    area=offset+weights@(w/(2*F[:,0])**1.5)-target
    cap=ref.labels>0
    return dict(support=float(min(w)),positive_cap_curvature=float(max(plus[cap])),
        virtual_curvature=float(max(peak)),area_residual=float(area)),w,plus,peak

def actual_score(rec,price):
    return max(0.,max(price))+.24*np.mean(np.maximum(price,0))+.035*max(0,rec['positive_cap_curvature'])+.025*max(0,rec['virtual_curvature']-1/RHO)+.07*abs(rec['area_residual'])

def main():
    out=Path('out');out.mkdir(exist_ok=True);ref=surf.Reference(.95)
    refj,xi,r0,_=h.reference_fields(ref,None,'reference');bd=h.Boundary(ref.raw[0],ref.hard.j)
    weights,meta=h.weights(xi,bd);target=abs(focus.solid_angle(ref.hard.j,surf.cap.PERIOD))
    rr=r0[:,0];offset=abs(focus.solid_angle(ref.raw[0],surf.cap.PERIOD))-weights@(np.sqrt(1-np.sum(r0[:,1:3]**2,axis=1))/rr**2)
    src=np.load('scalars/nested.npz');r=src['r'];seed=h.mul(r,r)/2
    b=based(ref,refj,xi,r0,seed,bd);M=b.dim
    paths=Paths(ref,b.op);n=len(ref.s)
    for name in ('original','narrow','wide','nested'):
        route=np.load('routes/'+name+'-spherical-contours-and-angular-paths.npz')['route-1']
        for s in range(0,n,12):paths.add(route,s,name+'-rot-'+str(s))
    for j in range(0,n,12):
        for sep in (n//4,7*n//16,n//2):
            side=(j+sep)%n
            paths.add([[0,j],[ref.raw.shape[0]+len(ref.alpha)-2,j],[ref.raw.shape[0]+len(ref.alpha)-2,side],[0,side]],0,'pole-'+str((j,side)))
    paths.assemble()
    coeff=np.zeros(M);reg=sp.eye(M,format='csr')*1.e-5;mass=weights/max(sum(weights),1e-8)
    for V,k in zip(b.op,(1,.15,.15,.003,.006,.003)):reg+=k*(V.T@V.multiply(mass[:,None]))
    pen=np.linalg.cholesky(reg.toarray()).T
    x,z=xi[:,0].T;bins=ref.labels*20000+np.floor((x+1.5)*13).astype(int)*65+np.floor((z+1.5)*13).astype(int)
    knots=np.argsort(bins,kind='stable');groups=np.split(knots,np.flatnonzero(np.diff(bins[knots]))+1)
    extra=set();hist=[]
    for step in range(13):
        F=seed+b.apply(coeff)
        rec,w,sign,peak=diagnostics(F,ref,weights,r0,target,offset)
        price,J=paths.price(F,True);score=actual_score(rec,price)
        rec.update(step=step,objective=score,maximum_path_excess=float(max(price)),
            number_over=int(sum(price>0)),mean_positive=float(np.mean(np.maximum(price,0))),actual_paths=len(price))
        if step==0:
            d0=np.random.default_rng(939).normal(size=M);d0/=np.linalg.norm(d0)
            dF=b.apply(d0);fd=(paths.price(F+1.e-6*dF)-paths.price(F-1.e-6*dF))/(2.e-6)
            rec['path_FD']=float(max(abs(fd-J@d0)))
            if rec['path_FD']>1.e-5:raise ValueError('actual-path first derivative failed')
        hist.append(rec)
        print('CONVEX_CAP_ANGULAR_PATH',json.dumps(rec),flush=True)
        np.savez_compressed(out/'latest-material-path-iterate.npz',r=h.root(2*F),F=F,coeff=coeff,centers=b.cen,labels=ref.labels,path_price=price)
        active=set(extra)
        for ids in groups:
            j=ids[np.argmin(w[ids])]
            if w[j]<1.16:active.add(int(j))
            j=ids[np.argmax(peak[ids])];active.add(int(j))
            if ref.labels[j]>0:active.add(int(ids[np.argmax(sign[ids])]))
        ii=np.array(sorted(active))
        dd=cp.Variable(M);t=cp.Variable(len(ii));e=cp.Variable(nonneg=True);c=cp.Variable(nonneg=True);hmax=cp.Variable(nonneg=True)
        f,p,q,xx,xz,zz=[F[ii,i]+b.op[i][ii]@dd for i in range(6)]
        tr=xx+zz-2;dv=xx-zz
        cons=[t>=RHO,cp.SOC(2*f+1,cp.vstack((2*p,2*q,2*t,2*f-1)),axis=0),cp.norm(pen@dd)<=2.4]
        for sgn in (-1,1):cons.append(cp.SOC(2*t/RHO+e+sgn*tr,cp.vstack((dv,2*xz)),axis=0))
        pos=np.flatnonzero(ref.labels[ii]>0)
        cons.append(cp.SOC(c-tr[pos],cp.vstack((dv[pos],2*xz[pos])),axis=0))
        val=price+J@dd;cons.append(val<=hmax)
        # The integrated solid angle is included as a genuine differential.
        A=2*F[:,0];fa=weights*(1/(w*A**1.5)-3*w/A**2.5)
        fp=-weights[:,None]*F[:,1:3]/(w*A**1.5)[:,None]
        wa=b.op[0].T@fa+b.op[1].T@fp[:,0]+b.op[2].T@fp[:,1]
        obj=hmax+.24*cp.sum(cp.pos(val))/len(price)+.017*c+.013*e+.07*cp.abs(rec['area_residual']+wa@dd)+.014*cp.sum_squares(pen@dd)
        prob=cp.Problem(cp.Minimize(obj),cons)
        try:prob.solve(solver='CLARABEL',max_iter=180)
        except cp.error.SolverError:prob.solve(solver='SCS',eps=1.e-5,max_iters=14000)
        if dd.value is None:break
        dF=b.apply(dd.value)
        F1=F+dF
        wp=2*F1[:,0]-np.sum(F1[:,1:3]**2,axis=1)
        zz=np.argsort(wp)[:200];extra.update(int(j) for j in zz if wp[j]<RHO**2)
        pick=None
        for a in (1.,.7,.45,.25,.14,.08,.035,.016,.008,.004,.002,.001,.0004):
            T=F+a*dF
            w2=2*T[:,0]-np.sum(T[:,1:3]**2,axis=1)
            if min(w2)<RHO**2-1.e-8:continue
            s,_,_,_=diagnostics(T,ref,weights,r0,target,offset)
            v=paths.price(T);cost=actual_score(s,v)
            if cost<score-1.e-8 and (pick is None or cost<pick[0]):pick=(cost,a)
        rec.update(accepted=0.,guard_count=len(ii),extra=len(extra))
        if pick is not None:coeff+=pick[1]*dd.value;rec['accepted']=pick[1]
        elif step>1 and hist[-2].get('accepted')==0 and hist[-2].get('extra')==len(extra):break
        (out/'path-fitting-history.json').write_text(json.dumps(hist,indent=2))
    F=seed+b.apply(coeff);rad=h.root(2*F);scores=paths.price(F)
    rec=diagnostics(F,ref,weights,r0,target,offset)[0]
    harddiff=np.max(abs(F[:n]-seed[:n]),axis=0)
    rec.update(maximum_path_excess=float(max(scores)),positive=int(sum(scores>0)),finite_paths=len(scores),hard_six_change=harddiff.tolist())
    report=dict(fit=rec,history=hist)
    np.savez_compressed(out/'full-path-adjusted-radial-field.npz',r=rad,F=F,coeff=coeff,labels=ref.labels,centers=b.cen,
        true_angular_targets=paths.end,path_names=paths.titles,angular_price=scores)
    (out/'full-results.json').write_text(json.dumps(report,indent=2))
    B0=ref.table[:,12:15];K=B0[:,0]*B0[:,2]-B0[:,1]**2
    R=regional.features(ref,rad,ref.raw,np.flatnonzero(ref.labels==0),K)
    C=regional.features(ref,rad,ref.capjet,np.flatnonzero(ref.labels==1),K)
    gate,route,prices=regional.path_graph(ref,rad,R,C,1,64)
    report['independent_all_64']=gate
    np.savez_compressed(out/'new-full-angular-grid-prices.npz',route=route,price=prices)
    print('NEW_ALL_64_ANGULAR_PATHS',json.dumps(gate),flush=True)
    shape=regional.sectors(ref,R,1)[0]
    base=regional.features(ref,r0,ref.raw,np.flatnonzero(ref.labels==0),K)
    shape-=regional.sectors(ref,base,1)[0]
    report['new_256_cell_price']=float(abs(shape).sum())
    for hard in (False,True):
        tag='actual-angular-path-0p95-'+str(int(hard))
        met=h.harmonic(ref,refj,xi,r0,rad,bd,weights,.115,hard,tag,phase=.95)
        a=np.load(out/('harmonic-world-'+tag+'.npz'));end=n*len(ref.y);Y=a['six'][end-n:end:n//4,0]
        met.update(receiver_width=float(np.ptp(Y[:,1])),receiver_diameters=[float(np.linalg.norm(Y[i]-Y[i+2])) for i in (0,1)])
        report[tag]=met
        print('REAL_ANGULAR_PATH_WORLD',json.dumps(met),flush=True)
        (out/'full-results.json').write_text(json.dumps(report,indent=2))
if __name__=='__main__':main()
