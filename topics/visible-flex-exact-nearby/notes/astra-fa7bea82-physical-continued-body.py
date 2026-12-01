"""The R313 continued first amplitude on true 2548, its transported outer trace and its full numerator tail."""
from pathlib import Path
from fractions import Fraction as Q
from hashlib import sha256
from importlib.util import spec_from_file_location,module_from_spec
from types import SimpleNamespace
import inspect,gzip,json,sys
from flint import arb,acb

hermite_src,owner,receiver=map(Path,sys.argv[1:4]);mode=sys.argv[4]
work,p293,endpoint_receipt,reference_stage=map(Path,sys.argv[5:9]);del sys.argv[1:9]
assert mode in ('body','tail','outer')
def paid(p,digest):
    data=p.read_bytes()
    assert sha256(data).hexdigest()==digest
    return data
h=paid(hermite_src,'9e9e58a861066fdda54b39752a75284030b9f5c2f5f7d13110024dd56568d90c').decode()
paid(owner,'2ed2f6971c525130b19cc9f943bee9695d6f9634f00ee103fd37f00f2f45d4ad')
r=paid(receiver,'bc2e0de6c84f1aaced5c15237ee5491bfd050b2d23f6e9d47e572d0178cc011b').decode()
br=json.loads(paid(p293,'3f3919386aac13dbb2163177046df265d32e47a48656f7356ca161005e9f6421'))
row=json.loads(paid(endpoint_receipt,'db38d7588b246bdb6babec221b8a0238818aa7fabcd1e3fb4ad8cc452ea46864'))
reference=json.loads(gzip.decompress(paid(reference_stage,'8b0b34617bf2f4532bd8fab3adec8e064248a1b5f610b92f60b8847e75d13d99')))
assert reference['complete'] and reference['name'].startswith('complete-reference-radius-')
spec=spec_from_file_location('admitted_R300_fields',owner);F=module_from_spec(spec);spec.loader.exec_module(F)
O,W,C,q,up,zero=F.O,F.W,F.C,F.exact,F.up,F.zero
null=(zero,zero);left,right=F.left,F.right
assert reference['payload']['exact_physical_rho_cover']==F.aa['exact_max_root_distance']
H=q(Q(reference['payload']['exact_physical_rho_cover']));lo=q(Q(F.O.ROOT[0])-right)
ntail=next(b for b in reference['payload']['budgets'] if Q(b['exact_output_phi_width'])==O.WIDTH)
ntail=[arb(ntail['complete_Nraw_finite_and_tail_parts']['strip_sup'][k]['0']['complete_full_tail']['ball']).upper() for k in ('a','b')]
circ=inspect.getsource(F.circle).split('    def diff(')[0]
assert circ.count('return field(k,r,p,True)')==1
circ=circ.replace('return field(k,r,p,True)','return field(k,r,p)')
circ=circ[:circ.index('    H=[[x.scale(ii)')]
circ+="""
    # Use the exact auxiliary numerator and separately its new true-minus-auxiliary coefficient action.
    local=[]
    for i,k in enumerate(('Nraw_a','Nraw_b')):
        signed=radial_laurent(raw[k],rho,0)
        loc=Field(signed.lo,signed.c,exact(row['jets']['0']['deltaLocal'][i]))
        local.append(loc if receiving!='tail' else zero.inflate(ntail[i]))
    balance=[zero.inflate(exact(x)) for x in row['jets']['0']['deltaTransport']] if receiving!='tail' else [zero,zero]
    cut={**g,'D':dict(g['D'])}
    for k in ('a0','b0'):
        cut[k]=C.Angular(zero,zero);cut['D'][k]=zero
    for i,k in enumerate(('w1a','w1b')):
        cut[k]=C.Angular(zero.inflate(exact(row['new_exit_value'][i])),zero.inflate(exact(row['whole_angular_derivative'][i])))
        cut['D'][k]=zero.inflate(exact(row['actual_exit_material'][i]))
    return SimpleNamespace(g=g,bg=bg,words=words,base=base,local=local,balance=balance,cut=cut,
        rho=rho,phase=g['chi'].separated_mean()[1],u=actual('T').cap())
"""
ns={**vars(F),'row':row,'ntail':ntail,'receiving':mode}
exec(compile(circ,str(owner),'exec'),ns)
v=ns['circle'](left,left if mode=='outer' else right)
w=v.words;g=v.g;circle=dict(piece=2548,mode=mode,trial='analytic_2549_first_amplitude')
ji=O.ReflectedInverse(v.base,w,circle=circle,qualify_background=lambda c,w0:c==circle and w0 is w and w0.b is v.base and w.eta>0)
adj=O.adjoint_mean.coefficient_rows(w,ji);assert ji.D>0
prims={1:q(F.p281['r1']),2:q(br['bounds']['7'][3]),3:q(br['bounds']['7'][4])}
lf=q('10.611');pre=q('.571')*q('4.394308');post=q('.571')*q('7.83')
P=O.plan_bands();d=arb(1) if mode=='outer' else q(right-left)
if mode=='tail':
    # Every unsigned analytic numerator tail begins at radial order 11. Its actual absolute coefficient majorant
    # at radius H bounds the residual at rho by (rho/H)^11 times the value at H. The radial receiver is uniform.
    d=H*(1-(lo/H)**12)/12
T=v.g['T'].value;center,fluct=T.separated_mean();assert center.imag.contains(0);scalar=center.real
model=F.top/'notes/astra-fa7bea82-physical-cayley-shear.py'
ms=paid(model,'89742e365906e0c41d13cea19540b4f05944af85687f66b887e48ec88fbae8e6')
m={'__file__':str(model)};save=sys.argv[:];sys.argv[1]=str(F.p271_path)
exec(compile(ms[:ms.index(b'cuts = [97,')],str(model),'exec'),m);sys.argv[:]=save
profile=h[h.index('def wave_pair(n,lo,hi):'):h.index("helper=(F.top/")]
exec(compile(profile,str(hermite_src),'exec'),globals())
helper=(F.top/'notes/astra-fa7bea82-physical-free-collar-body.py').read_text()
nshelp=dict(W=W,O=O,arb=arb);exec(helper[helper.index('def scale_local('):helper.index('if __name__')],nshelp)
scale_local=nshelp['scale_local'];scale_row=nshelp['scale_row'];category=nshelp['category']
print(json.dumps(dict(continued=mode,actual_duration=up(d),true_D=O.low(ji.D),radial_upper=up(v.rho.upper()),
    ordinary=[up(z.cap()) for z in v.local],transport=[up(z.cap()) for z in v.balance],source_tail=[up(z) for z in ntail])),flush=True)
main=r[r.index('def costs(lo,hi):'):]
for a,b in (("mode=='body'","mode!='outer'"),
            ("nf=O.receiver.band([[x] for x in f],lo,hi,Q(2,3));me=O.receiver.scalar_band([[x] for x in means],lo,hi)",
             "nf=O.receiver.band([[x] for x in f],lo,hi,Q(2,3)) if mode!='tail' else O.receiver.zero();me=O.receiver.scalar_band([[x] for x in means],lo,hi) if mode!='tail' else arb(0)"),
            ("checkpoint=work/('R300-'+mode+'-checkpoint.json.gz')","checkpoint=work/('R313-'+mode+'-checkpoint.json.gz')"),
            ("identity=[sha256(p.read_bytes()).hexdigest() for p in (src,Path(__file__))]","identity=[sha256(p.read_bytes()).hexdigest() for p in (hermite_src,owner,receiver,Path(__file__),endpoint_receipt,reference_stage)]")):
    assert a in main;main=main.replace(a,b)
import os,math
exec(compile(main,str(receiver),'exec'),globals())
