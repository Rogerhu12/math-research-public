"""Test the new radial momentum derivative columns at the dominant original Darboux row, holding the metric and all point states fixed."""
import argparse
from fractions import Fraction as F
import hashlib
import json
from pathlib import Path
import numpy as np
from affine_macro_model import install_background,metric_key,specification
from annulus_lobatto import Annulus,Q,fl,physical,restrict_or_lift


def read(p):return json.loads(p.read_bytes())
def sha(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
def exact(a):return np.vectorize(lambda q:F(*q.as_integer_ratio()),otypes=[object])(a)
def enc(v):return dict(value=float(v),numerator=str(v.numerator),denominator=str(v.denominator))


def ldl(A,b):
    n=len(b);L=np.eye(n,dtype=int).astype(object);D=np.empty(n,object)
    for j in range(n):
        D[j]=A[j,j]-sum(L[j,k]**2*D[k] for k in range(j))
        assert D[j]!=0
        for i in range(j+1,n):L[i,j]=(A[i,j]-sum(L[i,k]*D[k]*L[j,k] for k in range(j)))/D[j]
    assert np.array_equal((L*D[None,:])@L.T,A)
    x=np.empty(n,object)
    for i in range(n):x[i]=b[i]-sum(L[i,j]*x[j] for j in range(i))
    x=x/D
    for i in reversed(range(n)):x[i]-=sum(L[j,i]*x[j] for j in range(i+1,n))
    assert np.array_equal(A@x,b)
    return D,x


def run(a):
    rec=read(a.replay);g=read(a.geometry);assert sha(a.field)==rec['field']
    with np.load(a.field) as z:H=z['Hphysical'];coef=z['coefficients'];t=z['x'];base=z['y'].T;dv=z['dy'].T
    assert metric_key(g)==rec['metric'] and g==specification(g['log_bernstein'],coef)
    fl.RO=Q(1,100000);mesh=fl.numerical([(Q(l),Q(h),list(map(Q,x))) for l,h,x in g['log_bernstein']])
    report={};P=2**15
    for m in (40,48):
        note=rec['levels'][str(m)];loc=note['original_starting_peak'];n=loc['node'];sl=slice(n,n+1)
        md=Annulus(mesh,np.r_[H,np.zeros(m-32)],np.zeros(m),512);install_background(md,coef)
        r,w,A=md.background(t[sl]);assert loc['radius']==r[0] and loc['frequency']==66
        w2=F(float(w[0]*w[0]));E=F(float(1+w[0]*w[0]));K=2*m+1
        pp=a.partials/str(m)/'angular-ring/latest-homotopy.npz';assert sha(pp)==note['checkpoint']
        with np.load(pp) as z:
            assert float(z['fraction'])==note['actual_fraction'] and np.array_equal(t,z['x'])
            states=[('seed',restrict_or_lift(base[sl],m),restrict_or_lift(dv[sl],m)),('partial',z['y'].T[sl],z['dy'].T[sl])]
        cases={}
        for case,y,v in states:
            F0,guards,J,V=physical(md,t[sl],y,v,True);F0=F0[0];J=J[0];V=V[0]
            S=exact(y[0,m:]);S[0]+=1
            freq=2*np.arange(1,m+1)
            S[1:]-=E*(freq**2)*exact(y[0,:m])
            ix=np.arange(33,m+1)
            B=np.array([[S[0] if i==j else S[abs(i-j)]/2 for j in ix] for i in ix],dtype=object)
            sampled=V[np.ix_(m+ix,m+ix)]
            residual=exact(F0[m+ix]);D,delta=ldl(B,-residual)
            exact_leak=exact(sampled)@delta+residual
            trial=v.copy();trial[0,m+ix]+=np.array(delta,float)
            F1,dom1=physical(md,t[sl],y,trial);F1=F1[0]
            assert dom1[1]==guards[1] and np.array_equal(F1[:m],F0[:m])
            # The following angle-independent bounds follow directly from the real Fourier coefficients.
            u=exact(y[0,:m]);p=exact(y[0,m:]);ut=sum(abs(int(h)*x) for h,x in zip(freq,u,strict=True))
            Pbound=abs(1+p[0])+sum(abs(x) for x in p[1:]);Dlo=1-w2*(ut*ut+Pbound*Pbound/E)
            Slo=S[0]-sum(abs(x) for x in S[1:]);Shi=S[0]+sum(abs(x) for x in S[1:])
            # The high-high multiplication form can remain invertible where the leading real Fourier field changes sign.
            ev=np.linalg.eigvalsh(np.array(B,float));leak=np.max(np.abs(F1[m:m+33]-F0[m:m+33]))
            dQrow=J[m+33];dvrow=V[m+33];k=int(np.argmax(abs(dQrow)));l=int(np.argmax(abs(dvrow)))
            cases[case]=dict(all_angle_D_lower=enc(Dlo),all_angle_S_triangle_lower=enc(Slo),all_angle_S_triangle_upper=enc(Shi),
                 original_sample_S_min=guards[0],original_sample_D_min=guards[1],exact_ldl_pivot_signs=[1 if d>0 else -1 for d in D],
                 numerical_smallest_largest_eigenvalues=[float(ev[0]),float(ev[-1])],exact_first_new_radial_p_diagonal=enc(B[0,0]),
                 maximum_original_J_vs_exact_B=float(np.max(abs(sampled-np.array(B,float)))),
                 original_high_norm=float(max(abs(F0[m+ix]))),local_first_new_Darboux=float(F0[m+33]),corrected_high_norm=float(max(abs(F1[m+ix]))),
                 exact_high_block_solution_source_residual=enc(max(abs(x) for x in exact_leak)),
                 first_new_radial_p_correction=float(delta[0]),max_new_radial_p_correction=float(max(abs(x) for x in delta)),
                 unit_max_original_local_state_column=dict(index0=k,value=float(dQrow[k])),
                 unit_max_original_local_derivative_column=dict(index0=l,value=float(dvrow[l])),
                 changing_only_new_radial_p_leaks_into_lower_Darboux=float(leak))
        report[m]=cases
    a.out.write_text(json.dumps(dict(source=sha(Path(__file__)),field=sha(a.field),geometry=sha(a.geometry),partial_replay=sha(a.replay),
            rows=report,scope='At one original node only. Diagonal, LDL inertia, and all-angle guard estimates use exact rational coefficient arithmetic. The independently re-evaluated original sampled high residual uses binary64 and retains every low row.'),indent=2)+'\n')


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for name in ('replay','partials','field','geometry','out'):p.add_argument('--'+name,type=Path,required=True)
    run(p.parse_args())
