"""Uniform true-primitive cost from the zeroth-order conservative Codazzi law."""
import math
import numpy as np

def primitive_cost(rows,header,nu,maximum_scaled_error):
    M,J,N,d=map(int,header[:4]);dt=abs(header[4])*(1+3e-12)
    if list(rows[:,0].astype(int))!=list(range(J)):raise ValueError('incomplete primitive input')
    # The supplied nu encloses the true weight. Subtract .002 to cover both
    # one-sided dyadic states at every restart using the .001 bootstrap.
    v=np.asarray(nu,dtype=np.longdouble)-.002
    if min(v)<=0:raise ArithmeticError('primitive denominator')
    up=lambda x:np.abs(x)*(1+5e-12)+1e-280
    e=up(maximum_scaled_error)
    a2=1.323
    n0,n,A=rows[:,1],rows[:,2],rows[:,5]
    hu=rows[:,14];ru,rv=rows[:,8],rows[:,11]
    ju,jv=rows[:,22],rows[:,25]
    cut=J//2
    integrand=np.zeros(J,dtype=np.longdouble)
    early=A*((2*hu+n*e)*n/v+n*n+hu**2/v**2)
    ratio=np.full(J,2.,dtype=np.longdouble)
    positive=n0>0
    ratio[positive]=np.minimum(2.,up(A[positive]/n0[positive]))
    late=A*(2*hu+e)/v+A*n+ratio*(hu/v)**2
    integrand[:cut]=early[:cut];integrand[cut:]=late[cut:]
    radial=up(2*a2*dt*e*np.sum(integrand,dtype=np.longdouble))
    residual=up(math.pi/2*a2*dt*np.sum((ru+hu/v*rv)/v,dtype=np.longdouble))
    jump=up(math.pi/2*a2*np.sum((ju+hu/v*jv)/v,dtype=np.longdouble))
    return dict(oscillation=float(up(radial+residual+jump)),radial=float(radial),
                continuousResidual=float(residual),dyadicJumps=float(jump))

def main(input_path,libpath,trial_path,cost_path,paths):
    import hashlib,json,sys
    from pathlib import Path
    from importlib.util import spec_from_file_location,module_from_spec
    def load(name,suffix):
        f=Path(__file__).with_name('2026-12-05-a95a6ced-'+suffix)
        s=spec_from_file_location(name,f);m=module_from_spec(s);s.loader.exec_module(m);return m
    aud=load('slabs','negative-jet-slab-check.py');packed=load('packed','negative-jet-paired-roundoff.py')
    weight=load('weighted','negative-jet-weighted.py')
    M,J,N,d,h,rt,re,fe,rho,F,rad=aud.read(input_path);fj=aud.W(F,3);clock=fj+fe
    digest=hashlib.sha256(Path(input_path).read_bytes()).hexdigest()
    if digest!='16be6e6de1cab00c5ffa3fd8a7b751203d20a66a0d449655153981de41bb0887':raise ValueError('different donor')
    parts=sorted([np.load(p) for p in paths],key=lambda x:int(x['rows'][0,0]))
    rows=[];past=None;fields=[]
    for z in parts:
        if str(z['inputSHA'])!=digest:raise ValueError('different block')
        if past is None:
            if not np.array_equal(z['entry'],np.stack([0*rho,-rho]).astype(complex)):raise ValueError('initial')
        else:
            jump=np.abs(z['entry']-past)
            cost=np.array([aud.mat(aud.W(q,3),.65,clock)[:3] for q in jump])
            rows[-1][-1,22:28]=aud.up(rows[-1][-1,22:28]+cost.ravel())
        rows.append(z['rows'].copy());past=z['exit']
    if len(parts)!=8:raise ValueError('incomplete')
    rows=np.vstack(rows);rows=np.stack([packed.augment(r,rad[int(r[0])],fj,fe,M,N) for r in rows])
    old=json.loads(Path(cost_path).read_text());trials=json.loads(Path(trial_path).read_text())
    if (old['M'],old['J'],old['N'])!=(M,J,N) or trials['rawRimSHA256']!='3369677831517a6198f641d8a94821e3070d085e9cd56d88dda7f0604f16687d':raise ValueError('different rim')
    if trials['costsSHA256']!=hashlib.sha256(Path(cost_path).read_bytes()).hexdigest():raise ValueError('different endpoint receipt')
    nu=weight.lower_profile(rows,parts,F,M,N,aud.up(h),libpath)
    # Use the independently certified pointwise zeroth-order R400 maximum.
    v=primitive_cost(rows,parts[0]['header'],nu,8.964e-10)
    # Every old trial booked pi*e_B*K0 in its primitive cost before
    # multiplication by 1.323. Subtract a strict lower bound on this
    # deterministic positive charge and add the independent true cost.
    book=(1-5e-12)*1.323*math.pi*old['dB']*float(clock[0])
    new={}
    for size,t in trials['trials'].items():
        upper=t['outwardReport']['oscillation']
        residual=upper-book
        if residual<0:raise ArithmeticError('primitive ledger')
        new[size]=float(aud.up(residual+v['oscillation']+2e-15))
    print(json.dumps(dict(method='full conservative Codazzi',cost=v,trials=new,
              oldBookedLower=book,minimumPhysicalWeight=float(min(nu)),
              exactTrialsSHA256=hashlib.sha256(Path(trial_path).read_bytes()).hexdigest())))
if __name__=='__main__':
    import sys
    main(*sys.argv[1:5],sys.argv[5:])
