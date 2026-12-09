"""The complete original lower and upper meridian at a new common shift."""
import argparse
import hashlib
import io
import json
from fractions import Fraction as F
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from r633_higher_material_shift import PACKETS, TESTS, ID, SIGNATURE, SCALE, N, LocalBody, packet, field_error, common_matrix
from material_terminal_matched_segment import run as segment
from material_terminal_merge_backward import close, inertia
from material_terminal_selected_interface_gram import LOW, HIGH
from r623_ordered_turn_material_reactions import original_inputs, only
from r607_south_physical_dtn import digest
from r623_negative_material_loads import MESH_SHA

SHIFT=2.13e-6
TARGET=F('1e-6')
PERT=F('2.253431e-10')+F('1e-14')
DELTA=F(1,1024)
GRAM_UP=((F('64.62291186114655')+F('4e-9'),-F('5.585914324582497')),
         (-F('5.585914324582497'),F('61.39305524950136')+F('4e-9')))
Z_FEE=F('8.473978e-16')

def face_name(side):
    if side not in (-1,1):raise ValueError('invalid directed face')
    return 'lower' if side==-1 else 'upper'

def panels(root,j,side,out):
    label=face_name(side)
    a,b,nodes,body,radius=packet(only(root,'material-q-riesz-%02d.npz'%j),j)
    material=original_inputs(root,side)
    src=SimpleNamespace(body=LocalBody(a,body),cols=2,scale=SCALE,sha=SIGNATURE)
    out.mkdir(exist_ok=True,parents=True)
    bounds=sorted(set([a,b]+list(range(a+44,b,44))+([2032] if a<2032<b else [])))
    parts=[]
    for left,right in zip(bounds,bounds[1:]):
        target=out/('%s-%04d-%04d.npz'%(label,left,right))
        opts=SimpleNamespace(**material,first=left,end=right,which=side,scale=6,slices=5,
            source_arrays=None,source_hashes=[],source_scale=SCALE,out=target)
        segment(opts,source=src,directed_material_shift=SHIFT)
        parts.append([left,right,target.name,digest(target)])
    np.save(out/('nodes-%02d.npy'%j),nodes,allow_pickle=False)
    result=dict(side=side,packet=j,first=a,end=b,inputSHA=PACKETS[j][3],materialShift=SHIFT.hex(),
                rieszIdentity=ID,feeSquared=field_error(nodes,radius),parts=parts)
    (out/('dual-%s-%02d.json'%(label,j))).write_text(json.dumps(result,sort_keys=True)+'\n')
    print('HIGHER_MATERIAL_SHIFT_PANELS',json.dumps(result,sort_keys=True),flush=True)

def blocks(root,side):
    label=face_name(side)
    parts=[];edges=[];fees=np.zeros(2,np.longdouble);saved=[]
    for j,(_,a,b,sha) in enumerate(PACKETS):
        p=only(root,'dual-%s-%02d.json'%(label,j))
        v=json.loads(p.read_text())
        if (v['packet'],v['first'],v['end'],v['inputSHA'],v['materialShift'],v['rieszIdentity'])!=(
                j,a,b,sha,SHIFT.hex(),ID):
            raise ValueError('foreign directed graph')
        if v['side']!=side:raise ValueError('wrong face')
        nd=np.load(p.parent/('nodes-%02d.npy'%j),allow_pickle=False)
        if len(nd)!=b-a+1 or (edges and edges[-1][-1]!=nd[0]):raise ValueError('different meridian')
        edges.append(nd);fees+=np.array(v['feeSquared'],np.longdouble)
        last=a
        for l,r,name,expected in v['parts']:
            target=p.parent/name
            if l!=last or not l<r<=b or digest(target)!=expected:raise ValueError('incomplete higher-shift graph')
            last=r;parts.append(target);saved.append([l,r,expected])
        if last!=b:raise ValueError('missing last new graph')
    nodes=np.concatenate([t[:-1] for t in edges]+[edges[-1][-1:]])
    serial=io.BytesIO();np.save(serial,nodes,allow_pickle=False)
    if hashlib.sha256(serial.getvalue()).hexdigest()!=MESH_SHA:raise ValueError('different R606 nodes')
    price=F(float(sum(fees)*(1+1e-9)+1e-250))
    return parts,nodes,price,saved


def close_face(root,side):
    files,nd,fee,parts=blocks(root,side)
    src=SimpleNamespace(cols=2,scale=SCALE,cut=np.zeros((2,N,2)),sha=SIGNATURE)
    spec=dict(which=side,scale=6,table=LOW if side<0 else HIGH,directedMaterialShift=SHIFT.hex())
    matrix,gram,count,field,port=close(side,files,np.column_stack((nd[:-1],nd[1:])),5,matched=(spec,src))
    return dict(nd=nd,fee=fee,parts=parts,matrix=matrix,gram=gram,count=count,
                field=F(float(field)),port=port)

def joint_matrix(low,up,c,orientation):
    # Lower: two physical, eight old Kq, two actual Riesz, two gauges.
    # Upper: two physical, two actual Riesz, two gauges. The upper is subtracted.
    # orientation=+1 makes the passive columns pair with L(v)-L(u), the range projection.
    # orientation=-1 pairs with L(v)+L(u), the domain projection.
    if orientation not in (-1,1):raise ValueError('invalid projection orientation')
    physical=[0,1,4,5]
    U=up['matrix'];pp=up['port']
    if len(U)!=6 or len(pp)!=6 or len(low['matrix'])!=14: raise ValueError('wrong terminal shape')
    U4=[[U[i][j] for j in physical] for i in physical]
    a=common_matrix(low['matrix'],low['gram'],low['port'],U4,[F(float(pp[i])) for i in physical])
    # Restore only the old c=1e-8 physical diagonal and charge the new tested c.
    for i in range(4):a[i][i]-=2*(c-F('1e-8'))
    upper=[0,1,4,5,None,None,2,3]
    sig=[1,1,-1,-1,0,0,orientation,orientation]
    for i in range(8):
        for j in range(8):
            if max(i,j)<6 or upper[i] is None or upper[j] is None:continue
            a[i][j]-=sig[i]*sig[j]*(U[upper[i]][upper[j]]+U[upper[j]][upper[i]])/2
    for i in (6,7):a[i][i]-=F(float(pp[upper[i]]))
    return a

def evaluate(low,up,c,extra,orientation,rho,j2):
    # The same material loss is measured on both genuine faces, including origin-coordinate
    # and polar charges. The positive coupled Riesz square is applied only at their join.
    common=joint_matrix(low,up,c,orientation)
    count_base=8773825+low['count']-up['count']
    ordinary=count_base+inertia([row[:6] for row in common[:6]])-2
    rooms=[F('.49')*(F('2.13e-6')-v['field']-F('3e-11')-rho) for v in (low,up)]
    ze0=F('.09989084022195')
    zero0=ze0-2*(c+PERT)*j2
    ordinary_gate=ordinary==8773827 and min(rooms)>c+PERT and zero0>F('.0998')
    # Entire continuous error of L(v)-L(u): |e_v-e_u|^2 <=2|e_v|^2+2|e_u|^2;
    # split each e into the computed P6-center enclosure and the genuine Z functional.
    # A squared norm uses G^{-1}, with lambda_min(G)>57.
    split=2*extra*(1/DELTA-1)
    required=[c+PERT+split*y['fee']/57 for y in (low,up)]
    zero=ze0-2*max(required)*j2-split*Z_FEE
    gain=extra*(1-DELTA)/2
    if gain<=0:raise ValueError('positive bordered projection required')
    a=[row.copy() for row in common]
    for i in range(2):
        for j in range(2):
            a[6+i][6+j]-=GRAM_UP[i][j]/(gain*int(SCALE)**2)
    count=count_base+inertia(a)-4
    gate=count==8773827 and all(x>y for x,y in zip(rooms,required)) and zero>F('.0998')
    return dict(c=str(c),rieszShift=str(extra),orientation=orientation,rho=str(rho),
                ordinaryNegative=ordinary,ordinaryCertified=bool(ordinary_gate),
                borderedNegative=count,borderedCertified=bool(gate),expected=8773827,
                retainedRooms=list(map(str,rooms)),required=list(map(str,required)),
                originalZeroEnd=str(zero0),borderedZeroEnd=str(zero))

def terminal(root,out):
    low=close_face(root,-1);up=close_face(root,1)
    if not np.array_equal(low['nd'],up['nd']) or low['fee']!=up['fee']:
        raise ValueError('the two faces did not use the same original Riesz observations')
    h=F(float(np.max(np.diff(low['nd'])))*(1+1e-12));j2=1+(1+1062**2)*(h/11)**2
    tests=[]
    for c in map(F,('1e-6','6e-7','3e-7','1e-7')):
        for rho in map(F,('0','4.79154174e-10','2.43e-10')):
            # The ordinary target and the exact range/domain complements each have their own
            # inertia statement. A larger positive update only certifies a projected right inverse.
            for direction in (1,-1):
                for factor in (1,4,16):
                    tests.append(evaluate(low,up,c,factor*c,direction,rho,j2))
    def summary(t):
        return dict(count=t['count'],field=str(t['field']),ports=t['port'].tolist(),
                    parts=t['parts'],rieszFiniteRadius=str(t['fee']),
                    gram=t['gram'].tolist(),matrix=[[str(x) for x in r] for r in t['matrix']])
    result=dict(mesh=MESH_SHA,inputRiesz=ID,assemblyShift=SHIFT.hex(),target=str(TARGET),
                halfDimension=8773827,lower=summary(low),upper=summary(up),tests=tests)
    out.mkdir(parents=True,exist_ok=True)
    path=out/'two-directed-material-faces.json'
    path.write_text(json.dumps(result,sort_keys=True)+'\n')
    print('COMPLETE_MERIDIAN_TWO_FACE_COUNTS',json.dumps(dict(lower=low['count'],upper=up['count'],
        member=digest(path),whole=[(r['c'],r['rho'],r['ordinaryNegative'],r['ordinaryCertified'])
            for r in tests if r['orientation']==1 and r['c']==r['rieszShift']],
        range=[(r['c'],r['rho'],r['rieszShift'],r['borderedNegative'],r['borderedCertified'])
            for r in tests if r['orientation']==1 and r['rho']=='239577087/500000000000000000'],
        domain=[(r['c'],r['rho'],r['rieszShift'],r['borderedNegative'],r['borderedCertified'])
            for r in tests if r['orientation']==-1 and r['rho']=='239577087/500000000000000000'])),flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser();cmd=p.add_subparsers(dest='op',required=True)
    s=cmd.add_parser('panels');s.add_argument('root',type=Path);s.add_argument('j',type=int)
    s.add_argument('side',type=int,choices=(-1,1));s.add_argument('out',type=Path)
    s=cmd.add_parser('terminal');s.add_argument('root',type=Path);s.add_argument('out',type=Path)
    args=vars(p.parse_args());{'panels':panels,'terminal':terminal}[args.pop('op')](**args)
