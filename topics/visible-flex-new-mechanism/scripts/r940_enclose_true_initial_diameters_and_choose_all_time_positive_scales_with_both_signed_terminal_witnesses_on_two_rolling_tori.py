"""Use a complete diameter enclosure and the two signed motions to select true physical scales on two recovered torus movies."""
from fractions import Fraction as F
from math import isqrt
from pathlib import Path
import hashlib,json,subprocess
import numpy as np
from scipy.optimize import linprog
from flint import ctx
import spline
import terminal_signed_procrustes as signed
from independent_pinned_disk_fields import small_witnesses
from localized_focal_scale_repairs import law,target
from recovered_two_rolling_cores import CORE_RUN,CORE_ZIP,CORE_REPORT,CORE_PARAMS

OUT='critical_chord_enclosures_and_positive_physical_scale_changes_of_both_repaired_late_tori.json'
UNIT=2**32

def compile_diameter():
    src=spline.CPP.replace('constexpr int n=81,m=73;','constexpr int n=97,m=101;')
    if src.count('int main(int argc,char**argv){')!=1:raise ValueError('unknown inherited exact spline kernel')
    src=src.replace('int main(int argc,char**argv){','int original_spline_program(int argc,char**argv){')
    Path('critical_diameter.cpp').write_text(src+Path('four_foot_diameter.hpp').read_text())
    subprocess.run(['g++','-O3','-std=c++17','-fno-fast-math','-ffp-contract=off','critical_diameter.cpp','-o','critical_diameter'],check=True)

def sqrt_up(x,n=10**12):
    if x<0:raise ArithmeticError('negative squared length')
    u=isqrt((x.numerator*n*n)//x.denominator)
    return F(u+int(F(u*u,n*n)<x),n)

def diameter(K,d,cap,cert):
    raw=Path('world/world-time-spline-sites.bin')
    exact,at=cert.diameter_lower(K)
    lower=np.nextafter(float(exact),-np.inf)
    if F(float(lower))>exact:raise ArithmeticError('incorrect floating lower chord')
    (K.astype('<f8')/d).tofile(raw)
    try:
        got=subprocess.run(['./critical_diameter',repr(float(cap)),repr(float(lower)),'550'],check=True,text=True,stdout=subprocess.PIPE)
    finally:raw.unlink(missing_ok=True)
    parts=[x.split() for x in got.stdout.splitlines() if x.startswith('diameter-square-interval ')]
    if len(parts)!=1 or len(parts[0])!=8:raise ValueError('lost critical-cell queue bound')
    a,b=map(lambda t:F(float.fromhex(t)),parts[0][1:3])
    if not F(0)<a<=b or b<exact**2:raise ArithmeticError('invalid complete diameter interval')
    upper=min(cap,sqrt_up(b));lower=max(exact,F(isqrt(a.numerator*10**24//a.denominator),10**12))
    if lower>upper:raise ArithmeticError('diameter endpoints reversed')
    return lower,upper,dict(directed_lower=str(lower),directed_upper=str(upper),original_rational_chord=str(exact),material_pair=at,square_interval=list(map(str,(a,b))),pops_patches_tested_stationary_pending=list(map(int,parts[0][3:])))

def support(C,sign):
    P=np.eye(3,dtype=int).astype(object)
    _,below=signed.certificate(C,P,sign)
    D=2**44;hi=D;lo=0
    while not below(F(hi,D)):hi*=2
    while hi-lo>1:
        m=(hi+lo)//2
        if below(F(m,D)):hi=m
        else:lo=m
    return F(hi,D)

def base_spectrum(K,d,qr,W,ts,rho):
    B=law.Basis(qr,*law.SH,1);last=-2;a=b=None;out=[]
    for t in ts:
        k=min(int(t),434);z=t-k
        if k!=last:
            a=b if k==last+1 else W@B.jets(K[k]/d)[:,1:3]
            b=W@B.jets(K[k+1]/d)[:,1:3];last=k
        scale=1+float(rho-1)*max(0.,min(1.,t-429,433-t))
        T=scale*((1-z)*a+z*b);e=np.linalg.eigvalsh(T@T.swapaxes(1,2))
        i=int(e[:,0].argmin());j=int(e[:,1].argmax());out.append((e[i,0],e[j,1],i,j))
    return np.asarray(out)

def peak(net,ts,site,z,nodes):
    scale=np.interp(ts,nodes,z);a=scale*net[:,0];b=scale*net[:,1];i=int(a.argmin());j=int(b.argmax())
    return dict(lower=float(a[i]),upper=float(b[j]),peak=float(max(1-a[i],b[j]-1)),arg=[[float(ts[i]),site[int(net[i,2])].tolist()],[float(ts[j]),site[int(net[j,3])].tolist()]])

def weights(nodes,ts):
    j=np.clip(np.searchsorted(nodes,ts,side='right')-1,0,len(nodes)-2);frac=(ts-nodes[j])/(nodes[j+1]-nodes[j])
    A=np.zeros((len(ts),len(nodes)));rows=np.arange(len(ts));A[rows,j]=1-frac;A[rows,j+1]=frac
    return A

def scalar_test(net,ts,nodes,cap,old,data,held,last_equal):
    W=weights(nodes,ts);m=len(nodes);ones=np.ones(len(ts))
    A=list(np.vstack([np.column_stack([-net[:,0,None]*W,-ones]),np.column_stack([net[:,1,None]*W,-ones])]))
    b=list(np.r_[-ones,ones]);r=(cap/old)**2
    for j in range(1,m):
        row=np.zeros(m+1);row[0]=float(r);row[j]-=1;A.append(row);b.append(0.)
    floor=np.zeros(m+1);floor[0]=float(cap**2);floor[-2]=-float(data[1]@data[1]);A.append(floor);b.append(0.)
    for C,top,tau in held:
        X,Y,H=C
        left=np.trace(X)-tau*top-(F(3,10)*cap)**2
        right=np.trace(Y)-top/tau
        row=np.zeros(m+1);row[0]=-float(left);row[-2]=-float(right);A.append(row);b.append(-2.e-12)
    eq=np.zeros((1,m+1));eq[0,0]=1.;eq[0,-2]=-1.
    sol=linprog(np.r_[np.zeros(m),1.],A_ub=np.asarray(A),b_ub=np.asarray(b),A_eq=eq if last_equal else None,b_eq=[0] if last_equal else None,bounds=[(.55,1.6)]*m+[(0.,2.)],method='highs')
    if not sol.success:return None
    z=np.rint(sol.x[:-1]*UNIT).astype(np.int64);bound=r*int(z[0]);z[1:]=np.maximum(z[1:],-((-bound.numerator)//bound.denominator))
    if last_equal:z[-1]=z[0]
    if min(z)<=0 or min(map(int,z))<r*int(z[0]):raise ArithmeticError('incorrect finite all-time radius')
    endpoint=signed.endpoint_window(data,F(int(z[-1]),int(z[0]))*np.eye(3,dtype=int).astype(object),cap)
    return z,endpoint

def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True);ctx.prec=210;compile_diameter()
    report=dict(finished=False,source=CORE_RUN,archive=CORE_ZIP,cases={})
    def save():(o/OUT).write_text(json.dumps(report))
    core=json.loads((p/CORE_REPORT).read_text());raw=json.loads((p/law.parent.OUT).read_text())
    if not core['finished']:raise ValueError('missing repaired rolling donors')
    signed.check_algebra()
    q=np.vstack([law.grid((67,71),.347),law.grid((53,59),.719),law.grid((37,41),.433),[[(3+.843231201171875)/97,(70+.48040771484375)/101]]])
    qf=np.vstack([q,law.grid((73,79),.113),law.grid((47,51),.819),law.grid((31,37),.339)])
    tt=np.unique(np.r_[np.arange(0,435.01,.5),np.arange(429,433.01,.125),.9998779296875])
    fine=np.unique(np.r_[tt,np.arange(.25,435,.5)])
    for mode,rho,expected in [('matrix',F(4097,4096),172),('harmonic',F(1025,1024),265)]:
        rec=core['cases'][mode];ep=rec['endpoints'];old=F(*ep['D_rational'])
        if not rec['all_435_slabs_complete'] or rec['unchanged_rolling_slabs']!=433 or rec['original_focal_boxes']!=expected or not ep['valid'] or F(*rec['selected_core_gain'])!=rho:raise ValueError('wrong all-time physical tube')
        with np.load(p/(mode+'-'+CORE_PARAMS),allow_pickle=False) as f:
            K=f['controls'];d=int(f['spatial_denominator']);ref=f['reference_controls'];rd=int(f['reference_spatial_denominator']);log=f['log_metric'];fd=int(f['log_metric_denominator']);pr=f['initial_product'];clock=f['clock'];sha=hashlib.sha256(K.tobytes()).hexdigest()
            if sha!=str(f['world_sha256'].item()) or sha!=rec['base_control_sha256'] or F(int(f['gain_numerator']),int(f['gain_denominator']))!=rho or not np.array_equal(f['scale_ramp'],[429,430,432,433]):raise ValueError('wrong recovered world')
        cert=law.parent.certified;cert.DEN=d
        small,cap,details=diameter(K[0],d,old,cert)
        focal=max((F(int(v.get('working_lower',0)),10**10) for v in rec['directed_local_curvature']),default=F(0))
        row=dict(diameter=details,raw_unscaled_focal_lower=str(focal*small/old),original_radius=str(old/10),relative_radius_slack=str(1-cap/old),candidates=[],selected=None);report['cases'][mode]=row;save()
        print('true diameter and original unscaled focal obstruction',mode,details,float(focal*small/old),flush=True)
        marks,wit=small_witnesses(K,cap,raw);data=signed.marked_endpoint_data(cert,K[0],K[-1],wit);tops=[support(C,sg) for C,sg in zip(data[0],(1,-1))]
        def W(q):return target(q,ref,rd,pr[0]/8,pr[1]/pr[2],log,fd)
        net=base_spectrum(K,d,q,W(q),tt,rho);val=base_spectrum(K,d,qf,W(qf),fine,rho)
        # Include all integer times; each physical scale is the square root of the interpolated squared scale.
        nodes=np.arange(436,dtype=int);uniform=F(round(2*UNIT/(val[:,0].min()+val[:,1].max())),UNIT)
        donor=peak(val,fine,qf,np.full(len(nodes),float(uniform)),nodes);row['rounded_uniform_fine']=donor;row['uniform_scale_squared']=str(uniform)
        L=float(np.min(val[:,0]));U=float(np.max(val[:,1]));best_uniform=(U-L)/(U+L);row['optimal_uniform_fine_peak']=best_uniform
        seen=set();best=best_uniform;choice=None
        for tau in [F(1),F(39,40),F(41,40),F(19,20),F(21,20)]:
            held=[(C,top,tau) for C,top in zip(data[0],tops)]
            for same in ([True,False] if tau==1 else [False]):
                r=scalar_test(net,tt,nodes,cap,old,data,held,same)
                if r is None:continue
                z,proof=r
                if z.tobytes() in seen:continue
                seen.add(z.tobytes());cost=peak(val,fine,qf,z/UNIT,nodes)
                idx=len(row['candidates']);row['candidates'].append(dict(tangent_scale=str(tau),same_end=same,endpoint=proof,fine=cost,squared_scale_numerators=z.tolist()));save()
                if proof['valid'] and (z!=z[0]).any() and cost['peak']<best-1.e-10:
                    best=cost['peak'];choice=(idx,z)
        if choice is not None:
            idx,z=choice;row['selected']=idx
            np.savez_compressed(o/(mode+'-true_diameter_and_rolling_scale_selection.npz'),source=CORE_RUN,archive=CORE_ZIP,mode=mode,source_world=sha,squared_scale_numerators=z,squared_scale_denominator=UNIT,nodes=nodes,clock=clock,choice=idx,diameter_numerator=cap.numerator,diameter_denominator=cap.denominator,original_late_gain=[rho.numerator,rho.denominator])
        save();print('actual positive scale and two signed endpoint witnesses',mode,choice[0] if choice else None,best_uniform,best,flush=True)
    report['finished']=True;save()
if __name__=='__main__':main()
