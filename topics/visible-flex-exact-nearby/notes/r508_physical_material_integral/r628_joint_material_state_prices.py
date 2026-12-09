"""Apply the joint retained and continuous derivative estimate to the original two material tests."""
import argparse
import json
from pathlib import Path

import numpy as np

from r628_complete_original_source_tests import RHO, one
from r628_darboux_null_test_pairings import allocate, cell, weights, digest
from r628_full_cauchy_response import load_input
from r623_phase_trials_on_skew_reactions import EXTRA, PRINCIPAL, member
from r628_ordered_gauss_observations import BETA, ETA, XI, SCALE

UP = 1.000002
TINY = 1e-120
FIELD = 7.158933e-10
OVERLAP = 'e4fd3de9d47577e3e84ddeaa1f635ca1dbc76c138d8bda90b7cf9597663ff2c9'


def upper(x):
    return np.asarray(x)*UP+TINY


def euclidean(v):
    return upper(np.sqrt(np.sum(v*v,axis=-1)))


def positive_eigenvalue(matrices):
    # This directed row quotient is valid for every positive v. The floating
    # eigensolver only suggests v. Tiny coordinates can instead use row sums.
    trial=abs(np.linalg.eigh(matrices)[1][:,:,-1])+1e-50
    quotient=np.max(np.einsum('eij,ej->ei',matrices,trial)/trial,axis=1)
    return upper(np.minimum(quotient,matrices.sum(axis=-1).max(axis=-1)))


def bilinear_norm(matrices):
    # A rectangular matrix with nonnegative entries has this operator norm.
    square=matrices@np.swapaxes(matrices,-1,-2)
    return upper(np.sqrt(positive_eigenvalue(square)))


def local_prices(matrices,node,height,R,W,gamma,known,pulse,pulse_trace,field_cap):
    # Coordinate order for M is (height, radial derivative, angular derivative).
    dim=len(height)
    rid=np.broadcast_to(np.eye(3),(dim,3,3))
    r4id=np.diag([1.,1.,1.,0.])[None,:,:]
    rt=np.swapaxes(R,1,2)
    # At a node the zero-end component and every angular derivative of its
    # trace vanish. coth(x)<=1+1/x on the complete finite angular band.
    edge=upper(.5*(node[:-1]+node[1:]))
    traceW=upper(np.minimum(1062/np.sqrt(W[:,1]*W[:,2])+1/(height*W[:,2]),
                            49/(height*W[:,2])))
    traceH=upper(1063+1/height)
    m4=upper(rt@matrices@R+edge[:,None,None]*traceW[:,None,None]*r4id)
    m3=upper(matrices+edge[:,None,None]*traceH[:,None,None]*rid)
    # Per side of an endpoint, the factor sqrt(trace*local energy) uses that
    # element only. Splitting each knot into its two half-prices covers it once.
    x2=positive_eigenvalue(m4)
    e2=positive_eigenvalue(m3)
    xe=upper(bilinear_norm(rt@matrices)+edge*np.sqrt(traceW*traceH))
    md=upper(np.einsum('eij,ej->ei',matrices,pulse))
    xd=upper(euclidean(np.einsum('eij,ej->ei',rt,md))+edge*np.sqrt(traceW)*pulse_trace)
    ed=upper(euclidean(md)+edge*np.sqrt(traceH)*pulse_trace)
    d2=upper(np.sum(pulse*md,axis=1)+edge*pulse_trace**2)
    # The full unsplit h also has an independently proved ordinary H1 norm and
    # a per-element three-component norm cap. Optimize the two nonnegative
    # parts using their own measure. Fractions multiply the original forms.
    joined=[]
    prices=np.unique(np.r_[0.,np.quantile(e2,np.linspace(.01,1,50)),np.max(e2)])
    ratios=np.unique(np.r_[np.quantile(x2,np.linspace(.01,1,35)),np.max(x2)])
    for t in prices:
        keep=np.minimum(1.,upper(np.maximum(0.,1.-t/e2)+5e-15))
        if t==0:keep=np.ones_like(e2)
        # (1-keep)*M is dominated in the ordinary H1 metric by t, including
        # the full trace. Each next split is exact up to an outward interval.
        for v in ratios:
            alpha=np.minimum(1.,v/np.maximum(x2*keep,TINY))
            wt=np.minimum(1.,upper(keep*alpha))
            rest=upper(keep*np.maximum(0.,1-alpha)+1e-14)
            tested=gamma**2*np.max(wt*x2)
            comparison=known**2*np.max(wt*e2)+2*gamma*known*np.max(wt*xe)
            fixed=2*gamma*euclidean(wt*xd)+2*known*euclidean(wt*ed)+np.dot(wt,d2)
            remainder=min(np.dot(rest*e2,field_cap),allocate(rest*e2,field_cap,FIELD))
            total=float(upper(t*FIELD**2+tested+comparison+fixed+remainder))
            joined.append((total,float(t),float(v),float(tested),float(comparison),float(fixed),float(remainder)))
    old=float(allocate(e2,field_cap,FIELD))
    best=min(joined)
    return dict(squared=min(best[0],float(upper(old))),thresholds=list(best[1:3]),
                retainedAndZero=best[3],comparison=best[4],pulse=best[5],
                auxiliaryPointwisePart=best[6],ordinarySquared=float(upper(old)),
                largestJointCoefficient=float(x2.max()),worstJointCell=int(np.argmax(x2)),
                coefficients=x2)


def main(root,out):
    n,physical,rows=load_input(one(root,'all-material-real-jets.npz'),
                               one(root,'full-material-coefficient-budgets.json.gz'))
    with np.load(one(root,'two-wave-hessians-and-radial-jumps.npz')) as d:
        if not np.array_equal(d['nodes'],n):raise ValueError('different physical waves')
        q,jump=d['derivatives'],d['jumps']
    old=json.loads(one(root,'null-lagrangian-pairings.json').read_text())
    response=json.loads(one(root,'shared-gauge-response.json').read_text())
    with np.load(member(root,'installed-weights.npz',PRINCIPAL)) as p:
        if not np.array_equal(p['nodes'],n):raise ValueError('different original principal')
        pr=p['principal']
    with np.load(member(root,'extra-physical-principal-weights.npz',EXTRA)) as p:
        if not np.array_equal(p['nodes'],n):raise ValueError('different physical surplus')
        ex=p['extra'][p['key'].tolist().index(response['negativeRay'])]
    if response['negativeRay']!='4.79154e-10:2.1e-06:9:0.9:0.065':raise ValueError('wrong material reaction')
    overlap=one(root,'projected-gauss-source-time-overlaps.npz')
    if digest(overlap)!=OVERLAP:raise ValueError('different Gauss-source intersection')
    with np.load(overlap) as a:
        if not np.array_equal(a['nodes'],n):raise ValueError('different Gauss-source mesh')
        covered=a['covered'];l2=a['squaredL2Coefficient'];absF=a['absolutePointwise']
        vp=a['potentialEnergyMultiplier'];absV=a['potentialPointwise']
    if len(n)!=4120 or not covered[3035] or not covered[3080] or covered.sum()!=1940:
        raise ValueError('invalid patch coverage')
    h=np.diff(n);wide=upper(h+2e-13);narrow=(h-2e-13)/UP
    if np.any(narrow<=0):raise ValueError('nonpositive directed element width')
    W0=pr/(2*(1+1/.90))+RHO[0];W0[:,:2]+=ex/4
    W=W0[:,[2,0,1]]/UP
    R=np.zeros((4119,3,4))
    for j in range(3):R[:,j,j]=upper(1/np.sqrt(W[:,j]))
    R[:,:,-1]=upper(np.sqrt(BETA)*np.stack((.061151*wide,np.ones_like(h),1062*.061151*wide),axis=1))
    gamma=float(upper(response['postControlSource']+response['gaugeGain']*response['postControlGauges']))
    xi=1.503783e-9
    known=float(upper(4.395e-17+xi*(1.236115e-5+3.358096e-11*31.433103+1.002192e-11*95.329815)))
    eta=float(upper((known+8.546210e-14)/16))
    shell=np.array([bool(row['G']['shell']) for row in rows])
    pulse_support=np.zeros(4119,bool);pulse_support[3142:3159]=True
    ell=7/2048
    pulse=np.sqrt(wide[:,None])*xi*pulse_support[:,None]*np.array([2.32*ell**2,2.32*ell,.789*ell**2])*UP
    dp=xi*.789*ell**2*pulse_support*UP
    pars=[weights(row,v) for row,v in zip(rows,physical,strict=True)]
    M=np.stack([cell(p,v)[0] for p,v in zip(pars,q,strict=True)])
    if not np.isfinite(M).all() or M.min()<0:raise ValueError('invalid physical forms')
    w=np.array([row['G']['w'] for row in rows])
    bound=upper(np.stack((np.minimum(physical[:,0],np.sqrt(709*1.1)*FIELD),
        np.minimum(w*physical[:,1],w*w*physical[:,6]),
        np.minimum.reduce((w*physical[:,2],w*w*physical[:,7],np.full(4119,615*FIELD)))),axis=1))
    cap=upper(wide*np.sum(bound**2,axis=1))
    density=np.array([p['J']*p['iw']**2 for p in pars])*UP
    node=np.zeros_like(jump);node[1:-1]=upper(np.minimum(density[:-1],density[1:])[:,None]*jump[1:-1])
    # Psi of each of the two signed time labels includes the entire 355-mode
    # test. The corresponding C2 directions and the two physical P6 waves
    # observed by M are kept distinct.
    gradnorm=bilinear_norm(R[:,1:,:])
    gradpulse=euclidean(pulse[:,1:])
    k=1.349704e-8
    if xi>k:raise ValueError('original held pulse bound')
    ratios=upper(np.maximum(eta/ETA,np.where(shell,xi/XI,0.)))
    reports=[];costs=[];patches=[]
    selectors=[('both',[3035,3080]),('neighbors',list(range(3031,3040))+list(range(3076,3085))),
               ('complete',np.flatnonzero(covered))]
    for j in range(2):
        loc=local_prices(M[:,:,:,j],node[:,j],narrow,R,W,gamma,known,pulse,dp,cap)
        costs.append(loc.pop('coefficients'))
        k1=np.array([p['pm']*np.hypot(x[1,j],x[2,j]) for p,x in zip(pars,q,strict=True)])
        k0=np.array([p['vm']*x[0,j] for p,x in zip(pars,q,strict=True)])
        # Cauchy in the Euclidean gradient: use the rectangular gradient norm
        # for its two terms, and the exact scalar row for the height.
        rad=upper(ratios*np.sqrt(wide))
        kd=upper(rad*(k0*euclidean(R[:,0,:])+k1*gradnorm))
        ordinary=float(upper(euclidean(rad*np.hypot(k0,k1))))
        mix=float(upper(min(FIELD*ordinary,gamma*euclidean(kd)+known*ordinary+
                          np.dot(rad,k0*pulse[:,0]+k1*gradpulse))))
        metric=float(upper(.5*wide@(ratios**2*np.array([p['mp']*x[1,j]+p['mv']*x[0,j]
                                                      for p,x in zip(pars,q,strict=True)]))))
        o=old['results'][j]
        if o['test']!=[1,3][j]:raise ValueError('test order')
        ends=float(upper(o['free']+o['outerNew']+o['polar']))
        total=float(upper(.5*loc['squared']+mix+metric+ends))
        reports.append(dict(test=o['test'],scalarPlusJumps=loc,metricMixed=mix,metricSelf=metric,
                            capsAndAllFreeRows=ends,total=total,normalized=float(upper(total/SCALE[j]))))
        compare={}
        for name,ids in selectors:
            ids=np.asarray(ids)
            if not np.all(covered[ids]):raise ValueError('incomplete force patch')
            force=upper(np.sqrt(l2[ids,j]))
            joint=float(upper(gamma*euclidean(force*gradnorm[ids])+known*euclidean(force)+force@gradpulse[ids]))
            old_force=float(upper(min(FIELD*euclidean(force),sum(absF[ids,j]))))
            mat=np.zeros((len(ids),3,3))
            # vp is half the old product multiplier; 2*vp*h*(t+a) is a
            # legitimate upper bound on 2*vp*h*sqrt(t^2+a^2).
            mat[:,0,1]=mat[:,1,0]=vp[ids,j];mat[:,0,2]=mat[:,2,0]=vp[ids,j]
            price=local_prices(mat,np.zeros(len(ids)+1),narrow[ids],R[ids],W[ids],gamma,known,
                               pulse[ids],dp[ids],cap[ids])['squared']
            compare[name]=dict(force=min(joint,old_force),jointForce=joint,oldForce=old_force,
                potential=min(price,float(upper(FIELD**2*vp[ids,j].max())),float(upper(sum(absV[ids,j])))),
                jointPotential=price)
        patches.append(compare)
    out.mkdir(parents=True,exist_ok=True)
    np.savez_compressed(out/'joint-state-by-element.npz',nodes=n,jointCoefficient=np.stack(costs),weights=W,
                        gradientTestGain=gradnorm,heldSupport=pulse_support)
    report=dict(source=gamma,known=known,pulse=xi,metric=eta,field=FIELD,zeroWeight=BETA,
                tests=reports,projectedForceOnClosedDirections=patches,
                localSHA=digest(out/'joint-state-by-element.npz'),overlapSHA=OVERLAP)
    (out/'joint-state-prices.json').write_text(json.dumps(report,indent=2,allow_nan=False)+'\n')
    print('R628_JOINT_STATE_PRICES',json.dumps(report,sort_keys=True),flush=True)


if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('root',type=Path);parser.add_argument('out',type=Path)
    args=parser.parse_args();main(args.root,args.out)
