"""Vary the complete angular density while measuring the true height and normal slope of the resulting frame."""
import json
from pathlib import Path
import sys
import time
import traceback
import numpy as np
from scipy.optimize import linprog
from r938_carry_the_first_short_turn_and_vary_the_complete_longitude_by_period_preserving_angular_functions import Carry,Shear,Frame,TAU
from r938_repair_the_returning_small_core_gauss_latitude_and_register_the_actual_height_of_both_tangent_columns import (
    file_info,quad,centroid,report,inspect_ends,differential,radial_samples)


class Packed:
    def __init__(self,S,y,weights,n,shift):
        theta=TAU*(np.arange(n)+shift)/n;R=[];G=[];D=[]
        for x,co in zip(y,S.base.coefficients(y),strict=True):
            g,old,d=S.kernel(x,theta,co);G.append(g);R.append(old);D.append(d[:5])
        self.orig=np.concatenate(R,axis=1);self.G=np.repeat(np.array(G),n,axis=0)
        self.D=np.concatenate(D,axis=1);self.mass=np.repeat(weights/n,n)
        self.n=n;self.y=y;self.theta=theta
    def state(self,c):
        z,q,j,phi,v=self.orig[:5]+np.einsum('inq,q->in',self.D,c,optimize=True)
        p,ty=self.G.T
        if max(abs(z))>=1 or min(j)<=0:raise ValueError('Invalid finite angular chart')
        b=np.sqrt(1-z*z);a=b/j;d=q/(b*j)
        k=ty*j/b;h=-v*a;t=k-v*d
        cs=np.cos(phi);sn=np.sin(phi)
        curl=p*(-a*sn+d*cs-h*cs-t*sn)
        M=np.stack((a,h,d,t),axis=1).reshape((-1,2,2))/p[:,None,None]
        U,sv,V=np.linalg.svd(M,full_matrices=False)
        height=float(self.mass@(p*j*b*cs))
        im=np.imag(np.mean((p*j*b*np.exp(1j*phi)).reshape((-1,self.n)),axis=1))
        return dict(z=z,q=q,j=j,phi=phi,v=v,p=p,ty=ty,b=b,a=a,d=d,k=k,h=h,t=t,cs=cs,sn=sn,
            curl=curl,op=sv[:,0],aU=U[:,:,0],aV=V[:,0],height=height,period=float(TAU*max(abs(im))))
    def derivatives(self,R,ix):
        z,q,j,phi,v,p,ty,b,a,d,k,h,t,cs,sn=[R[n][ix,None] for n in ('z','q','j','phi','v','p','ty','b','a','d','k','h','t','cs','sn')]
        dz,dq,dj,dp,dv=self.D[:,ix,:];db=-z*dz/b
        da=db/j-a*dj/j;dd=dq/(b*j)-d*(db/b+dj/j)
        dh=-a*dv-v*da;dt=k*(dj/j-db/b)-d*dv-v*dd
        dc=p*(-sn*da+cs*dd-cs*dh-sn*dt+(-a*cs-d*sn+h*sn-t*cs)*dp)
        uu=R['aU'][ix];vv=R['aV'][ix]
        ddn=(uu[:,0,None]*(da*vv[:,0,None]+dh*vv[:,1,None])+uu[:,1,None]*(dd*vv[:,0,None]+dt*vv[:,1,None]))/p
        dzmean=p*((dj*b+j*db)*cs-j*b*sn*dp)
        return dc,ddn,dzmean


def values(R,off,goal):
    return np.array([max(abs(R['curl'])),max(R['op']),abs(off+R['height']-goal)])


def direction(G,R,off,goal,scale,trust,priority):
    n=G.D.shape[2];C=R['curl'];N=R['op'];nz=R['z'];nj=R['j'];nc=G.n
    # The global extrema and dispersed local extrema participate in both shape families.
    masks=[]
    for scores in (abs(C),N):
        sq=scores.reshape((-1,nc));rr=np.arange(len(sq),dtype=int)
        masks.append(np.unique(np.r_[np.argsort(scores)[-72:],rr*nc+np.argmax(sq,axis=1)]))
    idx=np.unique(np.concatenate(masks));dc,dn,_=G.derivatives(R,idx)
    jj=np.argsort(nj)[:52];zz=np.argsort(abs(nz))[-52:]
    rows=[];bounds=[]
    for label,(vv,jac) in enumerate(((C[idx],dc),(N[idx],dn))):
        for sign in ((-1,1) if label==0 else (1,)):
            mat=np.zeros((len(idx),n+3));mat[:,:n]=sign*jac/scale[label];mat[:,n+label]=-1.
            rows.append(mat);bounds.extend(-sign*vv/scale[label])
    Jz=np.zeros(n)
    for sl in np.array_split(np.arange(len(C)),max(1,len(C)//500)):
        Jz+=G.mass[sl]@G.derivatives(R,sl)[2]
    h=off+R['height']-goal
    for sgn in (-1,1):
        a=np.zeros((1,n+3));a[0,:n]=sgn*Jz/scale[2];a[0,n+2]=-1
        rows.append(a);bounds.append(-sgn*h/scale[2])
    for ix,sign,var,cap in ((jj,-1,2,-.04),(zz,1,0,.986),(zz,-1,0,.986)):
        a=np.zeros((len(ix),n+3));a[:,:n]=sign*G.D[var][ix]
        rows.append(a);bounds.extend(cap-sign*([nz,None,nj][var][ix]))
    v=values(R,off,goal)/scale
    low=np.r_[-trust*np.ones(n),np.zeros(3)]
    high=np.r_[trust*np.ones(n),v+.035]
    lp=linprog(np.r_[np.zeros(n),priority],A_ub=np.vstack(rows),b_ub=bounds,bounds=list(zip(low,high)),method='highs')
    return (lp.x[:n] if lp.success else None),dict(success=bool(lp.success),work_rows=len(bounds),active=len(idx),message=lp.message,
                prediction=lp.x[n:].tolist() if lp.success else [])


def main():
    cfg=json.loads(Path(sys.argv[1]).read_bytes());inp,out=map(Path,sys.argv[2:4]);out.mkdir(exist_ok=True)
    op=cfg['angular'];S=dict(status='enter',trials=[],stages=[],old_scalar_height_solves=0);start=time.perf_counter_ns()
    def save():
        S['inner_ns']=time.perf_counter_ns()-start;q=out/'partial.tmp';q.write_text(json.dumps(S,allow_nan=False)+'\n');q.replace(out/'summary.json')
    try:
        save()
        for k,rec in cfg['input_objects'].items():
            if file_info(inp/rec['name'])!=rec:raise ValueError('Changed original '+k)
        files={k:inp[v['name']] for k,v in cfg['input_objects'].items()}
        with np.load(files['parent'],allow_pickle=False) as d:
            base=Carry(Frame.load(files['frame']),*d['widths'],d['phase_windows'],int(d['order']),float(d['inner'])).carry()
        with np.load(files['rims'],allow_pickle=False) as w:
            edges=[w['independent_left'],w['independent_right']];ang=w['independent_u']
            off=w['left'][0].mean(axis=0)-w['right'][0].mean(axis=0)+np.array(json.loads(files['summary'].read_text())['pose']['pole'])
        S.update(base_frame=cfg['input_objects']['frame'],parent=cfg['input_objects']['parent'],turns=base.turn.tolist(),
            carried_first_height_coefficients=base.segments[0].zB.tolist(),second_transition_width=base.segments[1].radius)
        # First index 0 is kept as the measured shoulder continuation. Other pieces have compact controls.
        terms=[(i,a,b) for i in range(1,len(base.segments)) for a,b in op['intervals']]
        graph=Shear(base,terms,op['frequencies']);goal=op['goal_height']
        y0=radial_samples(base.F,67);y0=np.unique(np.r_[y0,base.breaks])
        def build(n,q,theta):
            y,dy=quad(base,q,[])
            x=np.sort(np.unique(np.r_[y0,y]))
            ww=np.zeros(len(x));np.add.at(ww,np.searchsorted(x,y),dy)
            return Packed(graph,x,ww,n,theta)
        work=build(op['work_angles'],op['work_order'],.121);check=build(op['check_angles'],op['check_order'],.389)
        def read(c):
            a=work.state(c);b=check.state(c)
            return a,b,np.maximum(values(a,off[2],goal),values(b,off[2],goal))
        a,b,score=read(graph.control);scale=np.maximum(score,np.array([1.,1.,.03]));initial=graph.control.copy()
        def description(q):return dict(curl=float(max(abs(q['curl']))),normal=float(max(q['op'])),height=float(q['height']+off[2]),period=q['period'])
        def snap(name,c):
            graph.control=c.copy();f=out/(name+'.npz');graph.archive(f,cfg['input_objects']['frame']['sha256']);return file_info(f)
        S.update(initial=[description(a),description(b)],carried=snap('carried-hard-density-before-new-angular-controls',initial),
            initial_rate_enclosure_estimate=graph.angular_rate_estimate(),variables=graph.n);save()
        c=initial
        for it,priority in enumerate(op['priority']):
            delta,rep=direction(work,a,off[2],goal,scale,op['trust']/(1+.1*it),priority)
            sr=dict(iteration=it,proposal=rep,trials=[]);S['stages'].append(sr);save()
            if delta is None:continue
            dp=out/('period-preserving-angle-proposal-%d.npy'%it);np.save(dp,delta);sr['direction']=file_info(dp);save()
            best=None;weights=np.array(priority);old=float(weights@(score/scale))
            for frac in op['fractions']:
                trial=c+frac*delta
                try:
                    aa,bb,v=read(trial);cost=float(weights@(v/scale));passed=bool(np.all(v<=score+.025*scale) and cost<old-1e-6)
                    row=dict(fraction=frac,objective=cost,score=v.tolist(),passed=passed)
                    if passed:
                        graph.control=trial
                        bound=graph.angular_rate_estimate();row['positive_rate_bound_estimate']=bound
                        if bound>.015 and (best is None or cost<best[0]):best=(cost,trial,aa,bb,v,frac)
                except (ValueError,ArithmeticError) as e:row=dict(fraction=frac,error=str(e))
                sr['trials'].append(row);save()
            if best is not None:
                _,c,a,b,score,sr['accepted']=best
                S['latest']=snap('selected-complete-period-preserving-gauss-frame',c)
            save()
        S['latest']=snap('selected-complete-period-preserving-gauss-frame',c)
        S['work_final']=[description(a),description(b)];S['held']=[]
        for tag,x in [('carried',initial),('selected',c)]:
            if tag=='selected' and np.array_equal(c,initial):
                S['held'].append(dict(same_as='carried'));break
            graph.control=x.copy();yy=np.unique(np.r_[y0,np.linspace(0,base.T,83),base.breaks]);u=TAU*(np.arange(op['held_angles'])+.348)/op['held_angles']
            W,stats=report(graph,yy,u)
            h=dict(tag=tag,whole=stats,end_rims=inspect_ends(graph,edges,ang),
                material_centroid=centroid(graph,off,op['final_height_order'],op['final_height_angles']).tolist(),
                finite_difference=differential(graph,base.T*(np.arange(1,18)+.323)/19,TAU*(np.arange(17)*.127+.329),1e-6))
            S['held'].append(h)
            f=out/('true-material-gauss-frame-'+tag+'.npz')
            np.savez_compressed(f,y=yy,u=u,**{k:W[k] for k in ('N','e','T','N_y','N_u','Uu','Uy','curl','div')});h['sampled']=file_info(f);save()
        S.update(status='complete_carried_angular_fields',scope='All angle controls are odd and half-turn-periodic in world Gauss longitude and have zero signed scalar moment on their branch. Positivity is measured using floating Bernstein bounds. The archived finite hard approximants have a small reflection error. All reported nonlinear counts and geometry are numerical. The complete position is a separate integration.');save()
    except BaseException as e:S.update(status='partial',error=repr(e),traceback=traceback.format_exc());save();raise
    finally:print('CARRIED_GAUSS_FRAME_RESULT',json.dumps(S,allow_nan=False),flush=True)

if __name__=='__main__':main()
