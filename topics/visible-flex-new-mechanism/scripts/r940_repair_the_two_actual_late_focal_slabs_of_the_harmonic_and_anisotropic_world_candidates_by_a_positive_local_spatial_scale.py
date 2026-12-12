"""Complete two physical candidates with saved late focal rectangles by dilating their actual moving images on those intervals only."""
from fractions import Fraction as F
from pathlib import Path
import hashlib,json,subprocess
import numpy as np
from flint import ctx
import actual_harmonic_shape_loads as harmonic
import actual_nine_matrix_shape_loads as nine
from spatial_patch_blend import law,target
from actual_two_new_physical_tori import PARAMETERS as SPACE,NEWPAR as CLOCK
from accepted_cartesian_patch_world import NEWPAR as PATCH
from selected_harmonic_and_unfinished_matrix_runs import HARM_RUN,HARM_ZIP,MAT_RUN,MAT_ZIP
OUT='localized_physical_scales_for_the_two_late_curvature_slabs_of_two_actual_proved_endpoint_repairs.json'
PAR='all_space_dilation_on_two_interior_slabs_of_a_retained_harmonic_or_matrix_torus.npz'
DEN=16384
def hashcontrol(Y):return hashlib.sha256(Y.tobytes(order='C')).hexdigest()
def control(p,n):
    with np.load(p/n,allow_pickle=False) as z:
        Y=z['controls'];key=str(z['world_sha256'].item())
        if key!=hashcontrol(Y):raise ValueError('Cartesian input hash mismatch')
        return Y,{k:z[k] for k in ('clock','reference_controls','reference_spatial_denominator','spatial_denominator','log_metric','log_metric_denominator','initial_product')}
def rebuild(p,mode):
    # Each donor stored the full directed Arb strings at its own working precision.
    ctx.prec = 198 if mode == 'matrix' else 196
    if mode=='matrix':
        K,info=control(p,SPACE);P,info2=control(p,CLOCK)
        if any(not np.array_equal(a,info2[k]) for k,a in info.items()):raise ValueError('different matrix donor references')
        hist=json.loads((p/nine.OUT).read_text())
        if not hist['finished'] or hist['selected'] is not None:raise ValueError('wrong matrix bank')
        idx=3;row=hist['trials'][idx];Y=np.rint(row['scale']*nine.world(K,P,np.array(row['parameters']))).astype(np.int64)
        prefix='true-initial-matrix-3';counts={430:105,431:67}
    else:
        K,info=control(p,PATCH);old,info2=control(p,harmonic.PAR)
        if any(not np.array_equal(a,info2[k]) for k,a in info.items()):raise ValueError('different harmonic donor references')
        hist=json.loads((p/harmonic.OUT).read_text())
        if not hist['finished'] or hist['selected']!=1:raise ValueError('wrong actual harmonic step')
        idx=5;row=hist['trials'][idx];d=int(info['spatial_denominator']);rd=int(info['reference_spatial_denominator'])
        j0=law.Basis(law.grid(law.SH,0.),*law.SH,1);g=law.grid((47,53),.293);B=law.Basis(g,*law.SH,1);pr=info['initial_product']
        W=target(g,info['reference_controls'],rd,pr[0]/8,pr[1]/pr[2],info['log_metric'],int(info['log_metric_denominator']))
        modes=[]
        for j in harmonic.KNOT:
            X=K[j]/d;T=j0.jets(X)[:,1:3];n=np.cross(T[:,0],T[:,1]);n=(n/np.linalg.norm(n,axis=1)[:,None]).reshape(*law.SH,3)
            _,_,V=harmonic.loads(X,B,W,n,(47,53));modes.append(V)
        modes=np.array(modes)
        def materialized(r):
            Z=harmonic.rotate_clock_loads(K,modes,np.array(r['coefficients']),d)
            return np.rint(r['scale']*Z).astype(np.int64)
        if not np.array_equal(materialized(hist['trials'][1]),old):raise ValueError('the recovered physical loads do not reproduce the saved accepted Cartesian array')
        Y=materialized(row);prefix='harmonic-shape-load-5';counts={430:169,431:96}
    tube=row['tube'];oldtab=np.loadtxt(p/(prefix+'-continuous-new-full-step-slab-counts.txt'),dtype=np.int64,ndmin=2)
    addr=np.loadtxt(p/(prefix+'-remaining-full-step-focal.txt'),dtype=np.int64,ndmin=2)
    if tube['inherited'] or set(tube['certified_slabs'])!=set(range(435))-{430,431} or tube['remaining_box_counts']!=[sum(counts.values()),0]:raise ValueError('different old physical coverage')
    if oldtab.shape!=(435,13) or set(oldtab[:,0])!=set(range(435)) or np.any(oldtab[:,-1]) or dict((int(t[0]),int(t[5])) for t in oldtab if t[5])!=counts:raise ValueError('different old slab ledger')
    if addr.shape!=(sum(counts.values()),4) or len(set(map(tuple,addr)))!=len(addr) or {int(k):int((addr[:,0]==k).sum()) for k in np.unique(addr[:,0])}!=counts:raise ValueError('incomplete old focal addresses')
    raw=json.loads((p/law.parent.OUT).read_text());cap=F(*row['endpoint']['D_rational']);C=law.parent.certified
    law.DEN=int(info['spatial_denominator']);C.DEN=law.DEN
    actual_cap=C.diameter(Y[0])
    if actual_cap!=cap:raise ValueError((mode,'different initial diameter',str(actual_cap),str(cap)))
    actual=law.endpoints(Y,raw,cap)
    if actual!=row['endpoint']:
        raise ValueError((mode,'different reconstructed endpoint fields',[(k,actual.get(k),row['endpoint'].get(k)) for k in set(actual)|set(row['endpoint']) if actual.get(k)!=row['endpoint'].get(k)]))
    print('recovered original directed endpoints at donor precision',mode,ctx.prec,hashcontrol(Y),flush=True)
    return Y,info,idx,row,addr
def compile_local():
    V=law.parent.cover
    base=V.read_string('spline','CPP').replace('constexpr int n=81,m=73;','constexpr int n=97,m=101;').replace('int main(int argc,char**argv){','int old_spline_main(int argc,char**argv){')
    path=V.read_string('intrinsic_path_rectangles','SOURCE').split('void halve(')[0]+'\n}\n'
    pairs=V.read_string('spatial_double_pairs','EXTRA').split('int main(){')[0]
    pairs=pairs.replace('void search_pair(int a,int b,int t){',V.read_string('complete_static_harmonic_torus_reach','SHORT')+'\nvoid search_pair(int a,int b,int t){').replace('if(near_pair(A,B)){near++;return;}','if(near_pair(A,B)){near++;return;} if(close_path(A,B)){bypath++;return;}')
    src=V.read_string('certify_dynamic_full_step','NET')
    if src.count('level>=16||fuel>=3500')!=1:raise ValueError('unknown focal termination')
    src=src.replace('level>=16||fuel>=3500','level>=18||fuel>=16000')
    Path('actual_core_repair.cpp').write_text(base+path+pairs+src+Path('local_core_repair.hpp').read_text())
    subprocess.run(['g++','-O3','-std=c++17','-ffp-contract=off','-fno-fast-math','actual_core_repair.cpp','-o','corecheck'],check=True)
def checkcap(Y,meta,row,addr,rec,save):
    cap=F(*row['endpoint']['D_rational']);d=int(meta['spatial_denominator'])
    raw=Path('world/world-time-spline-sites.bin');np.savetxt('specific-old-focal-addresses.txt',addr,fmt='%d')
    with raw.open('wb') as f:
        for K in Y:(K.astype('<f8')/d).tofile(f)
    def run(units,pair):
        rr=subprocess.run(['./corecheck',str(cap.numerator),str(cap.denominator),str(DEN+units),str(DEN),str(int(pair))],text=True,stdout=subprocess.PIPE,check=True)
        key='rechecked ' if pair else 'focused '
        out=[list(map(int,v.split()[1:])) for v in rr.stdout.splitlines() if v.startswith(key)]
        if len(out)!=2 or {v[0] for v in out}!={430,431}:raise ValueError('missing late interval')
        print('actual retained-address test',units,pair,out,flush=True);return out
    try:
        V=law.parent.cover;V.DEN=d
        initial_floor,locations=law.parent.certified.diameter_lower(Y[0])
        rec['directed_initial_chord']=[initial_floor.numerator,initial_floor.denominator,locations]
        candidates={}
        for slab,tile,depth,code in addr.tolist():
            lo=np.zeros(3);hi=np.ones(3);digits=[]
            for _ in range(depth):digits.append(code%8);code//=8
            if code or any(v>5 for v in digits):raise ValueError('invalid original focal address')
            for z in reversed(digits):
                ax=z//2;half=(lo[ax]+hi[ax])*.5
                if z%2:lo[ax]=half
                else:hi[ax]=half
            x,y,u=(lo+hi)*.5;q=np.array([(tile//101+x)/97,(tile%101+y)/101])
            pair=Y[slab:slab+2]
            jet0=V.sites(pair[0]/d,q.reshape(1,2));jet1=V.sites(pair[1]/d,q.reshape(1,2))
            _,v,dr=V.shape((1-u)*jet0+u*jet1);a=int(abs(v[0]).argmax());price=float(abs(v[0,a])*float(cap/10))
            key=(slab,tile)
            if key not in candidates or price>candidates[key][0]:candidates[key]=(price,dict(frac=u,q=q.tolist(),kind='focal'))
        actual=[]
        for (slab,tile),(value,test) in sorted(candidates.items(),key=lambda q:-q[1][0])[:6]:
            q=V.refine(Y,slab,test,float(cap/10));V.confirm(Y,q,cap/10,initial_floor/10);actual.append(q)
        rec['directed_local_curvature']=actual
        necessary=max((F(a.get('working_lower',0),10**10) for a in actual),default=F(0))
        print('actual focal lower and true initial diameter chord',float(necessary),float(initial_floor),flush=True)
        rec['curvature_attempts']=[]
        for units in (0,1,4,16,64,256,1024,4096):
            if necessary>F(DEN+units,DEN):
                rec['curvature_attempts'].append([units,'excluded by the saved directed focal point']);save();continue
            f=run(units,False);rec['curvature_attempts'].append([units,f]);save()
            if any(v[-1] for v in f):continue
            g=run(units,True);rec.setdefault('two_foot_attempts',[]).append([units,g]);save()
            if not any(v[-1] for v in g):return units
    finally:raw.unlink(missing_ok=True)
def spectrum(Y,meta,lower,rec):
    pre=np.vstack([law.grid((71,73),.219),law.grid((53,59),.719),law.grid((37,41),.433)])
    roots=np.asarray([pre[4962],(pre[4006]+[-.002,.002])%1,law.grid((47,43),.529)[11093-(len(pre)+36+54)],[(3+.6800537109375)/97,(70+.2445068359375)/101]])
    q=np.vstack([pre,law.grid((47,43),.529),law.grid((49,51),.563),np.vstack([[(z+[a,b])%1 for a in [-.002,0,.002] for b in [-.002,0,.002]] for z in roots])])
    B=law.Basis(q,*law.SH,1);pr=meta['initial_product'];d=int(meta['spatial_denominator'])
    W=target(q,meta['reference_controls'],int(meta['reference_spatial_denominator']),pr[0]/8,pr[1]/pr[2],meta['log_metric'],int(meta['log_metric_denominator']))
    intervals=[];prev=None
    for i,k in enumerate(Y):
        T=B.jets(k/d)[:,1:3];points=[(float(i),T)]
        if prev is not None:
            interp=(np.arange(1,8)/8 if 429<=i-1<=432 else [.5])
            points.extend((i-1+x,(1-x)*prev+x*T) for x in interp)
        for t,z in points:
            l,u=law.eig(z,W);a=int(l.argmin());b=int(u.argmax());intervals.append((t,l[a],u[b],a,b))
        prev=T
    ar=np.asarray(intervals);ramp=np.minimum(1,np.maximum(0,np.minimum(ar[:,0]-429,433-ar[:,0])))
    def evaluate(units):
        g=(1+ramp*units/DEN)**2;lo=ar[:,1]*g;hi=ar[:,2]*g
        i=int(np.argmin(lo));j=int(np.argmax(hi))
        return dict(low=float(lo[i]),high=float(hi[j]),peak=float(max(1-lo[i],hi[j]-1)),arg=[[float(ar[i,0]),q[int(ar[i,3])].tolist()],[float(ar[j,0]),q[int(ar[j,4])].tolist()]])
    rec['unmodified_spectrum']=evaluate(0);lo=lower;hi=max(lower,4096)
    while lo<hi:
        mid=(lo+hi)//2;z=evaluate(mid)
        if z['high']-1>=1-z['low']:hi=mid
        else:lo=mid+1
    units=min({lower,lo,max(lower,lo-1)},key=lambda v:(evaluate(v)['peak'],v));rec['spectral_sample_count']=[len(q),len(intervals)];rec['spectral']=evaluate(units);return units
def main():
    ctx.prec=196;p=Path('previous');out=Path('world');out.mkdir(exist_ok=True);law.parent.certified.prepare();compile_local()
    report=dict(finished=False,harmonic_run=HARM_RUN,harmonic_archive=HARM_ZIP,matrix_run=MAT_RUN,matrix_archive=MAT_ZIP,cases={})
    def save():(out/OUT).write_text(json.dumps(report))
    for mode in ('matrix','harmonic'):
        Y,meta,j,row,addr=rebuild(p,mode);rec=dict(row=j,base_control_sha256=hashcontrol(Y),endpoints=row['endpoint'],unchanged_rolling_slabs=433,original_focal_boxes=len(addr));report['cases'][mode]=rec;save()
        units=checkcap(Y,meta,row,addr,rec,save)
        if units is None:continue
        rec['first_complete_core_gain']=[DEN+units,DEN];chosen=spectrum(Y,meta,units,rec)
        rec['selected_core_gain']=[DEN+chosen,DEN];rec['all_435_slabs_complete']=True
        np.savez_compressed(out/(mode+'-'+PAR),controls=Y,gain_numerator=DEN+chosen,gain_denominator=DEN,scale_ramp=np.array([429,430,432,433]),world_sha256=hashcontrol(Y),source_row=j,**meta)
        save();print('complete local-scale world',mode,j,rec['first_complete_core_gain'],rec['selected_core_gain'],rec['spectral'],rec['endpoints'],flush=True)
    report['finished']=True;save()
if __name__=='__main__':main()
