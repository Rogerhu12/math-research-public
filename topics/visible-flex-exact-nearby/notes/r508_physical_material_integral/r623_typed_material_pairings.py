"""Apply the constant output cutoff and the measured reference coefficients to the saved material Gram."""
import argparse
import hashlib
import json
import math
from pathlib import Path
import numpy as np
from r607_negative_wave_trials import NORTH,SOUTH
from r607_south_physical_dtn import CollarBank,digest
from r623_actual_body_transfer import FIELD_SHA,compression
from r623_adaptive_cap_wave import BANK_SHA
from r623_correlated_material_tests import DIRECTIONS,SMALL,UP
from r623_material_gram_dual_residual import assemble,geometry,one,total

GROUPS='b26531692607236a487af00c8df8553f5d5b4a28'
OLD={'south':'7f15f4cb19fd03e669dd5ccb17e35e04b72c334a1b8e3dbce21b2dac1084874c',
     'north':'f36987fb7d92e55937b51cbe215f2638b281b751510f5afbbdbf5fafa8f0e201'}

def rates(a,b,wide,tape,group_file):
    buf=group_file.read_bytes()
    if hashlib.sha1(b'blob '+str(len(buf)).encode()+b'\0'+buf).hexdigest()!=GROUPS:
        raise ValueError('different R539 measurement')
    g=json.loads(buf);mesh=np.array(g['groups']);table=np.array(g['upper']);keys=g['keys']
    if digest(tape)!=FIELD_SHA:raise ValueError('different physical Gauss measurement')
    with np.load(tape,allow_pickle=False) as z:term=z['terms'][0];pulse=z['physicalSupport']
    ix=np.searchsorted(mesh,a,'right')-1
    if np.any(a<mesh[ix]) or np.any(b>mesh[ix+1]) or len(term)!=len(a):
        raise ValueError('nonconforming actual geometry tables')
    def col(key):return table[ix,keys.index(key)]
    J=col('Jmax'); D=col('Dmax');S=col('absS');G=col('absXJ');k=col('absK')
    dc=term[:,1]/8.154*UP;dm=term[:,2]/(2*1.145)*UP
    # The earlier literal positive radial allowance contains
    # 12.251 * 1.5 * dw/.612**2.5. A positive-term extraction preserves
    # its full prior upper bound, including all earlier direct jet cases.
    dw=np.minimum(2.00001e-6,wide[:,0]*.612**2.5/(12.251*1.5)*UP+SMALL)
    r=dw*J**(2/3)*UP+SMALL
    if np.max(r)>.001:raise ValueError('nonpositive comparison potential')
    ratio=UP/(1-r)**1.5;dj=1.5*r/(1-r)**2.5*UP+SMALL
    Jn=J*ratio*UP
    Cmin=(1/(col('1/Dmin')*J*UP)-dc)/UP-SMALL
    if np.min(Cmin)<.24 or np.min(a)<4.54 or np.max(b)>6.86:raise ValueError('original cutoff or elliptic denominator changed')
    # At chi=1 the typed G is J*(M^2+KW)/C. Use the actual original
    # weighted quantities J*X and J*M before dividing the numerator.
    dk=term[:,5]/4.427*UP
    numerator=ratio*(G*dc+2*S*dm)+Jn*(dm*dm+k*dw+1.885e-9)+ratio*dk*(J**(1/3)+J*dw)
    angular=G*dj+numerator/Cmin
    w0=col('wmax');wnew=w0*(1+1e-10)
    dclock=2501.*1.726**2*8.449e-13+1.699863e-7*pulse
    Wmin=(1-r)/(J**(2/3)*UP)-SMALL
    potential=2*(w0*w0*k*J*dj+dclock*Jn)+3*wnew*wnew*Jn*(term.sum(axis=1)*UP+1.885e-9)/Wmin
    return np.minimum(wide,np.stack((Jn*dc+D*dj,Jn*dm+S*dj,angular,potential),axis=1)*UP+SMALL)

def reprice(side,previous,bank_root,clock,tape,roots,groups,out):
    prior=one(previous,side+'-repriced-negative-material-gram.json')
    if digest(prior)!=OLD[side]:raise ValueError('altered previous physical summary')
    data=json.loads(prior.read_text())
    with np.load(one(previous,side+'-material-gram-contributions.npz'),allow_pickle=False) as z:
        nodes=z['nodes'];dirs=z['directions'];raw=z['clockCoefficient'];native=z['nativeCoefficient'];earlier=z['previousCoefficient']
    if not np.array_equal(dirs,DIRECTIONS) or not np.all(np.isfinite(raw)):
        raise ValueError('different material trial directions')
    bank=CollarBank(bank_root,SOUTH[1],NORTH[0])
    if len(bank.rows)!=3930 or set(bank.files.values())!=set(BANK_SHA):raise ValueError('different signed polar bank')
    a,b,wide=geometry(tape,clock,roots);small=rates(a,b,wide,tape,groups)
    adjusted=np.zeros_like(raw);cached={}
    for i,(l,r) in enumerate(zip(nodes,nodes[1:])):
        j=a.searchsorted(l,'right')-1;k=b.searchsorted(r,'left')+1
        if not 0<=j<k<=len(a):raise ValueError('missing signed cell')
        dt=np.maximum(0.,np.minimum(r,b[j:k])-np.maximum(l,a[j:k]))
        rounding=np.zeros(4);m=max(0,bank.starts.searchsorted(l,'right')-1)
        for n in range(m,len(bank.rows)):
            h=bank.rows[n][0]
            if h[0]>=r:break
            if h[1]<=l:continue
            if n not in cached:cached[n]=compression(h)[0]
            rounding=np.maximum(rounding,cached[n])
        # Both runs use the same dyadic trace polynomial on the same
        # physical element. Only the positive integrated multiplier changes.
        # raw was rounded upwards from (old_integral+h*compression)*test.
        den=(dt@wide[j:k]*UP+SMALL)+(r-l)*rounding
        num=(dt@small[j:k]*UP+SMALL)+(r-l)*rounding
        if np.any(den<=0):raise ValueError('nonpositive literal charge')
        adjusted[i]=raw[i]*np.minimum(1.,(num/den)*UP)*UP+SMALL
    result=[]
    for i,(w,item) in enumerate(zip(dirs,data,strict=True)):
        if list(w)!=item['ray']:raise ValueError('inconsistent meridian direction')
        aa,bb=w;u,v=2*(aa+bb)/3,(2*aa-bb)/3
        old=np.einsum('i,eij->ej',np.abs([u*u,2*u*v,v*v]),earlier)*UP+SMALL
        caps=np.minimum(old,np.minimum(native[:,i],adjusted[:,i]));cost=min(item['geometry'],total(caps))
        result.append(dict(**{k:v for k,v in item.items() if k not in ('geometry','radius','perSlot','largestCells')},
                 previousGeometry=item['geometry'],geometry=cost,radius=(cost+item['rounding']+item['pad'])*UP+SMALL,
                 perSlot=[total(caps[:,m]) for m in range(4)],largestCells=np.argsort(caps.sum(axis=1))[-8:][::-1].tolist()))
    out.mkdir(parents=True,exist_ok=True)
    np.savez_compressed(out/(side+'-typed-coefficient-charges.npz'),nodes=nodes,directions=dirs,coefficient=adjusted)
    dest=out/(side+'-repriced-negative-material-gram.json');dest.write_text(json.dumps(result,sort_keys=True)+'\n')
    print('TYPED_MATERIAL_GRAM',side,digest(dest),json.dumps(result,sort_keys=True),flush=True)

if __name__=='__main__':
    import sys
    if sys.argv[1]=='join':assemble(Path(sys.argv[2]),Path(sys.argv[3]))
    else:
        p=argparse.ArgumentParser();p.add_argument('side',choices=['north','south'])
        for name in ('previous','bank_root','clock','tape','roots','groups','out'):p.add_argument(name,type=Path)
        reprice(**vars(p.parse_args()))
