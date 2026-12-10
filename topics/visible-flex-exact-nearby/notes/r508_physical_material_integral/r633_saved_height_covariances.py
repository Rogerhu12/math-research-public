"""Seven existing retained height observations determine all positive P5 derivative averages."""
import numpy as np
from r633_critical_six_radial_moments import LD,UP,SM,prices as face_prices
from r633_original_material_moment_data import FREQ,REAL_JET,TO_UNIFORM,BETA,known
from r633_real_point_radial_observations import terminal,real_coefficients_at_corner,upper
from r633_material_radial_source_observations import KEYS

def seven_originals(left,right,cell,ws,rw,fields):
    """Both packed physical faces must have already passed their immutable ZIP/member hash checks."""
    with np.load(left) as l,np.load(right) as r:
        nodes=l['nodes'].astype(LD);h=nodes[1]-nodes[0]
        if not np.array_equal(nodes,r['nodes']) or h<=0 or LD(l['width'])!=LD(r['width']):
            raise ValueError('different original paired physical intervals')
        prices=[];angles=[];gammas=[]
        for j in range(7):
            ll=dict({k:l[k+str(j)] for k in KEYS},gram=l['gram'])
            rr=dict({k:r[k+str(j)] for k in KEYS},gram=r['gram'])
            avg,gamma,_,_=face_prices(ll,rr)
            gammas.append(gamma)
            signs=((-1,-1),(-1,1),(1,-1),(1,1))
            rows=[real_coefficients_at_corner(ll,rr,*terminal(ll,rr,a,b)) for a,b in signs]
            point=np.minimum(upper(rows)*gamma,np.min(avg*TO_UNIFORM[:,None],axis=0))*UP+SM
            prices.append(avg);angles.append(point)
    tab=np.array(prices);points=np.array(angles);gamma=max(gammas)
    kt,km,kti,kmi=fields(cell,nodes,ws)
    m=dict(cell=cell,nodes=nodes.astype(float).tolist(),
        p6=(kt+np.max(ws@tab[:,0,:],axis=0))*UP+SM,
        p6Sup=(kti+np.max(ws@points,axis=0))*UP+SM,
        angularValue=(kt+np.max(ws@tab[:,0,:]+np.sqrt(h*rw[:,None]*BETA)*gamma*FREQ,axis=0))*UP+SM,
        angularUniform=(kti+np.max(ws@points+np.sqrt(h*rw[:,None]*BETA)*gamma*REAL_JET,axis=0))*UP+SM,
        nodeOnly=(tab[:,0],points,km,kmi))
    return m,tab,points
