"""Certify the full original radial right blocks with common free outer H and construct a returned linear physical height direction."""
import argparse,hashlib,json,os,subprocess,sys,tempfile
from fractions import Fraction as F
from pathlib import Path
import numpy as np
from affine_macro_model import metric_key,specification,install_background
from annulus_lobatto import Annulus,Q,R,W,fl,assemble,interpolated,physical,restrict_or_lift

QA=1<<27
QC=1<<15
def sha(p):
    with p.open('rb') as file:return hashlib.file_digest(file,'sha256').hexdigest()
def word(z):return hashlib.sha256(np.ascontiguousarray(z,dtype='<f8').tobytes()).hexdigest()
def read(p):return json.loads(p.read_bytes())
def enc(z):return dict(numerator=str(z.numerator),denominator=str(z.denominator),display=float(z))
def norm(z):return float(np.max(abs(z)))


def certified(A,units):
    """Exact certificate on the square matrix of original binary64 words with exact dyadic row and column scales."""
    n=len(A);col=A*units[None,:];rowmax=np.max(abs(col),axis=1)
    assert min(rowmax)>0 and np.isfinite(col).all()
    row=np.ldexp(np.ones(n),-np.frexp(rowmax)[1])
    M=col*row[:,None];assert np.max(abs(M))<=1 and np.all(np.isfinite(M))
    # Diagonal powers of two are exact, including on nonzero small entries.
    assert np.array_equal(M/row[:,None]/units[None,:],A)
    C=np.linalg.inv(M);assert np.isfinite(C).all() and max(np.max(abs(C))*QC,QA)<2**53
    aq=np.floor(M*QA).astype(np.int64);cq=np.floor(C*QC).astype(np.int64)
    cn=int(np.max(np.sum(abs(cq),axis=1)))
    assert n*int(abs(cq).max())<2**60 and cn*int(np.max(abs(aq)))+QA*QC<2**62
    defect=QA*QC*np.eye(n,dtype=np.int64)-cq@aq
    assert n*int(np.max(abs(defect)))<2**62
    rn=int(np.max(np.sum(abs(defect),axis=1)))
    eta=F(rn+n*cn,QA*QC);assert eta<1
    inv=F(cn,QC)/(1-eta)
    # Infinity-norm upper bound for the unscaled original black-box matrix.
    unscaled=F(float(max(units)))*inv*F(float(max(row)))
    return M,row,eta,inv,unscaled


def normalize(z):
    peak=norm(z)
    if not np.isfinite(peak) or peak==0:raise ArithmeticError('Vanished computed test direction')
    shift=int(np.frexp(peak)[1])
    return np.ldexp(z,-shift),shift


def run(a):
    m=a.worker;k=2*m+1;rec=read(a.replay);cloud=read(a.cloud);g=read(a.geometry)
    assert sha(a.field)==rec['field']==cloud['field'] and sha(a.replay)==cloud['replay']
    with np.load(a.field) as z:t=z['x'];H=z['Hphysical'];coef=z['coefficients'];base=z['y'].T;der=z['dy'].T
    assert metric_key(g)==rec['metric'] and g==specification(g['log_bernstein'],coef)
    fl.RO=Q(1,100000);grid=fl.numerical([(Q(l),Q(h),list(map(Q,c))) for l,h,c in g['log_bernstein']])
    d=a.physical/str(m)/'high-native';bound=d/'independent-cut/boundary.npz';paid=read(d/'complete.json');meta=read(bound.parent/'return.json')
    assert sha(d/'complete.json')==rec['levels'][str(m)]['complete'] and paid['actual_cut']==sha(bound)==meta['boundary_sha256'] and meta['verified']
    assert paid['full_analytic_matrix']==sha(d/'physical.npz')
    md=Annulus(grid,np.r_[H,np.zeros(m-32)],np.zeros(m),512);install_background(md,coef)
    with np.load(bound) as z:md.U0[:]=z['U'];md.P0[:]=z['P']
    with np.load(d/'physical.npz') as z:
        assembled=z['assembled'];md.J0[:]=np.asarray(np.longdouble(.295)*np.vstack([assembled[2*m],assembled[:m]]),np.float64)
    truth=cloud['levels'][str(m)];assert word(md.J0)==truth['full_analytic_normalized_slope']
    seed=np.c_[restrict_or_lift(base,m),restrict_or_lift(der,m)];B,D=assemble(md,t,seed,1.)
    assert word(B)==truth['cloud_base_original_hash']
    pp=a.partials/str(m)/'angular-ring/latest-homotopy.npz';assert sha(pp)==rec['levels'][str(m)]['checkpoint']
    with np.load(pp) as z:
        assert np.array_equal(t,z['x']) and z['metric'].item()==rec['metric']
        y=z['y'].T;v=z['dy'].T;tau=float(z['fraction'])
    physical_F,dom=assemble(md,t,np.c_[y,v],1.);offset=norm(physical_F-(1-tau)*B);assert min(dom,D)>0 and offset<2e-9
    h=np.diff(t);mid=(t[:-1]+t[1:])/2;ym,vm=interpolated(y,v,h,.5);n=len(t);jl,jr=md.bc_jac(y[0],y[-1])
    assert not np.any(jr[m:]) and not np.any(jl[:m]) and np.array_equal(jr[:m,:m],np.eye(m))
    # First m input coordinates are a gauge on the inner u, the remaining rows are native p-Ju.
    E=np.eye(k);gauge=np.r_[E[:m],jl[m:]]
    f=2*np.arange(1,m+1);den=np.r_[f*f,1,f];baseunits=np.exp2(-np.ceil(np.log2(den))).astype(np.float64)
    dig=hashlib.sha256();leftdig=hashlib.sha256();eta=F(0);inv=F(0);raw=F(0);localerr=0.;where=[];reinsert=dict(node=0.,midpoint=0.,inner_native=0.,inner_fixed_height=0.,outer_height=0.)
    direction=np.zeros(2*k);direction[k+32]=1.
    mant=None;exponent=0;min_exp=0;max_exp=0;steps=0
    def take(A,hc,rhs):
        nonlocal eta,inv,raw,where,steps,localerr
        hv=np.ldexp(1.,-int(np.frexp(hc)[1]));units=np.r_[baseunits,baseunits*hv]
        M,row,d,c,ru=certified(A,units)
        if d>eta:eta=d
        if c>inv:inv=c;where=[steps]
        if ru>raw:raw=ru
        dig.update(np.ascontiguousarray(A,dtype='<f8').tobytes());steps+=1
        z=units*np.linalg.solve(M,row*rhs)
        aa=A.astype(np.longdouble);zz=z.astype(np.longdouble);bb=rhs.astype(np.longdouble)
        res=aa@zz-bb;scale=np.abs(aa)@np.abs(zz)+np.abs(bb)
        localerr=max(localerr,float(np.max(abs(res))/max(np.max(scale),np.longdouble('1e-300'))))
        return z
    _,_,jn,vn=physical(md,t[:1],y[:1],v[:1],True)
    first=np.block([[jn[0],vn[0]],[gauge,np.zeros((k,k))]])
    def rowcheck(key,terms,target):
        # Concatenating the original left/right terms in extended precision avoids
        # checking only a pre-rounded local subproblem right-hand side.
        zz=np.longdouble;values=[M.astype(zz)@x.astype(zz) for M,x in terms]
        b=np.asarray(target,dtype=zz)
        den=sum(abs(M.astype(zz))@abs(x.astype(zz)) for M,x in terms)+abs(b)
        reinsert[key]=max(reinsert[key],float(np.max(abs(sum(values)-b))/max(np.max(den),zz('1e-300'))))
    initial=take(first,h[0],direction)
    rowcheck('node',[(first[:k],initial)],np.zeros(k))
    rowcheck('inner_fixed_height',[(E[:m],initial[:k])],direction[k:k+m])
    rowcheck('inner_native',[(jl[m:],initial[:k])],np.zeros(m+1))
    mant,exponent=normalize(initial);min_exp=max_exp=exponent
    records=[[exponent,*mant.tolist()]]
    for i in range(0,n-1,8):
        end=min(n-1,i+8);sl=slice(i,end);right=slice(i+1,end+1)
        _,_,jn,vn=physical(md,t[right],y[right],v[right],True);_,_,jc,vc=physical(md,mid[sl],ym[sl],vm[sl],True)
        hh=h[sl,None,None]
        right_y=.5*jc+1.5*vc/hh;right_v=-hh*jc/8-vc/4
        left_y=.5*jc-1.5*vc/hh;left_v=hh*jc/8-vc/4
        for q in range(end-i):
            A=np.block([[jn[q],vn[q]],[right_y[q],right_v[q]]])
            L=np.hstack((left_y[q],left_v[q]));leftdig.update(np.ascontiguousarray(L,dtype='<f8').tobytes())
            rhs=np.r_[np.zeros(k),-L@mant]
            z=take(A,h[i+q],rhs)
            rowcheck('node',[(A[:k],z)],np.zeros(k))
            rowcheck('midpoint',[(L,mant),(A[k:],z)],np.zeros(k))
            nextv,s=normalize(z);exponent+=s;min_exp=min(min_exp,exponent);max_exp=max(max_exp,exponent)
            mant=nextv;records.append([exponent,*mant.tolist()])
    # A homogeneous all-internal-row direction, first added inner cosine k=33 (frequency 66).
    # At the last node its actual common H is R*W times the computed outer u variation.
    Hending=(R*W)*mant[:m];im=int(np.argmax(abs(Hending)))
    rowcheck('outer_height',[(jr[:m],mant[:k]),(-np.eye(m)/(R*W),Hending)],np.zeros(m))
    import math
    out=dict(count=steps,original_dimension=2*k,ordered_raw_right_blocks_sha256=dig.hexdigest(),
             ordered_raw_left_midpoint_blocks_sha256=leftdig.hexdigest(),maximum_Neumann_error=enc(eta),
             maximum_scaled_inverse_infinity=enc(inv),maximum_unscaled_inverse_infinity=enc(raw),worst_scaled_inverse_block=where[0],
             original_saved_source_sha=word(B),original_offset_full_rows=offset,domain=dom,common_outer_heights=m,
             full_analytic_native_J=word(md.J0),actual_partial=sha(pp),physical_matrix=sha(d/'physical.npz'),
             test_inner_frequency=66,test_mantissa_exponents_and_states_sha256=word(np.asarray(records)),minimum_binary_exponent=min_exp,
             maximum_binary_exponent=max_exp,terminal_exponent=exponent,terminal_H_mantissas=Hending.tolist(),
             maximum_terminal_H_frequency=2*(im+1),maximum_terminal_H_log10=exponent*math.log10(2)+math.log10(abs(Hending[im])),
             test_direction_local_original_group_backward=localerr,test_direction_independent_full_rows=reinsert)
    assert steps==977 and max([localerr,*reinsert.values()])<1e-11
    a.out.write_text(json.dumps(out,indent=2)+'\n')


if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for key in ('field','geometry','replay','cloud','partials','physical','out'):p.add_argument('--'+key,type=Path,required=True)
    p.add_argument('--worker',type=int,choices=[40,48]);a=p.parse_args()
    if a.worker is not None:run(a)
    else:
        with tempfile.TemporaryDirectory() as tmp:
            levels={}
            for m in (40,48):
                env=os.environ.copy();env.update(OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',OPENBLAS_CORETYPE='Haswell' if m==40 else 'SkylakeX')
                if m==40:env['NPY_DISABLE_CPU_FEATURES']='AVX512F,AVX512CD,AVX512_SKX,AVX512_CLX,AVX512_CNL,AVX512_ICL,AVX512_SPR'
                else:env.pop('NPY_DISABLE_CPU_FEATURES',None)
                dest=Path(tmp)/f'{m}.json';cmd=[sys.executable,str(Path(__file__).resolve())]
                for key in ('field','geometry','replay','cloud','partials','physical'):cmd.extend(('--'+key,str(getattr(a,key))))
                subprocess.run(cmd+['--worker',str(m),'--out',str(dest)],env=env,check=True)
                levels[m]=read(dest);print(m,levels[m]['maximum_Neumann_error']['display'],flush=True)
            a.out.write_text(json.dumps(dict(source=sha(Path(__file__)),field=sha(a.field),geometry=sha(a.geometry),replay=sha(a.replay),
                  cloud_folds=sha(a.cloud),matrix_fixed_point_QA=QA,inverse_fixed_point_QC=QC,levels=levels),indent=2)+'\n')
