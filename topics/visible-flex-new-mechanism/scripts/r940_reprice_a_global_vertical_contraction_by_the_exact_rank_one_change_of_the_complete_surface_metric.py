"""Exact metric and world jets of soft-height contractions fixing the complete carrier waist."""
import numpy as np
from scipy.optimize import linprog
from curved_pressure_exchange import sample_metrics,window
from curved_green_stress import new_price

CENTERS=np.array([1.31,1.55,1.8,2.05,2.30,2.55,2.81])
WIDTHS=np.array([.19,.20,.23,.23,.23,.22,.21])


def height_columns(y):
    u=np.clip((abs(y)[:,None]-CENTERS)/WIDTHS,-1.,1.)
    q=np.maximum(0.,1-u*u)
    C=35/32
    prim=C*(u-u**3+.6*u**5-u**7/7+16/35)
    return (-np.sign(y)[:,None]*prim,-C*q**3/WIDTHS,
            np.sign(y)[:,None]*6*C*u*q**2/WIDTHS**2)


def exact_metric(area,A,dy,y,coef):
    # A = area * G^{-1}. All terms are in the same element coordinates.
    speed=1+height_columns(y)[1]@coef
    if np.min(speed)<=0:raise ArithmeticError('nonmonotone world height')
    v=np.einsum('nij,nj->ni',A,dy)
    c=speed*speed-1
    m=np.einsum('ni,ni->n',v,dy)/area
    d=1+c*m
    if np.min(d)<=0:raise ArithmeticError('invalid Gram update')
    factor=np.sqrt(d)
    return area*factor, factor[:,None,None]*(A-(c/(area*d))[:,None,None]*v[:,:,None]*v[:,None,:])


def changed_world(W,coef):
    q=W.copy()
    h,p,pp=(column@coef for column in height_columns(W[:,0,1]))
    q[:,0,1]+=h
    q[:,1:3,1]*=1+p[:,None]
    for i,j,k in ((1,1,3),(1,2,4),(2,2,5)):
        q[:,k,1]=W[:,k,1]*(1+p)+pp*W[:,i,1]*W[:,j,1]
    return q


def data(rows,records,X,M,J):
    if len(rows)!=len(records):raise ArithmeticError('unmatched quadrature records')
    return dict(J=J,relative_Myy=M[:,1,1]@height_columns(X[:,1])[1]/J,
                E=np.concatenate([q[-1][:,:,1] for q in records]),y=X[:,1],
                A=np.concatenate([q[-2].reshape(-1,2,2) for q in rows]),area=np.concatenate([q[-1].ravel() for q in rows]))


class Replay:
    def __init__(self,source,c):
        self.radius=.07;self.source=source;self.pos=0
        self.area,self.A=exact_metric(source['area'],source['A'],source['E'],source['y'],c)

    def tensors(self,kind,x,t):
        k=len(x);sl=slice(self.pos,self.pos+k);self.pos+=k
        return self.A[sl],self.area[sl],[0.,0.,0.]


def solve_real_height_trials(items,worlds,width,output):
    import json
    from curved_material_quadratic import make_rows
    slopes=np.array([item[0]['relative_Myy'] for item in items])
    m=len(CENTERS)
    lp=linprog(np.r_[np.zeros(m),1.],A_ub=np.column_stack((slopes,-np.ones(len(slopes)))),
               b_ub=np.zeros(len(slopes)),A_eq=np.array([np.r_[np.ones(m),0.]]),b_eq=[1.],
               bounds=[(0,.65)]*m+[(None,None)],method='highs')
    if not lp.success:raise ArithmeticError(('common-height direction',lp.message))
    lam=np.maximum(0.,lp.x[:-1]);lam/=lam.sum()
    oldJ=np.array([item[0]['J'] for item in items])
    hist=dict(width=width,common_weights=lam.tolist(),relative_columns=slopes.tolist(),relative_slope=(slopes@lam).tolist(),trials=[])
    path=output/'whole-prices-under-a-pole-rigid-and-waist-fixed-height-contraction.json'
    def save():path.write_text(json.dumps(hist,indent=2))
    save();print('WHOLE_HEIGHT_PRESSURE_MEASURES_AT_BOTH_LEVELS',json.dumps(hist),flush=True)
    for step in [0.,.030,.015,.0075,.00375,.001875]:
        coef=step*lam
        limits=[window([sample_metrics(changed_world(W[k:k+7000],coef))]) for W in worlds for k in range(0,len(W),7000)]
        lo=max(z[0] for z in limits);hi=min(z[1] for z in limits)
        rec=dict(height=step,d_low=lo,d_high=hi)
        if step==0.:
            rec['J']=oldJ.tolist();hist['trials'].append(rec);save();continue
        if hi<=lo and any('J' in z and z['height']>0 for z in hist['trials']):
            hist['trials'].append(rec);save();continue
        cur=[]
        for source,angles,radial in items:
            atlas=Replay(source,coef)
            rows,n,waist,tail,_=make_rows(atlas,angles,radial,3)
            if atlas.pos!=len(source['y']):raise ArithmeticError('incomplete fixed material replay')
            cur.append(float(new_price(rows,n,waist,tail)));del rows
        rec['J']=cur;rec['ratios']=(np.array(cur)/oldJ).tolist()
        hist['trials'].append(rec);save()
        print('ACTUAL_HEIGHT_SHAPE_WITH_TWO_FITTED_WHOLE_PRICES',json.dumps(rec),flush=True)
        if hi>lo and max(rec['ratios'])<1-1e-8:
            np.savez_compressed(output/'finitely-improving-whole-height-shape-on-the-seam-fitted-polar-carrier.npz',
                                center=CENTERS,radius=WIDTHS,height=coef,width=width,oldJ=oldJ,J=cur,
                                sampled_d_window=[lo,hi])
            break
