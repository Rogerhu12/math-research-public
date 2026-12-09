"""Combine spatially supported material stress with the measured two turning corrections."""
import argparse
import hashlib
import json
from pathlib import Path
import numpy as np
from r633_closed_scalar_response_posterior import AFILES,loc
from r633_turn_radial_schur_prices import sq
from r633_weak_gauss_on_closed_responses import read_json

D=np.longdouble
UP=D('1.000015')
TINY=D('1e-65')
ZSHA='f3fb9949c30fe00bfd786b88cd0762253170152ff9373a8d1750112ca5906334'
MSHA=('f3ac2ea58cf0bdffdffa794281a79949c85cbad7012ecf2a6bb917a08b7ce69b','59b9fb7e10d10444b8be2ebe3ff75bc4734e9282c15d7af8d4e4e0a1fb000990')


def run(root,out,turn_directory=None,turn_sha=ZSHA,matrix_sha=MSHA):
    from r633_weak_gauss_on_closed_responses import PREVIOUS,RIESZ
    from r633_signed_closed_combinations import PAID
    prev=read_json(root/'prev','physical-closed-scalar-posterior.json',PREVIOUS)
    old=read_json(root/'paid','all-principal-closed-responses.json',PAID)
    rb=read_json(root/'riesz','complete-weighted-material-riesz.json',RIESZ)
    turn_directory=root/'originalturn' if turn_directory is None else turn_directory
    original=read_json(turn_directory,'two-turn-complete-material-responses.json',turn_sha)
    take=out/'bare-reference-force-and-signed-stress-sectors.json'
    data=json.loads(take.read_text());parts=[];answer={}
    blob=Path(__file__).with_name('r633-compact-stress-receipt.json').read_bytes()
    if hashlib.sha256(blob).hexdigest()!='a4ba14c980c0419cff927213776c184c35ae84a532a077038809742d5a44dccb':
        raise ValueError('different compact stresses')
    compact=json.loads(blob)
    for i,(cell,side,offset) in enumerate(((1216,'south',0),(3159,'north',2032))):
        with loc(turn_directory,f'cell-{cell}-radial-matrix.npz',matrix_sha[i]) as z:
            center=z['zeroCenter'].astype(D);error=z['zeroRadius'].astype(D)
        with loc(root/'active',side+'-two-active-native-rows.npz',AFILES[i]) as a:
            az=a['activeZeroCenter'][cell-offset].astype(D);ar=a['activeZeroRadius'][cell-offset].astype(D)
        parts.append((center,error,np.sqrt(np.maximum(0,np.diag(az)+np.diag(ar)))*UP+TINY))
    for key,row in data['rows'].items():
        choice=int(key.split(':')[2]);j=(4,9).index(choice)
        v=np.array(([33/64,1],[1,-5/8])[j],dtype=D);size=v@v
        orig=original['rows'][key];cc=np.array(prev['parameterCoordinates'],dtype=D)[:,:2]@v
        c=np.asarray(orig['ordinaryCenter'],dtype=D);er=np.asarray(orig['ordinaryRadius'],dtype=D)
        results=[]
        for oldcase in orig['all']:
            alpha=np.asarray(oldcase['scales'],dtype=D);K=np.array(row['normalizedTrial'],dtype=D)
            for a,t in zip(alpha,orig['cells']):
                pc=a*D(t['mixedCenter'])+a*a*D(t['selfCenter'])
                pr=a*(D(t['mixedRadius'])+abs(cc)@np.asarray(t['activeRadius'],dtype=D))+a*a*D(t['selfRadius'])
                K+=np.array([pc-pr,pc+pr])/size
            # Intersect independently valid complete strings for this same
            # corrected field. Guard binary64 export on every old signed term.
            K[0]=max(K[0]-D('2e-11'),D(oldcase['trial'][0])-D('2e-12'))
            K[1]=min(K[1]+D('2e-11'),D(oldcase['trial'][1])+D('2e-12'))
            if K[0]>K[1]:raise ValueError('incompatible physical corrected trial')
            charges=[];source=[]
            for k in range(2):
                wn=[];zz=[]
                for i,(cell,a,t,h0) in enumerate(zip((1216,3159),alpha,orig['cells'],row['halves'])):
                    half=prev['parts'][i]['prices'][key][k]
                    paid=h0['prices'][k];group=paid['compactSector']
                    if (group['first'],group['end'])!=(3141,3161):raise ValueError('different compact domain')
                    f=np.array(group['farSlots'],dtype=D);n=np.array(group['nearSlots'],dtype=D)
                    wt=np.array(t['weightedTrueAndArithmetic'],dtype=D);rr=a*D(t['rowRound'])
                    if i==1:
                        sub=np.hypot(np.linalg.norm(f),np.linalg.norm(n+a*wt)+D(group['compactOrdinary'])+rr)
                    else:
                        sub=np.linalg.norm(f+a*wt)+rr
                    wn.append(sub+D(half['physicalCut']))
                    z=D(half['referenceDerivative'])*UP
                    hit=next((D(p[1])*(1-D('1e-10')) for p in half['worstDerivativeCells'] if p[0]==cell),D(0))
                    rest=max(D(0),z*z-hit*hit)
                    u=np.zeros(6,dtype=D);u[2*k:2*k+2]=v;u[4:]=-a*v
                    cen,wid,act=parts[i];new=np.sqrt(sq(u,cen,wid))
                    if not k:new+=act@abs(cc)
                    zz.append(np.sqrt(rest+new*new)+D(paid['coefficientDerivative'])+a*D(t['trueDerivative']))
                u=np.array([int(k==0),int(k==1),-alpha[0],-alpha[1]],dtype=D)
                norm=np.sqrt(sq(u,c,er))+np.linalg.norm(wn)+D(old['rows'][key]['weakTotal'][k])+D(rb['rows'][key]['inputMomentArithmetic'][k])
                # The compact moment certificate lives beside the source for
                # this calculation and is checked before these prices are used.
                compact_rad=compact['rows'][key]['radialDerivative'][k]
                z=np.linalg.norm(zz)+D(old['rows'][key]['weakDerivative'][k])+D(compact_rad)
                norm=min(norm*UP+TINY,D(oldcase['ordinaryAndDerivative'][k][0])*UP+TINY)
                z=min(z*UP+TINY,D(oldcase['ordinaryAndDerivative'][k][1])*UP+TINY)
                if np.max(alpha)==0:
                    norm=min(norm,D(row['charges'][k]['ordinary'])*UP+TINY)
                    z=min(z,D(row['charges'][k]['derivative'])*UP+TINY)
                charges.append(float((norm*norm+18*(1+1/D('.065'))/D('.0998')*z*z)*UP/size))
                source.append([float(norm),float(z)])
            gain=(K[0] if j==0 else -K[1])-max(charges)
            results.append(dict(scales=oldcase['scales'],trial=K.astype(float).tolist(),charges=charges,
                                ordinaryAndDerivative=source,scalarMargin=float(gain-D('1e-10')),originalBorders=oldcase['originalBorders']))
        best=max(results,key=lambda t:t['scalarMargin'])
        answer[key]=dict(best=best,all=results)
        print('CORRECTED_ORIGINAL_BARE_FORCE_RAY',key,json.dumps(best),flush=True)
    path=out/'corrected-bare-force-and-material-reactions.json'
    path.write_text(json.dumps(dict(rows=answer,bareSource=hashlib.sha256(take.read_bytes()).hexdigest(),rules=data['rules']+original['rules']),
                               sort_keys=True,allow_nan=False)+'\n')
    print('SIGNED_CORRECTED_MEASUREMENT',hashlib.sha256(path.read_bytes()).hexdigest(),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('root',type=Path);p.add_argument('out',type=Path)
    args=p.parse_args();run(args.root,args.out)
