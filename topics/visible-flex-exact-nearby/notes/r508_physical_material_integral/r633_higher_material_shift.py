"""A higher-shift lower meridian comparison with the two original material H1 Riesz rows."""
import argparse
import hashlib
import io
import json
from fractions import Fraction as F
from pathlib import Path
from types import SimpleNamespace

import numpy as np

from material_terminal_matched_segment import run as segment
from material_terminal_merge_backward import close, inertia
from material_terminal_selected_interface_gram import LOW
from r623_ordered_turn_material_reactions import original_inputs, only
from r607_south_physical_dtn import digest
from r623_negative_material_loads import MESH_SHA

NE=4119
N=355
GROUPS=24
SHIFT=2.2e-8
SCALE=4096.
TESTS=(1,3)
# The manifest comes from the actual field-and-Riesz preparation in run 48338167897.
PACKETS=[[0,0,172,"ff5fb826f0cc5d711479e8ea67c34216ec516b78b861cd71f45a8862e193bfbf"],[1,172,344,"183a1bccbd75b8d17d5e1284998190d45f42cb48e70797f6ec373aefcc3f38c7"],[2,344,515,"6e7a465440825bcb0e5aa1ed79bfe8c0ad5c41f97a6f65e62b5cf24f71e8eb87"],[3,515,687,"e9a30dd63784a636b3c840d4de2618f269787af5c05442c392c5a1cdb19eb8ff"],[4,687,859,"18a930181156484bfc110cef61fc35079f10eed2cb4a374f0681838a1b37bfde"],[5,859,1030,"81668d419a8a8b95a628017df3bb54ec6a110992df5ad31efe5e7cf57b27816c"],[6,1030,1202,"6158340f1b98d21042425d8e3b9eae51d7bcbddd642d1d2c206d005bbe6e3c8a"],[7,1202,1373,"f8bc605f3b08dd47f8b5b3fc69597feb7b1fe7f50bba127930cc812469b922af"],[8,1373,1545,"9d5d67d77c1f3dfe749c48b6fa146e0cf827980a17ce904ef110a7ab6f77b5b5"],[9,1545,1717,"e2f7ee9fe066b97cce898e430d443ffa8056fe27aafee6ad562100f0d835fdfd"],[10,1717,1888,"0b3f4e1d41483403e830ae34140155bb2421a718f7d8df4d9c26a3d873d5cc9f"],[11,1888,2060,"4f2e996e2c6871e00e4f5815c5294608e2a06084556ec5053cc0fe037883e2c0"],[12,2060,2232,"0c7f5ac5b2a307a0131d1afa671e92b37fc6d137000e0681e1d380b05dce1a49"],[13,2232,2403,"3f2a02ed71c2279e558f0eff0713c279923544684b8dd6e97d3467df47d2ca84"],[14,2403,2575,"9547875a9996d6bca3292a46b230c2c0a0460085573fdf82f83ad444b7a3eff4"],[15,2575,2746,"01bea66e56c75430ef4cb4595273d19bb269cc764e7f6a2a320f321ed7626027"],[16,2746,2918,"c415d90904ee364a389128c3f57696c9fa38e7ae0a518163b25b885e60373789"],[17,2918,3090,"1f0f966061e0767f1143489629f006180c3a334b6d3d75cc208c4fd48499aa43"],[18,3090,3261,"51a693ce93b76b5c26dee1fa33ef42d329ed5c8e668d2fe1d5b0f8341cb1a6dc"],[19,3261,3433,"9344106b1b66f46bbe61e06a237abba3b13c0aeb0c03186b78745efa008d3e32"],[20,3433,3605,"73f259f019e4db8f610707e63fc428322f94516be19f8fec0559b725c40cc79b"],[21,3605,3776,"cd6b25ec7be58ab706fb1ebd0ea56fe0ffbf6f54fb902032f921ac4b3578a2db"],[22,3776,3948,"1c3f3b4d5c43d1908b4072fe45c3fec893e3a7e54925b9bc3b89b59a16979d54"],[23,3948,4119,"0ac1640b85c973fdecb517528de8b92a07394547fdf74715887bd8cbaaead0bc"]]
ID=hashlib.sha256(json.dumps(PACKETS,separators=(',',':')).encode('ascii')).hexdigest()
SIGNATURE=['H1-P6-packets/'+ID,'zero-physical-cut','zero-physical-border']

def packet(p,j):
    expected,first,end,sha=PACKETS[j]
    if expected!=j or digest(p)!=sha:raise ValueError(('wrong original Riesz packet',j))
    with np.load(p,allow_pickle=False) as z:
        if int(z['first'])!=first or int(z['end'])!=end or tuple(z['order'])!=TESTS:
            raise ValueError('different physical trial or range')
        nodes=z['nodes'];body=z['body'];radius=z['coefficientRadius']
    if body.shape!=(end-first,7,N,2) or radius.shape!=body.shape or not np.all(np.isfinite(body)):
        raise ValueError('the two material Riesz rows are incomplete')
    if np.any(np.diff(nodes)<=0) or len(nodes)!=end-first+1 or np.any(radius<0) or not np.isfinite(radius).all():
        raise ValueError('invalid field uncertainty')
    return first,end,nodes,body,radius

class LocalBody:
    def __init__(self,first,body):
        self.first=first
        self.data=body
    def __getitem__(self,key):
        cell,shape=key
        if not self.first<=cell<self.first+len(self.data):raise IndexError(cell)
        return self.data[cell-self.first,shape]

def field_error(nodes,rad):
    # Endpoint denominator h m_j(1+9j^2)/56 for each adjacent cell;
    # derivative mass 4 m_j/[h(2k-1)] for shapes k=2,...,6.
    h=np.diff(nodes).astype(np.longdouble)[:,None]
    j=np.arange(N);m=np.where(j==0,1.,.5)
    w=h*(m*(1+9*j*j)/56)[None,:]
    e=rad.astype(np.longdouble)
    positive=np.sum((e[:,0]**2+e[:,1]**2)/w[:,:,None],axis=(0,1))
    for k in range(2,7):
        positive+=np.sum(e[:,k]**2*(h*(2*k-1)/(4*m))[:,:,None],axis=(0,1))
    return (np.asarray(positive,float)*(1+1e-9)+1e-260).tolist()

def panels(root,j,out):
    a,b,nodes,body,radius=packet(only(root,'material-q-riesz-%02d.npz'%j),j)
    material=original_inputs(root,-1)
    src=SimpleNamespace(body=LocalBody(a,body),cols=2,scale=SCALE,sha=SIGNATURE)
    out.mkdir(exist_ok=True,parents=True)
    bounds=sorted(set([a,b]+list(range(a+44,b,44))+([2032] if a<2032<b else [])))
    parts=[]
    for left,right in zip(bounds,bounds[1:]):
        target=out/('lower-%04d-%04d.npz'%(left,right))
        opts=SimpleNamespace(**material,first=left,end=right,which=-1,scale=6,slices=5,
            source_arrays=None,source_hashes=[],source_scale=SCALE,out=target)
        segment(opts,source=src,lower_material_shift=SHIFT)
        parts.append([left,right,target.name,digest(target)])
    np.save(out/('nodes-%02d.npy'%j),nodes,allow_pickle=False)
    result=dict(packet=j,first=a,end=b,inputSHA=PACKETS[j][3],materialShift=SHIFT.hex(),
                rieszIdentity=ID,feeSquared=field_error(nodes,radius),parts=parts)
    (out/('shifted-lower-%02d.json'%j)).write_text(json.dumps(result,sort_keys=True)+'\n')
    print('HIGHER_MATERIAL_SHIFT_PANELS',json.dumps(result,sort_keys=True),flush=True)

def blocks(root):
    parts=[];edges=[];fees=np.zeros(2,np.longdouble);saved=[]
    for j,(_,a,b,sha) in enumerate(PACKETS):
        p=only(root,'shifted-lower-%02d.json'%j)
        v=json.loads(p.read_text())
        if (v['packet'],v['first'],v['end'],v['inputSHA'],v['materialShift'],v['rieszIdentity'])!=(
                j,a,b,sha,SHIFT.hex(),ID):
            raise ValueError('foreign directed graph')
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

def upper_rational(a):
    # Its negative count already includes both complete physical caps.
    if a['side']!=1 or a['negative']!=50585 or len(a['matrix'])!=8 or len(a['portCharges'])!=8:
        raise ValueError('different upper four-port comparison')
    select=[0,1,6,7]
    return ([[F(a['matrix'][i][j]) for j in select] for i in select],
            [F(float(a['portCharges'][i])) for i in select],F(a['fieldCharge']))

def common_matrix(low,gram,lower_price,upper,upper_price):
    # Lower order: eta,kappa,eight old Kq columns,two new Riesz columns,two gauges.
    # Restore the actual four physical ports before eliminating either exceptional pair.
    li=[0,1,12,13,3,5,10,11];sg=[1,1,-1,-1]
    if len(low)!=14 or np.max(abs(gram))>=.01:raise ValueError('signed lower endpoint order')
    a=[[low[i][j] for j in li] for i in li]
    for i in range(4):
        for j in range(4):a[i][j]-=sg[i]*sg[j]*upper[i][j]
        a[i][i]-=upper_price[i]
    for i,r in enumerate(li):a[i][i]-=F(float(lower_price[r]))
    # Both scalar sectors now charge only 3e-10 for the independent metric normalization.
    budget=[F('.025'),F('.000002'),F('.00000002'),F('.00000002')]
    c=F('1e-8');pert=F('2.253431e-10')
    for w0,w1,z0,z1,old in (
            ('.001839096','1.463023e-7','.00004815194','2.353897e-11','1e-9'),
            ('.002062864','1.442909e-7','.00004815199','2.353897e-11','1e-7')):
        weak=F(w0)+F('1.6e-7')**2*(1/F('3e-10')-1/F(old))
        for k,(w,z) in enumerate(((weak,F(z0)),(F(w1),F(z1)))):
            if F(17,16)*(4*w+18*z/F('.0998'))+F('1e-8')>=budget[k]:
                raise ArithmeticError('physical eta or kappa budget')
    for i in range(4):
        a[i][i]-=2*(budget[i]+c+pert+F('1e-14'))
    for i,j in enumerate(TESTS,4):
        a[i][i]-=F('1e-10')+F('1e-16')
        for k,q in enumerate(TESTS,4):
            a[i][k]-=F(6,35)*F(float(gram[j,q]))
    # Entrywise physical signed test errors dominated by a positive diagonal.
    a[4][4]-=(F('5.73401e-7')+F('1.648946e-8')+F('5.60167e-7')+F('1.601156e-8'))/35+F('1e-16')
    a[5][5]-=(F('5.47765e-7')+F('1.557460e-8')+F('5.60167e-7')+F('1.601156e-8'))/35+F('1e-16')
    return [[(a[i][j]+a[j][i])/2 for j in range(8)] for i in range(8)]

def evaluate(a,nl,el,eu,fee,maxwidth):
    c=F('1e-8');pert=F('2.253431e-10')+F('1e-14')
    b=F(1,8);d=F(1,1024)
    field_room=[F('.49')*(F('2.23e-8')-F('3e-10')-F(el)-F('3e-11')),
                F('.49')*(F('1.003e-7')-F('3e-10')-F(eu)-F('3e-11'))]
    forced=c*(1/b-1)/2
    surplus=c*(1-b)*(1/d-1)
    lower_required=c+pert+surplus*fee/57
    upper_required=c+pert+forced
    J2=1+(1+1062**2)*(maxwidth/11)**2
    ze=F('.09989084022195')-2*max(lower_required,upper_required)*J2-surplus*F('8.473978e-16')
    ordinary=8773825+nl-50585+inertia([r[:6] for r in a[:6]])-2
    # True H1 upper Gram, outward in Loewner order by explicit row-sum domination of the radii.
    g=[[F('64.62291186114655')+F('4e-9'),-F('5.585914324582497')],
       [-F('5.585914324582497'),F('61.39305524950136')+F('4e-9')]]
    t=c*(1-b)*(1-d)/2
    ar=[r.copy() for r in a]
    for i in range(2):
        for j in range(2):ar[6+i][6+j]-=g[i][j]/(t*int(SCALE)**2)
    restricted=8773825+nl-50585+inertia(ar)-4
    full=(ordinary==8773827 and min(field_room)>c+pert and ze>F('.0998'))
    projected=(restricted==8773827 and field_room[0]>lower_required and field_room[1]>upper_required and ze>F('.0998'))
    # A retained field reserve rho also applies to a zero-centered source in the
    # same original 17/16 port and 306/.0998 zero-derivative allocation.
    reserves={}
    for rho in map(F,('2.43e-10','4.79154174e-10')):
        available=[w-F('.49')*rho for w in field_room]
        gate=((ordinary==8773827 and min(available)>c+pert) or
              (restricted==8773827 and available[0]>lower_required and available[1]>upper_required))
        reserves[str(rho)]=dict(left=str(available[0]),right=str(available[1]),
                                commonSourceReserveProven=bool(gate and ze>F('.0998')))
    return dict(c=str(c),unprojectedComparisonNegative=ordinary,rankTwoComparisonNegative=restricted,
                halfDimension=8773827,lowerRooms=list(map(str,field_room)),required=list(map(str,(lower_required,upper_required))),
                radialCoercivity=str(ze),unrestrictedGapProven=full,restrictedGapProven=(full or projected),
                cappedRieszRadiusSquared=str(fee),physicalLowerInertia=nl,rankTwoCoefficient=str(t),sourceReserves=reserves)

def terminal(root,old,out):
    panels_,nodes,fee,hashes=blocks(root)
    src=SimpleNamespace(cols=2,scale=SCALE,cut=np.zeros((2,N,2)),sha=SIGNATURE)
    spec=dict(which=-1,scale=6,table=LOW,lowerMaterialShift=SHIFT.hex())
    L,G,n,e,p=close(-1,panels_,np.column_stack((nodes[:-1],nodes[1:])),5,matched=(spec,src))
    up,upp,eu=upper_rational(json.loads(only(old,'ordered-terminal-1.json').read_text()))
    a=common_matrix(L,G,p,up,upp)
    res=evaluate(a,n,e,eu,fee,F(float(max(np.diff(nodes))))*(1+F('1e-12')))
    out.mkdir(parents=True,exist_ok=True)
    product=dict(result=res,commonTerminal=[[str(v) for v in r] for r in a],fieldCharge=e,
                 portCharge=p.tolist(),gram=G.tolist(),lowerRaw=[[str(v) for v in r] for r in L],
                 higherShift=SHIFT.hex(),newPanels=hashes,oldUpperMember=digest(only(old,'ordered-terminal-1.json')))
    (out/'new-directed-material-shift.json').write_text(json.dumps(product,sort_keys=True)+'\n')
    print('DIRECTED_NEW_MATERIAL_SHIFT',json.dumps(res,sort_keys=True),flush=True)

if __name__=='__main__':
    ap=argparse.ArgumentParser();sub=ap.add_subparsers(dest='op',required=True)
    p=sub.add_parser('panels');p.add_argument('root',type=Path);p.add_argument('j',type=int);p.add_argument('out',type=Path)
    p=sub.add_parser('terminal');p.add_argument('root',type=Path);p.add_argument('old',type=Path);p.add_argument('out',type=Path)
    args=vars(ap.parse_args());{'panels':panels,'terminal':terminal}[args.pop('op')](**args)
