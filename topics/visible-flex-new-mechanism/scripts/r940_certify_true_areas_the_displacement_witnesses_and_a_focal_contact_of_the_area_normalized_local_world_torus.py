"""Enclose the exact integrals actually defining the local world's common area."""
from fractions import Fraction as F
from pathlib import Path
import json,os,subprocess
import numpy as np
from flint import arb,ctx
import r940_bound_the_two_complementary_period_energies_of_the_corrected_thick_torus_by_holomorphic_patch_quadrature as quadrature
import r940_change_the_continuously_thick_torus_by_local_world_maps_under_both_harmonic_periods_prescribed_area_density_and_real_focal_contacts as local
dom=quadrature.dom
first=dom.first
A=first.A
def ff(x):return F.from_float(float(x))
def dot(a,b):return first.dot(a,b)
def add(a,b):return first.plus(a,b)
def mul(c,x):return first.scale(c,x)
def six(W,g,L):
    Z=[first.mv(L,v) for v in W]
    for p,n,c,iv in g:
        d=first.minus(W[0],p);k=(-iv*dot(d,d)/2).exp()*c
        vals=[k]+[-k*iv*dot(d,w) for w in W[1:3]]
        for idx,(i,j) in enumerate(((1,1),(1,2),(2,2)),3):
            vals.append(k*(iv*iv*dot(d,W[i])*dot(d,W[j])-iv*(dot(W[i],W[j])+dot(d,W[idx]))))
        Z=[add(w,mul(v,n)) for w,v in zip(Z,vals)]
    return Z
def scalar(x):
    U=2**40
    if x==0:return ['0','0']
    return [str(int(a*U)) for a in (dom.lower(x,U),dom.upper(x,U))]
def flat(x):
    if isinstance(x,(list,tuple)):return sum((flat(v) for v in x),[])
    return scalar(x)
def matrix(c,basis):
    return [[A(int(i==j))+sum(A(ff(v[i,j]))*k for v,k in zip(basis,c)) for j in range(3)] for i in range(3)]
def store_maps(mp,localmap,gauss):
    q=[];o=mp.under
    def put(x):q.append(' '.join(flat(x)))
    put(o.Aworld);put(mp.lin);put(mp.s);q.append(str(len(o.one)))
    for c,b,k in o.one:put([c,b,first.imul(k,first.eye()),mp.u1])
    q.append(str(len(o.two)))
    for c,b,m in o.two:put([c,b,m,mp.u2])
    q.append(str(len(mp.c)))
    for i,(p,n,k) in enumerate(zip(mp.p,mp.n,mp.c)):put([p,n,mp.inv[i%2],k])
    Path('true-world-intervals.txt').write_text('\n'.join(q)+'\n');q.clear()
    put(localmap);q.append(str(len(gauss)))
    for p,n,c,iv in gauss:put([p,mul(c,n),[[arb(0)]*3 for k in range(3)],iv])
    Path('real-local-field.txt').write_text('\n'.join(q)+'\n')
def floors(x):
    return [str(dom.lower(x,10**11)),str(dom.upper(x,10**11))]
def main():
    ctx.prec=144;part=int(os.environ['TRUE_PART']);state=int(os.environ['TRUE_STATE'])
    cfg=np.load(next(Path('new-physical').rglob('local-equal-area-world-torus-with-two-period-and-unfiltered-harmonic-moment-controls.npz')))
    report=json.loads(next(Path('new-physical').rglob('actual-area-normalized-nonconformal-torus-period-density-and-focal-results.json')).read_text())
    bad=min(report['knots']+report['independent'],key=lambda x:x['focal'])
    states=[0,16,int(round(16*bad['t']))];kt=states[state];t=F(kt,16)
    if state==2 and kt in (0,16):
        Path('reused-endpoint-area-and-contact.json').write_text(json.dumps(dict(duplicate=kt,state=state,part=part)))
        print('REUSED ENDPOINT',kt,part);return
    z=np.load(next(Path('genuine-repair').rglob('actual-focal-repair-field-on-the-whole-registered-torus.npz')))
    w=first.driver.World();mp=dom.Map(w,z['controls'],z['labels'],t)
    co=first.blend(cfg['coef'],t);M=matrix(co[:5],cfg['affine_basis'])
    inv=1/A(ff(cfg['width']))**2;gauss=[]
    for label,k in zip(cfg['labels'],co[5:]):
        W=mp.true_six(tuple(ff(x) for x in label));gauss.append((W[0],first.unit(first.cross(W[1],W[2])),k,inv))
    bound=F(0)
    for row in cfg['coef']:
        mat=matrix([A(ff(v)) for v in row[:5]],cfg['affine_basis'])
        b=dom.frob(first.ma(mat,first.eye(-1)))+(-arb(1)/2).exp()*sum(A(abs(ff(v))) for v in row[5:])*inv.sqrt()
        bound=max(bound,dom.upper(b,10**12))
    bound=A(bound)
    store_maps(mp,M,gauss)
    if part==0:
        ph=local.h.grid(171,89,(.629,.247));src=local.h.pieces(mp)
        W=np.concatenate([local.physical(mp,src,q) for q in np.array_split(ph,11)]);C=local.physical(mp,src,cfg['labels'])
        f=W+np.einsum('pijk,k->pij',local.bank(W,C),np.asarray(co,float));ks=local.scalar(f);pt=ph[np.argmax(ks)]
        Fw=six(mp.true_six(tuple(ff(x) for x in pt)),gauss,M);T=np.array(Fw[1:3],object);N=first.unit(first.cross(*T))
        G=T@T.T;H=np.array([dot(v,N) for v in Fw[3:]],object)[[0,1,1,2]].reshape(2,2)
        from scipy.linalg import eigh
        ev,U=eigh(np.asarray(H,float),np.asarray(G,float));v=np.array([A(ff(x)) for x in U[:,np.argmax(abs(ev))]],object)
        kappa=abs((v@H@v)/(v@G@v));directed=dict(time=str(t),focal_parameter=pt.tolist(),raw_abs_normal_curvature=floors(kappa),world_derivative_upper=str(dom.upper(bound,10**10)))
        if kt in (0,16):
            end=kt//16;ep=local.h.registered.ep
            old,marks=ep.marked(mp,end,w);uv=[[F(v) for v in q] for q in marks['raw_centers']]
            Y=[six(mp.true_six(tuple(x)),gauss,M)[0] for x in uv];er=(1+bound)*(arb(ff(marks['world_radius']).numerator)/ff(marks['world_radius']).denominator*(1+arb(1)/10**7)+arb(1)/10**18)
            chord=dom.length(first.minus(*Y))+arb(0,float(er)*2.0000001)
            directed['marked_raw_chord']=floors(chord)
            pr=json.loads(next(Path('genuine-repair').rglob('actual-focal-repair-and-both-time-endpoint-witnesses.json')).read_text())
            ij=pr['independent']['sampled_diameter_labels'][-1]
            points=[six(mp.true_six(tuple(ff(v) for v in a)),gauss,M)[0] for a in ij]
            directed['raw_diameter_witness']=floors(dom.length(first.minus(*points)))
        Path('true-unscaled-physical-contacts-and-marks-'+str(kt)+'.json').write_text(json.dumps(directed))
        print('TRUE MATERIAL CONTACT '+json.dumps(directed,separators=(',',':')),flush=True)
    den=mp.under.denom;D=2**40
    with open('world-and-trial-patches.bin','wb') as f:
        for i in range(24*part,24*(part+1)):
            for j in range(32):
                P=mp.under.data[i,j].astype(object);W=np.zeros((6,6,4),dtype='<i8');W[:,:,:3]=np.asarray((2*P*D+den)//(2*den),dtype=np.int64)
                if np.max(abs(W))>=2**52:raise OverflowError('world rounding')
                W.tofile(f)
    quadrature.gauss()
    core=next(Path('scripts').glob('r940_enclose_material_subpatches_of_the_repaired_torus_under_all_three_world_derivatives_using_interval_bernstein_nets.cpp')).read_text()
    Path('area-composed-outer-cauchy.cpp').write_text(core[:core.index('using V=array<I,3>')]+Path(__file__).with_suffix('.cpp').read_text())
    subprocess.run(['g++','-std=c++17','-O3','-fno-fast-math','-ffp-contract=off','area-composed-outer-cauchy.cpp','-o','area-analytic'],check=True)
    subprocess.run(['./area-analytic',str(kt),str(part),str(24*32)],check=True)
if __name__=='__main__':main()
