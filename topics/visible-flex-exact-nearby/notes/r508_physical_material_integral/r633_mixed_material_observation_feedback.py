"""Test the four distributed defects after isolating their two original wave components."""
import argparse
import gzip
import json
from fractions import Fraction as Q
from itertools import product
from pathlib import Path
from zipfile import ZipFile

import numpy as np

from r623_native_reference_material_defects import EXTRA, MASS, WEIGHTS
from r633_distributed_adjoint_native_defects import upward_sqrt
from r633_global_material_observation_certificate import inverse
from r633_new_meridian_native_actions import FULL,full_rates
from r633_ordered_distributed_source_defects import BETA,E_Z,MU,ORIGINAL,POST,SIGMA
from r633_zero_gauge_distributed_section import checked_file,find

D=np.longdouble
UP=D('1.000002')
TINY=D('1e-95')
J=3*np.arange(355,dtype=D)
C=np.array([[6098764,-526766,1672,6],[-93810,1035693,2044,2623]],dtype=D)
QCAP=('5.8989046e-7','5.7617856e-7','5.6333960e-7')
PROOF='7f746713d8acc76213d797336b86b5a856a260d70b8a3528e53e8f66f94af5e7'
FEATURE='68ea1b5d3d0b2afe0563ef2177f71d1d58f509f12a0ddc684b0fde71d3b6d868'


def read(root,name,sha):
    return json.loads(checked_file(find(root,name),sha).read_text())


def rd(q):
    q=Q(q)
    return D(q.numerator)/D(q.denominator)


def enc(a):
    return np.asarray(np.abs(a)*UP+TINY,dtype=float).tolist()


def norm3(c,r,h):
    # Signed Legendre coefficients of the field and its physical time derivative.
    # The conversion and summation errors are paid from the uncombined entry sizes.
    p=np.zeros_like(c);v=np.zeros_like(c)
    pr=np.zeros_like(c);vr=np.zeros_like(c)
    v[0]=(c[0]+c[1])/2;v[1]=(c[1]-c[0])/2
    vr[:2]=(r[0]+r[1])/2
    p[0]=2*v[1]/h;pr[0]=2*vr[1]/h
    for k in range(2,7):
        t=c[k]/(2*k-1);u=r[k]/(2*k-1)
        v[k]+=t;v[k-2]-=t;vr[k]+=u;vr[k-2]+=u
        p[k-1]=2*c[k]/h;pr[k-1]=2*r[k]/h
    weights=h/(2*np.arange(7)+1)
    mass=weights[:,None,None]*MASS[None,:,None]
    p=abs(p)+pr;v=abs(v)+vr
    return np.stack([np.sqrt(np.sum(mass*x*x,axis=(0,1))) for x in (p,v*J[None,:,None],v)])*UP+TINY


def pair(a,fa,b,fb,trace):
    # fa,fb are indices into columns of the local component and trace arrays.
    bulk=np.einsum('eai,eaj->ij',a[:,:,fa],b[:,:,fb],optimize=False)
    caps=sum(v*np.outer(trace[k,fa],trace[k,fb]) for k,v in enumerate((D('.00015'),D('.00012'))))
    return (bulk+caps)*UP+TINY


def run(root,out):
    section=read(root,'zero-gauge-distributed-section.json',PROOF)
    signed=read(root,'actual-controlled-distributed-source.json',ORIGINAL)
    old=read(root,'distributed-four-scalar-defects.json',POST)
    rawsummary=read(root/'Y','summary.json','b57e72df1a84e7d100488212001acde571430d92b5c7b82ebbcf76e93cbc33a6')
    nodes=np.load(checked_file(find(root/'Y','nodes.npy'),rawsummary['files']['nodes.npy']))
    Y=np.load(checked_file(find(root/'Y','values.npy'),rawsummary['files']['values.npy']),mmap_mode='r')
    qdir=root/'waves'/'trace'
    q=np.load(checked_file(qdir/'values.npy','7a79be04eac725c993d56b7f459c6248565dcc6e5306f30a65c758922519eaad'),mmap_mode='r')
    current=[]
    for a,side in enumerate(('S','N')):
        meta=rawsummary['parts'][a]
        current.append(np.load(checked_file(find(root/side,'interiors.npy'),meta['files']['interiors.npy']),mmap_mode='r'))
    exact=np.array([[[rd(v) for v in pair] for pair in row] for row in section['inverse']])
    inv=exact.mean(axis=2);rad=(exact[:,:,1]-exact[:,:,0])/2+abs(inv)*D('2e-16')+TINY
    # The columns are q, signed v=Y-qC, and signs of v times the true interval inverse L.
    base=np.block([[np.eye(2),-C],[np.zeros((4,2)),np.eye(4)]]).astype(D)
    split=base[:,2:]
    tran=np.column_stack((base,split@inv));dtran=np.zeros_like(tran)
    dtran[:,6:]=abs(split)@(rad+abs(inv)*D('1e-15'))+TINY
    comp=np.zeros((4119,3,10),dtype=D);trace=np.zeros((2,10),dtype=D)
    start=0
    for g in range(8):
        part=root/'waves'/'interior'/f'real-meridian-trial-interiors-{g}-47962796091'
        meta=json.loads((part/'summary.json').read_text())
        a,b=meta['first'],meta['end']
        if a!=start or not a<b<=4119:raise ValueError('omitted wave cells')
        qin=np.load(checked_file(part/'interiors.npy',meta['interiorSha256']),mmap_mode='r')
        for e in range(a,b):
            side=int(e>=2032);row=e-(2032 if side else 0)
            qraw=np.concatenate((q[e:e+2],qin[e-a]))[:,:,[1,3]]
            yraw=np.concatenate((Y[e:e+2],current[side][row]))
            field=np.concatenate((qraw,yraw),axis=2).astype(D)
            nominal=field@tran
            scale=abs(field)@(abs(tran)*D('2e-15')+dtran)+TINY
            h=D(nodes[e+1])-D(nodes[e])
            comp[e]=norm3(nominal,scale,h)
            if e in (0,4118):
                ep=int(e==4118)
                value=abs(nominal[ep])+scale[ep]
                trace[ep]=np.sqrt(np.sum((MASS*np.sqrt(1+J*J))[:,None]*value**2,axis=0))*UP+TINY
        start=b
    if start!=4119 or np.finfo(D).nmant<63:raise ValueError('incomplete physical material or unsupported arithmetic')
    f=full_rates(checked_file(find(root/'geo','full-material-coefficient-budgets.json.gz'),FULL),nodes)
    f[:,2]+=D('2.09')/D('.242')*D('1.886e-9')
    f[:,3]+=3*D('1.726')**2*D('2.09')/D('.612')*D('1.886e-9')
    feature=checked_file(find(root,'energies.bin'),FEATURE).read_bytes()
    if feature[:8]!=b'MEREN001':raise ValueError('missing real material coefficient allowances')
    bank=np.frombuffer(feature,dtype='<f8',offset=8).reshape(4119,12)
    if not np.array_equal(nodes[:-1],bank[:,0]) or not np.array_equal(nodes[1:],bank[:,1]):raise ValueError('different geometry clock')
    coeff=(f+bank[:,8:12].astype(D))*UP+TINY
    d,m,g,v=coeff.T[:,:,None]
    tau,ang,val=comp.transpose(1,0,2)
    action=np.stack((d*tau+m*ang,m*tau+g*ang,v*val),axis=1)*UP+TINY
    with np.load(checked_file(find(root,'installed-weights.npz'),WEIGHTS)) as z:
        if not np.array_equal(z['nodes'],nodes):raise ValueError('different material reserve')
        principal=z['principal'].astype(D)
    with np.load(checked_file(find(root,'extra-physical-principal-weights.npz'),EXTRA)) as z:
        if not np.array_equal(z['nodes'],nodes):raise ValueError('different angular surplus')
        ext=z['extra'][z['key'].tolist().index(old['covarianceWeight'])].astype(D)
    w=principal/(2*(1+1/D('.90')))+MU
    w[:,:2]+=ext/4;w*=D('.999999')
    if np.min(w)<=0:raise ValueError('nonpositive physical reserve')
    h=np.diff(nodes.astype(D))
    kz=D('.061151')*np.max(h)*np.sqrt(1+D(1062)**2)*UP
    ep=(E_Z+kz*np.sqrt(BETA)*SIGMA)*UP
    trace_norm=E_Z/np.sqrt(np.tanh(nodes[-1]-nodes[0]))*UP
    caps=(D('.00015')*trace[0]+D('.00012')*trace[1])*UP
    # Native FFT/evaluation rounding on the full original Y remains a separate charge.
    n2=np.zeros(4,dtype=D);end=0
    for a,b,sha in old['inputs']:
        if a!=end:raise ValueError('gap in native arithmetic coverage')
        with np.load(checked_file(find(root/'packets',f'four-adjoint-actions-{a}-{b}.npz'),sha)) as z:
            if z['native'].shape!=(b-a,3,4):raise ValueError('wrong native axes')
            n2+=np.sum(z['native'].astype(D)**2/w[a:b,:,None],axis=(0,1))
        end=b
    if end!=4119:raise ValueError('missing native arithmetic')
    v_source=np.full(4,np.inf,dtype=D);choices=[]
    for n in range(33):
        lm=D(n)/32
        wt=((1-lm)*w/SIGMA**2+lm/ep**2)*(1-D('1e-10'))
        vv=np.sqrt(np.sum(action[:,:,2:6]**2/wt[:,:,None],axis=(0,1)))+caps[2:6]*trace_norm
        choices.append(enc(vv));v_source=np.minimum(v_source,vv)
    # Only the already certified pure Riesz source acts on z. The true q on Pw uses
    # an ordinary flat H1 denominator. Free-end H^(1/2) trace has norm sqrt(coth L).
    qnorm=(np.sqrt(np.sum(action[:,:,:2]**2,axis=(0,1)))+
           caps[:2]/np.sqrt(np.tanh(nodes[-1]-nodes[0])))*UP
    qV=pair(action,slice(0,2),comp,slice(6,10),trace)
    # P6 projection of a free-end H1 gauge representer costs at most 1+kz:
    # derivative contraction, then the zero-derivative orthogonal component's mass+angle.
    gaugeNorm=np.sqrt([rd(x[1]) for x in section['gaugeRepresenterNormSquared']])*UP
    lift=np.array([[max(abs(rd(v)) for v in a) for a in row] for row in section['gaugeLift']])*UP
    gaugeH=gaugeNorm@lift*UP
    qc=np.array([[rd(Q(QCAP[0])),rd(Q(QCAP[1]))],[rd(Q(QCAP[1])),rd(Q(QCAP[2]))]])*UP
    cq=abs(C@inv)+abs(C)@rad+(abs(C)@abs(inv))*D('1e-14')
    # Complete QQ prices were proved for Q versus Q. Pay both possible free-cap
    # actions on those two vectors again; this also covers the volume-only convention.
    for side,v in enumerate((D('.226'),D('.144'))):
        qc+=2*v*np.outer(trace[side,:2],trace[side,:2])
    obs=(abs(C).T@(qc@cq+qV+np.outer(qnorm,(1+kz)*gaugeH)))*UP
    qhard=abs(C).T@qnorm*UP
    fixed=(v_source+SIGMA*(np.asarray(old['referenceRiesz'],dtype=D)+np.asarray(old['rounding'],dtype=D)+
              np.sqrt(n2)+np.sqrt(BETA)*np.asarray(old['zeroDerivative'],dtype=D))+
              np.asarray(old['parameterFeedback'],dtype=D))*UP+TINY
    sh=np.array([rd(x) for x in section['sectionH1Upper']])*UP
    # For w=z-S nu, its actual scalar load is r-A S nu. Its physical gauge data
    # vanish exactly by construction. Price A S separately in the millionth-shift reserve.
    hcoeff=sh+kz*gaugeH
    with ZipFile(find(root,'domain-lower.zip')) as z:
        s,=[p for p in z.namelist() if p.endswith('-global-observations.json')]
        gram=json.loads(z.read(s))
    if gram['key']!='domain' or gram['proposal']!=old['source']:raise ValueError('unrelated four-observation Gram')
    gi=inverse([[Q(y) for y in r[:4]] for r in gram['gram'][:4]])
    def norm(box):
        return upward_sqrt(max(sum(gi[i][j]*box[i]*box[j]*ss[i]*ss[j] for i in range(4) for j in range(4))
                               for ss in product((-1,1),repeat=4)))
    wm=(principal/34+MU)*(1-D('1e-10'))
    beta0=D(306)/D('.0998')
    flatSigma=np.sqrt(1/np.min(wm)+beta0*(1+kz*kz))*UP
    dy=np.sqrt(np.max(w/wm)*np.array(old['ordinary'],dtype=D)**2+
               beta0*np.array(old['zeroDerivative'],dtype=D)**2)*UP
    bds=np.asarray(old['borders'],dtype=D)
    bnorm=np.sqrt(np.sum(bds**2*gaugeNorm[:,None]**2,axis=0))*UP
    ell=np.sqrt(np.array([rd(gram['gram'][i][i]) for i in range(4)]))*UP
    geom=checked_file(find(root/'geo','full-material-coefficient-budgets.json.gz'),FULL)
    with gzip.open(geom,'rt') as stream:
        js=json.load(stream)
    # Full true W, F, curvature and 1/C, including the angular type correction,
    # are needed for the nonpolynomial gauge lift. No P6 time RMS enters here.
    anorm=D(0)
    for item in js['rows']:
        back,actual=item['B'],item['G']
        ac=D(back['C'])+D('1.001e-5'); ax=D('8.216301');am=D('1.475019')
        cur=abs(D(actual['K'])); rawF=ax*ac+am*am+cur*D('7.278')
        anorm=max(anorm,D('2.090')*(ac+am),D('2.090')*(ax+am+rawF/D('.242')),
                  D('2.090')*D('1.726')**2*(2*cur+3*rawF/D('.612')))
    # The two full free polar maps are bounded by their principal multipliers
    # plus the R608 H^(1/2) errors, including the angular mean.
    anorm=(anorm+D('.371')/np.tanh(nodes[-1]-nodes[0]))*UP
    sigmaSection=((flatSigma*(ell+bnorm)+dy)@(abs(inv)+rad)+flatSigma*anorm*gaugeH)*UP
    reports=[]
    for sb in signed['boxes']:
        center=list(map(Q,sb['center']))
        original=[Q(x) for x in sb['radii']]
        source=[x-Q(float(y)) for x,y in zip(original,old['feedback'],strict=True)]
        if min(source)<0:raise ValueError('original radius does not contain model')
        b0=[abs(a)+r for a,r in zip(center,original,strict=True)]
        box=b0[:]
        for _ in range(32):
            y=norm(box);Z=min(Q('7.082200e-10'),upward_sqrt(Q('7.082200e-11')**2+Q('36.927315')*y*y))
            n=np.array([rd(x) for x in box])
            whole=rd(Z)+sh@n
            kernel=(D('7.082200e-14')+sigmaSection@n)*D(1000)
            p=(min(whole,kernel)+kz*(np.sqrt(BETA)*SIGMA+gaugeH@n))*UP
            price=(fixed+obs@n+qhard*p)*UP+TINY
            nxt=[min(v,abs(a)+r+Q(float(t))) for v,a,r,t in zip(box,center,source,price,strict=True)]
            if nxt==box:break
            box=nxt
        reports.append(dict(observation=[str(x) for x in box],norm=str(norm(box)),initial=[str(x) for x in b0]))
    result=dict(completeOriginal=ORIGINAL,section=PROOF,components=['tau','angle','value'],
                selectedCoefficients=C.tolist(),mixedVolumeOnStoredQ=enc(qV),trueQQ=enc(qc),
                fourFeedback=enc(obs),hardOrdinary=enc(qhard),qHard=enc(qnorm),remaining=enc(fixed),
                residualYOnOriginal=enc(v_source),sourceWeights=choices,sectionNorm=enc(sh),
                oldPhysicalSource=enc(np.asarray(old['feedback'],dtype=D)),normalizedGaugeH=enc(gaugeH),reserveForSection=enc(sigmaSection),
                fullPhysicalForm=float(anorm),hardScalarResidual=float(D('7.082200e-14')),
                trueRange='Both-zero-gauge section S only; the physical parameter rows are paired with the original z.',
                boxes=reports)
    result['selectedCoefficients']=C.astype(int).tolist()
    out.mkdir(parents=True,exist_ok=True)
    target=out/'mixed-material-observation-feedback.json'
    target.write_text(json.dumps(result,sort_keys=True)+'\n')
    import hashlib
    print('MIXED_DISTRIBUTED_GAUSS_OBSERVATIONS',json.dumps({k:result[k] for k in
          ('fourFeedback','hardOrdinary','qHard','remaining','residualYOnOriginal','normalizedGaugeH','boxes')}),
          hashlib.sha256(target.read_bytes()).hexdigest(),flush=True)


if __name__=='__main__':
    ap=argparse.ArgumentParser()
    ap.add_argument('root',type=Path);ap.add_argument('out',type=Path)
    args=ap.parse_args()
    run(args.root,args.out)
