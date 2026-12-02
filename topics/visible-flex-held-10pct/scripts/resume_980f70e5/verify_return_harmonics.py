"""Hold the measured finite Darboux height, projected rows and complete physical shoulder fixed while restoring selected annulus slope modes."""
import argparse,json,hashlib
from pathlib import Path
from fractions import Fraction as Q
import numpy as np
from verify_gram_harmonic import sha,read,q,cv,terms,isolate,plus,product,at,outward

def certify_axes(n,c):
    """Prove the larger axis maximizes |N|/C, or exhibit a rational interior value exceeding both axes."""
    from verify_35d_rim import poly
    from verify_earned_rim_ratio import power_to_bernstein,halves
    endpoints=[(abs(at(n,x)/at(c,x)),x) for x in (Q(-1),Q(1))]
    M,which=max(endpoints);records=[]
    for sign in (-1,1):
        coefficients=plus([M*t for t in c],n,sign)
        initial=power_to_bernstein(poly(coefficients))
        pending=[(Q(-1),Q(1),initial)];leaves=[]
        while pending:
            l,r,b=pending.pop()
            if min(b)>=0:
                leaves.append((str(l),str(r),str(min(b)),str(max(b))));continue
            if b[0]<0 or b[-1]<0:
                witness=l if b[0]<0 else r
                v=abs(at(n,witness)/at(c,witness));assert -1<witness<1 and v>M
                return dict(interior_above_both_axes=True,witness=str(witness),value=str(v),axis_max=str(M),axis=str(which))
            a,z=halves(b);mid=(l+r)/2
            assert mid.denominator.bit_length()<120,'Undecided exact polynomial sign'
            pending.extend(((mid,r,z),(l,mid,a)))
        records.append(dict(sign=sign,leaves=len(leaves),digest=hashlib.sha256(json.dumps(leaves).encode()).hexdigest()))
    return dict(interior_above_both_axes=False,equality_axis=str(which),exact_sup=str(M),positivity=records)

def main(a):
    rec=read(a.center/'columns/receipt.json');pa=a.center/'columns/macro-columns.npz'
    base=a.center/'annulus/field-001.npz';spec=read(a.target);res=read(a.ratio);ss=read(a.shoulder/'summary.json')
    assert spec['current_field']==sha(base)==rec['field'] and sha(pa)==spec['source_macro_columns']==rec['guard_and_column_packet']
    assert res['field']==ss['specification_sha256']==sha(a.field) and res['shoulder_physical']==ss['quintic_sha256']==sha(a.shoulder/'physical.npz') and res['shoulder_raw']==sha(a.shoulder/'state.npz')
    with np.load(pa) as p,np.load(a.field) as z:
        m=32;pp=cv(np.r_[p['value'][2*m],p['value'][:m]]);A=np.c_[p['columns'],p['Jphysical']];A=np.vstack([A[2*m],A[:m]])
        origin=cv(np.r_[p['coefficient_origin'],p['physical_H']]);r,w=q(p['radius']),q(p['background_slope'])
        h=[Q(0)]+cv(z['Hphysical']);u=cv(np.r_[z['coefficients'],z['Hphysical']])
        assert u==[q(float.fromhex(t)) for t in spec['coefficients_hex']+spec['target_height_hex']]
        observed=cv(z['slope']);second=cv(z['second'])
    predicted=[v+sum(q(coef)*(xx-oo) for coef,xx,oo in zip(row,u,origin)) for v,row in zip(pp,A,strict=True)]
    cap_c,cap_b,cl=terms(h,observed,r,w);true_e=plus(product(cap_c,second),cap_b,-1)
    sh_c,sh_b,clsh=terms(h,cv(ss['physical_slope']),r,w);sh_e=plus(product(sh_c,cv(ss['physical_second'])),sh_b,-1)
    actual=at(plus(sh_e,true_e,-1),Q(-1))/at(sh_c,Q(-1))
    cases={'affine':set(),'64':{32},'62':{31},'60':{30},'60-64':{30,31,32},'everything_except_64':set(range(32)),'actual':set(range(33))}
    boxes={};axes={}
    for name,restore in cases.items():
        p=[v if i in restore else predicted[i] for i,v in enumerate(observed)]
        boxes[name],axes[name]=isolate(h,p,true_e[:m+1],(sh_c,sh_e,clsh),r,w,True)
    location=certify_axes(plus(sh_e,true_e,-1),sh_c)
    origin_axis=at(plus(sh_e,true_e,-1),Q(1))/at(sh_c,Q(1))
    sharp=(Q(res['ratio']['lower']),Q(res['ratio']['upper']))
    # On a reflection quadrant cos(2 theta) ranges over [-1,1]. The preceding rational ratio enclosure is independent of the separate location proof.
    print('AXES_AND_PROVEN_LOWER',float(actual),float(origin_axis),float(sharp[0]),'equal',abs(origin_axis)==sharp[0],flush=True)
    aff=axes['affine'];only=axes['64']
    assert aff[0]>0>only[1]>actual
    explained=(aff[0]-only[1])/(aff[1]-actual)
    if 'exact_sup' in location:
        exact=Q(location['exact_sup']);assert sharp[0]<=exact<=sharp[1];sharp=(exact,exact)
    three=boxes['60-64']['whole_circle']
    assert Q(three[0])>sharp[1]
    result=dict(maximum_location=location,axis_zero_signed=[outward(origin_axis,-1),outward(origin_axis,1)],axis_zero_attains_proven_lower=abs(origin_axis)==sharp[0],axis_explained_by_64_lower=outward(explained,-1),highest_three_sup_divided_by_true_bounds=[outward(Q(three[0])/sharp[1],-1),outward(Q(three[1])/sharp[0],1)],field=res['field'],source=sha(Path(__file__)),source_column_packet=sha(pa),source_receipt=sha(a.center/'columns/receipt.json'),target=sha(a.target),actual_ratio=sha(a.ratio),true_signed_axis=[outward(actual,-1),outward(actual,1)],actual_slope64=outward(observed[-1],1),affine_slope64=outward(predicted[-1],1),cases=boxes,scope='Finite endpoint counterfactuals at the measured new physical shoulder and 33 measured projected annulus rows; each substitution changes only the listed boundary slope modes.')
    a.out.write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')
    for n,q0 in boxes.items(): print(n,q0['axis'],q0['whole_circle'],flush=True)
if __name__=='__main__':
    p=argparse.ArgumentParser()
    for k in ('center','target','field','shoulder','ratio','out'):p.add_argument('--'+k,type=Path,required=True)
    main(p.parse_args())
