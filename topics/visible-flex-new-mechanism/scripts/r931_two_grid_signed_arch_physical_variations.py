"""Fit the spatial first shoulder on two physical-arclength grids before comparing full shells."""
from fractions import Fraction as Q
import numpy as np
from scipy.optimize import lsq_linear
from r851_native_paid_book import aid
from r859_material_two_jets_with_variations import variable
from r871_enneper_interval_equations import val
from r910_directed_core_cone_and_stationary_clearance import lo,hi
from r917_tilted_annulus_and_exact_three_connector_material import EXTENSION
from r931_alternating_two_mode_spatial_bridge_and_positive_clock import EPS,L,SHAPES,first_shoulder

def grid_spec(model):
    n,m=(11,12) if model==0 else (14,17)
    x=L*np.linspace(0.,1.,n)
    if model:x+=.017*L*np.sin(2*np.pi*x/L)
    x=np.unique(np.r_[0.,EPS/2,EPS,2*EPS,x[1:-1],L-2*EPS,L-EPS,L-EPS/2,L])
    phi=2*np.pi*(np.arange(m)+(.31 if model else 0.))/m
    return x+float(EXTENSION),phi


def normdot(a,b):return np.sum(a*b,axis=-1)


def positive_residual(x,dx):
    p=np.maximum(x,0.)
    return p*p/(1+p),p*(2+p)*dx/(1+p)**2


def observations(port,law,model,c,d,labels=None):
    book=port.world.book
    s,p=grid_spec(model)
    y,dy,_=first_shoulder(book,variable(s[:,None],(1,0,0)),variable(p[None,:],(0,1,0)),
                           c,d,port.world.order,port.world.widths)
    def truth():
        a=[law.radius(val(Q.from_float(float(k)))) for k in s]
        if any(lo(v)<=0 for v in a):raise ArithmeticError('unresolved actual radius')
        return dict(outward=[[str(lo(v)),str(hi(v))] for v in a],
                    mid=np.asarray([float((lo(v)+hi(v))/2) for v in a]))
    target=book.unit('R931_full_registered_true_radii_at_local_search_labels',
                     [law.terminal['new_material'],aid(s)],truth)
    R=target['mid'][:,None,None]
    P,X,V,A,B,C=y;D,U,W,H,I,J=dy
    V=V/R;W=W/R;B=B/R;I=I/R;C=C/(R*R);J=J/(R*R)
    cross=np.cross(X,V);area=np.linalg.norm(cross,axis=-1)
    if not np.all(np.isfinite(area)) or np.min(area)<=0:raise ValueError('irregular physical prefit grid')
    n=cross/area[...,None]
    dn=np.cross(U,V)+np.cross(X,W);dn=(dn-n*normdot(dn,n)[...,None])/area[...,None]
    g=[normdot(X,X),normdot(X,V),normdot(V,V)]
    dg=[2*normdot(X,U),normdot(X,W)+normdot(U,V),2*normdot(V,W)]
    b=[normdot(n,t) for t in (A,B,C)]
    db=[normdot(dn,t)+normdot(n,u) for t,u in zip((A,B,C),(H,I,J),strict=True)]
    rows=[g[0]-1,g[1],g[2]-1];cols=list(dg)
    for k in (-port.tau,port.tau):
        e,f,h=[aa+k*bb for aa,bb in zip(g,b,strict=True)]
        de,df,dh=[aa+k*bb for aa,bb in zip(dg,db,strict=True)]
        for t,dt in ((-e,-de),(-h,-dh),(f*f-e*h,2*f*df-h*de-e*dh)):
            a,da=positive_residual(t,dt);rows.append(a);cols.append(da)
    pos,normal,delta,dnormal=(v.reshape(-1,3) for v in (P,n,D,dn))
    if labels is None:
        labels=[]
        for sign in (-1,1):
            # Keep the worst genuine partner of every source, then the twelve highest pairs.
            chosen=[]
            for i in range(len(pos)):
                chord=pos-pos[i];squared=normdot(chord,chord)
                if np.any(np.r_[squared[:i],squared[i+1:]]<=0):raise ValueError('distinct labels coincide')
                squared[i]=np.inf
                z=2*sign*port.tau*(chord@normal[i])/squared;z[i]=-np.inf
                j=int(np.argmax(z));chosen.append((float(z[j]),i,j))
            labels.extend((sign,i,j) for _,i,j in sorted(chosen,reverse=True)[:12])
    chord_values=[];chord_columns=[]
    for sign,i,j in labels:
        chord=pos[j]-pos[i];dc=delta[j]-delta[i];squared=chord@chord
        z=2*sign*port.tau*(normal[i]@chord)/squared
        dz=(2*sign*port.tau*(dnormal[i]@chord+normal[i]@dc)-2*z*(chord@dc))/squared
        v,dv=positive_residual(z-1,dz);chord_values.append(v);chord_columns.append(dv)
    rows.append(np.asarray(chord_values));cols.append(np.asarray(chord_columns))
    def flatten(v):return np.concatenate([np.ravel(k)/np.sqrt(k.size) for k in v])
    value,column=flatten(rows),flatten(cols)
    if not np.all(np.isfinite(value)) or not np.all(np.isfinite(column)):raise ValueError('nonfinite prefit row')
    return dict(value=value,column=column,labels=labels,norm=float(np.linalg.norm(value)),true_radius=target['outward'])


def fit(port,law,initial,opt):
    book=port.world.book
    c=np.array(initial,dtype=float);zero=np.zeros_like(c);history=[]
    stem=[list(port.world.widths),port.world.order,port.tau,law.terminal['new_material']]
    def read(m,q,d,labels=None):
        key=stem+[m,aid(q),aid(d),labels]
        return book.unit('R931_matched_arclength_Gram_principal_minors_and_actual_marked_chords',
                           key,lambda:observations(port,law,m,q,d,labels))
    for used in (list(range(30,36)),list(range(36))):
        before=[read(m,c,zero) for m in (0,1)]
        J=[];errors=[]
        for m,base in enumerate(before):
            names=base['labels'];cols=[read(m,c,np.eye(len(c))[i],names)['column'] for i in used]
            j=np.column_stack(cols);J.append(j)
            for seed in opt['check_seeds']:
                d=np.zeros_like(c);rng=np.random.default_rng(seed);d[used]=rng.normal(size=len(used));d/=np.linalg.norm(d)
                h=float(opt['check_step'])
                for i in used:
                    if c[i]<=-.65+2*h:d[i]=abs(d[i])
                    if c[i]>=.65-2*h:d[i]=-abs(d[i])
                edge=any(abs(c[i])>=.65-2*h for i in used)
                offsets=(1,2) if edge else (-1,1)
                r0,r1=[read(m,c+a*h*d,zero,names)['value'] for a in offsets]
                fd=(-3*base['value']+4*r0-r1)/(2*h) if edge else (r1-r0)/(2*h)
                jv=j@d[used];errors.append(float(np.linalg.norm(fd-jv)/max(1.e-12,np.linalg.norm(fd),np.linalg.norm(jv))))
        item=dict(columns=used,checked_errors=errors,starting=aid(c),before=[r['norm'] for r in before],trials=[])
        history.append(item)
        if any(not np.isfinite(e) or e>opt['operator_tolerance'] for e in errors):continue
        key=stem+[used,aid(c),opt['damping'],opt['trust']]
        def proposal():
            A=np.vstack((J[0],opt['damping']*np.eye(len(used))))
            sol=lsq_linear(A,np.r_[-before[0]['value'],np.zeros(len(used))],
                           bounds=(-.65-c[used],.65-c[used]),method='bvls')
            if not sol.success or not np.all(np.isfinite(sol.x)):raise ValueError('bounded prefit failed')
            return sol.x*min(1.,opt['trust']/max(1.e-12,np.linalg.norm(sol.x)))
        step=book.unit('R931_bounded_local_spatial_proposal_on_actual_complete_first_connector',key,proposal)
        for k in range(opt['backtracks']):
            test=c.copy();test[used]+=step/(2**k)
            try:after=[read(m,test,zero)['norm'] for m in (0,1)]
            except (ArithmeticError,ValueError,FloatingPointError) as er:
                item['trials'].append(dict(shape=aid(test),error=repr(er)));continue
            keep=all(np.isfinite(v) and v<orig['norm'] for v,orig in zip(after,before,strict=True))
            item['trials'].append(dict(shape=aid(test),norms=after,accepted=bool(keep)))
            if keep:c=test;break
    return dict(warm=c,stages=history,complete_shell_acceptance=False)
