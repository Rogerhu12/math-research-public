"""Signed two-turn Schur completion, P6 and derivative-only prices, and all six original rows."""
import argparse
import gzip
import json
from pathlib import Path
import numpy as np
from r607_south_physical_dtn import digest
from r623_material_probe_phase import cards
from r623_native_reference_material_defects import MASS, MODE, WEIGHTS, only
from r633_closed_scalar_response_posterior import AFILES,HFILES,LFILES,loc,weights
from r633_new_meridian_native_actions import inputs
from r633_weighted_material_riesz_residual import exact_riesz,global_nodes,shape_matrices
from r633_closed_principal_operator_prices import coefficients,components
from r633_weak_gauss_on_closed_responses import RIESZ,PREVIOUS,GEOMETRY,regular_value,read_json

D=np.longdouble
UP=D('1.000012')
TINY=D('1e-72')
CELLS=(1216,3159)
CHECKPOINT='a4ba14c980c0419cff927213776c184c35ae84a532a077038809742d5a44dccb'
OLDPRINCIPAL='d814411eb9fec39761c041ab0b36cf96ae0bc3d093362c3093104b5f337a5ff0'


def sq(v,c,r):
    return max(D(0),v@c@v+abs(v)@r@abs(v)+D('1e-11')*(abs(v)@abs(c)@abs(v))+TINY)*UP


def load_prior(root,nodes):
    high=[]
    for direction,pin in zip(('sn','ns'),HFILES):
        with loc(root/'high',direction+'-closed-material-flux.npz',pin) as f:high.append(f['fieldRows'])
    data=[]
    for i,(lo,hi) in enumerate(((0,2032),(2032,4119))):
        side=('south','north')[i];e=CELLS[i]
        with loc(root/'low',f'closed-response-{lo}-{hi}.npz',LFILES[i]) as f:
            low=f['rawRows'];activeCoeffs=f['parameterCoordinates'].astype(D)
        with loc(root/'active',side+'-two-active-native-rows.npz',AFILES[i]) as f:
            active=f['rows'];at=e-lo
            extra=[f[k][at].astype(D) for k in ('activeZeroCenter','activeZeroRadius','activeArithmeticSquared','activeMaterialSquared')]
        data.append((low,active,extra))
    return np.stack(high,axis=-1),data,activeCoeffs


def covariance(mesh,w,raw,cc,pr,v,Z):
    # Four original/P6 sources: H-X-parameters, H-Y-gauges, and the
    # southern and northern corrections. The complete 4120 physical nodes
    # precede the norm. Six pairwise positive combinations recover all
    # off-diagonal Riesz products by rigorous polarization.
    high,parts=raw
    h=np.diff(mesh.astype(D));basis=shape_matrices()
    pairs=[(a,b) for a in range(4) for b in range(a+1,4)]
    upper=np.zeros(10,dtype=D);lower=upper.copy()
    v64=np.asarray(v,dtype=float)
    params=cc[:,:2]@v;gau=cc[:,2:]@v
    for j in range(355):
        b=np.zeros((4119,7,4))
        for i,(l,r) in enumerate(((0,2032),(2032,4119))):
            lo,ac,_=parts[i];hh=high[l:r,:,j]@v64
            b[l:r,:,0]=hh-lo[:,:,j,:2]@v64-ac[:,:,j,:]@np.asarray(params,dtype=float)
            b[l:r,:,1]=hh-lo[:,:,j,2:]@v64
        if j==0:
            b[0,0,1]-=float(gau[0]);b[-1,1,1]+=float(gau[0])
        else:
            b[2031,1,1]-=float(gau[1]*(1-D(.43)**2)*j*D(.43)**(j-1))
        for i,e in enumerate(CELLS):b[e,:,2+i]=Z[i]['rows'][:,j]@v64
        # The four individual stored columns define binary centers. Form
        # the six polarization sums in extended precision and bound their
        # absolute errors in the original seven-shape dual itself. A
        # relative error in a cancelled mixed Riesz product is insufficient.
        b=b.astype(D)
        rhs=np.stack([b[:,:,q] for q in range(4)]+[b[:,:,a]+b[:,:,k] for a,k in pairs],axis=-1)
        pair_error=np.stack([D('3e-17')*(abs(b[:,:,a])+abs(b[:,:,k]))+TINY for a,k in pairs],axis=-1)
        pair_error/=np.sqrt(MASS[j])
        nv=h*(w[:,2]+MODE[j]**2*w[:,1])
        nd=global_nodes(np.stack((nv,nv),axis=1))/56
        nodal=np.sum(global_nodes(pair_error[:,:2])**2/nd[:,None],axis=0)
        bd=(4*w[:,0]/h)[:,None,None]/np.arange(3,12,2,dtype=D)[None,:,None]
        bubb=np.sum(pair_error[:,2:]**2/bd,axis=(0,1))
        er=np.r_[np.zeros(4,dtype=D),np.sqrt(nodal+bubb)*UP+TINY]
        g,num=exact_riesz(h,w,rhs,j,basis)
        ul=np.sqrt(np.maximum(0,g))*UP+er+TINY
        # Reverse triangle gives a lower norm for polarization only.
        ll=np.maximum(0,np.sqrt(np.maximum(0,g))*(1-D('1e-5'))-D('2.0001')*np.sqrt(num)-er-TINY)
        upper+=ul*ul;lower+=ll*ll
    c=np.zeros((4,4),dtype=D);rad=c.copy()
    for i in range(4):c[i,i]=(upper[i]+lower[i])/2;rad[i,i]=(upper[i]-lower[i])/2
    for k,(a,b) in enumerate(pairs):
        lo=(lower[k+4]-upper[a]-upper[b])/2
        hi=(upper[k+4]-lower[a]-lower[b])/2
        c[a,b]=c[b,a]=(lo+hi)/2;rad[a,b]=rad[b,a]=(hi-lo)/2
    # Floating formation of the original two source columns is separately
    # covered by the old joint inputMomentArithmetic. Addition in the six
    # polarization right sides and the two new field products uses the
    # sum of absolute seven moments from the signed turn matrix.
    radius=D('3e-13')*(abs(c)+rad+np.sqrt(upper[:4,None]*upper[None,:4]))+TINY
    return c,rad*UP+radius


def phase_data(root,e):
    old=cards(root/'phase','actual-field-phase.npz')
    new=cards(root/'refined','recentered-phase-squares.npz')
    for a,(b,file) in old.items():
        if a<=e<b:
            if b!=new[a][0]:raise ValueError('physical phase partition')
            with np.load(file) as f,np.load(new[a][1]) as g:
                return f['zeroDerivativeSquared'][e-a].astype(D),np.minimum(f['coefficientL2Squared'][e-a],g['coefficientL2Squared'][e-a]).astype(D)
    raise ValueError('missing terminal phase density')


def turn_terms(root,i,v,part,extra,z,geo,en,w):
    side=('south','north')[i];e=CELLS[i];raw,forms=geo
    h,rates,nodes=raw;delta=forms[e]
    # No unpriced extension through a polar boundary: zeta is zero at every
    # original node and is supported strictly inside the two material cells.
    ez=np.array([np.sqrt(sq(v,c,r)) for c,r in zip(z['energy'],z['energyRadius'])],dtype=D)
    az=abs(v);ce=np.asarray(z['rowSlotError'],dtype=D)@az*UP+TINY
    # The three true-minus-native slot bounds use the complete pointwise
    # typed coefficient on both cell interiors; no P6-only L-infinity
    # inequality is applied to a degree-12 field.
    physical=delta@ez
    weighted=(ce+physical)/np.sqrt(w[e])
    # The derivative correction feed for true-minus-model excludes numerical
    # Bz actions already inside the jointly measured radial matrix.
    dw=physical[0]+D('.061151')*h[e]*(1062*physical[1]+physical[2])
    low=read_low(root,side,e,nodes)
    zrows=z['rows'].astype(D);zabs=z['absoluteRows'].astype(D)
    # Seven separately stored covector rows may carry unequal endpoint
    # roundoff even for a pure derivative. This price therefore uses
    # their actual 7-shape moduli, including the free-node denominators.
    absrow=D('3e-11')*(zabs@az)+TINY
    hcell=h[e]
    nodal2=np.sum(absrow[:2]**2*56/(hcell*MASS*(w[e,2]+MODE**2*w[e,1])))
    bubble2=np.sum((absrow[2:]**2/MASS)*hcell*np.arange(3,12,2)[:,None]/(4*w[e,0]))
    rowRound=(np.sqrt(nodal2)+np.sqrt(bubble2))*UP+TINY
    pairs=[]
    for j in (0,2):
        t=low[:,:,j:j+2]@v
        center=np.sum((zrows@v)*t)
        rd=D('1e-11')*np.sum((zabs@az)*(abs(low[:,:,j:j+2])@az))+TINY
        pairs.append((center,rd))
    zH=v@z['highCorrected'].astype(D)@v
    zHr=az@z['highCorrectedRadius'].astype(D)@az+TINY
    zZ=v@z['selfCorrection'].astype(D)@v
    zZr=az@z['selfCorrectionRadius'].astype(D)@az+TINY
    A,Ar,nerr,terr=extra
    activeZero=np.sqrt(np.maximum(0,np.diag(A)+np.diag(Ar))+TINY)*UP
    active=activeZero*ez[0]+(np.sqrt(nerr)+np.sqrt(terr)).T@ez[[0,2]]
    # Original scalar phase: the signed design's radial-complement
    # error is stored separately for every physical cosine. The remaining
    # three complete coefficient enclosures are integrated on this cell.
    ph0,ph1=phase_data(root,e)
    modeGram=z['byModeDerivative'].astype(D)
    mode2=np.maximum(0,np.einsum('i,mij,j->m',v,modeGram,v)+D('3e-11')*np.einsum('i,mij,j->m',az,abs(modeGram),az))+TINY
    me=az@z['derivativeRepresentationError'].astype(D)
    ph=(np.sqrt(ph0)@np.sqrt(mode2)+np.linalg.norm(np.sqrt(ph0))*me+
        np.sqrt(ph1)@ez)*UP+TINY
    compact=D('1.47e-14')*np.linalg.norm(ez)*UP+TINY
    # Actual P_X and P_Y pairings for the arithmetic of the Bz moments.
    means=[]
    for j in (0,2):
        with loc(root/'low',f'closed-response-{part[0]}-{part[1]}.npz',LFILES[i]) as f:
            lowEnergy=np.sqrt(f['componentEnergy2'][e-part[0],:,4+j+en['j']].astype(D))*UP
        means.append(lowEnergy)
    # Together -2B(H,z)+B(X,z)+B(Y,z) has coefficient error bounded with
    # the original two true (H-X,H-Y) energies, not with the raw old fields.
    mixedCenter=pairs[0][0]+pairs[1][0]-2*zH
    mixedRad=sum(val[1] for val in pairs)+2*zHr+ce@(means[0]+means[1])+physical@(en['X']+en['Y'])
    return dict(energy=ez,weighted=weighted,rowRound=rowRound,derivative=dw,active=active*UP+TINY,phase=ph,compact=compact,
                mixed=mixedCenter,mixedRad=mixedRad*UP+TINY,self=zZ,selfRad=(zZr+physical@ez)*UP+TINY,
                Zcenter=z['zeroCenter'],Zradius=z['zeroRadius'],activeZ=activeZero)


def read_low(root,side,e,nodes):
    md,arr=inputs(root/side,side);j=e-md['first']
    return np.concatenate((arr['values.npy'][j:j+2],arr['interiors.npy'][j])).astype(D)


def all_rates(root,nodes):
    h,r,wm,W=regular_value(root,nodes)
    c,comp=coefficients(root,nodes,W,include_peak=True)
    with gzip.open(only(root/'geo','full-material-coefficient-budgets.json.gz',GEOMETRY),'rt') as f:rows=json.load(f)['rows']
    ans={}
    for e in CELLS:
        peak=D(rows[e]['F'][1])*UP+TINY
        # This includes non-F 2kJ, all cubic compression and the complete
        # raw Gauss potential on the true R607 point, no angular truncation.
        v=np.sum(r[e])+3*wm[e]**2*D('2.090')*peak/W[e]
        g=c[e,13]+comp[e,2];d=c[e,0]+comp[e,0];s=c[e,1]+comp[e,1]
        ans[e]=np.array([[d,s,0],[s,g,0],[0,0,v]])*UP+TINY
    return (h,r,nodes),ans


def run(root,mat,out,kernel_prior=None):
    with loc(root/'weights','installed-weights.npz',WEIGHTS) as f:nodes=f['nodes']
    saved=None if kernel_prior is None else read_json(kernel_prior,'two-turn-complete-material-responses.json',
        'f3fb9949c30fe00bfd786b88cd0762253170152ff9373a8d1750112ca5906334')
    complete=json.loads(only(root/'compact','compact-repriced-closed-meridian.json').read_text())
    tight=read_json(root/'compact','compact-signed-closed-stresses.json',CHECKPOINT)
    prev=read_json(root/'prev','physical-closed-scalar-posterior.json',PREVIOUS)
    prior=read_json(root/'paid','all-principal-closed-responses.json',OLDPRINCIPAL)
    rb=read_json(root/'riesz','complete-weighted-material-riesz.json',RIESZ)
    H,parts,cc=load_prior(root,nodes);geom=all_rates(root,nodes);graph={}
    Z=[]
    for e in CELLS:
        with np.load(mat/f'cell-{e}-radial-matrix.npz') as f:Z.append({k:f[k] for k in f.files})
    for key,j,v,ww in weights(root,nodes):
        w=np.nextafter(ww.astype(float),0).astype(D)
        cr=complete['rows'][key];old=prior['rows'][key];t0=tight['rows'][key]
        size=v@v;params=cc[:,:2]@v
        if saved is None:
            c,er=covariance(nodes,w,(H,parts),cc,rb,v,Z)
        else:
            if any(t['nativeKernelCheck'].shape!=(2,2) or np.any(t['rows']!=0) or np.any(t['rowSlotError']!=0) for t in Z):
                raise ValueError('the new modes must annihilate the complete nominal retained space')
            # Only the fixed original normal and transpose P6 sources remain.
            # Their directed joint enclosure is carried from the original same
            # two rays. Both new nominal rows vanish identically by construction.
            oldc=np.asarray(saved['rows'][key]['ordinaryCenter'],dtype=D)[:2,:2]
            oldr=np.asarray(saved['rows'][key]['ordinaryRadius'],dtype=D)[:2,:2]
            c=np.zeros((4,4),dtype=D);er=np.zeros_like(c);c[:2,:2]=oldc
            er[:2,:2]=oldr+D('2e-15')*(abs(oldc)+abs(oldr))+TINY
        data=[]
        for i,(l,r) in enumerate(((0,2032),(2032,4119))):
            target=cr['halves'][i]['prices']
            en=dict(X=np.array(target[0]['turnEnergy'],dtype=D),Y=np.array(target[1]['turnEnergy'],dtype=D),j=j)
            data.append(turn_terms(root,i,v,(l,r),parts[i][2],Z[i],geom,en,w))
        results=[]
        # Each fixed pair means the same physical correction for the normal
        # and transpose field, with independent southern/northern scale.
        for A in (0,.25,.5,.75,1):
          for B in (0,.25,.5,.75,1):
            scale=np.array([A,B],dtype=D);cost=[];source=[];K=np.array(cr['normalizedTrial'],dtype=D)
            borders=json.loads(json.dumps(cr['originalBorders']))
            for i,t in enumerate(data):
                alpha=scale[i]
                mc=alpha*t['mixed']+alpha**2*t['self']
                mr=alpha*(t['mixedRad']+abs(params)@t['active'])+alpha**2*t['selfRad']+TINY
                K+=np.array([mc-mr,mc+mr])/size
                for k,loss in (('phase',t['phase']),('compact',t['compact'])):
                    borders[k]['radius']+=float(alpha*loss*UP+TINY)
                borders['pi']['radius']=(np.asarray(borders['pi']['radius'])+np.asarray(alpha*t['active']*UP+TINY,dtype=float)).tolist()
            for k in range(2):
                wnorm=[];znorm=[]
                for i,sname in enumerate(('south','north')):
                    t=data[i];alpha=scale[i];paid=cr['halves'][i]['prices'][k];oldhalf=prev['parts'][i]['prices'][key][k]
                    wnorm.append(np.linalg.norm(np.asarray(paid['slots'],dtype=D)+alpha*t['weighted'])+D(oldhalf['physicalCut'])+alpha*t['rowRound'])
                    oldz=D(oldhalf['referenceDerivative'])*UP
                    oldcell=next((D(p[1])*(1-D('1e-10')) for p in oldhalf['worstDerivativeCells'] if p[0]==CELLS[i]),D(0))
                    rest=max(D(0),oldz*oldz-oldcell*oldcell)
                    u=np.zeros(6,dtype=D);u[2*k:2*k+2]=v;u[4:]=-alpha*v
                    zc=np.sqrt(sq(u,t['Zcenter'],t['Zradius']))
                    if k==0:
                        az,ar=parts[i][2][:2]
                        zc+=np.sqrt(sq(params,az,ar))
                    znorm.append(np.sqrt(rest+zc*zc)+D(paid['coefficientDerivative'])+alpha*t['derivative'])
                u=np.array([int(k==0),int(k==1),-A,-B],dtype=D)
                rnorm=np.sqrt(sq(u,c,er))+np.linalg.norm(wnorm)+D(old['weakTotal'][k])+D(t0['ordinary'][k])+D(rb['rows'][key]['inputMomentArithmetic'][k])
                z=np.linalg.norm(znorm)+D(old['weakDerivative'][k])+D(t0['radialDerivative'][k])
                if A==0 and B==0:
                    rnorm=min(rnorm,D(cr['charges'][k]['ordinary']));z=min(z,D(cr['charges'][k]['derivative']))
                cost.append(float((rnorm*rnorm+18*(1+1/D('.065'))/D('.0998')*z*z)*UP/size))
                source.append([float(rnorm*UP+TINY),float(z*UP+TINY)])
            endpoint=(K[0]-max(cost)) if j==0 else (-K[1]-max(cost))
            results.append(dict(scales=[A,B],trial=K.astype(float).tolist(),ordinaryAndDerivative=source,charges=cost,
                scalarMargin=float(endpoint-D('1e-10')),originalBorders=borders))
        best=max(results,key=lambda a:a['scalarMargin'])
        graph[key]=dict(best=best,all=results,ordinaryCenter=c.astype(float).tolist(),ordinaryRadius=er.astype(float).tolist(),
            cells=[dict(cell=e,energy=t['energy'].astype(float).tolist(),weightedTrueAndArithmetic=t['weighted'].astype(float).tolist(),
                   rowRound=float(t['rowRound']),trueDerivative=float(t['derivative']),activeRadius=t['active'].astype(float).tolist(),
                   compactRadius=float(t['compact']),phaseRadius=float(t['phase']),twoGauges=[0,0],
                   mixedCenter=float(t['mixed']),mixedRadius=float(t['mixedRad']),selfCenter=float(t['self']),
                   selfRadius=float(t['selfRad'])) for e,t in zip(CELLS,data)])
        print('RADIAL_SCHUR_RAY',key,json.dumps(best),flush=True)
    rules=[json.loads(line) for parent in (root/'radial',root.parent/'bk-rules') for p in parent.rglob('*.jsonl') for line in p.read_text().splitlines()]
    if len(rules)<3:raise ValueError('missing three pulls')
    dest=out/'two-turn-complete-material-responses.json';out.mkdir(exist_ok=True,parents=True)
    dest.write_text(json.dumps(dict(rows=graph,rules=rules),allow_nan=False,sort_keys=True)+'\n')
    print('RADIAL_MATRIX_AND_RULES',digest(dest),json.dumps(rules),flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser()
    for n in ('root','mat','out'):p.add_argument(n,type=Path)
    p.add_argument('--kernel-prior',type=Path)
    run(**vars(p.parse_args()))
