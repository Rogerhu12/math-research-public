"""Physical cut adjoint action on the new low field, at each of the two original cuts."""
import gzip, hashlib, json
from pathlib import Path
from fractions import Fraction as Q
from r633_polar_collar_covariances import element, INTERPOLATION
from r623_parameter_and_field_skew import sqrt_upper, upper
from r633_original_source_on_closed_meridians import CORRECTED
from r633_original_source_angular_contours import ORIGINAL
from r633_original_closed_low_flux_profile import POLY, read
import numpy as np
from r633_actual_two_regular_cap_responses import cap_constants, norm_combinations, wiener
from r633_original_closed_low_flux_profile import support, rational_upper
from r633_original_source_angular_contours import observer
from r633_original_source_on_closed_meridians import RAYS
D=np.longdouble
UP=D("1.00004")
TINY=D("1e-85")
N=3*np.arange(355,dtype=D)
M=np.where(N==0,D(1),D(".5"))
def one(p,n): 
    v=list(p.rglob(n))
    if len(v)!=1:raise ValueError((n,len(v)))
    return v[0]
def doc(p,n):return json.loads(one(p,n).read_bytes())
def bound(v):return D(v)*UP+TINY

def local_trials(root,side,e,see):
    part=doc(root/('16313362212','16314485072')[side],'part.json')
    if part['side']!=('south','north')[side]:raise ValueError('wrong end')
    node=one(root/('16313362212','16314485072')[side],'values.npy')
    inner=one(root/('16313022656','16312344737')[side],'interiors.npy')
    for path in (node,inner):
        if hashlib.sha256(path.read_bytes()).hexdigest()!=part['files'][path.name]:raise ValueError('different material solution')
    y=np.load(node,mmap_mode='r');b=np.load(inner,mmap_mode='r')
    ans=[]
    for cell in e:
        k=cell-part['first']
        c=np.concatenate((y[k:k+2,:,:2],b[k,:,:,:2])).astype(D)
        row=[]
        for ray in RAYS:
            a=np.asarray(ray,dtype=D)
            q=abs(c@a)+(abs(c)@abs(a))*D('4e-17')+TINY
            # A convex blend of the two endpoint fields and five integrated Legendre bubbles.
            v=np.maximum(q[0],q[1])+np.sum(q[2:]*(2/(2*np.arange(2,7,dtype=D)-1))[:,None],axis=0)
            row.append([np.sqrt(np.dot(v*v,M*N**(2*j)))*UP+TINY for j in (0,1)])
        ans.append([D(float(support(see,[rational_upper(row[0][j]),rational_upper(row[1][j])])))*UP+TINY for j in (0,1)])
    return np.array(ans)
def prefix(x,tab,heights,cut_eta,cut_l2,source,H):
    widths=x;n=len(widths); t=np.r_[D(0),np.cumsum(widths,dtype=D)]
    pref=np.full(n,H,dtype=D)
    l2,a=cut_l2
    cap=(D('.00015') if cut_eta==0 else D('.00012'))*l2*np.hypot(l2,a)+cut_eta*D('.000034432437')*l2
    for m in range(1,n):
        for end in range(m+1,n+1):
            lam=tab[:end,0].min()*(1-D('1e-7'))
            if lam<=0:continue
            length=t[end]-t[m]
            if length<D('1e-10'):continue
            d=UP/length
            chi=np.ones(end,dtype=D)
            chi[m:]=np.minimum(1,(t[end]-t[m:end])*d+D('1e-10'))
            hb=heights[:end];w=widths[:end]*UP
            cost=np.sum(w[m:]*tab[m:end,1]*(hb[m:]*d)**2)+np.sum(w*chi**2*(tab[:end,2]*hb**2+source[:end]*hb))+cap
            pref[m-1]=min(pref[m-1],np.sqrt(cost*UP/lam)*UP+TINY)
    return np.minimum.accumulate(pref[::-1])[::-1]
def state(root):
    orig=read(root,'original-source-on-both-closed-meridians.json',ORIGINAL)
    poly=read(root,'spectrally-weighted-closed-meridian-source.json',POLY)
    see=observer([tuple(map(Q,x)) for x in poly['rationalVertices']],orig)
    caps=doc(Path('cap-report'),'two-actual-regular-cap-responses.json')
    profile=doc(root,'closed-meridian-low-response-on-the-material.json')
    reaction=read(root,'corrected-bare-force-and-material-reactions.json',CORRECTED)
    gamma=[];gauges=[]
    beta=18*(1+1/Q('.065'))/Q('.0998')
    for ray in (4,9):
        key=f'4.79154e-10:2.1e-06:{ray}:0.9:0.065'
        row=reaction['rows'][key]['best']
        ordinary,zero=map(Q,row['ordinaryAndDerivative'][0])
        gamma.append(sqrt_upper(ordinary**2+beta*zero**2))
        b=row['originalBorders']['gamma']
        gauges.append(sqrt_upper(sum((abs(Q(c))+Q(r))**2 for c,r in zip(b['center'],b['radius'],strict=True))))
    xi=Q(poly['extended']['deltaXi'])
    correction=Q('1.000001')
    G=correction*(Q('6.559012e-14')+support(see,gamma)+xi*Q('3.479143e-6'))
    B=Q('2.241e-20')+support(see,gauges)+xi*Q('3.075e-18')
    return see,caps,profile,D(upper(G)),D(upper(B)),list(map(upper,gamma))
def local_constants(side):
    # R478's full history and R484's true cut coordinates.
    radial_length=Q(".01834")
    h0=Q(1) if side==0 else Q(".63471")/Q(".999975")
    curvature=Q("1.02")*h0;dlo=Q("2.087");dhi=Q("2.124")
    grad=Q(".147");speed=Q(".9997");port=Q(".000712")
    dA=[1/Q(".989153")+Q(".003000411")*Q(".000426")/Q(".99919716"),
        Q(".003000411")/Q(".99919716")]
    # S/w=(rho/w)(b^2+c)/(1+a). Include the mixed entry in its row sum.
    r=Q(".007")
    factor=h0*Q("1.000025")*max((Q("1.000022")+r*r)/(1-r)**2,1+2*r/(1-r),1)*2/(1-Q(".091"))
    gain=1-curvature/dlo*(radial_length**2+grad*radial_length)
    if factor>=Q("2.24") or gain<=0:raise ValueError("polar tangent contraction lost")
    cut=[port/6,Q("2.12")**2]
    K=[(curvature/dlo*cut[j]+dhi*factor*dA[j])/gain for j in range(2)]
    # Covariant Hessian, the trace itself, and the first tangential slots.
    # Threefold rotational invariance forces the polar gradient to vanish.
    coeff=[max(K[j]/speed,cut[j]+radial_length**2*K[j]) for j in range(2)]
    scale=2*(Q("3.3")+coeff[0]*Q(".00296745")+coeff[1]*Q(".500803"))
    return coeff,scale



def run(root):
    from material_terminal_local_cut_energy import group_price
    weights,_=INTERPOLATION
    geo=json.loads(gzip.decompress(one(root,'full-material-coefficient-budgets.json.gz').read_bytes()))
    see,caps,profile,g,gc,gammas=state(root)
    polyphase=bound(doc(root,'spectrally-weighted-closed-meridian-source.json')['extended']['deltaXi'])
    H=bound(profile['lowChangeH1'])
    sx=bound(profile['phaseChange'])
    if g>D('6.74827e-13') or gc>D('2.261e-20'):raise ValueError('source bounds changed')
    g=D('6.74827e-13');gc=D('2.261e-20')
    fine=[16235321650,16235136588];err=[16235102841,16236615775];ener=[16237360497,16236891327]
    cov=np.load(one(root,'closed-material-low-flux-profile.npz'));allF=cov['absoluteValueSource'].astype(D);nodes=cov['nodes'].astype(D)
    dirs=3*np.arange(355,dtype=D)
    reports=[]
    for side in (0,1):
        names=[root/str(z[side]) for z in (fine,err,ener)]
        ref=doc(names[0],'refined.json');field=np.load(one(names[0],'fine-costs.npz'))
        pn=doc(names[1],'price.json');ad=np.load(one(names[1],'actual-error-by-cell.npz')); eq=np.load(one(names[2],'local-collar-energy.npz'))
        e=ad['cells'].astype(int);cc=eq['coeff'].astype(D);model=ad['model'].astype(D)
        if not np.array_equal(e,eq['cells']) or not np.array_equal(e,field['cells']) or not np.array_equal(nodes,field['nodes']):raise ValueError('different material cells')
        expected=np.arange(12) if side==0 else np.arange(4118,4106,-1)
        if not np.array_equal(e,expected) or field['cutCoefficients'].shape!=(355,258):raise ValueError('incomplete physical collar')
        wid=np.diff(nodes)[e];den=D(('.000698','.0001255')[side]);Y=bound(np.sqrt(np.sum(field['fieldMass2'].astype(D),axis=2)))
        witnesses=[element(root,int(i),nodes,g,gc) for i in e]
        rr=witnesses[0][0][side]
        trial=local_trials(root,side,e,see)
        # All seven samples of the calibrated P6 pulse are enclosed before interpolation.
        if any(geo['rows'][i]['G'][key] for i in e for key in ('active','shell')):raise ValueError('nonzero radial source')
        with np.load(one(root,'actual-seven-shape-trial.npz')) as cal:
            if not np.array_equal(nodes,cal['nodes']):raise ValueError('different pulse nodes')
            data=cal['l2'][e,:,0,:2].astype(D)
        pcal=sx/D('1.349704e-8')*np.max(weights@data,axis=1)*UP
        
        cut=rr[0,:2]+trial[0]+pcal[0]
        vv=np.asarray([x[1] for x in witnesses],dtype=D)*UP+trial+pcal
        v0,v1=vv.T
        eta=D(16)*bound(profile['etaChange'])*side;value=allF[e]*UP+TINY
        pre=prefix(wid,cc,v0,eta,cut,value,H)
        rad=group_price(model[:,0],pre)
        ang=np.sum((model[:,1]/model[:,6])*v1)*UP
        val=np.sum((model[:,2]/model[:,5])*v0)*UP
        # The complete local inhomogeneity includes the physical high field and both coefficient parameters.
        force=np.sum(np.sqrt(wid)*value*Y[:,2])*UP
        # True original map at the cut. Its principal Fourier multiplier is included in the test.
        ht=np.sqrt(cut[0]*np.hypot(*cut))*UP;td=(D('.000088310')+D('6.85e-8'),D('.000016162')+D('8.88e-8'))[side]
        mu=(D('.000035918233789'),D('.000004099098897'))[side];terr=(D('8.147e-8'),D('1.235e-9'))[side]
        mcut=field['cutCoefficients'].astype(D);L2=np.sqrt(np.dot(M,np.sum(abs(mcut),axis=1)**2))*UP
        hm=D(ref['hHalfCut']);mz=np.sum(abs(mcut[0]))*UP
        cap=td*ht*hm+(mu+terr)*cut[0]*mz+terr*(cut[0]*hm+mz*ht)+eta*D('.000034432437')*L2
        base=H*(D('2.533')*D(pn['referenceFieldRetained'][0])+D(pn['referenceFieldComplement'][0]))
        # Recover only the original j>=97 contribution by its own 258 simultaneous adjoints.
        oldterms=doc(names[2],'energy.json')['positiveCosts']
        if len(oldterms)!=8 or min(oldterms)<0:raise ValueError('unknown original high observation')
        oldU=D('.381')*(D(('1.945e-17','2.333e-18')[side])+D('1.00691')*sum(map(D,oldterms))/den)*UP
        hi=(base+rad+ang+val+force+cap)*UP*D('1.00691')/den*D('.381')+oldU
        lo=wiener(rr,dirs[1:97],den) 
        # Explicit normal low trials, calibrated pulse and the R620 five original traces.
        known=(D('2e-22')+D(caps['physicalCaps'][side]['traceTrial'][0])+D(polyphase)*D(caps['physicalCaps'][side]['pulseTrial'][0]))*UP
        total=lo+known+hi
        co,sc=local_constants(side)
        meanBound=D(caps['physicalCaps'][side]['mean'])*UP
        scale=D(caps['physicalCaps'][side]['homothety'])*UP
        result=(D(float(co[0]))*total+D(float(co[1]))*meanBound+D(float(sc))*scale)*UP
        reports.append(dict(wholeDisk=float(result),uniformBothSides=float((D('4.800435')*total+D('4.495145')*meanBound+D('11.130855')*scale)*UP),field=float(g),gauge=float(gc),rayGamma=gammas,smallestShift=min(v[2] for v in witnesses),observedCells=e.tolist(),sourceTests=int(field['cutCoefficients'].shape[1]),allEight=float(result),mult=list(map(float,co)),mean=float(meanBound),scale=float(scale),side=side,prefix=pre.astype(float).tolist(),rr=[float(lo),float(hi),float(total)],term=list(map(float,(rad,ang,val,force,cap,base))),trial=trial.max(axis=0).astype(float).tolist(),gH=float(H),V=float(max(value)),old=float(oldU)))
    if any(r['uniformBothSides']>=.001 for r in reports):raise ValueError('two regular disks did not pass')
    target=Path('cap-report/two-physical-collar-observations.json')
    target.write_text(json.dumps(reports,sort_keys=True,allow_nan=False)+'\n')
    print('TWO_COMPLETE_REGULAR_DISKS',target.read_text(),flush=True)
if __name__=='__main__':run(Path('input'))

