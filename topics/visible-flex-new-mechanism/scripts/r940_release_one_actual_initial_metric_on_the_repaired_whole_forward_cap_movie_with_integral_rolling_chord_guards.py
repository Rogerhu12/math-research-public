"""Retain one physical initial surface while jointly changing it with every later cap, using stable short chords."""
from pathlib import Path
import json
import sys
import numpy as np
from scipy import sparse
from r940_integrate_the_near_rolling_chord_once_and_reuse_its_exact_linear_world_response_in_a_common_rotated_cap_displacement import StableRolling
from r940_change_the_actual_initial_cap_and_every_time_by_spatially_integrable_common_rotated_loads_and_remeasure_the_new_induced_metric import Bank,Registered,report,spatial,rot,inverse_frame,price,diameter,score,check_identity
from r940_locate_the_actual_registered_spherical_ball_feet_and_integrate_their_second_order_normal_chord_without_position_subtraction import Patched
from r940_repair_the_real_between_grid_contacts_on_the_attained_full_world_continuation_and_keep_the_longest_repriced_prefix import World,field,time_weight

from r940_repair_the_earliest_actual_curvature_contact_in_the_saved_macro_cap_movie_and_integrate_every_suspect_short_ball_chord import Front

class Movie:
    def __init__(self,root,aux):
        self.r=Registered(root,aux);self.S=self.r.S;self.first=Patched(self.r,aux)
        self.Z=Front(root,aux)
        v=report(aux,'attained-earliest-contact-complete-cap.json')
        if v['attained'] is None:raise ValueError('no genuine chronological physical starting slice')
        self.Z.blend=v['blend'];self.Z.a=v['base_correction_start'];self.Z.original=v['base_loads']
        self.loads=v['loads'];self.end=float(v['attained'])
        self.hot=[q for row in v['details'] for q in row[4] if q[1]<=self.end+1e-14]
    def evaluate(self,t,y,u):
        if t<=self.S.extended:return self.first.value(t,y,u,True)
        return self.Z.evaluate(t,y,u,self.loads)[1]
    def poles(self,t,ep):
        if t<=self.S.extended:return self.r.pole(t,ep)
        p=self.Z.sample(np.array([.5]),np.zeros(1))
        if t<=self.Z.start:return p.parent.pole(t)
        return p.pole(t)

def split_axis(values,tol):
    # The ordinary rolling audit has an independent short-chord integral; this
    # spacing avoids creating thousands of redundant Cartesian products.
    a=[]
    for x in sorted(values):
        if not a or x-a[-1]>tol:a.append(x)
    return np.array(a)

class Work(Bank):
    def __init__(self,movie,n,m,nt):
        self.reg=movie;self.end=movie.end;self.oldD=movie.S.world.D
        hot=sorted(movie.hot,reverse=True)[:12];hq=np.asarray(hot)
        yv=split_axis(np.r_[0.,(np.arange(n)+.327)/n,np.arange(5,512,19)/512,hq[:,2],.223,1-4e-7],3e-5)
        uv=split_axis(np.r_[(np.arange(m)+.2154)*2*np.pi/m,hq[:,3],4.747820365938809],6e-5)
        y,u=np.meshgrid(yv,uv,indexing='ij');self.shape=y.shape;self.y=y.ravel();self.u=u.ravel()
        # Price the historical subpixel pair separately at its actual chart addresses.
        self.ts=np.unique(np.r_[np.linspace(0,self.end,nt),movie.r.Z.tc,.15,movie.S.T,movie.S.extended,.15975,.160194809375,movie.Z.start,self.end,hq[:,1]])
        self.ts=self.ts[self.ts<=self.end+2e-14]
        B=[[] for t in self.ts];D=[[] for k in range(6)]
        for i in range(0,len(self.y),112):
            sl=slice(i,i+112);Y=self.y[sl];U=self.u[sl];S=movie.S.patch(Y,U)
            phi,ep=spatial(S.sites,movie.S,5);self.n=ep.shape[1]-27;self.ep=ep[:,:self.n]
            for k in range(6):D[k].append(sparse.csr_matrix(phi[:,k,:self.n]))
            for j,t in enumerate(self.ts):B[j].extend(movie.evaluate(t,Y,U))
        self.base=np.asarray(B);self.D=[sparse.vstack(v,format='csr') for v in D]
        self.pole=np.stack([movie.poles(t,ep) for t in self.ts]);self.stable=StableRolling(movie,self.n)
    def rates_with_response(self,X,poles,cs,Ct,balls):
        upper=diameter(self.oldD,cs,True);r=upper/10
        rows=[];metrics=[];focal=[];L=inverse_frame(poles[0])
        for j,t in enumerate(self.ts):
            row,e,f=price(np.stack((X[0],X[j])),r,False);T=L@poles[j]
            pe=abs(np.linalg.eigvalsh(T@T.T)-1).max();i=e.argmax()
            if balls:
                if j==0:initial=self.stable.price(t,X[0],self.y,self.u,Ct[0],r)
                now=initial if j==0 else self.stable.price(t,X[j],self.y,self.u,Ct[j],r)
                row.update(held_ordinary_and_opposite=[initial[0],now[0]],raw_ordinary=[initial[1],now[1]],near=now[2])
            row.update(peak=max(float(pe),row['peak']),where=[float(self.y[i]),float(self.u[i])] if e[i]>=pe else [1.,0.],s=float(t))
            rows.append(row);metrics.append(e);focal.append(f)
        return rows,np.asarray(metrics),np.asarray(focal)
    def historical_pair(self,Ct,j,X0,r):
        # Reconstruct the old exact material labels even after the shared world fields change.
        a=np.array([[.1564928876826945,4.747820365938809]])
        b=np.array([[.15649290154788734,4.747820374398719]])
        y=np.array([(a[0,0]-.025)/self.stable.axial]);u=a[:,1]
        x=self.reg.evaluate(self.ts[j],y,u)
        S=self.reg.S.patch(y,u);phi=spatial(S.sites,self.reg.S,5)[0][:,:,:self.n]
        X=x+phi@Ct[j];N=np.cross(X[:,1],X[:,2]);N/=np.linalg.norm(N,axis=1)[:,None]
        if (X[:,0]*N).sum()<0:N*=-1
        return float(self.stable.apply(float(self.ts[j]),a,b,Ct[j],N,-1,r)[0])

def process(B,hist,balls):
    X,ep,cs=B.fields(hist);Ct=np.zeros((len(B.ts),B.n,3))
    for k,c in hist:
        for j,t in enumerate(B.ts):Ct[j]+=c@rot(t,B.end,k).T
    rows,E,F=B.rates_with_response(X,ep,cs,Ct,balls)
    return X,ep,cs,Ct,rows,E,F

def main(root,aux,out):
    out.mkdir(exist_ok=True);movie=Movie(root,aux);B=Work(movie,25,37,9)
    hist=[];trace=[];X,ep,cs,Ct,rows,E,F=process(B,hist,True)
    finite=check_identity(B,X,0);parent=score(rows)
    print('STABLE FULL FAMILY PARENT',parent,finite,flush=True)
    trust=.0018
    for i in range(16):
        kind=i%5;v0,p0,_,geom=score(rows)
        s,ok=B.linear(X,ep,cs,E,F,kind,trust,max(.000001,.82*p0)),False
        if s is None:trust=max(.00012,.75*trust);continue
        d=B.jets(s);dp=B.ep@s
        dv=np.stack([d@rot(t,B.end,kind).T for t in B.ts])
        dpp=np.stack([dp@rot(t,B.end,kind).T for t in B.ts])
        dc=np.stack([s@rot(t,B.end,kind).T for t in B.ts])
        for k in range(10):
            a=2.**-k;Y=X+a*dv;pf=ep+a*dpp;cc=cs+a*s;cd=Ct+a*dc
            rr,ee,ff=B.rates_with_response(Y,pf,cc,cd,False)
            if max(max(q['focal']) for q in rr)>max(1.,geom[0])+2e-8 or max(q['peak'] for q in rr)>p0+.00025:continue
            rr,ee,ff=B.rates_with_response(Y,pf,cc,cd,True);v,p,tip,g=score(rr)
            if (v0>0 and (v>v0-1e-8 or p>p0+.00025)) or (v0==0 and (v>0 or p>=p0-1e-7)):continue
            X,ep,cs,Ct,rows,E,F=Y,pf,cc,cd,rr,ee,ff;hist.append((kind,a*s))
            D0=diameter(B.oldD,cs,True);trace.append((i,k,D0,p,tip,g))
            np.savez_compressed(out/('common-world-step-%02d.npz'%len(hist)),kinds=[q for q,c in hist],fields=[c for q,c in hist],end=B.end,D0_upper=D0)
            print('ATTAINED NEW SHARED PHYSICAL INITIAL AND WHOLE MOVIE',trace[-1],flush=True);ok=True;break
        trust=min(.0028,1.1*trust) if ok else max(.00012,.78*trust)
    fine=Work(movie,51,69,23);held=[];best=None
    for j in range(len(hist)+1):
        X,p,C,Ct,rr,_,_=process(fine,hist[:j],True);v,g,tip,geom=score(rr);D0=diameter(fine.oldD,C,True)
        i=int(np.argmin(abs(fine.ts-.15975)));oldfoot=fine.historical_pair(Ct,i,X,D0/10)
        held.append((j,v,g,tip,geom,D0,oldfoot))
        if j and v==0 and (best is None or g<best[1]):
            best=(j,g)
            np.savez_compressed(out/'selected-world-and-its-one-actual-initial-metric.npz',kinds=[k for k,c in hist[:j]],fields=[c for k,c in hist[:j]],end=fine.end,D0_upper=D0)
    result=dict(end=fine.end,selected=best,work=trace,held=held,finite_identity_error=finite,work_parent=parent)
    (out/'stable-closed-cap-common-initial-world-response.json').write_text(json.dumps(result))
    print('INDEPENDENT STABLE COMMON ROTATED INITIAL RETURN',json.dumps(result),flush=True)
if __name__=='__main__':main(Path(sys.argv[1]),Path(sys.argv[2]),Path(sys.argv[3]))
