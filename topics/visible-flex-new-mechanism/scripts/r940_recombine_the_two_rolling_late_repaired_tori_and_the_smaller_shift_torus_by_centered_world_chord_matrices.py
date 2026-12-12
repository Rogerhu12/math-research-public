"""Compare three real rolling movies by changing every spatial matrix of their centered time-neighbor differences."""
from fractions import Fraction as F
from pathlib import Path
import hashlib,json,os
import numpy as np
from scipy import sparse
from flint import ctx
import physical_matrix_chords as matrix
import integral_shift_physical_torus as shifts
from actual_selected_shift_controls import NEW_RUN,NEW_ZIP,NEW_REPORT,NEW_PARAMS
from recovered_two_rolling_cores import CORE_RUN,CORE_ZIP,CORE_REPORT,CORE_PARAMS
from localized_focal_scale_repairs import hashcontrol

OUT='matrix_projections_of_the_two_repaired_late_worlds_and_the_smaller_shift_world_on_the_same_static_metric.json'
PAR='selected_dynamic_three_world_matrix_projection_with_the_true_harmonic_carrier_scale.npz'
SOURCES=[('matrix',0),('shift',0),('matrix',-1),('matrix',1),('shift',-1),('shift',1)]
UNIT=matrix.UNIT;NB=matrix.NB

def gain(t,row):
    return 1+max(F(0),min(F(1),F(t)-429,433-F(t)))*(row-1)

def nearest(x,mul):
    n,b=mul.numerator,mul.denominator
    if int(np.abs(x).max())*n+b>=2**62:
        return ((x.astype(object)*n+b//2)//b).astype(np.int64)
    return (x*n+b//2)//b

def extract(path):
    with np.load(path,allow_pickle=False) as z:
        K=z['controls']
        if hashlib.sha256(K.tobytes()).hexdigest()!=str(z['world_sha256'].item()):raise ValueError('wrong donor coordinates')
        keys=('clock','reference_controls','reference_spatial_denominator','log_metric','log_metric_denominator','initial_product')
        return K,int(z['spatial_denominator']),{k:z[k] for k in keys}

class Worlds:
    def __init__(self,arrays,gains):
        self.stored=arrays;self.gains=gains;self.den=max(d for K,d in arrays.values())
        if any(self.den%d or d&(d-1) for K,d in arrays.values()):raise ValueError('different binary coordinate scales')
        KH,dh=arrays['harmonic']
        self.raw=KH.astype(np.int64)*(self.den//dh)
        if int(np.abs(self.raw).max())>=2**52:raise ArithmeticError('reference array is not exactly representable')
    def columns(self,k):
        result=[]
        for name,dt in SOURCES:
            j=max(0,min(435,k+dt));X,d=self.stored[name]
            mul=F(self.den,d)*gain(j,self.gains[name])/gain(k,self.gains['harmonic'])
            delta=nearest(X[j],mul)-self.raw[k]
            # Subtract one exactly integral spatial translation; it cannot alter the tangent field.
            result.append(delta-delta[0,0])
        return result
    def arrays(self,nodes,c):
        Y=self.raw.copy()
        for j,coef in zip(nodes,c):
            if not coef.any():continue
            n=-int(coef[0])*self.raw[j];bound=abs(int(coef[0]))*int(np.abs(self.raw[j]).max())
            for delta,Q in zip(self.columns(j),coef[1:].reshape(-1,3,3)):
                bound+=int(np.abs(delta).max())*max(sum(abs(int(v)) for v in Q[:,i]) for i in range(3))
                if bound>=2**62:raise ArithmeticError('matrix combination exceeds the safe accumulator')
                n=n+delta@Q
            Y[j]+=(n+UNIT//2)//UNIT
        if int(np.abs(Y).max())>=2**52:raise ArithmeticError('rounding changed the exact interval input')
        return Y
    def tangents(self,q,W,nodes):
        B=shifts.law.Basis(q,*shifts.law.SH,1)
        base=shifts.white_tangents(self.raw,self.den,q,W)
        diff={k:np.stack([W@B.jets(delta/self.den)[:,1:3] for delta in self.columns(k)],axis=1) for k in nodes}
        return base,diff

def first_cap(c,oscill,den,cap):
    if not c.any():return cap
    required=F(2,den)+sum(F(v,den)*sum(F(abs(int(z)),UNIT) for z in col[b]) for col,O in zip(c[1:].reshape(-1,3,3),oscill) for b,v in enumerate(O))
    ratio=required/cap
    c[0]=max(int(c[0]),-((-ratio.numerator*UNIT)//ratio.denominator))
    if not 0<=c[0]<UNIT:raise ArithmeticError('unavailable initial diameter')
    exact=cap*(1-F(int(c[0]),UNIT))+required
    upper=min(cap,F(-((-exact.numerator*10**9)//exact.denominator),10**9))
    if not exact<=upper<=cap or max(upper.numerator,upper.denominator)>=2**53:raise ArithmeticError('only exact binary64 integer cap parameters may enter the covering program')
    return upper

def sample(Y,den,qt,W,times,rho):
    B=shifts.law.Basis(qt,*shifts.law.SH,1);last=-2;a=b=None;lo=np.inf;hi=-np.inf;at=[None,None]
    for t in times:
        k=min(int(t),434);z=t-k
        if k!=last:
            a=b if k==last+1 else W@B.jets(Y[k]/den)[:,1:3]
            b=W@B.jets(Y[k+1]/den)[:,1:3];last=k
        T=((1-z)*a+z*b)*float(gain(float(t),rho))
        ev=np.linalg.eigvalsh(T@T.swapaxes(1,2));i=int(ev[:,0].argmin());j=int(ev[:,1].argmax())
        if ev[i,0]<lo:lo=float(ev[i,0]);at[0]=[float(t),qt[i].tolist()]
        if ev[j,1]>hi:hi=float(ev[j,1]);at[1]=[float(t),qt[j].tolist()]
    return dict(lower=lo,upper=hi,peak=max(1-lo,hi-1),arg=at)

def constraints(base,diff,loc,x,times,rho):
    results=[];rhs=[]
    for t in times:
        r=float(gain(float(t),rho));keys=[j for j,_ in matrix.weights(t)]
        B={k:r*base[k] for k in keys};D={k:r*diff[k] for k in keys if k in loc}
        a,b=matrix.cuts(B,D,loc,x,[t]);results.append(a);rhs.append(b)
    # Permit broad mixing of the other two movies; reserve the direct scalar coordinate for a small correction.
    A=np.zeros((2*len(loc),x.size+1))
    for i in range(len(loc)):A[2*i,i*NB]=1;A[2*i+1,i*NB]=-1
    results.append(sparse.csr_matrix(A));rhs.append(np.full(2*len(loc),.055))
    return sparse.vstack(results,format='csr'),np.concatenate(rhs)

def complete_groups(Y,den,cap,ch,rho,row,save,stop):
    cover=shifts.law.parent.cover;cover.DEN=den
    old={k for k in range(435) if k not in ch and k+1 not in ch}
    rest=sorted(set(range(435))-old);done=set(old);row['unchanged_intervals']=sorted(old);row['new_tests']=[]
    for special in (True,False):
        group=[k for k in rest if (k in (430,431))==special]
        if not group:continue
        allowed=cap/(rho if special else 1)
        if max(allowed.numerator,allowed.denominator)>=2**53:raise ArithmeticError('unrepresentable scaled cap')
        data={};rec=dict(raw_diameter_proxy=[allowed.numerator,allowed.denominator],requested=group);row['new_tests'].append(rec)
        def checkpoint():
            f=data.get('new',{});rec['certified']=f.get('certified_slabs',[]);rec['remaining']=f.get('remaining_box_counts');save()
        skip={k:0 for k in range(435) if k not in group}
        valid=shifts.movie.geometry(cover,Y,dict(D_rational=[allowed.numerator,allowed.denominator]),skip,group,stop,data,checkpoint,'three-source-'+str(row['index'])+'-'+str(int(special)))
        checkpoint()
        if not valid or set(rec['certified'])!=set(group) or rec['remaining']!=[0,0]:return False
        done.update(group)
    row['all_435_rolling_intervals']=sorted(done);save();return done==set(range(435))

def main():
    ctx.prec=200;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    core=json.loads((p/CORE_REPORT).read_text());shift=json.loads((p/NEW_REPORT).read_text())
    if not core['finished'] or not shift['finished'] or shift['selected']!=2:raise ValueError('incomplete physical donors')
    sr=shift['trials'][2]
    if sr['tube']['remaining_box_counts']!=[0,0] or set(sr['tube']['certified_slabs'])!=set(range(435)):raise ValueError('the changed shift world lacks its complete tube')
    material={};worlds={};gain_table={}
    for mode,want in (('matrix',F(4097,4096)),('harmonic',F(1025,1024)),('shift',F(1))):
        file=NEW_PARAMS if mode=='shift' else mode+'-'+CORE_PARAMS
        K,d,meta=extract(p/file)
        if mode!='shift':
            rec=core['cases'][mode]
            if not rec['all_435_slabs_complete'] or rec['unchanged_rolling_slabs']!=433 or F(*rec['selected_core_gain'])!=want or not rec['endpoints']['valid'] or hashcontrol(K)!=rec['base_control_sha256']:raise ValueError('wrong recovered late tube')
            with np.load(p/file,allow_pickle=False) as z:
                if F(int(z['gain_numerator']),int(z['gain_denominator']))!=want or not np.array_equal(z['scale_ramp'],[429,430,432,433]):raise ValueError('wrong continuous physical interpolation')
        worlds[mode]=(K,d);gain_table[mode]=want
        if material and any(not np.array_equal(material[k],meta[k]) for k in material):raise ValueError('registered comparison tensors or clocks differ')
        material=meta
    carrier=Worlds(worlds,gain_table);K=carrier.raw;den=carrier.den;rho=gain_table['harmonic']
    cap=F(*core['cases']['harmonic']['endpoints']['D_rational'])
    if cap!=F(51728501,20000000):raise ValueError('wrong first-frame diameter')
    ref=material['reference_controls'];rd=int(material['reference_spatial_denominator']);pr=material['initial_product'];ww=F(int(pr[0]),8);cc=F(int(pr[1]),int(pr[2]));log=material['log_metric'];fd=int(material['log_metric_denominator'])
    def white(q):return shifts.target(q,ref,rd,float(ww),float(cc),log,fd)
    rays=[(2*i-1,a[1]) for i,a in enumerate(shift['old_true_rays'])]+[(2*(i%2)-1,a[2]) for i,a in enumerate(sr['early_directed'])]
    important=np.vstack([shifts.EARLY,[r['q'] for _,r in rays]]);grid=shifts.law.grid
    probe=np.vstack([important,grid((37,39),.419),grid((31,33),.753)])
    B=shifts.white_tangents(K,den,probe,white(probe));scores=shifts.costs([float(gain(i,rho))*a for i,a in enumerate(B)]);del B
    nodes=shifts.active_nodes(scores,shift['old_true_rays']);loc={k:i for i,k in enumerate(nodes)};blank=np.zeros((len(nodes),NB))
    hs=probe[list(dict.fromkeys(r[2] for r in sorted(scores,reverse=True)))[:42]]
    probe=np.unique(np.vstack([probe,hs+[.0018,.0011],hs-[.0018,.0011]]),axis=0)%1
    check=np.vstack([probe,grid((71,73),.219),grid((53,59),.719),grid((43,47),.611)])
    ts=np.unique(np.r_[np.arange(0,435.01,.5),np.arange(429,433.01,.125),.9998779296875,[a['k']+a['u'] for _,a in rays]])
    S=white(check);B,J=carrier.tangents(probe,white(probe),nodes);osc=[list(map(int,np.ptp(x,axis=(0,1)))) for x in carrier.columns(0)]
    full=sample(K,den,check,S,ts,rho);alt={}
    for mode,(a,b) in worlds.items():alt[mode]=sample(a,b,check,S,ts,gain_table[mode])
    base=min(v['peak'] for v in alt.values())
    report=dict(finished=False,core_run=CORE_RUN,core_zip=CORE_ZIP,shift_run=NEW_RUN,shift_zip=NEW_ZIP,sources=SOURCES,unit=UNIT,nodes=nodes,donor_prices=alt,carrier_price=full,initial_oscillations=osc,candidates=[],selected=None)
    def save():(o/OUT).write_text(json.dumps(report))
    save();print('three separately rolling actual donors on the same grid',alt,flush=True)
    raw=json.loads((p/shifts.law.parent.OUT).read_text());cert=shifts.law.parent.certified;cert.DEN=den;shifts.law.DEN=den
    A,b=constraints(B,J,loc,blank,ts,rho);seen=set();pending=[]
    for radius in (.15,.45,1.):
        AA,bb=A,b
        for it in range(3):
            fit=matrix.solve(AA,bb,blank,radius,cap,osc,den)
            if fit is None:break
            extra=[];when=[]
            for g in (1.,.5,.25):
                c=np.rint(g*fit*UNIT).astype(np.int64);newcap=first_cap(c[0],osc,den,cap)
                if not c.any() or c.tobytes() in seen:continue
                seen.add(c.tobytes());Y=carrier.arrays(nodes,c);ep=shifts.law.endpoints(Y,raw,newcap)
                sp=sample(Y,den,check,S,ts,rho);idx=len(report['candidates']);row=dict(index=idx,trust=radius,exchange=it,gain=g,coefficients=c.tolist(),spectrum=sp,endpoint=ep)
                report['candidates'].append(row);save();print('actual cross-world matrix image',idx,float(newcap),ep['valid'],sp['peak'],flush=True)
                for t,q in sp['arg']:extra.append(q);when.append(t)
                if ep['valid'] and sp['peak']<full['peak']-1e-8:pending.append((sp['peak'],idx,c.copy(),newcap))
            a1,b1=constraints(B,J,loc,fit,ts,rho);blocks=[AA,a1];bounds=[bb,b1]
            if extra:
                q=np.unique(extra,axis=0);b0,b2=carrier.tangents(q,white(q),nodes)
                for u in (blank,fit):
                    ex,ey=constraints(b0,b2,loc,u,np.unique(when),rho);blocks.append(ex);bounds.append(ey)
            AA=sparse.vstack(blocks,format='csr');bb=np.concatenate(bounds)
    del B,J;cert.prepare();stop=int(os.environ['BOUR_SCIENCE_START'])+308*60
    for peak,idx,c,newcap in sorted(pending,key=lambda u:u[0]):
        Y=carrier.arrays(nodes,c);row=report['candidates'][idx];ch=[k for k in nodes if not np.array_equal(K[k],Y[k])];row['changed_nodes']=ch
        if not complete_groups(Y,den,newcap,ch,rho,row,save,stop):continue
        report['selected']=idx;report['beats_all_three_on_this_grid']=bool(peak<base)
        np.savez_compressed(o/PAR,controls=Y,spatial_denominator=den,nodes=nodes,coefficients=c,unit=UNIT,choice=idx,scale_ramp=[429,430,432,433],gain_numerator=rho.numerator,gain_denominator=rho.denominator,world_sha256=hashcontrol(Y),**material)
        save();break
    report['finished']=True;save();print('retained actual complete projection of the three tori',report['selected'],report.get('beats_all_three_on_this_grid'),flush=True)
if __name__=='__main__':main()
