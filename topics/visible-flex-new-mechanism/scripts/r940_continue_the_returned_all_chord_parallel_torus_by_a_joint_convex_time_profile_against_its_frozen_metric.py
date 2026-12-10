"""Move one actual returned torus by a jointly optimized parallel and similarity profile."""
import hashlib,json
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from flint import arb,ctx

import actual_new_scalar_chord_windows as old
from selected_joint_parallel_parent import ID,ZIP
from joint_parallel_profile_fit import Slice,solve
from full_normal_chord_prices import chords
from compact_after_scale import initial_diameter_lower
from affine_conformal_rows import Periods
from physical_conormal_world import focal
from finite_cylindrical_world_cones import spectrum
from joint_period_physical_torus_step import points,unique_rows,distances,report

DEN=2**39
OUTPUT='jointly_fitted_parallel_coordinates_with_the_actual_complete_material_tensor_and_all_sampled_chords.json'
COEFF='actual_retained_joint_scale_and_normal_offset_coefficients_on_the_returned_world.npz'


class Actual:
    def __init__(self,path):
        b=json.loads((path/'bound_complete_physical_parent.json').read_text())
        prev=json.loads((path/old.OUTPUT).read_text())
        if b['run']!=ID or b['sha256']!=ZIP or prev['parent']!=old.ID:raise ArithmeticError('wrong two true scalar-window worlds')
        class Files:
            def __truediv__(self,key):
                if key=='bound_complete_physical_parent.json':
                    return SimpleNamespace(read_text=lambda:json.dumps({'run':old.ID,'sha256':old.ZIP}))
                return path/key
            def __getattr__(self,key):return getattr(path,key)
            def __fspath__(self):return str(path)
        A=old.Source(Files());self.A=A;sel=prev['selected']
        self.index=[0,4,5].index(prev['selected_original_parallel_index'])
        self.peak_budget=(max(prev['returned']['lower'],prev['returned']['upper']) if sel is not None else
                          max(prev['actual_unscaled_held'][0][:2]))
        with np.load(path/old.COEFF) as z:
            if int(z['selection'])!=(-1 if sel is None else sel) or int(z['denominator'])!=old.DEN:
                raise ArithmeticError('wrong positive-scale return')
            self.nodes=np.array([0.,1.]) if sel is None else z['knots_'+str(sel)].copy()
            self.sticks=np.array([old.DEN]*2,dtype=np.int64) if sel is None else z['ticks_'+str(sel)].copy()
        if prev['target']!=A.ref.sha or prev['retained_input']!=A.world:raise ArithmeticError('different fixed tensor')
        if sel is not None and hashlib.sha256(self.nodes.tobytes()+self.sticks.tobytes()).hexdigest()!=prev['profile_identities'][sel]:
            raise ArithmeticError('changed actual scale path')
        self.r=A.r;self.ref=A.ref;self.D=A.D;self.Dlo,self.lower_labels=initial_diameter_lower(A.raw)
        self.mark,self.image=A.bounds(self.index,self.sticks[-1])
        self.mark=list(map(arb,self.mark));self.image=arb(self.image)
        self.world=hashlib.sha256(A.world.encode()+A.bank[self.index].tobytes()+self.nodes.tobytes()+self.sticks.tobytes()).hexdigest()

    def frame(self,t,q,registered=True):
        X,T,n,N,_=self.A.raw.frame(t,q,registered)
        d,s=old.parent.profile.interpolate(t,self.A.clock,self.A.bank)[self.index]
        k=s*np.interp(t,self.nodes,self.sticks/old.DEN)
        return k*(X+d*n),k*(T+d*N),n,N

    def end_bounds(self,ticks):
        s=1+arb(int(ticks[0]))/DEN;y=abs(arb(int(ticks[1]))/DEN)
        return ([str((s*a-abs(s-1)/arb(2).sqrt()-y/self.Dlo).lower()) for a in self.mark],
                str((s*self.image-abs(s-1)*self.D-y).lower()))


def controls(t,clock,ticks):
    return np.array([np.interp(t,clock,row/DEN) for row in ticks.T])


def held(A,times,q,feet,clock,bank,need_period=False):
    H=A.ref.at(q);answer=np.zeros((len(bank),5))
    at=np.zeros((len(bank),5,3));period=np.zeros((len(bank),2))
    shape=(33,37);hq=points(shape);Ht=A.ref.period(shape)
    area0=None
    for t in times:
        _,T,_,N=A.frame(t,q)
        X,U,n,Z=A.frame(t,feet,False)
        if need_period:_,P,_,Q=A.frame(t,hq,False)
        for j,ticks in enumerate(bank):
            ds,y=controls(t,clock,ticks);s=1+ds
            B=s*T+y*N;D=s*U+y*Z
            ev=spectrum(B,H)[0];f,i=focal(B,N,limit=1);g,k=focal(D,Z,limit=1)
            vals,ii=chords(s*X+y*n,n,A.r)
            js=ev.argmax(0)
            pos=np.vstack((q[js],q[i[0]] if f[0]>=g[0] else feet[k[0]],feet[ii[:,0]]))
            v=np.r_[ev[js,np.arange(2)],A.r*np.sqrt(max(f[0],g[0])),vals[:2]]
            for z in np.flatnonzero(v>answer[j]):
                answer[j,z]=v[z];at[j,z]=[t,*pos[z]]
            if need_period:
                chart=Periods((s*P+y*Q).reshape(*shape,2,3))
                if area0 is None:area0=chart.density.mean()
                period[j]=np.maximum(period[j],[distances(chart.H[None],Ht)[0],abs(np.log(chart.density.mean()/area0))])
    return answer,at,period



def audit(A):
    from joint_parallel_singular_support import whiten,singular_support,principal
    q=points((7,9),.337);H=A.ref.at(q);logs=[]
    for t in (0.,.487,1.):
        _,T,_,N=A.frame(t,q);C,E=whiten(T,N,H)
        s=1.006;y=.0023;h=2**-18
        v,g=singular_support(C,E,s,y)
        good=v[:,1]-v[:,0]>1e-5
        if good.sum()<3:raise ArithmeticError('no simple eigenvalue for the independent derivative audit')
        def sv(s,y):return np.linalg.svd(s*C+y*E,compute_uv=False)[:,::-1]
        deriv=np.stack(((sv(s+h,y)-sv(s-h,y))/(2*h),(sv(s,y+h)-sv(s,y-h))/(2*h)),axis=-1)
        error=float(abs(deriv[good]-g[good]).max())
        gap=0.
        for ds,dy in ((.013,-.005),(-.011,.006),(.009,.004)):
            actual=sv(s+ds,y+dy);plane=v+g@np.array([ds,dy])
            gap=max(gap,float((actual[:,0]-plane[:,0]).max()),float((plane[:,1]-actual[:,1]).max()))
        k=principal(T,N)
        kk=principal(s*T+y*N,N)
        curv=float(abs(kk-k/(s-y*k)).max())
        if error>3e-6 or gap>3e-10 or curv>1e-7:
            raise ArithmeticError(('two physical coordinates, both spectral supports or true parallel focus',t,error,gap,curv))
        logs.append([t,error,gap,curv])
    return logs

def main():
    ctx.prec=192;path=Path('previous');out=Path('world');out.mkdir(exist_ok=True);A=Actual(path);derivative_checks=audit(A)
    raw=A.A.raw;old_sites=np.asarray(A.A.source,dtype=float)
    if old_sites.ndim!=2 or old_sites.shape[1]!=3:raise ArithmeticError(('expected time and two material coordinates',old_sites.shape))
    q=unique_rows(np.vstack((old_sites[:,1:],raw.qh[::6],points((41,47),.661))))
    feet=unique_rows(np.vstack((old_sites[:,1:],raw.g['BG'].x[::5],points((31,37),.493))))
    nodes=np.unique(np.r_[A.A.clock,raw.ts[::8],A.nodes[::4],old_sites[:,0],0.,1.])
    times=np.unique(np.r_[nodes,A.nodes[::2],raw.ts[::4],(np.arange(83)+.371)/83])
    H=A.ref.at(q);slices=[];period_rows=[];pstat=[]
    shape=(21,25);hq=points(shape);Href=A.ref.period(shape)
    for t in times:
        slices.append(Slice(A.frame(t,q),H,A.frame(t,feet,False),A.r))
        _,P,_,N=A.frame(t,hq,False)
        def harmonic(y):return distances(Periods((P+y*N).reshape(*shape,2,3)).H[None],Href)[0]
        e=2**-16;p=harmonic(0.);g=(harmonic(e)-harmonic(-e))/(2*e)
        pstat.append((float(t),float(p),float(g)))
    pmax=max(z[1] for z in pstat)
    terminal=float(min(a.lower()-arb('.3') for a in A.mark));image=float(A.image)
    scale=max(0.,min(.025,.42*terminal/(max(map(float,A.mark))+.708),.42*image/(float(A.D)+image)))
    distance=max(0.,min(.018,.42*terminal*float(A.Dlo),.42*image))
    ranges=[(-scale,scale),(-distance,distance)]
    zero=np.zeros((len(nodes),2),np.int64)
    options=[zero];models=[];source_budget=float(A.peak_budget)
    for goal,hold in ((source_budget-.011,False),(source_budget-.025,True),(source_budget-.043,False)):
        cuts=[(t,p-pmax,np.array([0.,g])) for t,p,g in pstat] if hold else []
        field,log=solve(times,slices,nodes,goal,ranges,period_rows=cuts)
        models.append(dict(epsilon=goal,period_support=hold,exchange=log))
        if field is None:continue
        for a in (1.,.5,.25,.125):
            options.append(np.rint(a*DEN*field).astype(np.int64))
    _,inds=np.unique(np.stack(options).reshape(len(options),-1),axis=0,return_index=True)
    bank=np.stack(options)[np.sort(inds)]
    base,wh,_=held(A,times,q,feet,nodes,bank)
    hq=unique_rows(np.vstack((q,raw.qh,wh.reshape(-1,3)[:,1:],points((51,59),.517))))
    hfeet=unique_rows(np.vstack((feet,wh.reshape(-1,3)[:,1:],raw.g['BG'].x[::4],points((43,47),.313))))
    ht=np.unique(np.r_[times,raw.ts,A.nodes,(nodes[1:]+nodes[:-1])/2,(np.arange(97)+.723)/97])
    baseline,wb,_=held(A,ht,hq,hfeet,nodes,bank[:1])
    ids=[j for j in range(1,len(bank)) if max(base[j,:2])<max(baseline[0,:2])+1e-10 and max(base[j,2:])<1.]
    vals,wa,_=(held(A,ht,hq,hfeet,nodes,bank[ids]) if ids else (np.empty((0,5)),np.empty((0,5,3)),None))
    values=np.vstack((baseline,vals));where=np.concatenate((wb,wa));tested=[0,*ids]
    marks=[A.end_bounds(v[-1]) for v in bank]
    good=[j for i,j in enumerate(tested) if j and max(values[i,:2])<max(baseline[0,:2]) and max(values[i,2:])<1.
          and min(map(arb,marks[j][0]))>arb('.3') and arb(marks[j][1])>0]
    sel=min(good,key=lambda j:max(values[tested.index(j),:2])) if good else 0
    keep=list(dict.fromkeys([0,sel]));_,_,period=held(A,times,q[:1],feet[:5],nodes,bank[keep],True)
    sha=hashlib.sha256(A.world.encode()+nodes.tobytes()+bank[sel].tobytes()).hexdigest() if sel else A.world
    data=dict(parent=ID,source=A.world,world=sha,target=A.ref.sha,initial_diameter=str(A.D),initial_diameter_lower=str(A.Dlo),
              selected=sel,objective=values[tested.index(sel)].tolist(),baseline=baseline[0].tolist(),
              selected_signed=marks[sel][0],selected_image=marks[sel][1],grid=[len(ht),len(hq),len(hfeet)],
              models=models,actual_world_differentials=derivative_checks,working=base.tolist(),independent_indices=tested,independent=values.tolist(),witnesses=where.tolist(),
              period_indices=keep,period_area=period.tolist(),terminal_scale_offset_box=ranges)
    report(out,OUTPUT,data);np.savez_compressed(out/COEFF,clock=nodes,denominator=DEN,ticks=bank,selected=sel)
    print('true jointly convex physical parallel profile',dict(selected=sel,world=sha,grid=data['grid'],baseline=data['baseline'],
              objective=data['objective'],actual_jet_audit=derivative_checks,period=period.tolist(),signed=marks[sel][0],image=marks[sel][1],models=models),flush=True)


if __name__=='__main__':main()
