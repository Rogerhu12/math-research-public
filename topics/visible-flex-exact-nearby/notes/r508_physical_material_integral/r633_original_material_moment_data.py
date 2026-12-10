"""Read two normal fields, their fitted corrections, and thirteen signed port observations."""
import hashlib
import json
from pathlib import Path

import numpy as np

from material_terminal_complete_angular_sweep import radial_weights
from r607_south_physical_dtn import CollarBank
from r633_critical_six_radial_moments import LD, MASS, N, SM, UP, XI, Y, one
from r633_full_critical_source import verified

FITTED = "7fe4248c074cee72be019bd3886733b1bfdf69076dfb4e9aab17261d192892df"
CHOSEN = "fadc74317c79c60283978982e84bdfb1923baab5de59a4bf281c678b1a98fa09"
PROFILE = "closed-material-low-flux-profile.npz"
STRIPS = np.asarray([0, .0009, .00225, .005],dtype=LD)
TO_UNIFORM = np.asarray([np.sqrt(np.sum(1/(MASS*np.cosh(2*N*b)))) for b in STRIPS])*UP
REAL_JET = np.asarray([np.sqrt(np.sum(N**(2*d)/MASS)) for d in range(3)])*UP
BETA = 18*(1+1/LD(".065"))/LD(".0998")
FREQ = LD(1062)**np.arange(3)
FACES = {"south": (16313362212,16313022656), "north": (16314485072,16312344737)}


def supplemental_heights(root, cell, h):
    """Both fitted fields return to zero at the endpoints and annihilate all P5 derivative moments."""
    if cell not in (1216,3159):
        return np.zeros(3,dtype=LD)
    side=(1216,3159).index(cell)
    fitted=json.loads(verified(root/'16346103792','two-turn-complete-material-responses.json',FITTED))
    choices=json.loads(verified(root/'16351601424'/'read','corrected-bare-force-and-material-reactions.json',CHOSEN))
    # Invert the two unnormalized ray columns (33/64,1) and (1,-5/8).
    alpha=[(LD(5)/8*Y[0]+Y[1])*512/677,(Y[0]+LD(33)/64*Y[1])*512/677]
    out=np.zeros(3,dtype=LD)
    for k,v in enumerate((4,9)):
        key=f"4.79154e-10:2.1e-06:{v}:0.9:0.065"
        row=fitted['rows'][key]['cells'][side]
        scales=choices['rows'][key]['best']['scales']
        if row['cell']!=cell or scales!=([1,1] if v==4 else [1,.75]):
            raise ValueError('incorrect fitted correction or ray')
        et,ea,ev=np.asarray(row['energy'],dtype=LD)*UP+SM
        zero_ends=np.sqrt(h)*et*FREQ/2
        # For an H1 function vanishing on the boundary, sup||u||² <= 2||u||||u'||.
        angular=np.sqrt(2*ea*1062*et)
        interpolated=np.array([np.sqrt(2*ev*et),angular,1062*angular])
        out+=alpha[k]*abs(scales[side])*np.minimum(zero_ends,interpolated)
    return out*UP+SM


def known(root,cell,nodes,ws):
    side='south' if cell<2032 else 'north'
    trace,interior=FACES[side]
    tr=root/str(trace)
    meta=json.loads(one(tr,'part.json').read_bytes())
    if meta['side']!=side or meta['kind']!=['normal','normal','transpose','transpose']:
        raise ValueError('original normal meridian fields required')
    i=cell-int(meta['first'])
    heights=np.load(one(tr,'values.npy'),mmap_mode='r')
    bubbles=np.load(one(root/str(interior),'interiors.npy'),mmap_mode='r')
    if i<0 or i>=len(bubbles) or i+1>=len(heights) or len(heights)!=1+len(bubbles):
        raise ValueError('incompatible physical field interval')
    x=np.concatenate([heights[i:i+2,:,:2],bubbles[i,:,:,:2]]).astype(LD)
    if x.shape!=(7,355,2):
        raise ValueError('two complete seven-shape fields required')
    def angular(q):
        return np.array([np.sqrt(np.sum(MASS[:,None]*(q*N[:,None]**j)**2,axis=0))@Y for j in range(3)])*UP+SM
    def pointwise(q):
        return np.asarray([np.sum(q*N[:,None]**j,axis=0,dtype=LD)@Y for j in range(3)])*UP+SM
    nodal=np.maximum(abs(x[0]),abs(x[1]))+sum(2*abs(x[k])/(2*k-1) for k in range(2,7))
    coefficient=[abs(x[1]-x[0])+LD("2e-16")*(abs(x[0])+abs(x[1]))]+list(abs(x[2:]))
    ht=angular(nodal)
    moments=np.asarray([angular(q) for q in coefficient])
    moment_sup=np.asarray([pointwise(q) for q in coefficient])
    with np.load(one(root/'16226792050','actual-seven-shape-trial.npz')) as f:
        tables=f['l2'][cell,:,:,:3].astype(LD)*XI/LD("1.349704e-8")
    pulse=np.max(ws@tables[:,0],axis=0)*UP
    pulse_sup=np.max(ws@np.min(tables*TO_UNIFORM[None,:,None],axis=1),axis=0)*UP
    zh=supplemental_heights(root,cell,nodes[1]-nodes[0])
    return ht+pulse+zh,moments,pointwise(nodal)+pulse_sup+np.minimum(TO_UNIFORM[0]*zh,REAL_JET*zh[0]),moment_sup


def measurement(root,cell,row,ws,rw):
    path=one(root,f'six-full-material-observations-{cell}.npz')
    with np.load(path,allow_pickle=False) as f:
        nodes=f['nodes'].astype(LD)
        tab=f['radii'].astype(LD)
        gamma=LD(np.max(f['source']))
        if int(f['cell'])!=cell or tab.shape!=(13,4,3) or np.any(tab<0) or np.any(f['gauge']<=0):
            raise ValueError('incomplete signed face prices')
    with np.load(one(root,PROFILE)) as p:
        if not np.array_equal(p['nodes'][cell:cell+2],nodes):
            raise ValueError('original meridian changed')
    kt,km,kti,kmi=known(root,cell,nodes,ws); h=nodes[1]-nodes[0]
    full=kt+np.max(ws@tab[:7,0,:]+np.sqrt(h*rw[:,None]*BETA)*gamma*FREQ,axis=0)
    tab_inf=np.min(tab*TO_UNIFORM[None,:,None],axis=1)
    full_inf=kti+np.max(ws@tab_inf[:7]+np.sqrt(h*rw[:,None]*BETA)*gamma*REAL_JET,axis=0)
    bank=CollarBank(root/'16212781065',float(nodes[0]),float(nodes[1]))
    header=max(float(item[0][2]) for item in bank.rows)
    delta=(LD(header)+LD(row['G']['dA']))*UP+SM
    p6=kt+np.max(ws@tab[:7,0,:],axis=0)
    p6i=kti+np.max(ws@tab_inf[:7],axis=0)
    return dict(p6=(p6*UP+SM).astype(float).tolist(),p6Sup=(p6i*UP+SM).astype(float).tolist(),cell=cell,nodes=list(map(float,nodes)),source=hashlib.sha256(path.read_bytes()).hexdigest(),
                angularValue=(full*UP+SM).astype(float).tolist(),momentL2=((tab[7:,0,:]+km)*UP+SM).astype(float).tolist(),
                momentUniform=((tab_inf[7:]+kmi)*UP+SM).astype(float).tolist(),
                angularUniform=(full_inf*UP+SM).astype(float).tolist(),trueMinusReference=[float(delta)])

