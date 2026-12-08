"""Apply both complete coefficient tubes to the eight BK trials and the phase pair."""
import argparse,json
from pathlib import Path
import numpy as np
from material_terminal_phase_row import digest,only
from material_terminal_phase_pair_costs import verified,UP,OLD,POST,RHO
from material_two_turn_meridian_center import NODE_SHA

def retained_costs(root):
    tr=only(root,'trace-pair.npy');off=only(root,'phase-pair-prices.npz');pr=only(root,'refined-d1-control.npz')
    for f,h in ((tr,'eebeeaf75aeffc0d706b446adbc1dd158ac80c5b6ef31728b52e290216cb6f71'),
                (off,'7ecfc831ec643a20785ef4708ceeba6bcc0e27bad791c89b902999c705a07b6f'),
                (pr,'ceb6c3fe742ed7cbfa800e9a22244ccdabfe9505d17c5d25f24aaf6d5b024e35')):
        if digest(f)!=h:raise ValueError('different canonical response, weights or original pulse')
    jj=np.arange(355);m=np.where(jj,.5,1.);y=np.load(tr,mmap_mode='r')[[0,-1]]
    hf=np.sqrt(np.sum((m[1:]*np.sqrt(1+9*jj[1:]**2))[None,:,None]*y[:,1:]**2,axis=1))*(1+1e-10)+1e-140
    with np.load(off) as w,np.load(pr) as p:
        W=w['commonWeight'][3142:3159]
        if not np.array_equal(w['nodes'][3142:3160],p['nodes']):raise ValueError('different pulse support')
        coef=np.sqrt(np.sum(p['coefficient2']/W))
        profile=np.sqrt(np.sum(p['profile2']/(W[:,:,None]*m)))
        rho=4.79154174e-10
        physical=np.sqrt(np.sum(np.array([1.54279e-11,1.16370e-11,2.47259e-11])**2/np.min(W,axis=0)))
        return dict(cutMeans=y[:,0,:].tolist(),nonconstantCutHalf=hf.tolist(),supportWeightMinimum=np.min(W,axis=0).tolist(),
                    geometryWeighted=float((physical+1.47e-14/np.sqrt(rho))*(1+1e-8)),
                    refinedProfileWeighted=float((coef+profile+(1.518e-13+1.275e-20)/np.sqrt(rho))*(1+1e-8)))

def rows(root,name,key,nodes):
    x=np.array([json.loads(l) for l in verified(root,name,key).read_text().splitlines()])
    return np.stack([np.max(x[(x[:,0]<b)&(x[:,1]>a),2:],axis=0) for a,b in zip(nodes[:-1],nodes[1:])])

def price(root,out):
    base=only(root,'border-residual.npy').parent
    info=json.loads((base/'summary.json').read_text())
    if info['mesh']!=NODE_SHA or info['meet']!=2032:raise ValueError('different meridian clock')
    def checked(p,h):
        if digest(p)!=h:raise ValueError(('different weak input',p.name))
        return np.load(p,mmap_mode='r',allow_pickle=False)
    nodes=checked(base/'nodes.npy',NODE_SHA);h=np.diff(nodes)
    vals=checked(base/'values.npy',info['files']['values.npy'])
    par=checked(base/'parameters.npy','6862c771f39d1bed238055b425a22dae9a2c46a7f0f03623d0bdc0a5d2230043')
    ports=abs(checked(base/'border-residual.npy',info['files']['border-residual.npy']))
    j=np.arange(355);mm=np.where(j,.5,1.);omega=np.sqrt(1+9*j*j)
    obs=verified(root,'trace-pair.npy','eebeeaf75aeffc0d706b446adbc1dd158ac80c5b6ef31728b52e290216cb6f71')
    oth=np.load(obs,mmap_mode='r');obsinfo=json.loads(obs.with_name('two-sided.json').read_text())
    p0=np.asarray(obsinfo['directPhysicalCoordinates']);qg=np.array(obsinfo['gaugeAdjoint'])
    record=verified(root,'phase-pair-prices.npz','7ecfc831ec643a20785ef4708ceeba6bcc0e27bad791c89b902999c705a07b6f')
    with np.load(record) as k:
        if not np.array_equal(nodes,k['nodes']):raise ValueError('different phase clock')
        W=k['commonWeight'];pE=k['energy']
    mesh=verified(root,'energies.bin','68ea1b5d3d0b2afe0563ef2177f71d1d58f509f12a0ddc684b0fde71d3b6d868')
    data=np.fromfile(mesh,offset=8,dtype='<f8').reshape(-1,12)
    if not np.array_equal(data[:,0],nodes[:-1]) or not np.array_equal(data[:,1],nodes[1:]):raise ValueError('different reference radii')
    E2=np.zeros((4119,3,10));E2[:,:,8:]=pE;edges=np.zeros((4120,355,8));er=np.zeros_like(edges);bub=np.zeros((4119,8))
    for side,sha in (('south','69c6bb193a6d5ff26d4514a3ef225f5ab969b03ae7f647455fac43534d3bffc0'),('north',"b04befd7926541cd96490d0e3354dd7c092b8defeb371245c9c8e92f74643ffd")):
        f=verified(root,'weak-actions.npz',sha);u=np.load(f);i,k=(0,2032) if side=='south' else (2032,4119)
        E2[i:k,:,:8]=u['energy'];bub[i:k]=u['bubble'];edges[i:k+1]+=u['endpoints']
        er[i:k+1]+=5e-14*(u['endpointSum']+abs(u['endpoints']))+1e-148
    cols=[False,False,True]+[False]*5+[True,False]
    A=np.column_stack((par,qg,p0));R=np.sqrt(E2)*UP;H=np.sqrt(E2.sum(axis=(0,1)))*UP
    # One reference cell contributes to each side of its two endpoints.
    both=(np.r_[h,0]+np.r_[0,h])[:,None]*mm[None,:]*omega[None,:]**2/56
    ref=np.sqrt(np.sum((abs(edges)+er)**2/both[:,:,None],axis=(0,1))+bub.sum(axis=0))*UP
    old=json.loads(record.with_name('phase-pair-prices.json').read_text())
    ref=np.r_[ref+3e-11*(H[:8]+np.sum(abs(A[:,:8]),axis=0)),old['referenceRetained']]
    pp=np.stack((np.r_[ports[0],0,abs(old['gauge'][0])],np.r_[ports[1],abs(old['physicalBorder'][1]),abs(old['gauge'][1])]))
    cuts=np.concatenate((vals[[0,-1]],oth[[0,-1]]),axis=2)
    tr=np.sqrt(np.sum(mm[None,:,None]*omega[None,:,None]*cuts**2,axis=1))*UP
    osc=np.sqrt(np.sum((mm*omega)[None,1:,None]*cuts[:,1:]**2,axis=1))*UP
    m=abs(cuts[:,0]);prices=np.zeros((4119,4));Z=np.zeros((4119,10));done=np.zeros(4119,dtype=bool)
    for f in root.rglob('eight-radial-complements.npz'):
        with np.load(f) as s:
            i,k=int(s['first']),int(s['end'])
            if np.any(done[i:k]) or s['derivativeSquared'].shape!=(k-i,355,8):raise ValueError('overlapping BK cells')
            done[i:k]=True;Z[i:k,:8]=np.sqrt(s['derivativeSquared'].sum(axis=1))*UP;prices[i:k]=s['parameterError']
    if not done.all():raise ValueError('unpaid continuous BK cell')
    if not np.isfinite(prices).all() or np.min(prices)<0 or not np.isfinite(W).all() or np.min(W)<.99999*RHO:raise ValueError('bad source weights')
    phasezero=np.array(old['referenceZero']);zprice=[];ret=[];unw=[];scalar=[]
    HT=np.hypot(H,np.linalg.norm(A,axis=0))*UP
    for name,key in [('new.ndjson',OLD),('posterior.ndjson',POST)]:
        change=rows(root,name,key,nodes);d,s,g,v=((data[:,8:]+change[:,:4])*UP+1e-140).T
        field=np.stack((d[:,None]*R[:,0]+s[:,None]*R[:,1],s[:,None]*R[:,0]+g[:,None]*R[:,1],v[:,None]*R[:,2]),axis=1)
        fd,fv,kl,kh=(prices*UP).T;fd=fd+change[:,4]*UP;fv=fv+change[:,5]*UP
        reg=np.stack((fd*0,fd*0,fd*0),axis=1)[:,:,None]*np.zeros((1,1,10))
        a=abs(A).copy();a[:,cols]=0
        rt=np.sqrt(h)[:,None]
        reg[:,0]=rt*fd[:,None]*a[0]
        reg[:,1]=rt*kh[:,None]/291*a[1]
        reg[:,2]=rt*(fv[:,None]*a[0]+kl[:,None]*a[1])
        ll=(field+reg)*UP
        ret.append(np.sqrt(np.sum(ll**2/W[:,:,None],axis=(0,1)))*UP)
        unw.append(np.sqrt(np.sum(ll**2,axis=(0,1)))*UP)
        zreg=rt*((fd+h*fv/11)[:,None]*a[0]+(h*(kl+kh)/11)[:,None]*a[1])
        geom=field[:,0]+h[:,None]*(1062*field[:,1]+field[:,2])/11+zreg
        z=np.sqrt(np.sum((Z+geom)**2,axis=0))*UP;z[8:]+=phasezero
        zprice.append(z+1.533*2.253431e-10*HT)
        # Scalar outputs of a transpose probe receive coefficient differences, not the full signed columns.
        el=np.sum(rt*(fd[:,None]*R[:,0]+fv[:,None]*R[:,2]),axis=0)*UP
        kk=np.sum(rt*(kl[:,None]*R[:,2]+kh[:,None]*np.minimum(R[:,2],R[:,1]/291)),axis=0)*UP
        scalar.append(np.stack((el,kk)))
    ret=np.max(ret,axis=0);unw=np.max(unw,axis=0);zprice=np.max(zprice,axis=0);sc=np.max(scalar,axis=0)
    # The full cap fees also reserve the two actual radial Hessian trace prices.
    ordinary=ref+2.253431e-10*HT+1.000001*(.000090*tr[0]+.000017*tr[1])
    ordinary[~np.array(cols)]+=8.16001e-6*abs(A[0,~np.array(cols)])
    for k in range(10):
        if cols[k]:
            pp[0,k]+=sc[0,k]+8e-6*tr[1,k]+(1.6e-7+3e-11)*H[k]
            pp[1,k]+=sc[1,k]+3e-11*H[k]
    scale=3.5e-8
    model=1.000001
    # Retain the mean in each price for the two measured common cut variables,
    # then bound only the remaining cap output on either nonconstant test.
    pOrd=ref[9]+2.253431e-10*HT[9]+np.linalg.norm(pp[:,9])
    pOrd+=model*(.000090*osc[0,9]+.000017*osc[1,9]+(8.147e-8+6.9e-8)*m[0,9]+(1.235e-9+8.95e-8)*m[1,9])
    pOrd+=model*(1.60e-6*tr[0,9]+.74e-6*tr[1,9]+scale*abs(p0[0]))+1.6e-7*abs(p0[0])
    cutCoef=np.array([.000035918233789*m[0,9], .000004099098897*m[1,9]+1.236*.00000904277925/16*abs(p0[0])])*UP
    report=dict(fullH=H.tolist(),cutMeans=cuts[:,0].tolist(),oscillatoryCutHalf=osc.tolist(),cutHalf=tr.tolist(),
        HwithPorts=HT.tolist(),reference=ref.tolist(),sourceWeighted=ret.tolist(),ordinaryRegression=ordinary.tolist(),
        border=pp.tolist(),complement=zprice.tolist(),unweightedField=unw.tolist(),separatePulseOrdinary=pOrd,subtractedCutMagnitude=cutCoef.tolist(),
        materialSource=retained_costs(root),maximumCommonWeight=float(np.max(W)*UP), 
        scope='0..7 new fields, 8 original phase transpose, 9 original pulse; all Z and both true coefficient tubes; measured phase/compact source errors separate')
    report['originalPhaseGate']=certify_original_phase(report)
    out.mkdir(exist_ok=True,parents=True)
    (out/'true-eight-physical-tests.json').write_text(json.dumps(report)+'\n')
    print('EIGHT_PHYSICAL_TEST_PRICES',json.dumps(report),flush=True)
def certify_original_phase(report):
    # All square roots below are dual norms. The input was priced at the common
    # locked field. Columns 8 and 9 are the original transpose and pulse trials.
    h=np.asarray(report['HwithPorts'])
    w=np.asarray(report['sourceWeighted'])
    ordinary=np.asarray(report['ordinaryRegression'])
    unweighted=np.asarray(report['unweightedField'])
    border=np.asarray(report['border'])
    z=np.asarray(report['complement'])
    mu=np.asarray(report['subtractedCutMagnitude'])
    d=report['materialSource']
    sqrho=np.sqrt(RHO)
    zfactor=np.sqrt(306/.0998)
    # Include the residual of the two physical unit means in their own columns.
    gw=np.hypot(w+ordinary/sqrho,zfactor*z)*UP
    sw=w[9]+report['separatePulseOrdinary']/sqrho+d['geometryWeighted']+d['refinedProfileWeighted']
    su=(unweighted[9]+report['separatePulseOrdinary']
        +np.linalg.norm([1.54279e-11,1.16370e-11,2.47259e-11])+1.47e-14
        +1.52e-13+1.30e-12)
    # Keep the original pulse uncertainty on the complementary tests as well.
    sz=z[9]+1.533*(1.531e-9+3.64e-10+3.3e-11+1.47e-14)
    gs=(np.hypot(sw,zfactor*sz)+mu@gw[:2])*UP
    su=(su+mu@(ordinary[:2]+unweighted[:2]))*UP
    sz=(sz+mu@z[:2])*UP
    sc=(np.linalg.norm(border[:,9])+mu@np.linalg.norm(border[:,:2],axis=0))*UP
    # lambda is chosen symbolically, to remove the exact eta component of the full
    # transpose residual, including the unit adjoint trial's own calibration.
    eta_lower=1-border[0,2]
    if eta_lower<=0:raise ValueError('the eta calibration trial does not yet certify a pivot')
    lam=(.028988195+border[0,8]+4e-14)/eta_lower*UP
    qw=892.316538+w[8]+ordinary[8]/sqrho
    qz=.020336729+z[8]
    gq=(np.hypot(qw,zfactor*qz)+lam*gw[2])*UP
    qc=(border[1,8]+lam*border[1,2])*UP
    qu=(np.sqrt(report['maximumCommonWeight'])*892.316538
        +unweighted[8]+ordinary[8]+lam*(unweighted[2]+ordinary[2]))*UP
    qz=(qz+lam*z[2])*UP
    # The common comparison is used only on the fields. Price the independent
    # scalar ports with the complete R608 inverse; this also covers their joint
    # product. A retained trial has zero complementary coordinate.
    ports=4094536292*(qc*(2.533*su+sz+sc)+sc*(2.533*qu+qz))*UP
    tested=(su+sc)*(h[8]+lam*h[2])*UP
    leaves=(1.162e-7+2.799e-7+600*(mu@h[:2]))*UP
    mixed=(gs*gq+ports)*UP
    total=(leaves+tested+mixed)*UP
    return dict(leftFieldDiagonalRoot=float(gq),rightFieldDiagonalRoot=float(gs),
                leftScalarResidual=float(qc),rightScalarResidual=float(sc),etaAdjustment=float(lam),
                residualOnTransposeTrial=float(tested),phaseOnPulseTrial=float(leaves),
                fieldMixed=float(gs*gq*UP),remainingScalarPortFee=float(ports),
                completeFeedback=float(total),negativePivotMargin=float(.005802581035904-total))

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--root',type=Path,required=True);p.add_argument('--out',type=Path,required=True)
    a=p.parse_args();price(a.root,a.out)
