"""Change the matrix coefficients of the actual integer-shift torus on its retained coordinates."""
from fractions import Fraction as F
from pathlib import Path
import hashlib,json,os
import numpy as np
from flint import ctx
from scipy import sparse
from scipy.optimize import linprog
import integral_shift_physical_torus as donor
from actual_selected_shift_controls import NEW_RUN,NEW_ZIP,NEW_REPORT,NEW_PARAMS

OUT='matrix_mixing_of_translated_cartesian_chords_on_the_selected_integer_shift_torus.json'
PAR='changed_three_coordinate_matrix_chord_movie_with_its_initial_diameter_budget_and_all_knot_coefficients.npz'
SHIFTS=np.array([(1,0),(0,1),(-1,0),(0,-1),(2,1),(1,-2)],dtype=int)
UNIT=32768
NB=1+9*len(SHIFTS)

def numerators(X,coef):
    bound=abs(int(coef[0]))*int(np.abs(X).max())
    n=-int(coef[0])*X
    for step,Q in zip(SHIFTS,coef[1:].reshape(-1,3,3)):
        delta=donor.shifted(X,step)-X
        # The coordinate order is input b, output a. Reject overflows before multiplication.
        bound+=int(np.abs(delta).max())*max(sum(abs(int(e)) for e in Q[:,a]) for a in range(3))
        if bound>=2**62:raise ArithmeticError('increase the integer accumulator width')
        n=n+delta@Q
    return n

def world(K,nodes,coef):
    Y=K.copy()
    for n,c in zip(nodes,coef):
        # The nearest integer is taken on the existing spatial denominator.
        error=numerators(K[n],c)
        Y[n]+=(error+UNIT//2)//UNIT
    if int(np.abs(Y).max())>=2**52:raise ArithmeticError('the world no longer has exact binary64 controls')
    return Y

def initial_price(X,d,C,coef):
    oscill=[]
    for step in SHIFTS:
        delta=donor.shifted(X,step)-X
        oscill.append([int(v) for v in np.ptp(delta,axis=(0,1))])
    chords=coef[1:].reshape(-1,3,3)
    amount=sum(F(o,d)*sum(F(abs(int(x)),UNIT) for x in Q[b]) for O,Q in zip(oscill,chords) for b,o in enumerate(O))
    # Each component of the rounded displacement has error <= 1/(2d) on the entire material torus.
    # The two endpoint rounding errors differ by at most sqrt(3)/d <= 2/d.
    if not coef.any():return C,oscill,F(0)
    required=(amount+F(2,d))/C
    coef[0]=max(int(coef[0]),-((-required.numerator*UNIT)//required.denominator))
    if not 0<=coef[0]<UNIT:raise ArithmeticError('initial contraction exceeds the geometric allowance')
    cap=(1-F(int(coef[0]),UNIT))*C+amount+F(2,d)
    if cap>C:raise ArithmeticError('the rational initial cap increased')
    # The interval executable reads its two integer cap parameters through binary64.
    # This rounded upper cap stays below the independently known donor cap.
    cap=min(C,F(-((-cap.numerator*10**9)//cap.denominator),10**9))
    if max(cap.numerator,cap.denominator)>=2**53:raise ArithmeticError('cap parameters exceed exact binary64 integers')
    return cap,oscill,amount

def tangent_columns(K,d,q,W,nodes):
    base=donor.white_tangents(K,d,q,W)
    mats=[donor.law.Basis((q+s/np.asarray(donor.law.SH))%1,*donor.law.SH,1) for s in SHIFTS]
    dif={k:np.stack([W@B.jets(K[k]/d)[:,1:3]-base[k] for B in mats],axis=1) for k in nodes}
    return base,dif

def weights(t):
    k=min(int(t),434);z=t-k
    return [(j,h) for j,h in ((k,1-z),(k+1,z)) if h]

def tangent(base,dif,limit,coef,t):
    ends=weights(t)
    T=sum(h*base[k] for k,h in ends);Z=T.copy()
    for k,h in ends:
        if k not in limit:continue
        c=coef[limit[k]]
        Z+=h*(-c[0]*base[k]+np.einsum('nskb,sba->nka',dif[k],c[1:].reshape(-1,3,3)))
    return T,Z

def cuts(base,dif,loc,candidate,times):
    out=[];rhs=[];m=candidate.size;fixed=0.
    for t in times:
        T,Z=tangent(base,dif,loc,candidate,t)
        ends=[(k,h) for k,h in weights(t) if k in loc]
        # The lower affine matrix at the physical parent is sufficient for every direction.
        lower=T@Z.swapaxes(1,2)+Z@T.swapaxes(1,2)-T@T.swapaxes(1,2)
        upper=Z@Z.swapaxes(1,2)
        for sign,S,side in ((-1,lower,0),(1,upper,1)):
            ev,V=np.linalg.eigh(S);err=sign*(ev[:,side]-1)
            if not ends:
                fixed=max(fixed,float(err.max()));continue
            ix=np.argsort(-err)[:8];v=V[ix,:,side]
            a=np.einsum('ni,nic->nc',v,(T if sign<0 else Z)[ix])
            block=np.zeros((len(ix),m+1));block[:,-1]=-1
            for k,h in ends:
                a0=np.einsum('ni,nic->nc',v,base[k][ix])
                ds=np.einsum('ni,nsic->nsc',v,dif[k][ix])
                C=np.column_stack([-np.sum(a0*a,axis=1),(ds[:,:,:,None]*a[:,None,None,:]).reshape(len(ix),-1)])
                b=loc[k]*NB;block[:,b:b+NB]=2*sign*h*C
            out.append(sparse.csr_matrix(block));rhs.extend(-err[ix]+block[:,:-1]@candidate.ravel())
    row=np.zeros((1,m+1));row[:,-1]=-1;out.append(sparse.csr_matrix(row));rhs.append(-fixed)
    return sparse.vstack(out,format='csr'),np.asarray(rhs)

def solve(A,b,cent,trust,C,osc,d):
    # Absolute values pay the initial chord budget and select a low-amplitude solution
    # to otherwise nearly degenerate spectral equations.
    m=cent.size;I=sparse.eye(m,format='csr');Z=sparse.csr_matrix((m,1));O=sparse.csr_matrix((A.shape[0],m))
    aug=sparse.vstack([sparse.hstack([A,O]),sparse.hstack([I,Z,-I]),sparse.hstack([-I,Z,-I])],format='csr')
    first=np.zeros((1,2*m+1));first[0,0]=-float(C)
    first[0,m+2:m+NB+1]=np.repeat(np.asarray(osc).ravel()/d,3)
    aug=sparse.vstack([aug,sparse.csr_matrix(first)],format='csr')
    rhs=np.r_[b,np.zeros(2*m),0.]
    box=[(-trust,trust)]*m;box[0]=(0.,min(trust,.025))
    res=linprog(np.r_[np.zeros(m),1.,np.zeros(m)],A_ub=aug,b_ub=rhs,bounds=box+[(0,2.)]+[(0,trust)]*m,method='highs')
    if not res.success:return None
    cap=np.zeros(2*m+1);cap[m]=1.
    res2=linprog(np.r_[np.zeros(m+1),np.ones(m)],A_ub=sparse.vstack([aug,sparse.csr_matrix(cap[None,:])]),b_ub=np.r_[rhs,res.x[m]+max(1e-6,1e-4*res.x[m])],bounds=box+[(0,2.)]+[(0,trust)]*m,method='highs')
    return (res2 if res2.success else res).x[:m].reshape(cent.shape)

def exact_rays(Y,d,ref,rd,w,c,f,fd,sites):
    out=[]
    for sign,a in sites:
        val,rec=donor.exact_site(Y,d,ref,rd,w,c,f,fd,a['k'],a['u'],a['q'],a['v'])
        err=sign*(val-1);out.append([float(err.lower()),float(err.upper()),rec,sign])
    return out

def main():
    ctx.prec=210;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    hist=json.loads((p/NEW_REPORT).read_text());old=json.loads((p/donor.REPORT).read_text());j=hist['selected'];prior=hist['trials'][j]
    if j!=2 or not hist['finished'] or not prior['endpoint']['valid'] or set(prior['tube']['certified_slabs'])!=set(range(435)) or prior['tube']['remaining_box_counts']!=[0,0]:raise ValueError('the selected rolling donor is missing')
    with np.load(p/NEW_PARAMS,allow_pickle=False) as z,np.load(p/donor.PARAMETERS,allow_pickle=False) as r:
        K=z['controls'];d=int(z['spatial_denominator']);ref=z['reference_controls'];rd=int(z['reference_spatial_denominator']);f=z['log_metric'];fd=int(z['log_metric_denominator']);pr=z['initial_product']
        if int(z['choice'])!=j or hashlib.sha256(K.tobytes()).hexdigest()!=str(z['world_sha256'].item()) or not np.array_equal(K,donor.new_array(r['controls'],z['nodes'],z['coefficients'])) or any(not np.array_equal(z[a],r[a]) for a in ('clock','reference_controls','log_metric','initial_product','reference_spatial_denominator','log_metric_denominator')):raise ValueError('different stored physical array or static comparison')
        meta={a:z[a] for a in ('clock','reference_controls','spatial_denominator','reference_spatial_denominator','log_metric','log_metric_denominator','initial_product')}
    w=F(int(pr[0]),8);c=F(int(pr[1]),int(pr[2]));C=F(*prior['endpoint']['D_rational'])
    if C!=F(2586851178169,10**12):raise ValueError('different physical diameter')
    def white(q):return donor.target(q,ref,rd,float(w),float(c),f,fd)
    sites=[(2*i-1,a[1]) for i,a in enumerate(hist['old_true_rays'])]+[(2*(i%2)-1,a[2]) for i,a in enumerate(prior['early_directed'])]
    pts=np.array([s['q'] for _,s in sites])
    fulltime=np.unique(np.r_[np.arange(0,435.01,.5),[a['k']+a['u'] for _,a in sites]])
    grid=donor.law.grid
    q=np.vstack([grid((37,41),.59),grid((31,37),.367),pts,donor.EARLY])
    start=donor.white_tangents(K,d,q,white(q));scores=donor.costs(start);del start
    nodes=donor.active_nodes(scores,hist['old_true_rays']);loc={k:i for i,k in enumerate(nodes)}
    hot=q[list(dict.fromkeys(v[2] for v in sorted(scores,reverse=True)))[:40]]
    q=np.unique(np.vstack([q,hot+np.array([.0011,.0019]),hot-np.array([.0011,.0019]),hot+[.0015,-.001]]),axis=0)%1
    fine=np.vstack([pts,hot,donor.EARLY,grid((73,79),.343),grid((59,61),.765),grid((43,47),.611)])
    B=donor.law.Basis(fine,*donor.law.SH,1);W=white(fine)
    base,dif=tangent_columns(K,d,q,white(q),nodes)
    blank=np.zeros((len(nodes),NB));_,osc,_=initial_price(K[0],d,C,np.zeros(NB,dtype=np.int64))
    # Compare the auxiliary matrices to jets of the rounded world controls at an interior time.
    probe=q[np.linspace(0,len(q)-1,29,dtype=int)]
    bv,sv=tangent_columns(K,d,probe,white(probe),nodes)
    cc=np.rint(23*np.sin(.937*np.arange(blank.size))).astype(np.int64).reshape(blank.shape)
    for t in (.37,434.63):
        mix=np.zeros_like(K[0],dtype=float)
        for k,h in weights(t):
            control=K[k] if k not in loc else K[k]+(numerators(K[k],cc[loc[k]])+UNIT//2)//UNIT
            mix+=h*(control/d)
        observed=white(probe)@donor.law.Basis(probe,*donor.law.SH,1).jets(mix)[:,1:3]
        expected=tangent(bv,sv,loc,cc/UNIT,t)[1]
        tolerance=max(3.e-9,5000./d)*max(1.,np.abs(white(probe)).max())
        if np.abs(observed-expected).max()>tolerance:raise ArithmeticError('rounded physical array and matrix differential disagree')
    del bv,sv
    donor.law.DEN=d;cert=donor.law.parent.certified;cover=donor.law.parent.cover;cert.DEN=d;cover.DEN=d
    raw=json.loads((p/donor.law.parent.OUT).read_text());bp=donor.law.prices(K,B,W);br=exact_rays(K,d,ref,rd,w,c,f,fd,sites)
    price0=max(bp['peak'],max(x[1] for x in br))
    report=dict(finished=False,source=NEW_RUN,archive=NEW_ZIP,donor_choice=j,baseline=bp,baseline_rays=br,nodes=nodes,shifts=SHIFTS.tolist(),initial_oscillation=osc,candidates=[],selected=None)
    def save():(o/OUT).write_text(json.dumps(report))
    save();print('fully rolling matrix-chord donor',len(nodes),price0,flush=True)
    A,b=cuts(base,dif,loc,blank,fulltime);seen=set();pending=[]
    for trust in (.013,.038,.083):
        AA,bb=A,b;guess=blank
        for step in range(3):
            selected=solve(AA,bb,guess,trust,C,osc,d)
            if selected is None:break
            moved_points=[];moved_times=[]
            for gain in (1.,.5,.25):
                coeff=np.rint(gain*selected*UNIT).astype(np.int64)
                cap,_,paid=initial_price(K[0],d,C,coeff[0]);key=coeff.tobytes()
                if key in seen or not coeff.any():continue
                seen.add(key);Y=world(K,nodes,coeff)
                ep=donor.law.endpoints(Y,raw,cap)
                sp=donor.law.prices(Y,B,W);rays=exact_rays(Y,d,ref,rd,w,c,f,fd,sites);peak=max(sp['peak'],max(x[1] for x in rays))
                for k,z,point in sp['arg']:
                    moved_points.append(fine[point]);moved_times.append(float(k)+float(z))
                idx=len(report['candidates']);row=dict(trust=trust,cut=step,gain=gain,spectrum=sp,rays=rays,peak=peak,endpoint=ep,coefficients=coeff.tolist(),initial_chord_budget=str(paid))
                report['candidates'].append(row);save();print('actual matrix chord trial',idx,ep['valid'],float(cap),peak,flush=True)
                if ep['valid'] and peak<price0-1.e-8:pending.append((peak,idx,coeff.copy()))
            more,rhs=cuts(base,dif,loc,selected,fulltime);pieces=[AA,more];values=[bb,rhs]
            if moved_points:
                extra=np.unique(np.asarray(moved_points),axis=0);orig,sh=tangent_columns(K,d,extra,white(extra),nodes)
                for c0 in (blank,selected):
                    sub,rhs=cuts(orig,sh,loc,c0,np.unique(moved_times));pieces.append(sub);values.append(rhs)
            AA=sparse.vstack(pieces,format='csr');bb=np.concatenate(values);guess=selected
    del base,dif;cert.prepare();stop=int(os.environ['BOUR_SCIENCE_START'])+308*60
    for _,idx,coeff in sorted(pending,key=lambda e:e[0]):
        Y=world(K,nodes,coeff);row=report['candidates'][idx];ep=row['endpoint'];cap=F(*ep['D_rational'])
        changed=[k for k in nodes if not np.array_equal(K[k],Y[k])]
        inherited={k:0 for k in range(435) if cap<=C and k not in changed and k+1 not in changed}
        row['changed_nodes']=changed;tube=dict(inherited=inherited);row['tube']=tube;save()
        first=[min(434,int(v[0])) for v in row['spectrum']['arg']]
        if not donor.movie.geometry(cover,Y,ep,inherited,first,stop,tube,save,'matrix-chord-'+str(idx)):continue
        report['selected']=idx
        np.savez_compressed(o/PAR,controls=Y,coefficients=coeff,nodes=nodes,shifts=SHIFTS,unit=UNIT,choice=idx,world_sha256=hashlib.sha256(Y.tobytes()).hexdigest(),**meta)
        save();break
    report['finished']=True;save();print('selected fully rolling matrix-chord torus',report['selected'],flush=True)
if __name__=='__main__':main()
