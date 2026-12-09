"""Test two original material Riesz covectors and two measured physical trace covectors."""
import argparse
import hashlib
import json
from fractions import Fraction as F
from math import comb, isqrt, prod
from pathlib import Path
from types import SimpleNamespace

import numpy as np

from material_terminal_centered_scalar import n, nn, w
from material_terminal_merge_backward import close, inertia
from material_terminal_segment_backward import join
from material_terminal_selected_interface_gram import LOW, HIGH
from r607_south_physical_dtn import digest
from r623_ordered_turn_material_reactions import only
from r633_higher_material_shift import SCALE, SIGNATURE, common_matrix, packet
from r633_two_face_material_gap import GRAM_UP, DELTA, PERT, SHIFT, blocks, face_name
from r633_changed_material_pivots import CASES, LocalRecord

OLD_TERMINAL = '09967bb619bdc6a4b6eb022a0361621a7388746b997b7585c11ed20e7a0a29c1'
ZERO_EIGEN_UP = F('5.073e-14')  # Row-sum bound on the full two by two derivative-complement Gram.
BINARY_SCALE = 2**48
# Actual proposals, selected from the two original certified comparisons in run 48418059837.
PROPOSALS = {
    9: ('53cb020607919c1781feb25fe864e0516bba8bc84fe627430334b897c7cc5c93',
        'a3de5f0e20de2a5215701ae16059709e49dba3e9e5cc51b6eda30262f9b25099',1709),
    16: ('779cf2b0a2ae64cccdae815a5147c04dfdee2a9cb3d3e1088207e6d43b0a8480',
         'ed92ef93030d2ae2167780d3039e6707ea24aa5edb1df5794e6b7f5a546554cc',2822)}



def dyadic_up(x, bits=80):
    den=1<<bits
    return F(-((-x*den).__floor__()),den)


def tanh_down(x):
    """tanh(x) from Taylor's positive lower sum for exp(2*x)."""
    x=min(x,F(16))
    step=total=F(1)
    for j in range(1,53):
        step*=2*x/j
        total+=step
    return F(((total-1)/(total+1)*BINARY_SCALE).__floor__(),BINARY_SCALE)


def norm2_bound(heights,left,right):
    # Free-end energy on this disjoint interval already pays this point value.
    # Sum after ceiling to keep the rational row budgets tractable.
    assert left>0 and right>0
    ans=F(0)
    for j,height in enumerate(heights):
        if not height:
            continue
        k=F(isqrt((1+9*j*j)*BINARY_SCALE**2),BINARY_SCALE)
        m=F(1,2) if j else F(1)
        denom=m*k*(tanh_down(k*left)+tanh_down(k*right))
        ans+=dyadic_up(F(float(height))**2/denom)
    return ans


def choose(root,index,side,nodes):
    l,r=CASES[index]
    tag=f'{l}-{r}'
    p=only(root,'local-trace-proposals-'+tag+'.json')
    b=only(root,'local-trace-proposals-'+tag+'.npz')
    row=json.loads(p.read_text())
    if (digest(p),digest(b))!=PROPOSALS[index][:2]:raise ValueError('different physical proposals')
    mfile=only(root,f'{face_name(side)}-{tag}.json')
    meta=json.loads(mfile.read_text())
    if row['segment']!=[l,r] or dict(row['sources'])[side]!=digest(mfile):
        raise ValueError('unrelated directed local observations')
    if (meta['first'],meta['end'],meta['side'],meta['nodes'])!=(l,r,side,digest(mfile.parent/'nodes.npy')):
        raise ValueError('different local graph')
    if not np.array_equal(nodes[l:r+1],np.load(mfile.parent/'nodes.npy',allow_pickle=False)):
        raise ValueError('different material nodes')
    # A deterministic choice when more than one local count changes:
    # first index gaining negatives, first physical vector in its published proposal.
    choices=sorted((x for x in row['proposals'] if x['indexDifference']>0),key=lambda x:(x['node'],x['key']))
    if not choices:raise ValueError('no excess directed pivot in this interval')
    sel=choices[0];node=sel['node']
    if node!=PROPOSALS[index][2]:raise ValueError('proposal node changed')
    with np.load(b,allow_pickle=False) as saved:
        cov=saved[sel['key']+'TraceCovector'].copy()
        height=saved[sel['key']+'Height'].copy()
    if cov.shape!=(n,) or height.shape!=(n,) or not np.all(np.isfinite(height)) or not np.all(np.isfinite(cov)) or not np.any(cov) or sel['tau']!=nodes[node]:
        raise ValueError('invalid selected trace covector')
    return dict(l=l,r=r,node=node,cov=cov,height=height,key=sel['key'],part=mfile.parent,meta=meta,
                proposal=[digest(p),digest(b)],leafManifest=digest(mfile))


def widen(M):
    # Both new passive axes precede the two original gauge coordinates.
    d=len(M);new=np.zeros((d+2,d+2),dtype=M.dtype)
    existing=np.r_[np.arange(d-2),d,d+1]
    new[np.ix_(existing,existing)]=M
    return new


def add_axes(port):
    return np.r_[port[:-2],0.,0.,port[-2:]]


def local_segment(root,nodes,side,i,trial,old_file,outfile,signature):
    l,r,at=trial['l'],trial['r'],trial['node']
    meta=trial['meta'];directory=trial['part']
    with np.load(old_file,allow_pickle=False) as old, np.load(directory/'whole.npz',allow_pickle=False) as same:
        if digest(directory/'whole.npz')!=meta['whole']:
            raise ValueError('unidentified reconstructed segment')
        info=json.loads(str(old['metadata']));gram=old['gram'].copy();expected=int(old['negative'])
        if info!=json.loads(str(same['metadata'])) or expected!=int(same['negative']) or (l,r)!=(int(old['first']),int(old['end'])):
            raise ValueError('different indexed physical segment or source family')
        # Independent certified pivots on the same dyadic inputs may choose different
        # floating approximants. Replace the two complete local graphs and their prices.
        # The existing eight-column Gram is a separate sum on the original physical inputs.
    info['sourceHashes']=signature
    p=4+(8 if side<0 else 0)+4
    ww=np.ones(p);edges=np.diff(nodes)
    def weight(j):
        dx=(edges[j-1] if j else 0)+(edges[j] if j<len(edges) else 0)
        return np.asarray(dx*w*(1+nn**2)/56,float)
    heights=np.zeros((r-l+1,n));ports=np.zeros(p);bubble=0.;neg=0;stack=[]
    for j,name,sha in meta['elements']:
        file=directory/name
        if not l<=j<r or digest(file)!=sha:
            raise ValueError('different certified element')
        with np.load(file,allow_pickle=False) as leaf:
            A=(widen(leaf['high']),widen(leaf['low']))
            er=leaf['charges']
            bubble=max(bubble,float(np.max(er[:5*n])))
            heights[j-l]+=er[5*n:6*n];heights[j-l+1]+=er[6*n:7*n];ports+=add_axes(er[7*n:])
        if j==at:
            col=2*n+p-4+i
            val=np.ldexp(trial['cov'],-12)
            if not np.array_equal(np.ldexp(val,12),trial['cov']):
                raise ValueError('trace source did not admit exact dyadic scaling')
            assert not np.any(A[0][:n,col]) and not np.any(A[1][:n,col]) and SCALE==4096.
            A[0][:n,col]=val;A[0][col,:n]=val
        stack.append((j,j+1,A))
        while len(stack)>1:
            a,m,X=stack[-2];mm,b,Y=stack[-1]
            if mm!=m:raise ValueError('broken element patch')
            if m-a!=b-m and j+1!=r:break
            joined,e,nc,_=join(X,Y,weight(a),weight(m),weight(b),ww,5)
            heights[m-l]+=e[:n];heights[a-l]+=e[n:2*n];heights[b-l]+=e[2*n:3*n]
            ports+=e[3*n:];neg+=nc;stack[-2:]=[(a,b,joined)]
    if len(stack)!=1 or stack[0][:2]!=(l,r) or neg!=expected:
        raise ValueError('changing a passive port altered the scalar inertia')
    H,L=stack[0][2]
    np.savez(outfile,high=H,low=L,left=heights[0],right=heights[-1],
             inner=max(bubble,float(np.max(heights[1:-1],initial=0.))),port=ports,gram=gram,
             negative=neg,first=l,end=r,metadata=json.dumps(info,sort_keys=True))


def unchanged(old_file,new_file,signature):
    with np.load(old_file,allow_pickle=False) as z:
        info=json.loads(str(z['metadata']));info['sourceHashes']=signature
        np.savez(new_file,high=widen(z['high']),low=widen(z['low']),port=add_axes(z['port']),
                 metadata=json.dumps(info,sort_keys=True),
                 **{k:z[k] for k in ('left','right','inner','gram','negative','first','end')})


def eval_poly(b,x):
    return sum((v*x**i for i,v in enumerate(b)),F(0))


def derivative(b):
    return [i*b[i] for i in range(1,len(b))]


def square_integral(b):
    return sum((u*v/F(i+j+1) for i,u in enumerate(b) for j,v in enumerate(b)),F(0))


def bernstein_sup(b):
    d=len(b)-1
    return max(abs(sum(b[j]*F(comb(i,j),comb(d,j)) for j in range(i+1))) for i in range(d+1))


def compact_spline(nodes,t,root,index):
    """An exactly joined C2 physical trial on at most four original cells."""
    node=t['node']
    start=max(t['l'],min(t['r']-4,node-2))
    knots=list(map(lambda x:F(float(x)),nodes[start:start+5]))
    if not start<node<start+4 or len(knots)!=5:raise ValueError('no interior cardinal spline knot')
    # Truncated-power divided difference formula for the cubic B-spline.
    den=[prod(a-b for j,b in enumerate(knots) if j!=i) for i,a in enumerate(knots)]
    polys=[];widths=[b-a for a,b in zip(knots,knots[1:])]
    for k,h in enumerate(widths):
        coeff=[]
        for j in range(4):
            coeff.append((knots[-1]-knots[0])*comb(3,j)*(-h)**j*
                         sum((knots[i]-knots[k])**(3-j)/den[i] for i in range(k+1,5)))
        polys.append(coeff)
    scale=polys[node-start][0]
    if scale<=0:raise ValueError('zero cardinal spline')
    polys=[[y/scale for y in p] for p in polys]
    fixed=[]
    for k,poly in enumerate(polys):
        h=widths[k];dc=[x/h for x in derivative(poly)];dd=[x/h for x in derivative(dc)]
        fixed.append([poly,dc,dd])
    for k in range(5):
        for j in range(3):
            left=eval_poly(fixed[k-1][j],F(1)) if k else F(0)
            right=fixed[k][j][0] if k<4 else F(0)
            if left!=right:raise ValueError('C2 trace mismatch')
    radial_max=[max(bernstein_sup(z[j]) for z in fixed) for j in range(3)]
    height=list(map(lambda x:F(float(x)),t['height']))
    cov=list(map(lambda x:F(float(x)),t['cov']))
    angular=[sum(abs(v)*(3*j)**d for j,v in enumerate(height)) for d in range(3)]
    mass_norm=[sum((u**2*(1 if j==0 else F(1,2))*(3*j)**(2*d)
                    for j,u in enumerate(height)),F(0)) for d in (0,1)]
    nm=sum(h*(mass_norm[0]*square_integral(z[1])+(mass_norm[0]+mass_norm[1])*square_integral(z[0]))
           for h,z in zip(widths,fixed))
    a,b,nd,body,radius=packet(only(root,'material-q-riesz-%02d.npz'%index),index)
    if not np.array_equal(nd,nodes[a:b+1]) or not a<=start<start+4<=b:
        raise ValueError('spline support leaves the validated Riesz packet')
    center=[F(0),F(0)];error=[F(0),F(0)]
    shapes=[]
    for i,poly in enumerate(polys):
        c3=poly[3]/4;c2=(poly[2]+6*c3)/2
        v=[poly[0],sum(poly),c2,c3]
        if poly[1]!=v[1]-v[0]-2*c2+2*c3:raise ValueError('wrong physical Legendre bubbles')
        shapes.append(list(map(str,v)))
        for s,coef in enumerate(v):
            for j,hh in enumerate(height):
                y=coef*hh
                for q in range(2):
                    center[q]+=y*F(float(body[start+i-a,s,j,q]))
                    error[q]+=abs(y)*F(float(radius[start+i-a,s,j,q]))
    return dict(first=start,end=start+4,node=node,nodes=list(map(str,knots)),shapes=shapes,
               trialHeightMember=t['key']+'Height',endpointAndFiveBubbleOrder=[0,1,2,3,4,5,6],
               H1Squared=str(dyadic_up(nm)),traceSelf=str(sum(x*y for x,y in zip(cov,height))),
               oldMaterialRieszCenter=list(map(str,center)),oldMaterialRieszError=list(map(str,error)),
               flatDerivativeSup={f'{k},{j}':str(dyadic_up(radial_max[k]*angular[j])) for k in range(3) for j in range(3-k)},
               zeroTwoPhysicalCuts=True,zeroTwoGaugeValues=(start>0 and start+4<len(nodes)-1 and not start<=2032<=start+4),
               fieldParameterCoordinates=[0,0,0],zeroContinuousDerivativeComplement=True)


def gram(root,trials,nodes):
    cross=[];diag=[]
    # Disjoint Neumann intervals meet at an exact material node between the targets.
    a,b=trials[0]['node'],trials[1]['node']
    if not(a<b):raise ValueError('non-disjoint physical trace observations')
    mid=(a+b)//2
    for t,i,j in zip(trials,(0,mid),(mid,len(nodes)-1)):
        l,r=t['l'],t['r']
        low=only(root,f'lower-{l}-{r}.json')
        qfile=low.parent/'q-traces.npy'
        with qfile.open('rb') as stream:q=np.load(stream,allow_pickle=False)
        if q.shape!=(r-l+1,n,2):raise ValueError('incorrect original test trace dimensions')
        vals=q[t['node']-l]
        cross.append([sum((F(float(p))*F(float(v)) for p,v in zip(t['cov'],vals[:,k])),F(0)) for k in range(2)])
        tau=F(float(nodes[t['node']]))
        diag.append(norm2_bound(t['cov'],tau-F(float(nodes[i])),F(float(nodes[j]))-tau))
    matrix=[[F(0) for j in range(4)] for i in range(4)]
    for i in range(2):
        for j in range(2):
            matrix[i][j]=GRAM_UP[i][j];matrix[i][2+j]=matrix[2+j][i]=cross[j][i]
        matrix[2+i][2+i]=diag[i]
    comp=[[matrix[i][j]-sum(cross[k][i]*cross[k][j]/diag[k] for k in range(2)) for j in range(2)] for i in range(2)]
    tr=comp[0][0]+comp[1][1];det=comp[0][0]*comp[1][1]-comp[0][1]**2
    if tr<=0 or det<=0:raise ValueError('upper Gram Schur complement is not positive')
    eig=max(det/tr,min(comp[k][k]-abs(comp[0][1]) for k in range(2)))
    return matrix,eig


class GlobalPivots(LocalRecord):
    def cap(self,l,r,offset,before,count,cert):
        high,low=before
        center=np.asarray(high[:n,:n].astype(np.longdouble)+low[:n,:n].astype(np.longdouble),dtype=np.float64)
        p=self.out/f'polar-pivot-{offset}.npz'
        np.savez_compressed(p,center=center)
        self.joins.append([int(l),int(l if offset==0 else r),int(r),int(count),float(cert),p.name,digest(p)])


def face(root,side,out):
    files,nodes,fee,parts=blocks(root,side)
    old=only(root,'two-directed-material-faces.json')
    if digest(old)!=OLD_TERMINAL:raise ValueError('different complete two-face terminal')
    reference=json.loads(old.read_text())[face_name(side)]
    if reference['parts']!=parts or F(reference['rieszFiniteRadius'])!=fee:
        raise ValueError('source or directed block changed')
    trials=[choose(root,j,side,nodes) for j in sorted(CASES)]
    signature=SIGNATURE+['nodal-trace/'+hashlib.sha256(t['cov'].tobytes()).hexdigest() for t in trials]
    lookup={(t['l'],t['r']):(i,t) for i,t in enumerate(trials)}
    out.mkdir(parents=True,exist_ok=True)
    folder=out/'graphs';folder.mkdir(exist_ok=True);new=[]
    for oldfile,(l,r,_) in zip(files,parts):
        target=folder/f'{l:04}-{r:04}.npz'
        if (l,r) in lookup:
            i,t=lookup[l,r];local_segment(root,nodes,side,i,t,oldfile,target,signature)
        else:unchanged(oldfile,target,signature)
        new.append(target)
    spec=dict(which=side,scale=6,table=LOW if side<0 else HIGH,directedMaterialShift=SHIFT.hex())
    src=SimpleNamespace(cols=4,scale=SCALE,cut=np.zeros((2,n,4)),sha=signature)
    pivs=out/'interface-centers';pivs.mkdir(exist_ok=True)
    observer=GlobalPivots(pivs)
    M,G,count,field,port=close(side,new,np.column_stack((nodes[:-1],nodes[1:])),5,matched=(spec,src),observer=observer)
    if len(observer.joins)!=len(parts)+1:raise ValueError('incomplete set of global material pivots')
    if count!=reference['count'] or not np.array_equal(G,np.asarray(reference['gram']).reshape(G.shape)):
        raise ValueError('the passive observations changed the original graph')
    result=dict(side=side,oldTerminal=OLD_TERMINAL,count=count,ports=port.tolist(),field=str(F(float(field))),
                maxWidth=str(F(float(max(np.diff(nodes)))*(1+1e-12))),gram=G.tolist(),
                matrix=[[str(x) for x in row] for row in M],signature=signature,
                finiteFee=str(fee),globalPivots=observer.joins,trials=[dict(node=t['node'],key=t['key'],proposal=t['proposal'],leaf=t['leafManifest']) for t in trials])
    if side==-1:
        result['compactTrials']=[compact_spline(nodes,t,root,i) for t,i in zip(trials,sorted(CASES))]
        gm,e=gram(root,trials,nodes);result.update(traceGram=[[str(x) for x in row] for row in gm],errorDenominator=str(e))
    p=out/f'{face_name(side)}-four-observations.json'
    p.write_text(json.dumps(result,sort_keys=True)+'\n')
    print('FOUR_MATERIAL_OBSERVATIONS',side,count,port.tolist(),field,digest(p),flush=True)


def reduced(lower,upper,c,orient):
    M=[[F(x) for x in r] for r in lower['matrix']]
    U=[[F(x) for x in r] for r in upper['matrix']]
    p=list(map(lambda x:F(float(x)),lower['ports']));u=list(map(lambda x:F(float(x)),upper['ports']))
    if len(M)!=16 or len(U)!=8:raise ValueError('incorrect directed terminal dimensions')
    # Put the six original active and two old Riesz axes into their established order.
    li=[0,1,2,3,4,5,6,7,8,9,10,11,14,15]
    ui=[0,1,6,7]
    A=common_matrix([[M[i][j] for j in li] for i in li],np.array(lower['gram']),
                    [p[i] for i in li],[[U[i][j] for j in ui] for i in ui],[u[i] for i in ui])
    a=[r+[F(0),F(0)] for r in A]+[[F(0)]*10 for _ in range(2)]
    il=[0,1,14,15,3,5,10,11,12,13]
    iu=[0,1,6,7,None,None,2,3,4,5]
    sig=[1,1,-1,-1,0,0,orient,orient,orient,orient]
    for i in range(10):
        for j in range(10):
            if max(i,j)>=8:a[i][j]=(M[il[i]][il[j]]+M[il[j]][il[i]])/2
            if max(i,j)>=6 and iu[i] is not None and iu[j] is not None:
                a[i][j]-=sig[i]*sig[j]*(U[iu[i]][iu[j]]+U[iu[j]][iu[i]])/2
        if i<4:a[i][i]-=2*(c-F('1e-8'))
        if i>=8:a[i][i]-=p[il[i]]
        if i>=6:a[i][i]-=u[iu[i]]
    return a


def terminal(root,out):
    lower=json.loads(only(root,'lower-four-observations.json').read_text())
    upper=json.loads(only(root,'upper-four-observations.json').read_text())
    if any(lower[k]!=upper[k] for k in ('oldTerminal','maxWidth','signature','finiteFee')) or \
       any(l['proposal']!=u['proposal'] or l['node']!=u['node'] or l['key']!=u['key'] for l,u in zip(lower['trials'],upper['trials'])):
        raise ValueError('the two faces used different physical observations')
    gm=[[F(x) for x in r] for r in lower['traceGram']]
    eig=F(lower['errorDenominator']);fee=F(lower['finiteFee'])
    width=F(lower['maxWidth']);j2=1+(1+1062**2)*(width/11)**2
    base=8773825+lower['count']-upper['count'];tests=[]
    for c in map(F,('1e-6','6e-7','3e-7','1e-7')):
        for o in (-1,1):
            A=reduced(lower,upper,c,o)
            for rho in map(F,('0','4.79154174e-10','2.43e-10')):
                rooms=[F('.49')*(F('2.13e-6')-F(x['field'])-F('3e-11')-rho) for x in (lower,upper)]
                for factor in (1,4,16,64,256,1024,16384):
                    s=c*factor;split=2*s*(1/DELTA-1)
                    required=c+PERT+split*fee/eig
                    zero=F('.09989084022195')-2*required*j2-split*ZERO_EIGEN_UP/eig
                    gain=s*(1-DELTA)/2
                    B=[r.copy() for r in A]
                    for i in range(4):
                        for j in range(4):B[i+6][j+6]-=gm[i][j]/(gain*int(SCALE)**2)
                    neg=base+inertia(B)-6
                    tests.append(dict(c=str(c),s=str(s),orientation=o,rho=str(rho),
                                      inertia=neg,required=str(required),rooms=list(map(str,rooms)),
                                      zero=str(zero),passCount=neg==8773827,
                                      passAll=neg==8773827 and min(rooms)>required and zero>F('.0998')))
    pivots=[]
    left=lower['globalPivots'];right=upper['globalPivots']
    if len(left)!=98 or len(right)!=98:raise ValueError('missing global directed pivots')
    for x,y in zip(left,right):
        if x[:3]!=y[:3] or x[5]!=y[5]:raise ValueError('incomparable global directed pivots')
        if x[3]!=y[3]:pivots.append([*x[:3],x[5],x[3],y[3]])
    if sum(v[4]-v[5] for v in pivots)!=3:raise ValueError('global three-count difference not recovered')
    out.mkdir(exist_ok=True,parents=True);p=out/'four-observations-complete-meridian.json'
    p.write_text(json.dumps(dict(lower=lower,upper=upper,tests=tests,changedGlobalPivots=pivots,
        update='L* GramUpper^-1 L is a positive contraction below the exact rank-four orthogonal projector',
        errorDenominatorScope='Schur lower bound for the chosen GramUpper; the true Gram was not bounded below here'),sort_keys=True)+'\n')
    print('CERTIFIED_GLOBAL_PIVOT_DIFFERENCES',pivots,flush=True)
    print('FULL_MATERIAL_FOUR_OBSERVATION_TESTS',json.dumps([{k:t[k] for k in ('c','s','orientation','inertia','passAll')}
        for t in tests if t['rho']==str(F('4.79154174e-10'))],sort_keys=True),digest(p),flush=True)


if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('mode',choices=['face','terminal'])
    parser.add_argument('root',type=Path)
    parser.add_argument('out',type=Path)
    parser.add_argument('--side',type=int,choices=[-1,1])
    args=parser.parse_args()
    if args.mode=='face':face(args.root,args.side,args.out)
    else:terminal(args.root,args.out)
