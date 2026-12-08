"""Open each certified scalar material segment against both genuine exterior graphs."""
import argparse
import hashlib
import json
from dataclasses import dataclass
from fractions import Fraction as F
from pathlib import Path

import numpy as np

from material_terminal_centered_scalar import n, nn, w
from material_terminal_dyadic_blocks import pair, sl
from material_terminal_load_budget import radial_file
from material_terminal_matched_source_merge import conditional, physical_budgets
from material_terminal_merge_backward import inertia, rmat
from material_terminal_segment_backward import add_block, pivot
from material_terminal_selected_interface_gram import HIGH, LOW, NODE, SOURCE, UP


@dataclass
class Panel:
    left: int
    right: int
    matrix: tuple
    trace_left: np.ndarray
    trace_right: np.ndarray
    inner: float
    ports: np.ndarray
    negative: int


@dataclass
class Exterior:
    matrix: tuple
    trace: np.ndarray
    inner: float
    ports: np.ndarray
    negative: int


def read_panels(root, side):
    keep = np.array([0,1,3,5,13,14] if side < 0 else [0,1,5,6])
    take = np.r_[np.arange(2*n), 2*n+keep]
    ix = np.ix_(take,take)
    panels = []
    gram = np.zeros((2,2),dtype=np.longdouble)
    hashes = []
    for path in root.rglob('segment.npz'):
        with np.load(path,allow_pickle=False) as z:
            m = json.loads(str(z['metadata']))
            l, r = m['first'], m['end']
            if m['which'] != side or l < NODE < r:
                continue
            if (m['table'] != (LOW if side<0 else HIGH) or m['scale']!=6 or
                    m['sourceHashes']!=SOURCE or m['sourceScale']!=2.**-38):
                raise ValueError(('different comparison segment',path))
            panels.append(Panel(l,r,(z['high'][ix],z['low'][ix]),z['left'],z['right'],
                                float(z['inner']),z['port'][keep],int(z['negative'])))
            if side<0:
                gram += z['gram'][np.ix_([1,3],[1,3])].astype(np.longdouble)
            hashes.append([l,hashlib.sha256(path.read_bytes()).hexdigest()])
    panels.sort(key=lambda a:a.left)
    if (not panels or panels[0].left!=0 or panels[-1].right!=4119 or
            any(a.right!=b.left for a,b in zip(panels,panels[1:]))):
        raise ValueError('incomplete physical meridian')
    return panels, np.asarray(gram,float), sorted(hashes)


def initial(side, north, p):
    d = np.longdouble
    ell, radius = (('.143429934','.000025') if north else ('.225620999','.00009'))
    m = np.zeros((n+p,n+p),dtype=d)
    j = np.arange(n)
    m[j,j] = (d(ell)*nn+side*(d(radius)+1e-13)*np.sqrt(1+nn.astype(d)**2))*w
    m[0,-2] = m[-2,0] = -1 if north else 1
    return Exterior(pair(m),np.zeros(n),0.,np.zeros(p),0)


def sweep(parts, direction, side, W):
    p = len(parts[0].ports)
    front = initial(side,direction<0,p)
    reverse = np.ix_(np.r_[np.arange(n,2*n),np.arange(n),np.arange(2*n,2*n+p)],
                     np.r_[np.arange(n,2*n),np.arange(n),np.arange(2*n,2*n+p)])
    attach = np.r_[np.arange(n),np.arange(2*n,2*n+p)]
    result = []
    for k,part in enumerate(parts[::direction]):
        result.append(front)
        if k+1==len(parts):
            break
        if direction>0:
            a,b = part.left,part.right
            old,new = part.trace_left,part.trace_right
            matrix = tuple(m.copy() for m in part.matrix)
        else:
            a,b = part.right,part.left
            old,new = part.trace_right,part.trace_left
            matrix = sl(part.matrix,*reverse)
        weights = np.r_[W(a),W(b),np.ones(p)]
        rows = np.zeros(2*n+p)
        add_block(matrix,attach,front.matrix,weights,rows)
        S,e,neg,_ = pivot(matrix,weights,False,5)
        rows += e
        front = Exterior(S,new+rows[n:2*n],
                         max(front.inner,part.inner,float(np.max(old+front.trace+rows[:n]))),
                         front.ports+part.ports+rows[2*n:],front.negative+part.negative+neg)
    return result[::direction]


def close_leaf(part, left, right, W):
    p = len(part.ports)
    matrix = tuple(m.copy() for m in part.matrix)
    weights = np.r_[W(part.left),W(part.right),np.ones(p)]
    rows = np.r_[part.trace_left+left.trace,part.trace_right+right.trace,
                 part.ports+left.ports+right.ports]
    for start,env in ((0,left),(n,right)):
        ii = np.r_[np.arange(start,start+n),np.arange(2*n,2*n+p)]
        add_block(matrix,ii,env.matrix,weights,rows)
    neg = part.negative+left.negative+right.negative
    for offset in (0,n):
        matrix,e,count,_ = pivot(matrix,weights[offset:],False,5)
        rows[offset:] += e
        neg += count
    field = UP*max(part.inner,left.inner,right.inner,float(np.max(rows[:2*n])))
    return (rmat(matrix),rows[2*n:]*UP,field,neg)


def save_exterior(path,left,right,p):
    ix = np.tril_indices(n+p)
    np.savez_compressed(path,high=np.stack([a.matrix[0][ix] for a in (left,right)]),
                        low=np.stack([a.matrix[1][ix] for a in (left,right)]),
                        trace=np.stack([a.trace for a in (left,right)]),
                        ports=np.stack([a.ports for a in (left,right)]),
                        inner=[left.inner,right.inner],negative=[left.negative,right.negative])
    return hashlib.sha256(path.read_bytes()).hexdigest()

def paired_gate(lo,hi,gram):
    L,eL,fieldL,negL = lo
    H,eH,fieldH,negH = hi
    li = [0,1,4,5,2,3]
    ui = [0,1,2,3,None,None]
    sign = [1,1,-1,-1,0,0]
    A = [[L[i][j]-(sign[a]*sign[b]*H[ui[a]][ui[b]] if sign[a]*sign[b] else 0)
          for b,j in enumerate(li)] for a,i in enumerate(li)]
    for j in range(6):
        A[j][j] -= F(float(eL[li[j]]))
        if ui[j] is not None:
            A[j][j] -= F(float(eH[ui[j]]))
    for j,budget in enumerate(physical_budgets()):
        A[j][j] -= 2*budget
    for i in range(2):
        A[4+i][4+i] -= F('1e-10')
        for j in range(2):
            A[4+i][4+j] -= F(6,35)*F(float(gram[i,j]))
    P,Z = conditional(A,4)
    e0 = (F('5.73401e-7')+F('1.648946e-8'))/35
    e1 = (F('5.60167e-7')+F('1.601156e-8'))/35
    e2 = (F('5.47765e-7')+F('1.557460e-8'))/35
    a = Z[0][0]-e0-F('1e-16')
    d = Z[1][1]-e2-F('1e-16')
    cross = abs(Z[0][1])+e1+F('1e-16')
    determinant = a*d-cross**2
    count = 8773825+negL-negH+inertia(P)-2
    if a<=0 or d<=0 or determinant<=0 or inertia(P)!=1 or count!=8773827:
        raise ArithmeticError(('incomplete selected physical inertia',negL,negH,float(determinant)))
    # Charge R607 ordinary support and reserve W_d/34 plus rho I for the source.
    room = min(F('1.3e-9')-F('3e-10')-F(fieldL),F('1.003e-7')-F('9e-8')-F(fieldH))-F('3e-11')
    shift = F(49,100)*(room-F('4.79154174e-10'))-F('2.253431e-10')-F('4e-15')
    reserve = F('4.79154174e-10')
    if shift<=0:
        smaller=F('2.43e-10')
        shift += F(49,100)*(reserve-smaller)
        reserve=smaller
    if shift<=0:
        raise ArithmeticError(('insufficient common-weight room',fieldL,fieldH))
    return dict(count=count,reserve=float(reserve),shiftLower=float(shift)*(1-1e-10),
                positiveDeterminantLower=float(determinant)*(1-1e-10))


def main(root,out):
    radial = list(root.rglob('penalties.bin'))
    if len(radial)!=1 or np.finfo(np.longdouble).eps>1.1e-19:
        raise ValueError('radial data or arithmetic precision')
    rd = radial_file(radial[0])
    nodes = np.r_[rd[:,0],rd[-1,1]]
    if len(nodes)!=4120 or nodes[NODE]!=5.244888502563817:
        raise ValueError('incorrect physical node')
    h = np.diff(nodes)
    def W(j):
        widths = (h[j-1] if j else 0)+(h[j] if j<len(h) else 0)
        return np.asarray(widths*w*(1+nn**2)/56,float)
    out.mkdir(exist_ok=True,parents=True)
    runs = []
    for side in (-1,1):
        panels,gram,inputs = read_panels(root,side)
        if side<0:
            full_gram = gram
        south = sweep(panels,1,side,W)
        north = sweep(panels,-1,side,W)
        closed = []
        files = []
        terminal = []
        for k,part in enumerate(panels):
            graph = close_leaf(part,south[k],north[k],W)
            closed.append(graph)
            terminal.append([[[str(v) for v in row] for row in graph[0]],np.asarray(graph[1],float).tolist()])
            name = f'exterior-{side}-{part.left}-{part.right}.npz'
            digest = save_exterior(out/name,south[k],north[k],len(part.ports))
            files.append([part.left,part.right,name,digest,graph[2],graph[3]])
        runs.append((panels,closed))
        with (out/f'manifest-{side}.json').open('w') as f:
            json.dump(dict(segments=files,terminal=terminal,gram=gram.tolist(),originalHashes=inputs,ports=len(panels[0].ports),
                           packing='south/north exterior, lower triangle, endpoint then ports'),f)
    (lower,lclose),(upper,uclose) = runs
    cells = []
    for i,L in enumerate(lower):
        for j,H in enumerate(upper):
            l,r=max(L.left,H.left),min(L.right,H.right)
            if l<r:
                cells.append(dict(first=l,end=r,lowerLeaf=i,upperLeaf=j,
                                  **paired_gate(lclose[i],uclose[j],full_gram)))
    cells.sort(key=lambda x:x['first'])
    if cells[0]['first']!=0 or cells[-1]['end']!=4119 or any(a['end']!=b['first'] for a,b in zip(cells,cells[1:])):
        raise ValueError('incomplete common physical cover')
    (out/'common-partition.json').write_text(json.dumps(cells)+'\n')
    report=dict(lowerSegments=len(lower),upperSegments=len(upper),commonIntervals=len(cells),
                maxFieldCharge=[max(s[2] for s in lclose),max(s[2] for s in uclose)],
                minimumShift=min(x['shiftLower'] for x in cells),
                minimumSignedDeterminant=min(x['positiveDeterminantLower'] for x in cells))
    print('SIGNED_MERIDIAN_EXTERIORS',json.dumps(report),flush=True)


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('root',type=Path)
    parser.add_argument('out',type=Path)
    args=parser.parse_args()
    main(args.root,args.out)
