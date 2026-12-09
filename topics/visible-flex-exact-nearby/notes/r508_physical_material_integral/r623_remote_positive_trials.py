"""Make two full-wing Ritz trials for the actual remote turning heights."""
import argparse
import json
from pathlib import Path

import numpy as np
from scipy import sparse
from scipy.sparse import linalg

from r607_south_physical_dtn import CollarBank, digest
from r623_adaptive_cap_wave import BANK_SHA

INPUT = "9bc9004f43bea2ee75404746de8c0fcbf484cdf04a841c96344e429dc1ec6276"
# Each fixed face lies inside the positive wing for every admitted turning time.
# The stored root height is extended constantly from that face to the true root.
FACE = {"south": 4.67141821484540, "north": 6.2309203310798}
CUT = {"south": 0., "north": 11.969690529955187}
CAP = {"south": .225620999, "north": .143429934}
BAND = 12  # selection of a numerical field only
XI, WG = np.polynomial.legendre.leggauss(4)


def selected_mesh(side, h):
    extent = abs(CUT[side] - FACE[side])
    distances = [0.]
    # The true weak reader uses every dyadic mesh point that is chosen here.
    for stop, count in ((.001, 25), (.009, 100), (.03, 160), (.07, 120),
                        (.14, 80), (.35, 76), (1., 66), (extent, 90)):
        distances.extend(np.linspace(distances[-1], stop, count+1)[1:])
    distances = np.asarray(distances)
    j = np.arange(len(h))
    tail = np.cumsum(((1+9*j*j)**(1/3)*h**2)[::-1])[::-1]
    keep = np.flatnonzero(tail > max(tail[0]*1.e-20, 1.e-280))
    top = max(354, int(keep[-1]) if len(keep) else 0)
    counts = 1 + np.minimum(top, np.maximum(20, np.ceil(14/(distances+.002)**1.5))).astype(int)
    counts[0] = len(h)
    if side == 'south':
        nodes = (FACE[side]-distances)[::-1].copy()
        counts = counts[::-1].copy()
        nodes[0] = CUT[side]
    else:
        nodes = FACE[side]+distances
        nodes[-1] = CUT[side]
    if min(np.diff(nodes)) <= 0 or min(counts) < 1:
        raise ValueError('invalid physical mesh')
    return nodes, counts


def moments(bank, lo, hi):
    # All four signed cubic coefficients, in the physical clock of this element.
    width = hi-lo
    coeff = np.zeros((3,4,BAND+1))
    cell = max(0, bank.starts.searchsorted(lo,side='right')-1)
    left = lo
    while left < hi:
        a,b = bank.rows[cell][0][:2]
        right = min(b,hi)
        if not a <= left < right:
            raise ValueError('missing original coefficient interval')
        x = ((left-lo)+(right-lo)+(right-left)*XI)/(2*width)
        y = ((left-a)+(right-b)+(right-left)*XI)/(b-a)
        G = np.stack((np.ones_like(y),y,y*y,y**3),axis=1)
        C = np.einsum('qt,ctj->qcj',G,bank.coeff(cell)[:,:,:BAND+1])
        vals = np.stack((np.ones_like(x),x,x*x))*(.5*(right-left)*WG)
        coeff += np.einsum('nq,qcj->ncj',vals,C)
        cell += 1
        left = right
    return coeff


def element(C, width, n, m, row_end, col_end):
    # Columns represent e0=1, ej=sqrt(2)cos(3j theta). The mixed coefficient
    # is the signed odd Fourier series of -M J in the original bank.
    s,t = 2*row_end-1, 2*col_end-1
    a,b = 1-row_end,1-col_end
    d = -s*t*C[0,0]/width**2
    st = s*(b*C[0,1]+t*C[1,1])/width
    ts = t*(a*C[0,1]+s*C[1,1])/width
    basis = (a*b*C[0]+(a*t+b*s)*C[1]+s*t*C[2])
    g,v = -basis[2],-basis[3]
    rows,cols,values = [],[],[]
    for diff in range(-BAND,BAND+1):
        i = np.arange(max(0,-diff), min(n,m-diff), dtype=np.int32)
        if not len(i):
            continue
        j = i+diff
        k = abs(diff)
        z = d[k]+3*j*np.sign(diff)*st[k]-3*i*np.sign(diff)*ts[k]+9*i*j*g[k]+v[k]
        # Only Fourier modes through BAND define the numerical form.
        total = i+j
        use = total <= BAND
        ku = total[use]
        z[use] += (d[ku]+3*j[use]*st[ku]+3*i[use]*ts[ku]
                   -9*i[use]*j[use]*g[ku]+v[ku])
        z[i==0] /= np.sqrt(2.)
        z[j==0] /= np.sqrt(2.)
        rows.append(i); cols.append(j); values.append(z)
    return sparse.coo_matrix((np.concatenate(values),(np.concatenate(rows),np.concatenate(cols))),
                             shape=(n,m)).tocsr()


def assemble(nodes, counts, bank, side):
    links = []
    diagonal = [None]*len(nodes)
    for e,(a,b) in enumerate(zip(nodes,nodes[1:])):
        C = moments(bank,a,b)
        for k in (0,1):
            n = counts[e+k]
            part = element(C,b-a,n,n,k,k)
            old = diagonal[e+k]
            diagonal[e+k] = part if old is None else old+part
        links.append(element(C,b-a,counts[e],counts[e+1],0,1))
    cut = 0 if side=='south' else len(nodes)-1
    diagonal[cut] += sparse.diags(3*CAP[side]*np.arange(counts[cut]))
    blocks = np.empty((len(nodes),len(nodes)),dtype=object); blocks.fill(None)
    for i,d in enumerate(diagonal):
        blocks[i,i] = (d+d.T)*.5
        if i < len(links):
            blocks[i,i+1] = links[i]
            blocks[i+1,i] = links[i].T
    return sparse.bmat(blocks,format='csr')


def solve(A, rhs, angular_order):
    # Block Jacobi in angular order, retaining every radial entry of each block.
    groups = angular_order//16
    factors = []
    for k in range(int(groups.max())+1):
        idx = np.flatnonzero(groups==k)
        if len(idx):
            factor = linalg.splu(A[idx,:][:,idx].tocsc(),permc_spec='MMD_AT_PLUS_A')
            factors.append((idx,factor))
    def precondition(v):
        out = np.zeros_like(v)
        for idx,factor in factors:
            out[idx] = factor.solve(v[idx])
        return out
    prec = linalg.LinearOperator(A.shape,matvec=precondition,dtype=float)
    it = []
    x,status = linalg.gmres(A,rhs,M=prec,rtol=3e-11,atol=1e-20,restart=30,maxiter=12,
                           callback=lambda r:it.append(float(r)),callback_type='pr_norm')
    if not np.all(np.isfinite(x)):
        raise ArithmeticError('nonfinite positive-wing trial')
    return x, status, len(it)


def maximum_principle(endpoints, library, out):
    """Bound each actual outer mean by a whole-domain ground-state comparison."""
    import ctypes
    from fractions import Fraction as F
    from r623_adaptive_reference_residual import Synthesis
    from r623_endpoint_measurements import decimal
    if digest(endpoints)!=INPUT:
        raise ValueError('wrong complete turning endpoints')
    N=65536
    fft=Synthesis(ctypes.CDLL(str(library.resolve())),N)
    result={}
    halfstep=F('3.141592653589794')/N  # normalized angle X=3theta
    # Upward second-order error from the nearest grid point at an extremum.
    with np.load(endpoints,allow_pickle=False) as z:
        for direction in ('sn','ns'):
            prices={}
            for side,key,bottom in (('south','s','0.40214326728'),('north','n','0.23261053485')):
                h=z[direction+'_'+key][:,0].copy()
                coeff=h.copy();coeff[1:]*=np.sqrt(2.)
                samples=fft.grid(coeff[None,:],[0])[0]
                coeff_upper=[F.from_float(abs(v))*F('1.000000000000001') for v in coeff]
                l1=sum(coeff_upper)
                roundoff=F('1e-11')*l1+F('1e-120')
                second=sum(i*i*v for i,v in enumerate(coeff_upper))
                residual=roundoff+second*halfstep**2/2
                L=F.from_float(float(np.min(samples)))-residual
                U=F.from_float(float(np.max(samples)))+residual
                L=max(L,-l1);U=min(U,l1)
                cuts=(min(F(0),L)/F(bottom),max(F(0),U)/F(bottom))
                prices[side]=(cuts,dict(modes=len(h),turn=[decimal(L,-1),decimal(U,1)],
                    samplingError=decimal(residual,1),outerMean=[decimal(cuts[0],-1),decimal(cuts[1],1)]))
            sl,su=prices['south'][0]; nl,nu=prices['north'][0]
            result[direction]=dict(south=prices['south'][1],north=prices['north'][1],
                                  southMinusNorth=[decimal(sl-nu,-1),decimal(su-nl,1)])
    out.mkdir(parents=True,exist_ok=True)
    (out/'both-original-cut-means.json').write_text(json.dumps(result,sort_keys=True)+'\n')
    print('GROUND_MAXIMUM_ORIGINAL_MEANS',json.dumps(result,sort_keys=True),flush=True)

def main(models, endpoints, side, out):
    if digest(endpoints)!=INPUT:
        raise ValueError('wrong complete signed endpoint archive')
    with np.load(endpoints,allow_pickle=False) as z:
        h = z['ns_s' if side=='south' else 'sn_n'][:,0].copy()
    if h.shape != ((4097,) if side=='south' else (2049,)):
        raise ValueError('incomplete remote height')
    nodes,counts = selected_mesh(side,h)
    starts = np.r_[0,np.cumsum(counts)]
    root = 0 if side=='north' else len(nodes)-1
    cut = len(nodes)-1-root
    bank = CollarBank(models,nodes[0],nodes[-1])
    if len(bank.files)!=24 or set(bank.files.values())!=set(BANK_SHA):
        raise ValueError('changed original material bank')
    A = assemble(nodes,counts,bank,side)
    cols = np.arange(starts[root],starts[root+1])
    unknown = np.arange(starts[-1]) < starts[root] if root else np.arange(starts[-1]) >= starts[1]
    rhs = -(A[unknown,:][:,cols]@h)
    order = np.concatenate([np.arange(n,dtype=np.int32) for n in counts])
    sub = A[unknown,:][:,unknown]
    print('REMOTE_RITZ_DIMENSIONS',side,len(rhs),sub.nnz,flush=True)
    state,status,it = solve(sub,rhs,order[unknown])
    values = np.zeros(starts[-1])
    values[unknown] = state; values[cols] = h
    r = A@values
    if not np.array_equal(values[cols],h):
        raise ValueError('lost literal root trace')
    out.mkdir(parents=True,exist_ok=True)
    path = out/'remote-positive-trial.npz'
    np.savez_compressed(path,side=side,nodes=nodes,counts=counts,starts=starts,
                        field=values,rootHeight=h,outerTrace=values[starts[cut]:starts[cut+1]],
                        designPort=r[cols],bank=json.dumps(bank.files,sort_keys=True))
    report = dict(side=side,fieldInput=INPUT,bank=bank.files,
                  physicalOrder='e0=1, e_j=sqrt(2)cos(3jtheta); tau increasing',
                  rootPressure='outward from positive wing (+tau south, -tau north)',
                  scope='numerical trial; complete physical enclosure is a separate measurement',
                  nodeCount=len(nodes),unknowns=len(state),designBand=BAND,
                  referenceStatus=int(status),iterations=it,
                  referenceInteriorNorm=float(np.linalg.norm(r[unknown])),
                  outerMean=float(values[starts[cut]]),normHeight=float(np.linalg.norm(h)),
                  referenceEnergy=float(values@r),memberSHA256=digest(path))
    (out/'remote-positive-trial.json').write_text(json.dumps(report,sort_keys=True))
    print('REMOTE_POSITIVE_TRIAL',json.dumps(report,sort_keys=True),flush=True)


if __name__ == '__main__':
    parser = argparse.ArgumentParser()
    sub=parser.add_subparsers(dest='command',required=True)
    p=sub.add_parser('design')
    p.add_argument('models',type=Path); p.add_argument('endpoints',type=Path)
    p.add_argument('side',choices=('south','north')); p.add_argument('output',type=Path)
    p=sub.add_parser('means')
    p.add_argument('endpoints',type=Path);p.add_argument('library',type=Path);p.add_argument('output',type=Path)
    args=parser.parse_args()
    if args.command=='means':
        maximum_principle(args.endpoints,args.library,args.output)
    else:
        main(args.models,args.endpoints,args.side,args.output)
