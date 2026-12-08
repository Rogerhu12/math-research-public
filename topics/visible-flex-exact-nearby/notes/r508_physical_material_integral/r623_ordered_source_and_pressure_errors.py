"""Pair both true material sources in their causal order and retain all endpoint jumps."""
import argparse
import json
import hashlib
from pathlib import Path
import numpy as np

UP=1.00000002
TINY=1e-100
SH=2e-14
TURN=[(4.67141821484552,4.67141821484573),(6.23092033107630,6.23092033107966)]

def ordered_pairs(x,y):
    # Source rows: physical location lower,upper; integrated H1,L2 amplitudes.
    # y is sorted by the right endpoint, so every possible s<=t is included.
    mid=5.45176731631273
    bounds=np.zeros(4)
    for cls in range(3):
        select=(y[:,1]<mid-SH) if cls==0 else ((y[:,0]>mid+SH) if cls==1 else
                      ((y[:,1]>=mid-SH)&(y[:,0]<=mid+SH)))
        z=y[select]
        if not len(z):continue
        z=z[np.argsort(z[:,1])]
        suffix=lambda a:np.r_[np.cumsum(a[::-1],dtype=np.longdouble)[::-1],0.]
        s0,s1=suffix(z[:,2]),suffix(z[:,3])
        tr=suffix((z[:,1]-4.)*z[:,3])
        pos=np.searchsorted(z[:,1],x[:,0]-2*SH,side='left')
        X0,X1=x[:,2],x[:,3]
        vec=5649.542*s1[pos]
        same=x[:,1]<mid-SH if cls==0 else x[:,0]>mid+SH
        other=x[:,0]>mid+SH if cls==0 else x[:,1]<mid-SH
        if cls!=2:
            # Directed allowance for both accumulated positive moments, including
            # loss when the nearby time coordinate is subtracted.
            dist=np.maximum(0.,tr[pos]-(x[:,0]-4.)*s1[pos])+1e-9*s1[pos]+TINY
            vec=np.where(same,np.minimum(vec,([144.647,47.444][cls])*dist),vec)
            vec=np.where(other,np.minimum(vec,3089.379*s1[pos]),vec)
        bounds+=UP*np.array([485.241*(X0@s0[pos]),1143.018*(X0@s1[pos]),
                             1143.018*(X1@s0[pos]),X1@vec],dtype=float)+TINY
    return UP*bounds+TINY

def cap_pair():
    # Genuine physical conormal errors in the full L2 norm, together with
    # cumulative low-frequency prices and the two independently proven tails.
    cut=[0,1,8,256,1024,16384,524288]
    green={0:3089.379,1:2149.228,8:333.846,256:39.100,1024:22.875,16384:6.214,524288:2.018}
    limits=[[.100177658,.100186569,.111357157,.170342218,.423764388,1.103086,1.103086],
            [.438202050,.438299082,.550899703,.869599791,2.180709127,3.922713,3.922713]]
    def price(side,low,after):
        maxnorm=limits[side][after-1] if after<len(cut) else limits[side][-1]
        val=maxnorm+6e-6 if low<1136 else maxnorm
        if low>1135:
            val=min(val,1.415*[6.647e9,3.688e9][side]*np.exp(-[.000087,.000247][side]*low)*UP+TINY)
        return UP*val
    best=float('inf');parts=None
    for sa in range(1<<6):
        left=[0]+[i for i in range(1,7) if sa>>(i-1)&1]+[7]
        for nb in range(1<<6):
            right=[0]+[j for j in range(1,7) if nb>>(j-1)&1]+[7]
            total=0.
            for i,k in zip(left,left[1:]):
                for j,m in zip(right,right[1:]):
                    total+=green[min(cut[i],cut[j])]*price(0,cut[i],k)*price(1,cut[j],m)
            if total<best:best,parts=total,[left,right]
    return UP*best,parts


def widen_original_angles(folder,metrics,notes,verified,side,times,fees):
    from r623_actual_body_transfer import FIELD_SHA,metric_denominator,overlap
    def sha(p):
        with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
    tape=folder/'negative-gauss-time-budgets.npz'
    clocks=list(metrics.rglob('metric.json'))
    if (sha(tape)!=FIELD_SHA or len(clocks)!=1 or
        sha(clocks[0])!='6e3db1b9b6fc366477b66d8431643c643267677178a62e3ce3422b44e8073b5e'):
        raise ValueError('wrong original geometry')
    groups=json.loads((notes/'2026-12-07-e68bc6c3-R539-middle-radial-coefficient-receipt.json').read_text())
    with np.load(tape) as d:
        l,r,terms,width=d['left'],d['right'],d['terms'],d['width_X']
    if not np.array_equal(width,[0.,.0027,.0054]) or np.max(terms[0,:,2])>.001:
        raise ValueError('unresolved original real drift')
    km=metric_denominator(l,r,json.loads(clocks[0].read_text()),groups)
    charges=[]
    for j in (1,2):
        dw=UP*terms[j,:,4]/km+1e-120
        if np.max(dw)>.001:raise ValueError('complex W')
        dj=UP*1.5*dw/(.56890-dw)**2.5+1e-120
        extra=np.array([7.525,1.141,8.152])*np.expm1(3*width[j]*np.array([98,97,96]))
        charges.append(UP*dj[:,None]*extra/(width[j]/3)+1e-120)
    dtheta=np.maximum(*charges)
    parts=[]
    name='south-to-north' if side=='sn' else 'north-to-south'
    for p in verified.glob('*/*.json'):
        m=json.loads(p.read_text())
        if m.get('direction')!=name:continue
        a=p.with_suffix('.npz')
        if sha(a)!=m['output']:raise ValueError('different P7 norms')
        with np.load(a) as d:parts.append((m['first'],m['end'],d['rows']))
    parts.sort(key=lambda t:t[0])
    if (not parts or parts[0][0]!=0 or parts[-1][1]!=3930
            or any(x[1]!=y[0] for x,y in zip(parts,parts[1:]))):
        raise ValueError('missing original time intervals')
    field=np.vstack([part[2] for part in parts])
    if not np.array_equal(field[:,1:4],times):raise ValueError('incompatible time meshes')
    adjusted=fees.copy()
    weak_self=0.
    for i,row in enumerate(field):
        a,b,w=times[i];sel,dt=overlap(l,r,a,b)
        av=UP*np.sqrt(w*(dt@(dtheta[sel]**2)))+1e-120
        mx=UP*np.max(dtheta[sel],axis=0)+1e-120
        ht,ha=row[13],row[15]
        op=fees[i]
        den=op[3]+op[4]-4e-120
        inv=min(200.,UP*op[1]/den) if den>1e-90 else 200.
        # The original successful piece certified floor>.005 and
        # first >= (g+gtheta)/floor. The actual real |S/D| is below five.
        c=5.
        gth=av[0]*ht+av[1]*ha
        rr=av[1]*ht+av[2]*ha
        dh=inv*gth+inv**2*mx[0]*op[3]
        dp=rr+c*gth+inv*(mx[1]+c*mx[0])*op[3]
        fresh=UP*np.array([op[1]+dh,op[2]+dp])+1e-120
        # A second valid estimate multiplies the original regular row by
        # max exp(98*3*.0054)<5. All derivative prices are positive linear.
        adjusted[i,1:3]=np.minimum(fresh,5*UP*op[1:3]+1e-120)
        true_r=min(5*UP*op[5],UP*(op[5]+rr))+1e-120
        weak_self+=8*UP*(op[3]*ht+true_r*row[11])+1e-120
    return adjusted,UP*weak_self

def main(data,tape,metrics,notes,verified,out):
    files={};strong={}
    for side in ('sn','ns'):
        with np.load(data/(side+'-physical-source.npz')) as f:
            adj,weak_self=widen_original_angles(tape,metrics,notes,verified,side,f['times'],f['fees'])
            rows=np.c_[f['times'][:,:2],adj[:,1:3]]
            first,last=TURN if side=='sn' else TURN[::-1]
            rows=np.vstack((np.r_[first,f['pads'][0,1:3]],rows,np.r_[last,f['pads'][1,1:3]]))
            files[side]=rows
            vals=UP*np.sum(rows[:,2:],axis=0)+1e-100
            strong[side]=dict(height=float(vals[0]),pressure=float(vals[1]),total=float(UP*vals.sum()),
                              weakSelfUpper=float(UP*(weak_self+.051*sum(f['pads'][:,5]))))
    # The actual scale is the measured common positive dyadic; this upper is directed.
    s=.000938966723
    sc=np.array([[*TURN[0],0.,s*(1.103086+6e-6)]])
    nc=np.array([[*TURN[1],0.,s*(3.922713+6e-6)]])
    budget,pattern=cap_pair()
    costs=dict(correctedTrueSources=strong,bodyBody=ordered_pairs(files['sn'],files['ns']).tolist(),
              southPressureAgainstReverseSource=ordered_pairs(sc,files['ns']).tolist(),
              forwardSourceAgainstNorthPressure=ordered_pairs(files['sn'],nc).tolist(),
              twoPhysicalPressureRemainders=UP*s*s*budget,pressurePartitions=pattern)
    actions=json.loads((data/'paired-physical-actions.json').read_text())
    one=3.253146e-7
    if not (0 < actions['sn']['wholeCanonicalActionUpper'] <= one):
        raise ValueError('inconsistent independent single-action certificate')
    tot=UP*(one+sum(costs['bodyBody'])+sum(costs['southPressureAgainstReverseSource'])+
            sum(costs['forwardSourceAgainstNorthPressure'])+costs['twoPhysicalPressureRemainders'])+TINY
    costs.update(forwardSingleInsertion=one,completeRemainder=tot,
                 trueSignedBoundaryInterval=[.00000299311270-tot,.00000665632315+tot])
    out.write_text(json.dumps(costs,sort_keys=True)+'\n')
    print('ACTUAL_CAUSAL_DUAL_REMAINDER',json.dumps(costs,sort_keys=True),flush=True)

if __name__=='__main__':
    p=argparse.ArgumentParser(description=__doc__)
    for k in ('data','tape','metrics','notes','verified','out'):p.add_argument(k,type=Path)
    a=p.parse_args();main(**vars(a))
