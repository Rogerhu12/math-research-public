"""Enclose two signed material errors using the complete original controlled equation."""
import argparse
import json
from fractions import Fraction as F
from itertools import combinations, product
from pathlib import Path
from zipfile import ZipFile

import numpy as np

from r623_native_reference_material_defects import EXTRA, MASS, MODE, WEIGHTS, only
from r633_distributed_adjoint_native_defects import upward_sqrt
from r633_global_material_observation_certificate import inverse
from r633_ordered_distributed_source_defects import BETA, E_Z, MU, POST, SIGMA
from r633_signed_q_reference_primitives import D, UP, TINY, QTRACE, digest, one
from r633_weighted_material_riesz_residual import exact_riesz, global_nodes, lower_node_cost, shape_matrices

C = np.array([[6098764,-526766,1672,6],[-93810,1035693,2044,2623]],dtype=np.int64)
GRID = 2**40
SEVEN = '636fa9f80f1731b6939a9a2cdf5e4a3588828ee5902e6355e70cd38780755698'
MIX = 'd680b29cb5e66fe887c6b42a0f56d797dcb8cdbf299da4409ba0cf02caad9d93'
DIRECTIONS = [(1,0),(0,1),(1,1),(1,-1),(6098764/F(2**22),-93810/F(2**22)),
              (-526766/F(2**20),1035693/F(2**20))]


def rational(x):
    p = F(x)
    return D(p.numerator)/D(p.denominator)


def weighted_modes(rows, mode):
    y = np.zeros((len(rows),7,8),dtype=D)
    y[:,:,:6] = rows[:,:,mode]
    if mode:
        y[2031,1,7] = (1-D(.43)**2)*mode*D(.43)**(mode-1)
    else:
        y[0,0,6]=1
        y[-1,1,6]=-1
    return y


def selector_gram(rows,h,w):
    # Positive comparison weights used only to select the literal eight coefficients.
    gram = np.zeros((8,8))
    for j in range(355):
        x = weighted_modes(rows,j)
        end = np.asarray(global_nodes(x[:,:2]),dtype=float)
        weights = np.asarray(global_nodes(np.tile((h*(w[:,2]+MODE[j]**2*w[:,1])/56)[:,None],(1,2)))*MASS[j],dtype=float)
        gram += end.T@(end/weights[:,None])
        bubbles = np.asarray(x[:,2:],dtype=float).reshape(-1,8)
        weight = np.asarray((h[:,None]*np.arange(3,12,2)[None,:])/(4*w[:,0,None]*MASS[j]),dtype=float).ravel()
        gram += bubbles.T@(weight[:,None]*bubbles)
    return (gram+gram.T)/2


def choose(g,d):
    # alpha=d+C u exactly. The last two coordinates add genuine zero gauge rows.
    lift = np.zeros((8,6))
    lift[:2,:4]=C
    lift[2:6,:4]=-np.eye(4)
    lift[6:,4:]=np.eye(2)
    b = np.zeros(8); b[:2]=list(map(float,d))
    gram = lift.T@g@lift
    scale = np.maximum(1e-100,np.sqrt(np.maximum(0,gram.diagonal())))
    rhs = (lift.T@g@b)/scale
    v = -np.linalg.pinv(gram/(scale[:,None]*scale[None,:]),rcond=1e-13)@rhs/scale
    if not np.all(np.isfinite(v)):
        raise ArithmeticError('nonfinite selector')
    yield np.zeros(4,dtype=np.int64),np.zeros(2)
    for f in (.5,1.):
        u = np.rint(GRID*f*v[:4])
        if abs(u).max() > GRID/8 or abs(f*v[4:]).max()>1e6:
            continue
        yield u.astype(np.int64),np.array(f*v[4:],dtype=float)


def vertices(C,box,errors,strips,gi):
    # Every vertex in (nu,t) fixes two independent t-lines, from a strip face
    # or a coincident nu endpoint and residual endpoint. Remaining nu endpoints are explicit.
    lines=[]
    for (a,b),(lo,hi),(el,eh) in zip(C,box,errors,strict=True):
        lines += [(F(a),F(b),v-e) for v,e in product((lo,hi),(el,eh))]
    for (a,b),lo,hi in strips:
        lines.extend([(F(a),F(b),lo),(F(a),F(b),hi)])
    best=F(-1); count=0
    for (a,b,g),(c,d,k) in combinations(lines,2):
        det=a*d-b*c
        if not det:
            continue
        t=((d*g-b*k)/det,(a*k-c*g)/det)
        if any(not lo<=a*t[0]+b*t[1]<=hi for (a,b),lo,hi in strips):
            continue
        seg=[]
        for (a,b),(lo,hi),(el,eh) in zip(C,box,errors,strict=True):
            x=a*t[0]+b*t[1]
            seg.append((max(lo,x+el),min(hi,x+eh)))
        if any(l>h for l,h in seg):
            continue
        for y in product(*seg):
            count+=1
            best=max(best,sum(y[i]*gi[i][j]*y[j] for i in range(4) for j in range(4)))
    if best<0:
        raise ValueError('inconsistent or empty feedback section')
    return upward_sqrt(best),count


def prepare(root,dest):
    old = json.loads(only(root/'original','distributed-four-scalar-defects.json',POST).read_text())
    seven = json.loads(one(root/'seven','original-test-actions.json').read_text())
    if seven['outputSHA256']!=SEVEN or digest(one(root/'seven','original-test-actions.npz'))!=SEVEN:
        raise ValueError('different seven-source test')
    mixed = json.loads(only(root/'mixed','mixed-material-observation-feedback.json',MIX).read_text())
    orig = json.loads(only(root/'original','actual-controlled-distributed-source.json',mixed['completeOriginal']).read_text())
    if mixed['selectedCoefficients']!=C.tolist() or orig['defect']!=POST:
        raise ValueError('different signed material action')
    with np.load(only(root/'weights','installed-weights.npz',WEIGHTS)) as z:
        nodes=z['nodes'];principal=z['principal'].astype(D)
    with np.load(only(root/'extra','extra-physical-principal-weights.npz',EXTRA)) as z:
        if not np.array_equal(z['nodes'],nodes):
            raise ValueError('different surplus mesh')
        ext=z['extra'][z['key'].tolist().index(old['covarianceWeight'])].astype(D)
    w=principal/(2*(1+1/D('.90')))+MU
    w[:,:2]+=ext/4;w*=D('.999999')
    h=np.diff(nodes.astype(D))
    p = dest/'two-equation-rows.npy'
    rows=np.lib.format.open_memmap(p,'w+','<f8',(4119,7,355,6))
    rr=np.empty((4119,7,6),dtype=D)
    nr=np.empty((4119,3,6),dtype=D)
    zz=np.empty((4119,4),dtype=D)
    pc=np.zeros((2,6),dtype=D);pr=np.zeros_like(pc)
    start=0;records=[]
    for m in sorted((root/'qparts').rglob('native-two-wave-equations-*.json')):
        rec=json.loads(m.read_text());a,b=rec['first'],rec['end']
        if a!=start or not a<b<=4119 or rec['trace']!=QTRACE or digest(m.with_suffix('.npz'))!=rec['output']:
            raise ValueError('disconnected original q packets')
        with np.load(m.with_suffix('.npz')) as z:
            rows[a:b,:,:,:2]=z['rows'];rr[a:b,:,:2]=z['rounding']
            nr[a:b,:,:2]=z['native'];zz[a:b]=z['zdual']
            pc[:,:2]+=z['parameterCenter'];pr[:,:2]+=z['parameterRadius']+abs(z['parameterCenter'])*D('1e-14')
        start=b;records.append(rec)
    if start!=4119:raise ValueError('incomplete original q actions')
    for a,b,sha in old['inputs']:
        with np.load(only(root/'packets',f'four-adjoint-actions-{a}-{b}.npz',sha)) as z:
            rows[a:b,:,:,2:]=z['rows'];rr[a:b,:,2:]=z['arithmetic'];nr[a:b,:,2:]=z['native']
    if old['source']!=orig['load'] or len(records)!=8:
        raise ValueError('different material basis')
    pc[:,2:]=old['parameterCenter'];pr[:,2:]=old['parameterRadius']
    rows.flush()
    with ZipFile(only(root,'domain-lower.zip',orig['domainGramFile'])) as z:
        mem,=[f for f in z.namelist() if f.endswith('-global-observations.json')]
        gg=json.loads(z.read(mem));gi=inverse([[F(v) for v in row[:4]] for row in gg['gram'][:4]])
    qwidth=np.minimum(*[np.asarray(t['halfWidth'],dtype=D) for t in seven['budgets']])[:,:2]
    qwidth+=np.asarray(seven['budgets'][0]['wholeWeighted'][:2],dtype=D)*D('3.479143e-6')*D('1.503783e-9')
    yw=np.array([[rational(v)-D(o) for v,o in zip(case['radii'],old['feedback'],strict=True)]
                 for case in orig['boxes']],dtype=D)
    if np.min(yw)<0 or seven['budgets'][0]['reserve']<seven['budgets'][1]['reserve']:
        raise ValueError('wrong comparison reserve')
    source_width=np.hstack((qwidth,yw))*UP+TINY
    center=np.hstack((np.asarray(seven['center'],dtype=D)[:,:2],np.array([x['center'] for x in orig['boxes']],dtype=D)))
    return rows,rr,nr,zz,pc,pr,w,h,source_width,center,gi,orig,mixed,old,records


def run(root,out):
    out.mkdir(parents=True,exist_ok=True)
    rows,sr,native,zq,pc,pr,w,h,width,center,gi,orig,mixed,old,records=prepare(root,out)
    basis=shape_matrices()
    kz=D('.061151')*np.max(h)*np.sqrt(1+D(1062)**2)*UP
    ep=(E_Z+kz*np.sqrt(BETA)*SIGMA)*UP
    original_parameters=np.asarray(old['componentControls'],dtype=D)*UP
    yzero=np.asarray(old['zeroDerivative'],dtype=D)*UP
    vmax=np.asarray(mixed['residualYOnOriginal'],dtype=D)*UP
    selections=[]
    for lam in (D(0),D('.75'),D(1)):
        weight=((1-lam)*w+lam*(SIGMA/ep)**2)*(1-D('3e-12'))
        gram=selector_gram(rows,h,weight)
        entries=[]; X=[]
        for m,d in enumerate(DIRECTIONS):
            for ui,borders in choose(gram,d):
                u=ui.astype(D)/GRID
                alphaq=[F(v)+sum(F(int(c))*F(int(a),GRID) for c,a in zip(row,ui)) for v,row in zip(d,C)]
                if any(v.numerator.bit_length()>62 for v in alphaq):
                    continue
                alpha=np.array([rational(v) for v in alphaq],dtype=D)
                entries.append((m,ui,alpha,borders))
                X.append(np.r_[alpha,-u,borders])
        X=np.stack(X,axis=1).astype(D);sx=abs(X)
        sq=np.zeros(X.shape[1],dtype=D)
        radius=np.zeros((len(h),7,X.shape[1]),dtype=D)
        for j in range(355):
            mat=weighted_modes(rows,j)
            rhs=np.einsum('esb,bk->esk',mat,X)
            arithmetic=D('2e-13')*np.einsum('esb,bk->esk',abs(mat),sx)+TINY
            radius+=arithmetic**2/MASS[j]
            vals,_=exact_riesz(h,weight,rhs,j,basis)
            sq+=vals
        rad=np.sqrt(radius)+np.einsum('esb,bk->esk',sr,sx[:6])
        rad[2031,1]+=D('1e-12')*sx[7]
        er=np.einsum('eab,bk->eak',native,sx[:6])
        bank=np.sqrt(np.sum(er**2/weight[:,:,None],axis=(0,1)))
        end=lower_node_cost(h,weight,global_nodes(rad[:,:2]))
        bub=np.sum(rad[:,2:]**2*(h[:,None,None]*np.arange(3,12,2)[None,:,None])/(4*weight[:,0,None,None]),axis=(0,1))
        nominal=(np.sqrt(sq)+np.sqrt(end**2+bub)+bank)*SIGMA*UP+TINY
        for j,(m,ui,alpha,borders) in enumerate(entries):
            u=ui.astype(D)/GRID;s=np.r_[alpha,-u];av=abs(alpha)
            # Both original sign combinations of the two q primitives were actually measured.
            k=int(np.argmax(av));small=min(av);sign=2 if alpha[0]*alpha[1]>=0 else 3
            qz=(max(av)-small)*zq[:,k]+small*zq[:,sign]
            zero=SIGMA*np.sqrt(BETA)*(np.sqrt(np.sum(qz**2))+yzero@abs(u))*UP+TINY
            cap_delta=vmax@abs(u)*UP+TINY
            pbound=abs(pc@s)+(pr+D('2e-13')*abs(pc))@abs(s)+TINY
            param=original_parameters@pbound*UP+TINY
            signed=-center@s
            source=width@abs(s)+D('2e-13')*abs(center)@abs(s)+TINY
            total=(source+nominal[j]+zero+cap_delta+param)*UP+TINY
            price=(abs(signed)+total)*UP+TINY
            selection=dict(direction=m,lambdaValue=float(lam),u=list(map(int,ui)),den=GRID,
                           gauge=borders.tolist(),source=source.astype(float).tolist(),
                           p6=float(nominal[j]),zero=float(zero),twoParameters=float(param),
                           differenceOfV=float(cap_delta),upper=price.astype(float).tolist(),
                           intervals=[[str(F(float(v))-F(float(t*UP+abs(v)*D('2e-14')+TINY))),
                                       str(F(float(v))+F(float(t*UP+abs(v)*D('2e-14')+TINY)))] for v,t in zip(signed,total)])
            selections.append(selection)
    cert=[];A=list(zip(*C.tolist()));all_boxes=[];all_errors=[]
    for k,(case,bx) in enumerate(zip(orig['boxes'],mixed['boxes'],strict=True)):
        ctr=list(map(F,case['center']));rad=list(map(F,case['radii']));lim=list(map(F,bx['observation']))
        box=[(max(-h,c-r),min(h,c+r)) for c,r,h in zip(ctr,rad,lim)]
        width=[v-F(float(x))+F(float(y)) for v,x,y in zip(rad,old['feedback'],mixed['remaining'])]
        errors=[(c-r,c+r) for c,r in zip(ctr,width)]
        all_boxes.append(box);all_errors.append(errors)
        strips=[]
        for m,d in enumerate(DIRECTIONS):
            ints=[tuple(map(F,v['intervals'][k])) for v in selections if v['direction']==m]
            lo=max(a for a,_ in ints);hi=min(b for _,b in ints)
            if lo>hi:raise ValueError('certified intervals inconsistent')
            strips.append((d,lo,hi))
        y,n=vertices(A,box,errors,strips,gi)
        cert.append(dict(y=str(y),corners=n,intervals=[[str(a),str(b)] for _,a,b in strips]))
    # A projected feasible set can have a larger section between two Bernstein
    # controls than at either endpoint. Hull each independent genuine input
    # first, then intersect the resulting strips. This covers every common xi.
    def hull(group):
        return [(min(p[0] for p in column),max(p[1] for p in column)) for column in zip(*group,strict=True)]
    strips=[]
    for m,d in enumerate(DIRECTIONS):
        valid=[]
        for v in selections:
            if v['direction']==m:
                pairs=[tuple(map(F,t)) for t in v['intervals']]
                valid.append((min(t[0] for t in pairs),max(t[1] for t in pairs)))
        lo=max(x[0] for x in valid);hi=min(x[1] for x in valid)
        if lo>hi:raise ValueError('empty uniform signed strip')
        strips.append((d,lo,hi))
    y,n=vertices(A,hull(all_boxes),hull(all_errors),strips,gi)
    uniform=dict(y=str(y),corners=n,intervals=[[str(a),str(b)] for _,a,b in strips])
    bare=F('2.259636e-12')+upward_sqrt(F('7.082200e-11')**2+F('36.927315')*y*y)
    result=dict(signedDirections=[[str(x) for x in d] for d in DIRECTIONS],sections=cert,uniform=uniform,
                controls=selections,packets=records,y=str(y),candidate=str(bare),
                unheld=str(min(bare,F('7.104796e-10'))),held=str(min(bare+F('.0036')*F('1.503783e-9'),F('7.158933e-10'))))
    p=out/'two-actual-signed-wave-errors.json';p.write_text(json.dumps(result,sort_keys=True)+'\n')
    print('TWO_SIGNED_MATERIAL_ERRORS',json.dumps(dict(y=float(y),candidate=float(bare),sections=cert,uniform=uniform,sha=digest(p)),sort_keys=True),flush=True)
    del rows
    (out/'two-equation-rows.npy').unlink()


if __name__ == '__main__':
    p=argparse.ArgumentParser()
    p.add_argument('root',type=Path);p.add_argument('out',type=Path)
    a=p.parse_args();run(a.root,a.out)
