"""Optimize physical ellipsoids using the radius actually certified on each Cartesian torus interval."""
from fractions import Fraction as F
from pathlib import Path
import json
import math
import numpy as np
from scipy import sparse
from scipy.optimize import linprog
import actual_harmonic_period_worlds as worlds
from exact_world_perturbation import full_bound
from recovered_geometric_volume import recover, separation

OUT='exact_volumes_and_intervalwise_rolling_spatial_ellipsoids_on_the_period_loaded_torus.json'
PAR='positive_spatial_ellipsoids_of_the_period_loaded_physical_torus_on_its_original_clock.npz'
UNIT=1<<29
DIRECTIONS=[(1,0,0),(0,1,0),(0,0,1),(1,1,0),(1,-1,0),(1,0,1),(1,0,-1),(0,1,1),(0,1,-1)]
FORMS=np.stack([np.eye(3)]+[np.eye(3)+np.outer(n,n)/np.dot(n,n) for n in DIRECTIONS])
NODES=sorted(set([*range(1,16),*range(280,288),*range(390,396),*range(428,435)]))
POSITIONS={v:i for i,v in enumerate(NODES)}
WIDTH=len(FORMS)


def scale(t):
    return (2043+min(t,5))/2048


def rational_scale(k):
    return F(2043+min(k,5),2048)


def node_matrix(z,k):
    return np.einsum('j,jab->ab',z[POSITIONS[k]],FORMS) if k in POSITIONS else np.zeros((3,3))


def tensor_terms(a,b):
    for d in range(5):
        terms=[]
        for x in (0,1):
            for j in range(3):
                y=d-x-j
                if y in (0,1):
                    terms.append((x,y,(1-j/2)*a+(j/2)*b,j,math.comb(2,j)/math.comb(4,d)))
        yield terms


def evaluate(frames,z,panels,with_rows):
    result=dict(lower=float('inf'),upper=-float('inf'),arg=[None,None])
    rows=[];cols=[];values=[];rhs=[];fixed=0.
    total=len(NODES)*WIDTH
    for k in range(435):
        P,Q=frames[k],frames[k+1]
        C0,C1=node_matrix(z,k),node_matrix(z,k+1)
        use=k in POSITIONS or k+1 in POSITIONS
        for panel in range(panels):
            a,b=panel/panels,(panel+1)/panels
            T=[(1-a)*P+a*Q,(1-b)*P+b*Q]
            s,t=scale(k+a),scale(k+b)
            bs=[s*s,s*t,t*t]
            for degree,terms in enumerate(tensor_terms(a,b)):
                G=np.zeros((len(P),2,2))
                for x,y,u,j,w in terms:
                    form=bs[j]*np.eye(3)+(1-u)*C0+u*C1
                    G+=w*((T[x]@form)@T[y].swapaxes(-1,-2))
                G=.5*(G+G.swapaxes(-1,-2))
                eig,v=np.linalg.eigh(G)
                for side,sign in [(0,-1),(1,1)]:
                    e=sign*(eig[:,side]-1)
                    idx=int(np.argmax(e))
                    key='lower' if side==0 else 'upper'
                    if sign*eig[idx,side]>sign*result[key]:
                        result[key]=float(eig[idx,side]);result['arg'][side]=[k,panel,degree,idx]
                    if not with_rows:
                        continue
                    if not use:
                        fixed=max(fixed,float(e[idx]))
                        continue
                    if e[idx]<.29:
                        continue
                    for i in np.argsort(-e)[:3]:
                        q=v[i,:,side]
                        left=np.zeros(WIDTH);right=np.zeros(WIDTH)
                        for x,y,u,j,w in terms:
                            va=q@T[x][i];vb=q@T[y][i]
                            h=sign*w*np.einsum('i,mij,j->m',va,FORMS,vb)
                            left+=(1-u)*h;right+=u*h
                        offset=float(e[i])
                        n=len(rhs)
                        for k0,vec in [(k,left),(k+1,right)]:
                            if k0 in POSITIONS:
                                ip=POSITIONS[k0];offset-=vec@z[ip]
                                for m,val in enumerate(vec):
                                    rows.append(n);cols.append(WIDTH*ip+m);values.append(float(val))
                        rows.append(n);cols.append(total);values.append(-1.);rhs.append(-offset)
    if with_rows:
        rows.append(len(rhs));cols.append(total);values.append(-1.);rhs.append(-fixed)
    result['peak']=max(1-result['lower'],result['upper']-1)
    matrix=sparse.coo_matrix((values,(rows,cols)),shape=(len(rhs),total+1)).tocsr() if with_rows else None
    return result,matrix,rhs


def schedule(inherited):
    return [F(2043,2048) if k in inherited else F(1) for k in range(435)]


def geometry(radii):
    n=len(NODES)*WIDTH
    A=[];b=[];minimum={k:F(-1) for k in NODES}
    for k,r in enumerate(radii):
        sk,st=rational_scale(k),rational_scale(k+1)
        for knot,s in [(k,sk),(k+1,st)]:
            if knot in POSITIONS:
                minimum[knot]=max(minimum[knot],r*r-s*s)
            elif s<r:
                raise ValueError('original physical knot violates its certified radius')
        x=np.zeros(n+1)
        for knot in (k,k+1):
            if knot in POSITIONS:
                x[WIDTH*POSITIONS[knot]]-=1.
        A.append(x);b.append(float(2*(sk*st-r*r)))
    return sparse.csr_matrix(A),b,minimum


def round_and_certify(z,radii,minimum):
    ints=np.rint(z*UNIT).astype(np.int64)
    ints[:,1:]=np.maximum(0,ints[:,1:])
    for k,low in minimum.items():
        i=POSITIONS[k]
        ints[i,0]=max(int(np.ceil(z[i,0]*UNIT)),math.ceil(low*UNIT))
    def number(k):
        return int(ints[POSITIONS[k],0]) if k in POSITIONS else 0
    for k,r in enumerate(radii):
        a,b=rational_scale(k),rational_scale(k+1)
        deficiency=math.ceil(2*(r*r-a*b)*UNIT)-number(k)-number(k+1)
        if deficiency>0:
            free=next((i for i in (k,k+1) if i in POSITIONS),None)
            if free is None:raise ArithmeticError('no degree of freedom to restore the middle radius')
            ints[POSITIONS[free],0]+=deficiency
    for k,r in enumerate(radii):
        a,b=rational_scale(k),rational_scale(k+1)
        if min(a*a+F(number(k),UNIT),b*b+F(number(k+1),UNIT),a*b+F(number(k)+number(k+1),2*UNIT))<r*r:
            raise ArithmeticError('the exact Bernstein radius cone is violated')
    return ints


def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    base,chart,meta,endpoint,cap=worlds.read_worlds(p)
    original,_,oldmeta,sha,_=worlds.anchor.source_meta(p)
    if sha!='01cb66a0c6b868c39fed42021c4d93f32742414d58bd6245b61423211671fe77' or any(not np.array_equal(meta[k],oldmeta[k]) for k in meta):
        raise ValueError('different globally certified marked-density world or frozen metric')
    receipt=json.loads((p/worlds.path.OUT).read_text())['trials'][1]
    inherited=set(map(int,receipt['tube']['inherited']))
    if len(inherited)!=420:raise ValueError('different intervalwise rolling partition')
    den=int(meta['spatial_denominator'])
    info=dict(finished=False,selected=None,parent=worlds.hash_net(base),chart=worlds.hash_net(chart),comparison=[],physical_volumes=[])
    def save():(o/OUT).write_text(json.dumps(info))
    for key,net,lo in [('chart',chart,F(1)),('period',base,F(2043,2048))]:
        window=full_bound(original,net,lo,F(1))
        info[key+'_full_domain']=window
        print('transferred every material point and every physical time',key,window.get('full_error'),window.get('active_material_tile'),flush=True);save()
    del original
    slots=[k for k in range(6,435) if not np.array_equal(base[k],chart[k])]
    site=max(slots,key=lambda k:np.max(abs(base[k]-chart[k])))
    R=F(*endpoint['D_rational'])/10
    for k in dict.fromkeys([site,0,435]):
        v1,w1,p1=recover(base[k],den);v2,w2,p2=recover(chart[k],den)
        s=rational_scale(k)
        result=separation(v1*s**3,v2,[s*x for x in w1],w2,R)
        row=dict(k=k,period_volume=str(v1*s**3),chart_volume=str(v2),residues=[p1,p2],geometry=result)
        info['physical_volumes'].append(row);save()
        print('exact absolute volume gap and rigid Hausdorff lower bound',k,float(F(result['absolute_volume_difference'])),float(F(result['unmarked_hausdorff_lower'])),flush=True)
    pr=meta['initial_product']
    def frames(shape,shift):
        q=np.unique(np.vstack([worlds.anchor.EARLY,worlds.law.grid(shape,shift)]),axis=0)
        B=worlds.law.Basis(q,*worlds.law.SH,1)
        W=worlds.anchor.anchor.previous.target(q,meta['reference_controls'],int(meta['reference_spatial_denominator']),
            pr[0]/8,pr[1]/pr[2],meta['log_metric'],int(meta['log_metric_denominator']))
        return [W@B.jets(a/den)[:,1:3] for a in base]
    radii=schedule(inherited)
    GA,gb,minimum=geometry(radii)
    f=frames((31,37),.37)
    z=np.zeros((len(NODES),WIDTH));zero=z.copy();n=z.size
    baseline,_,_=evaluate(f,z,1,False)
    constraints=[GA];rhs=list(gb);schedules=[]
    for step in range(4):
        now,A,b=evaluate(f,z,1,True)
        constraints.append(A);rhs.extend(b)
        lim=.004
        bounds=[]
        for k in NODES:
            bounds.append((max(-lim,float(minimum[k])),lim))
            bounds.extend([(0,lim)]*(WIDTH-1))
        opt=linprog(np.r_[np.zeros(n),1.],A_ub=sparse.vstack(constraints),b_ub=rhs,
                    bounds=bounds+[(0.,1.)],method='highs')
        if not opt.success:break
        z=opt.x[:-1].reshape(-1,WIDTH)
        ints=round_and_certify(z,radii,minimum)
        if not any(np.array_equal(ints,earlier) for earlier in schedules):schedules.append(ints)
        else:break
    del f
    fine=frames((71,73),.219)
    initial,_,_=evaluate(fine,zero,2,False)
    info['finite_bernstein_parent']=initial
    best=initial['peak']
    for stage,ints in enumerate(schedules):
        for factor in [F(1),F(1,2)]:
            y=round_and_certify(ints/UNIT*float(factor),radii,minimum)
            if not np.any(y):continue
            stats,_,_=evaluate(fine,y/UNIT,2,False)
            info['comparison'].append(dict(stage=stage,gain=str(factor),result=stats))
            if stats['peak']>=best:continue
            best=stats['peak'];info['selected']=len(info['comparison'])-1
            window=info['period_full_domain']
            if window['certified']:
                alpha=F(2043,2048)**2
                low=1+F(min(0,int(y[:,0].min())),UNIT)/alpha
                high=1+F(max(0,max(int(a[0])+2*sum(map(int,a[1:])) for a in y)),UNIT)/alpha
                info['selected_full_domain_error']=str(max(1-low*F(window['tangent_lower']),high*F(window['tangent_upper'])-1))
            np.savez_compressed(o/PAR,positive_fields=y,unit=UNIT,nodes=NODES,world=info['parent'],
                                choice=info['selected'],directions=DIRECTIONS,clock=meta['clock'])
            save()
    info['finished']=True;save()
    print('retained intervalwise physical ellipsoid',info['selected'],initial, info.get('selected_full_domain_error'),flush=True)

if __name__=='__main__':main()
