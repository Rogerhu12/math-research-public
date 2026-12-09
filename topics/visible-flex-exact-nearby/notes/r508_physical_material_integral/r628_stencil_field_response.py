"""Absorb the original quintic slope uncertainty as a field on complete fine cells."""
import argparse
import json
import tarfile
from pathlib import Path
import numpy as np
from r628_correlated_meridian_model_errors import unique
from r628_joint_nonlinear_meridian_source import digest
from r628_seven_meridian_first_variations import MASS, MODES, RHO, PILOT

UP = 1.00000001
SIGNED = "2ac0dc96db67d4fb310dcdc108553e433c344f20d1d9a6458bbe921e6637d99b"


def regular_runs(mask):
    edges = np.diff(np.r_[False, mask, False].astype(int))
    return list(zip(np.flatnonzero(edges == 1), np.flatnonzero(edges == -1)))


def upper(x):
    return float(np.nextafter(x * UP, np.inf))


def core_forms(root, nodes, ids):
    measured = np.zeros(4119, bool)
    measured[ids] = True
    measured[list(PILOT)] = False
    intervals = [(nodes[a], nodes[b]) for a, b in regular_runs(measured)]
    # a,potential and angular norms are real normalized physical L2.
    difference = np.array([[.000146334,.000052723,0],
                           [.000052723,.021612,0], [0,0,3.872857]])
    actual = np.array([[25.607,3.084,0], [3.084,17.176,0], [0,0,66.]])
    # Coefficient upper bounds: |C_b|<12.251, |M_b|<1.475, |X_b|<8.206, J<2.09;
    # add the previously proved true/reference differences, including the typed term.
    if np.any(actual[:2,:2] < 2.09*np.array([[12.251,1.475],[1.475,8.206]])+difference[:2,:2]):
        raise AssertionError("original coefficient range")
    local = np.zeros((4119,3,3,3))
    ordinary = np.zeros((4119,3,3)); zslots = np.zeros_like(local)
    covered = np.zeros(4119); excluded = np.zeros(4119)
    hf = np.diff(nodes); threshold = .061151*hf
    pack=unique(root/'trial','selected-cells.tar.gz')
    def tiles():
        with tarfile.open(pack,'r|gz') as archive:
            for item in archive:
                if item.isfile() and item.name.endswith('/physical-trial.json'):
                    yield json.load(archive.extractfile(item))
    for meta in tiles():
        idx = meta['first']; stop = meta['end']
        if not np.array_equal(meta['nodes'],nodes[idx:stop+1]):
            raise ValueError("different physical parent cells")
        a,b=meta['span']
        sub = meta['trial']
        for (L,R,_), gg in zip(sub,meta['guards'],strict=True):
            left=max(a,L);right=min(b,R)
            if left>=right:continue
            ok=any(v<=L and R<=w for v,w in intervals)
            i = max(idx,int(np.searchsorted(nodes,left,'right')-1))
            g = np.asarray(gg,dtype=float)*UP
            if g.shape!=(3,3,3) or np.any(g<0):raise ValueError("guard units")
            while i<stop and nodes[i]<right:
                dl=max(left,nodes[i]);dr=min(right,nodes[i+1]);length=dr-dl
                if length>0:
                    if ok:
                        covered[i]+=length
                        P=g@difference.T
                        local[i]+=length*P**2*UP
                        ordinary[i]+=length*np.sum(g**2,axis=-1)*UP
                        B=g@actual.T
                        zslots[i]+=length*B**2*UP
                    else:excluded[i]+=length
                i+=1
    if np.any(abs(covered+excluded-measured*hf)>hf*1e-11+1e-22):
        raise ValueError("every nonpilot leaf must occur exactly once")
    # The P6 complement estimate is local to a whole parent.  Price
    # each field slot in L2 on that parent before applying it.
    zb=np.sqrt(zslots[ids])*UP
    zz=(zb[:,:,:,0]+threshold[ids,None,None]*(1062*zb[:,:,:,1]+zb[:,:,:,2]))**2*UP
    return local[ids],ordinary[ids],zz,(excluded[ids]>0)|np.isin(ids,PILOT),covered[ids]


def response(body, cap, h1, zerofee):
    mu,rho=RHO; z=5.498117e-16+zerofee; scalar=2.241e-20
    tt=3.917e-17+1.444e-19+7.223e-20+4.989246e-19+h1
    n=np.asarray([.540785e-18/np.sqrt(w)+s+7.129300e-15*np.sqrt(mu/w)+b+c
            for w,s,b,c in zip(RHO,[3.143477e-18,4.107954e-18],body,cap,strict=True)])
    gam=np.hypot(n,np.sqrt(306/.0998)*z)*UP
    bf=gam[1]/np.sqrt(2.442279e-10-.49*rho-2e-15)+4094536292*scalar+tt
    num=(4.420258e-21+600*(3.917e-17+h1)+2.993548e-16+
         (6.754583+.029194207*532.702421)*(1.105e-17+scalar)+
         345.951078*gam[0]+1.012397e-7*(bf+tt)+112991000*scalar)
    xi=num/.0047141229
    gr=gam[0]+xi*3.479143e-6;cr=scalar+xi*3.074358e-18
    a=tt+xi*(1.236115e-5+3.358096e-11*31.433103+1.002192e-11*95.329815)
    u=a+gr*np.sqrt(1/mu+306*1.533**2/.0998)+4094536292*cr*(2.533+1.533)
    return dict(G=upper(gr),source=gam.tolist(),xi=upper(xi),field=upper(u),held=upper(u+.0036*xi))


def elevate(x):
    # Starting shape (cells,3); all arguments nonnegative.
    a,b,c=np.moveaxis(x,1,0)
    return np.stack([a,(a+b)/2,(a+4*b+c)/6,(b+c)/2,c],axis=1)*UP


def main(root,out):
    inp=unique(root/'join','signed-seven-window-increment.npz')
    old=json.loads(unique(root/'join','seven-window-total.json').read_text())
    target=unique(root/'rank','retained-cell-squares.npz')
    if digest(inp)!=SIGNED or old['centerSHA256']!=SIGNED or digest(target)!=old['rankSHA256']:
        raise ValueError("different source or common weight")
    with np.load(target) as S, np.load(inp) as D:
        ids=D['cells']; nodes=S['nodes'];pr=S['principal']; model=D['model2']; frame=D['stencil2']
        frozen=D['frozen2'];direct=S['originalQ2'];high=S['high2']
        if not np.array_equal(nodes,D['nodes']):raise ValueError("unaligned original grid")
    loc,H,Z,keep,covered=core_forms(root,nodes,ids)
    om=np.ones(len(pr),bool);om[ids]=False;records=[]
    for layer in range(3):
        # lambda=0 reproduces the original source computation; all other
        # choices are admissible scalar changes of the comparison only.
        result=[]
        for lam in [0.,.25,.5,.75,1.]:
            trial=upper(lam*np.sqrt(np.max(np.sum(H[:,layer],axis=0))))
            z=upper(lam*np.sqrt(np.max(np.sum(Z[:,layer],axis=0))))
            inside=[];body=[]
            for k,rho in enumerate(RHO):
                W=(pr/34+rho)*(1-3e-12);wc=W[ids]
                od=upper(high[om,k].sum()+np.sum(direct[om]/(MASS[:47]*(W[om,2,None]+W[om,1,None]*MODES[:47]**2))))
                m=np.asarray(old['outside'][k]['modelControls'])
                ext=elevate(m[None,:])[0];fo=old['outside'][k]['force'];nominal=old['nominal'][k]
                frac=np.where(keep,1.,1-lam)
                ee=np.sqrt(model)+np.sqrt(frame[:,layer])*frac[:,None,None]+lam*np.sqrt(loc[:,layer].transpose(0,2,1))
                E=np.stack([elevate(ee[:,d]) for d in range(3)],axis=2)
                F=elevate(np.sqrt(frozen[:,:,k]))
                I=np.sqrt(np.sum((np.sqrt(np.sum(E**2/wc[:,None,:],axis=2))*UP+F)**2,axis=0)*UP)*UP
                tot=np.minimum(fo+np.hypot(ext,I),np.hypot(np.sqrt(od)+ext,I))+nominal
                if lam == 0:
                    for recovered, recorded in [(I,old['inside'][k][layer]),
                                                (tot,old['updated'][k][layer])]:
                        recorded=np.asarray(recorded)
                        if np.any(abs(recovered-recorded)>2e-6*recorded+1e-35):
                            raise ValueError(('unchanged five original prices',k,layer))
                inside.append(upper(I.max()));body.append(upper(tot.max()))
            rr=response(body,[1.431944e-14,1.856196e-14],trial,z)
            result.append(dict(fraction=lam,trial=trial,extraZ=z,inside=inside,body=body,response=rr))
        records.append(result)
    result=dict(originalIncrement=SIGNED,unabsorbedParents=ids[keep].tolist(),
        coveredLength=upper(covered.sum()),prices=records)
    out.write_text(json.dumps(result,indent=2)+'\n')
    for i,row in enumerate(records):
        print('R628_STENCIL_TRIAL',i,json.dumps(min(row,key=lambda x:x['response']['held'])),flush=True)


if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('root',type=Path);p.add_argument('output',type=Path)
    a=p.parse_args();main(a.root,a.output)
