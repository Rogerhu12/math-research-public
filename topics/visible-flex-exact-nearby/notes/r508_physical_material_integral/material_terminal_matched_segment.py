"""Certify an R596 material segment with its eight comparison tests and physical sources."""
import argparse
import json
from pathlib import Path
import numpy as np

from material_terminal_centered_scalar import LD, MD, MV, cell, n, nn, twotrace, w
from material_terminal_dyadic_blocks import pair
from material_terminal_joint_radial_border import JointColumns
from material_terminal_load_budget import prepare, radial_file
from material_terminal_matched_endpoint import PhysicalSource, read_weight
from material_terminal_moments import Bank, MomentMeridian
from material_terminal_segment_backward import elem, join
from material_terminal_wave_energy import digest


def comparison_columns(raw, field, width):
    """KQ and Q*KQ in the centered basis. Only the covectors change to endpoint heights."""
    q = raw.astype(LD)
    left = q[0].copy()
    q[0] = (left + q[1]) / 2
    q[1] = (q[1] - left) / 2
    kq = np.einsum("ak,kjt->ajt", MD, q) * (w*field[0]/width)[None,:,None]
    kq += np.einsum("ak,kjt->ajt", MV, q) * (w*width*(field[1]*nn**2+field[2]))[None,:,None]
    product = q.reshape(-1,8).T @ kq.reshape(-1,8)
    columns = [pair(a) for a in kq]
    twotrace(columns)
    return columns, product


def run(o, *, source=None, lower_material_shift=None, directed_material_shift=None, observer=None):
    if digest(o.clock) != "f829db475b1b531ef816e2b79c27a88583d839a6d97ab6fc852801f5b9ea528d":
        raise ValueError("different material clock")
    table_hash = digest(o.local)
    if table_hash not in {"fcca04d56dea6bef5cc1e339709f36c147fc336091e7616230bdd19dbf64b0ff",
                          "e1d25e939ef186ea52d6fd6c3e98e3758618e7187dfcf23c0e7fd483cb4b1848"}:
        raise ValueError("different material tube")
    if digest(o.midpoint) != "7f5a394173eecb0a890d3274d69e83fc7491c33fc8bcc2f48122a373b3ce89a0":
        raise ValueError("different positive complementary graph")
    if o.which not in (-1,1) or o.scale not in (6,10):
        raise ValueError("unknown ordered comparison")
    bank = Bank(o.bank, o.clock, o.head, None, o.low_border, o.high_border)
    rd = radial_file(o.radial)
    arr = np.array([json.loads(line) for line in o.local.read_text().splitlines()])
    if arr.shape != (582,8):
        raise ValueError("missing physical coefficient or parameter price")
    def table(l,r):
        return np.max(arr[(arr[:,0]<r)&(arr[:,1]>l),2:], axis=0)
    aux, weak, residual = prepare(bank, table, rd)
    floors = np.array([1e-10,1e-10,1e-9])
    field = (aux-floors+1e-21)/1.05*(1+1e-9)
    if np.min(field) <= 0:
        raise ValueError("nonpositive field weight")
    lower = o.which < 0
    mu = 1e-9 if lower else 1e-7
    if lower_material_shift is not None:
        if not lower or not np.isfinite(lower_material_shift) or lower_material_shift <= mu:
            raise ValueError("the enlarged material shift needs the lower comparison")
        mu = lower_material_shift
    if directed_material_shift is not None:
        if lower_material_shift is not None or not np.isfinite(directed_material_shift) or directed_material_shift <= mu:
            raise ValueError("a new directed shift must enlarge this face exactly once")
        mu = directed_material_shift
    aux = (1.05*field + floors + mu + 3e-10)*(1+1e-9)
    H = read_weight(o.midpoint, b"MIDN0001", 23, rd).reshape(-1,7,3)*1.125*(1+1e-10)
    if lower:
        if digest(o.zero) != "4803043f45da4f3596873e26dcea2c49ad09ee39d129059e1196d4a7953b4308":
            raise ValueError("different two physical radial tests")
        qc = JointColumns(rd,o.trace,o.inside,field,o.scale)
        ss = read_weight(o.zero, b"ZTEST001",4,rd)*1.125*(1+1e-10)
    src = source
    if o.source_arrays:
        if src is not None:raise ValueError("conflicting source representations")
        src = PhysicalSource(o.source_arrays, o.source_hashes, o.source_scale)
    extra = src.cols if src else 0
    signed = 8 if lower else 0
    p = 4 + signed + extra
    weights = np.ones(p)
    nodes = np.r_[rd[:,0],rd[-1,1]]
    ds = np.diff(nodes)
    if not 0 <= o.first < o.end <= len(ds):
        raise ValueError("invalid segment")
    def W(k):
        width = (ds[k-1] if k else 0.) + (ds[k] if k<len(ds) else 0.)
        return np.array(width*w*(1+nn**2)/56,float)
    anchor = bank.head["grid"][bank.head["anchor"]]
    model = MomentMeridian(354,6)
    charges = np.zeros((o.end-o.first+1,n))
    ports = np.zeros(p)
    gram = np.zeros((signed,signed),dtype=LD)
    bubble = pivots = 0.
    neg = 0
    stack = []
    for i in range(o.first,o.end):
        l,r = nodes[i:i+2]
        raw = face = price = None
        coefficients = aux[i]
        if lower:
            j = np.searchsorted(qc.end,i,side="right")
            start = qc.end[j-1] if j else 0
            raw = np.concatenate((qc.val[i:i+2],qc.groups[j][i-start]))
            face = H[i]
            price = ss[i]
            # The common radial correction uses precisely tests 1 and 3.
            # The original cell adds 5*K internally. This selects (scale-1)*K.
            coefficients = aux[i].astype(LD) + (o.scale-6)*field[i].astype(LD)
        blocks,cols,_ = cell(bank,model,l,r,o.which,coefficients,field[i],
                            raw[:,:,[1,3]] if lower else None,face,price)
        if lower:
            add,g = comparison_columns(raw,field[i],LD(r)-LD(l))
            gram += g
        for a in range(7):
            parts = [(v[:,:2]) for v in cols[a]]
            if lower:
                parts = [np.concatenate((parts[k],add[a][k]),axis=1) for k in (0,1)]
            if src is not None:
                ext = pair(src.body[i,a].astype(LD) / LD(src.scale))
                parts = [np.concatenate((parts[k],ext[k]),axis=1) for k in (0,1)]
            cols[a] = tuple(parts)
        ww = np.r_[np.concatenate([4*w/(ds[i]*(2*k-1)) for k in (6,5,4,3,2)]),
                   W(i),W(i+1),weights].astype(float)
        E,err,c = elem(blocks,cols,ww,p,o.slices)
        del blocks,cols
        if l == anchor:
            j = np.arange(n)
            v = (1-.43**2)*j*.43**np.maximum(0,j-1)
            E[0][:n,-1] += v
            E[0][-1,:n] += v
        offset = i-o.first
        pivots = max(pivots,c)
        bubble = max(bubble,max(err[:5*n]))
        charges[offset] += err[5*n:6*n]
        charges[offset+1] += err[6*n:7*n]
        ports += err[7*n:]
        if observer is not None:
            observer.element(i, E, err)
        stack.append((i,i+1,E))
        while len(stack)>1:
            a,b,A = stack[-2]
            b1,c,C = stack[-1]
            if b != b1:
                raise ValueError("disjoint elements")
            if b-a != c-b and i+1 != o.end:
                break
            graph,err,nc,cert = join(A,C,W(a),W(b),W(c),weights,o.slices)
            if observer is not None:
                observer.interface(a, b, c, A, C, nc, cert)
            pivots = max(pivots,cert)
            neg += nc
            charges[b-o.first] += err[:n]
            charges[a-o.first] += err[n:2*n]
            charges[c-o.first] += err[2*n:3*n]
            ports += err[3*n:]
            stack[-2:] = [(a,c,graph)]
        if (offset+1)%24==0:
            print("completed",offset+1,"of",o.end-o.first,flush=True)
    if len(stack)!=1 or not np.isfinite(charges).all() or not np.isfinite(ports).all():
        raise ValueError("unfinished congruence")
    graph = stack[0][2]
    meta = dict(first=o.first,end=o.end,which=o.which,scale=o.scale,table=table_hash,
                sourceScale=src.scale if src else None,sourceHashes=src.sha if src else [])
    if lower_material_shift is not None:
        meta["lowerMaterialShift"] = float(lower_material_shift).hex()
    if directed_material_shift is not None:
        meta["directedMaterialShift"] = float(directed_material_shift).hex()
    np.savez_compressed(o.out, high=graph[0],low=graph[1],left=charges[0],right=charges[-1],
        inner=max(bubble,np.max(charges[1:-1],initial=0.)),port=ports,gram=gram.astype(float),
        negative=neg,first=o.first,end=o.end,metadata=json.dumps(meta,sort_keys=True))
    print(json.dumps(dict(**meta,negative=neg,localPivotResidual=pivots,
        bubbleRow=bubble*(1+1e-9),maximumFieldRow=charges.max()*(1+1e-9),
        portRows=(ports*(1+1e-9)).tolist(),segmentSHA=digest(o.out))),flush=True)


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    for key in ("clock","head","local","radial","midpoint","out"):
        parser.add_argument("--"+key,type=Path,required=True)
    for key in ("bank","low-border","high-border"):
        parser.add_argument("--"+key,type=Path,required=True,action="append")
    parser.add_argument("--inside",type=Path,action="append")
    parser.add_argument("--trace",type=Path)
    parser.add_argument("--zero",type=Path)
    parser.add_argument("--source-arrays",nargs=3,type=Path)
    parser.add_argument("--source-hashes",nargs=3,default=[])
    parser.add_argument("--source-scale",type=float,default=2.**-38)
    for key in ("first","end","which","scale"):
        parser.add_argument("--"+key,type=int,required=True)
    parser.add_argument("--slices",type=int,default=5)
    run(parser.parse_args())
