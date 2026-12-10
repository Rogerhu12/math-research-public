"""Move the entire attained cap by its actual waist frame, contracting the saved support bias to the terminal curve."""
from pathlib import Path
import json
import sys
import numpy as np
from scipy.optimize import linprog
from r940_correct_a_whole_active_curvature_latitude_and_its_material_metric_on_the_saved_second_biased_macro_cap_segment import (
    Model as Prior, mesh, mask, report, R, price, scan, deriv, inverse_frame, signed_support_window)
from r940_advance_the_attained_nonuniform_macro_waist_with_its_true_support_bias_and_local_world_hessians import (
    cap_slice, support_modes, raw, normalized, time_profile, NewGuard)
from r940_transport_the_macro_waist_at_a_depth_dependent_time_on_the_attained_full_world_with_both_actual_partial_derivatives import times,ratio
from r940_correct_a_whole_active_curvature_latitude_and_its_material_metric_on_the_saved_second_biased_macro_cap_segment import Bank as OldBank, Guard as OldGuard, local_peaks as old_peaks

def certify_saved(P,D,out):
    controls=np.array(D['controls']);times_=np.asarray(P.times)
    seen=[e['piece'] for v in D['attempts'] for e in v.get('geometry',[])+v.get('independent_finer',[])]
    seen+=P.seeds
    hotspots=[]
    for q in sorted(seen,reverse=True):
        if all(abs(q[2]-v[2])>.004 or abs(np.angle(np.exp(1j*(q[3]-v[3]))))>.055 for v in hotspots):hotspots.append(q)
        if len(hotspots)>=16:break
    B=OldBank(P,60,83,.283,hotspots)
    old_times=np.r_[P.I.end,times_];old_coeff=np.concatenate((np.zeros_like(controls[:1]),controls),axis=0)
    solved=[];previous=None;init=None;peak=P.state['peak'];reason=None
    for k,(a,b) in enumerate(zip(old_times[:-1],old_times[1:])):
        c0,c1=old_coeff[k:k+2];G=OldGuard(P,a,b,c0,c1)
        for t in np.linspace(a,b,9)[int(k>0):]:
            c=c0+(t-a)/(b-a)*(c1-c0);X,J,row,e,f=B.rates(t,c,True)
            i=int(f.argmax());hot=[float(f[i]),float(t),float(B.y[i]),float(B.u[i])]
            seeds=[hot]+hotspots[:4];crit=[old_peaks(P,G,h,t,t) for h in seeds];focus=max([max(row['focal'])]+[s[0] for s in crit])
            ordinary=max(s[0] for s in row['held_ordinary_and_opposite']);opp=min(s[1] for s in row['held_ordinary_and_opposite'])
            if ordinary>=1.000003:
                if init is None:init=scan(G,0.,B.left,B.y,B.u,G.seam(0.),True)
                z=scan(G,float(t),X,B.y,B.u,G.seam(t),True);ordinary=max(z['stable'],init['stable'])*R/(P.S.world.D/10)
            v=dict(t=float(t),q=float(P.macro(t)),g=float(row['peak']),f=float(focus),ordinary=float(ordinary),opposite=float(opp),
                   support=float(min(row['support'])),contact=max(crit),control=c.tolist())
            solved.append(v)
            if focus>=1. or ordinary>=1.000003 or opp<.999997 or min(row['support'])<=R:reason=v;break
            peak=max(peak,row['peak']);previous=(float(t),c.copy(),peak)
        if reason is not None:break
    file=dict(rows=solved,first_failure=reason,previous_time=None if previous is None else previous[0],all_previous_max=peak,contacts=hotspots)
    (out/'sharp-replay-of-the-saved-ring-prefix-on-the-newly-identified-contact.json').write_text(json.dumps(file))
    print('SAVED RING WORLD REPLAY WITH ALL REJECTED REGIONS',file['previous_time'],reason,'PRIOR LABELED END',times_[-1],flush=True)
    return previous,hotspots

class Model:
    def __init__(self,root,aux,out):
        self.prior=P=Prior(root,aux);self.S=P.S
        D=report(aux,'attained-macro-with-band-dilations-and-physical-first-second-jets.json')
        if D['parent']!=P.state:raise ValueError('wrong actual third support segment')
        P.definitions=D['sites'];P.height_center=D['center_height'];P.times=D['times'];P.controls=[np.array(a) for a in D['controls']]
        P.I._nominal=P.c
        previous,hots=certify_saved(P,D,out)
        if previous is None:self.valid=False;return
        self.anchor,self.anchor_control,self.oldpeak=previous;self.valid=True;self.macro=P.macro(self.anchor)
        self.offset=P.I.bias+(self.anchor-P.I.end)*P.c[:6];self.speed=-self.offset/(1.-self.macro)
        self.born=signed_support_window(P.I,self.anchor);self.uniform=min(self.born,.9999998*.225)
        if self.uniform<=R or abs(P.macro(P.times[-1])-D['macro'])>1e-12:raise ValueError('old radius or macro changed')
        self.seeds=hots+P.seeds+[q['piece'] for step in D['steps'] for q in step.get('independent_finer',[])]
        self.upper=.981;self.win=self.S.window[0];self.jerr=0.;self.fail=[]
    def group(self,y,u):return Group(self,np.asarray(y),np.asarray(u))

class Group:
    def __init__(self,M,y,u):
        self.M=M;self.y=y;self.u=u;P=M.prior
        old=P.make_points(y,u);self.left=old.left;self.X=old.at(M.anchor,M.anchor_control);self.wfull=old.seg.P.Q.sites.w
        self.ep=old.seg.P.parent.source.patch.ep
        a=M.anchor_control;pole_scales=np.array([1+sum(a[:3])+a[3]+a[4],1+sum(a[:3])+a[3]-a[4],1+sum(a[:3])-a[3]])
        self.pole=old.seg.pole(M.anchor-P.I.end)*pole_scales
        self.idx=np.flatnonzero(y<M.upper);ids=self.idx;self.w=[v[ids] for v in self.wfull];self.jerr=0.
        if not len(ids):return
        self.q0=np.zeros((len(ids),6));O=np.zeros((len(ids),6,3));g=self.transport(O,self.q0);A=[]
        for j in (0,1):
            E=O.copy();E[:,0,j]=1.;A.append(self.transport(E,self.q0)-g)
        B=raw(self.w,self.X[ids]);b=B-g
        a,b1=A[0][:,:,0],A[1][:,:,0];c,d=A[0][:,:,1],A[1][:,:,1]
        det=times(a,d)-times(b1,c)
        if min(det[:,0])<=0:raise ArithmeticError('inverse of real waist frame')
        v=ratio(times(d,b[:,:,0])-times(b1,b[:,:,1]),det)
        w=ratio(times(a,b[:,:,1])-times(c,b[:,:,0]),det)
        self.pre=np.stack((v,w,B[:,:,2]),axis=-1);self.raw0=B
        resolved=self.transport(self.pre,self.q0)
        self.jerr=float(abs(normalized(self.w,resolved)-self.X[ids]).max());M.jerr=max(M.jerr,self.jerr)
        if self.jerr>2e-8:raise ArithmeticError(('actual two-jet join',self.jerr))
    def transport(self,X,Q):
        return cap_slice(self.M.S.p,X,self.u[self.idx],Q,support_modes(self.M.speed),0.,macro_rate=1.,macro_start=self.M.macro,offset_modes=support_modes(self.M.offset))
    def value(self,t,outer,mix):
        dt=t-self.M.anchor;out=self.X.copy()
        if dt==0 or not len(self.idx):return out
        y=self.y[self.idx];s=self.M.win
        v=(1-mix)*time_profile(y,s,outer,0.,dt)+mix*time_profile(y,s,s+.72*(outer-s),0.,dt)
        # The actual old world is unchanged outside the clock support.
        moving=np.flatnonzero(y<outer)
        if not len(moving):return out
        f=self.transport(self.pre,v)
        out[self.idx[moving]]=normalized([a[moving] for a in self.w],f[moving])
        return out
    def directions(self,X):
        # Ambient first/second jets multiplied by functions vanishing through second order at the cylindrical rim.
        V=[];z0=self.M.prior.height_center
        for x0,x1,axis in ((.15,.54,[1,1,1]),(.2,.62,[1,1,-1]),(.17,.65,[1,-1,0]),(.34,.74,[0,0,1]),(.52,.84,[1,1,0]),(.63,.92,[1,-1,0])):
            x0=max(x0,self.M.win);f,f1,f2=mask(self.y,x0,x1);A=X.copy();A[:,0,2]-=z0
            B=f[:,None,None]*A;ii=np.flatnonzero((self.y>x0)&(self.y<x1))
            if len(ii):
                w=[u[ii] for u in self.wfull];a=raw(w,A[ii]);v=a*f[ii,None,None];v[:,1]+=f1[ii,None]*a[:,0]
                v[:,3]+=f2[ii,None]*a[:,0]+2*f1[ii,None]*a[:,1];v[:,4]+=f1[ii,None]*a[:,2];B[ii]=normalized(w,v)
            V.append(B*np.array(axis))
        return np.stack(V,axis=-1)
    def corrected(self,t,o,m,C):
        X=self.value(t,o,m)
        return X if not np.any(C) else X+self.directions(X)@C

class Bank:
    def __init__(self,M,n,m,shift,seeds):
        self.M=M;self.y,self.u=mesh(M.prior.I.old,n,m,shift,seeds)
        self.parts=[M.group(self.y[i:i+96],self.u[i:i+96]) for i in range(0,len(self.y),96)]
        self.left=np.concatenate([p.left for p in self.parts]);self.L=inverse_frame(self.left[:,1:3]);self.cache={}
        ep=self.parts[0].ep;P=M.prior;self.pole0=inverse_frame(P.I.W.I.Z.frame(0.,*P.I.W.I.P.c.params,ep))
        self.pole=self.parts[0].pole
    def full(self,t,o,m,C,balls=False):
        k=(float(t),float(o),float(m))
        if k not in self.cache:
            Y=[p.value(t,o,m) for p in self.parts]
            if len(self.cache)>9:self.cache.clear()
            self.cache[k]=np.concatenate(Y),np.concatenate([p.directions(x) for p,x in zip(self.parts,Y)])
        Y,J=self.cache[k];X=Y+J@C;v,g,f=price(np.stack((self.left,X)),R,balls)
        axes=np.asarray([[1,1,1],[1,1,-1],[1,-1,0],[0,0,1],[1,1,0],[1,-1,0]])
        E=self.pole0@(self.pole*(1+C@axes));v['peak']=max(v['peak'],float(abs(np.linalg.eigvalsh(E@E.T)-1).max()))
        return X,J,v,g,f[-1]

class Guard(NewGuard):
    def __init__(self,M,o,m,a,b,c,d):
        self.M=M;self.S=M.S;self.reg=self;self.o=o;self.mix=m;self.a=a;self.b=b;self.c=c;self.d=d
    def evaluate(self,t,y,u):
        if t==0:return self.S.patch(y,u).left
        if t<self.a-1e-12:raise ValueError('outside current affine control segment')
        z=np.clip((t-self.a)/(self.b-self.a),0.,1.);return self.M.group(y,u).corrected(t,self.o,self.mix,self.c+z*(self.d-self.c))

def solve(W,o,m,at,dt,c,d):
    rows=[];rhs=[]
    for h in (.3,.67,1.):
        X,J,v,e,f=W.full(at+h*dt,o,m,c+h*(d-c))
        ids=np.unique(np.r_[np.argsort(e)[-22:],np.argsort(f)[-30:]])
        cross=np.cross(X[:,1],X[:,2]);sign=1 if np.median((cross*X[:,0]).sum(axis=1))>0 else -1
        G,B,dG,dB,E,s,ds=deriv(X[ids],W.L[ids],h*J[ids],R,sign)
        for sg in (-1,1):
            g,U=np.linalg.eigh(sg*(G-np.eye(2)));u=U[:,:,-1];q=np.einsum('ni,nijk,nj->nk',u,sg*dG,u)
            rows.extend(np.c_[q,-np.ones(len(ids)),np.zeros(len(ids))]);rhs.extend(-g[:,-1])
            k,U=np.linalg.eigh(.9985*G+sg*R*B);u=U[:,:,0];q=np.einsum('ni,nijk,nj->nk',u,.9985*dG+sg*R*dB,u)
            rows.extend(np.c_[-q,np.zeros(len(ids)),-np.ones(len(ids))]);rhs.extend(k[:,0])
    b=[(max(-.022,-.11-x),min(.022,.11-x)) for x in d]+[(0,None),(0,None)]
    z=linprog([0.]*len(c)+[1.,14.],A_ub=rows,b_ub=rhs,bounds=b,method='highs')
    return z.x[:len(c)] if z.success else None

def inspect(M,B,o,m,at,to,c,d,seeds):
    G=Guard(M,o,m,at,to,c,d);records=[];new=[];initial=None;last=at
    for t in np.linspace(at,to,11):
        h=(t-at)/(to-at);X,_,v,e,f=B.full(t,o,m,c+h*(d-c),True)
        i=int(np.argmax(f));s=[float(f[i]),float(t),float(B.y[i]),float(B.u[i])]
        for seed in [s]+sorted(seeds,reverse=True)[:2]:
            vbest=0.;st,sy,su=float(t),float(seed[2]),float(seed[3])
            for k in range(4):
                z=.48**k;ys=np.unique(np.clip(np.r_[sy+.009*z*np.arange(-1,2),np.floor(512*sy)/512,np.ceil(512*sy)/512],0.,1-4e-7))
                us=su+.059*z*np.arange(-1,2);y,u=np.meshgrid(ys,us,indexing='ij');y=y.ravel();u=u.ravel();grp=M.group(y,u)
                for ht in np.unique(np.clip(st+z*(to-at)/14*np.arange(-1,2),at,t)):
                    beta=(ht-at)/(to-at);Y=grp.corrected(ht,o,m,c+beta*(d-c));_,_,fk=price(np.stack((grp.left,Y)),R)
                    j=int(fk[-1].argmax())
                    if fk[-1,j]>vbest:vbest,st,sy,su=float(fk[-1,j]),float(ht),float(y[j]),float(u[j])
            new.append([vbest,st,sy,su])
        recent=new[-(1+min(2,len(seeds))):]
        focus=max(max(v['focal']),max(z[0] for z in recent));ordinary=max(z[0] for z in v['held_ordinary_and_opposite'])
        opposite=min(z[1] for z in v['held_ordinary_and_opposite']);sup=min(v['support'])
        if ordinary>=1.000003:
            if initial is None:initial=scan(G,0.,B.left,B.y,B.u,G.seam(0.),True)
            fixed=scan(G,float(t),X,B.y,B.u,G.seam(t),True);ordinary=max(initial['stable'],fixed['stable'])*R/(M.S.world.D/10)
        records.append(dict(t=float(t),q=float(M.macro+t-M.anchor),g=float(v['peak']),f=float(focus),ordinary=float(ordinary),
                            opposite=float(opposite),support=float(sup),extremum=max(recent),g_site=[float(B.y[e.argmax()]),float(B.u[e.argmax()])]))
        if focus>=1 or ordinary>=1.000003 or opposite<.999997 or sup<=R:break
        last=float(t)
    return last,records,new

def main(root,aux,out):
    out.mkdir(exist_ok=True);M=Model(root,aux,out)
    if not M.valid:return
    a=M.anchor;b=M.macro;zero=np.zeros(6);seeds=sorted(M.seeds,reverse=True)[:16]
    W=Bank(M,24,37,.327,seeds[:8]);candidates=[]
    for o in (.53,.69,.82,.93,.978):
        if o<=M.win+.025:continue
        for m in (0.,.40):
            values=[]
            for q in (b+.006,b+.025,b+.09,.5,1.):
                if q<=b:continue
                X,J,v,e,k=W.full(a+q-b,o,m,zero)
                values.append([q,float(v['peak']),float(max(v['focal'])),float(min(v['support']))])
            rank=max(v[1]+15*max(0.,v[2]-.9985)+8*max(0.,R-v[3]) for v in values[:2])
            candidates.append(dict(outer=o,mix=m,rank=rank,baseline=values))
    candidates.sort(key=lambda v:v['rank']);best=candidates[0];o,m=best['outer'],best['mix']
    (out/'entire-return-to-the-unbiased-final-waist.json').write_text(json.dumps(dict(anchor=a,macro=b,bias=M.offset.tolist(),
        velocity=M.speed.tolist(),signed_radius_at_anchor=M.born,minimum_radius_all_remaining_q=M.uniform,samples=candidates,join=M.jerr)))
    print('TRUE REATTACHED FRAME, ENTIRE TERMINAL SUPPORT AND FROZEN WIDTHS',M.jerr,M.born,M.uniform,candidates,flush=True)
    at=a;c=zero.copy();gap=.018;g=M.oldpeak;steps=[];trials=[];times=[a];controls=[c.copy()]
    for it in range(15):
        to=min(at+gap,a+1-b)
        if to<=at+1e-7:break
        dt=to-at;W=Bank(M,25,39,.327,seeds[:12]);H=Bank(M,41,61,.639,seeds[:20]);F=Bank(M,53,79,.781,seeds[:23])
        def merit(B,d):
            v=[B.full(at+h*dt,o,m,c+h*(d-c))[2] for h in (.3,.67,1.)]
            return max(a['peak'] for a in v)+14*max(0.,max(max(a['focal']) for a in v)-.9985)+8*max(0.,R-min(min(a['support']) for a in v))
        choices=[c.copy()];v=c.copy()
        for j in range(4):
            u=solve(W,o,m,at,dt,c,v)
            if u is None:break
            w=min([v+u*h for h in (1.,.5,.25,.125)],key=lambda x:merit(W,x))
            if merit(W,w)>=merit(W,v)-1e-8:break
            v=w;choices.append(w.copy())
        observed=[];chosen=None
        for d in sorted(choices,key=lambda x:merit(H,x))[:3]:
            end,rows,ss=inspect(M,H,o,m,at,to,c,d,seeds);observed+=ss
            note=dict(start=at,requested=to,coeff=d.tolist(),coarse=rows);trials.append(note)
            if end<=at+1e-13:continue
            w=c+(end-at)/dt*(d-c);end2,rows2,ss2=inspect(M,F,o,m,at,end,c,w,seeds+ss);observed+=ss2;note['fine']=rows2
            if end2<=at+1e-13:continue
            v=c+(end2-at)/dt*(d-c);ng=max([g]+[r['g'] for r in rows2 if r['t']<=end2+1e-14])
            if chosen is None or (end2,-ng)>(chosen[0],-chosen[1]):chosen=end2,ng,v,note
            if end2==to:break
        seeds=sorted(seeds+observed,reverse=True)[:80]
        if chosen is None:gap*=.50
        else:
            at,g,c,which=chosen;steps.append(which);times.append(at);controls.append(c.copy())
            gap=min(.095,gap*(1.45 if at==to else .77))
        result=dict(parent_time=a,parent_macro=b,actual_parent_coeff=M.anchor_control.tolist(),initial_bias=M.offset.tolist(),support_velocity=M.speed.tolist(),outer=o,mix=m,
            times=times,coeff=[v.tolist() for v in controls],macro=b+at-a,physical_at=at,peak=g,join_error=M.jerr,steps=steps,trials=trials,
            horizon_profiles=candidates,waist_curvature_lower_over_all_remaining_q=M.uniform)
        (out/'attained-real-cap-on-the-contracted-support-waist-with-actual-frame-transport.json').write_text(json.dumps(result))
        print('ACTUAL REBASED MACRO UPDATE',it,at,b+at-a,g,gap,trials[-1].get('fine',trials[-1]['coarse'])[-1] if trials else None,flush=True)
        if gap<.00008 or at>=a+1-b-2e-12:break
    print('ACTUAL LATEST PRESERVED TWO-JET WORLD',at,b+at-a,g,len(steps),M.jerr,flush=True)
if __name__=='__main__':main(Path(sys.argv[1]),Path(sys.argv[2]),Path(sys.argv[3]))
