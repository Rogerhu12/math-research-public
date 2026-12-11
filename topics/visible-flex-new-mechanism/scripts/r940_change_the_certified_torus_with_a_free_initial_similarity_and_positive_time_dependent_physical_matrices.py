"""Apply continuously interpolated positive world matrices and release the common initial scale on a certified all-knot torus."""
import json
from pathlib import Path

import numpy as np
from flint import arb, ctx
from scipy.optimize import linprog
from scipy.sparse import csr_matrix

import portable_registered_integer_world as portable
import affine_conformal_rows as aff
import both_marked_rows_on_all_whole_knots as parent
import true_remaining_three_intervals_of_the_all_knot_torus as cover
from selected_covered_all_knot_torus_before_world_affinities import ID, ZIP

fit = parent.fit
DEN = 2**27
OUT = 'positive_post_affine_world_fields_on_the_verified_all_knot_torus.json'
PAR = 'exact_nonnegative_world_matrix_coefficients_and_the_shared_initial_scale.npz'
I = np.eye(3)


def atoms():
    lines = [*np.eye(3)]
    for i in range(3):
        for j in range(i):
            for sign in (-1, 1):
                lines.append(I[i] + sign * I[j])
    projections = [np.outer(v, v) / (v @ v) for v in lines]
    return np.array([I + p for p in projections] + [2*I - p for p in projections])


def interpolate(t, knots):
    k = int(np.clip(np.searchsorted(knots, t, side='right') - 1, 0, len(knots)-2))
    w = float((t-knots[k]) / (knots[k+1]-knots[k]))
    return [(k, 1-w), (k+1, w)]


def root(M):
    values, vectors = np.linalg.eigh(M)
    return (vectors * np.sqrt(values)) @ vectors.T


def marked_jet(T, atom):
    H = aff.Periods(T)
    G = np.einsum('...ik,akl,...jl->a...ij', T, atom, T)
    tr = np.einsum('...ij,a...ji->a...', H.inverse, G)
    dC = .5 * tr[...,None,None] * H.C - H.density[...,None,None]*(H.inverse @ G @ H.inverse)
    dH = (H.D.swapaxes(-1,-2) @ dC @ H.D).mean((1,2))
    half = .5*np.trace(np.linalg.inv(H.H) @ dH, axis1=-2, axis2=-1)
    deriv = np.stack((dH[:,0,0]/H.H[0,0]-half,
                      (dH[:,0,1]-H.H[0,1]*half)/np.sqrt(np.linalg.det(H.H))))
    return parent.coordinates(H.H), deriv


def signed_bound(proof, cover_result, model, b_ticks, end_ticks):
    # The stored motion lower bounds used the very same directed raw diameter D.
    # A post-affine expansion preserves the strict original terminal chord.
    b = arb(int(b_ticks))/DEN
    x = arb(int(np.sum(end_ticks)))/DEN
    ep = proof['endpoint']
    m = arb(int(np.max(abs(model.K[-1]))))*arb(3).sqrt()/portable.saved.reg.DEN
    pole = model.g['maps']['centers'][-1]
    bn = arb(sum(int(v)**2 for v in pole)).sqrt()/int(model.g['maps']['denominator'])
    if not 1-m*bn>0:
        if x>0:return dict(valid=False,reason='terminal cage crosses the pole')
        loss = arb(0)
    else:
        rel = arb(ep['relative_scales'][1])
        loss = ((1+2*x/b).sqrt()-1)*rel*m/((1-m*bn)*arb(ep['raw_diameter']))
    signs = [(arb(z)-loss).lower() for z in cover_result['signed']]
    return dict(initial_upper=str((b.sqrt()*arb(cover_result['initial_diameter'])).upper()),
                signed=list(map(str,signs)),image=str((b.sqrt()*arb(cover_result['image'])).lower()),
                normalized_marked_loss=str(loss.upper()),valid=bool(min(signs)>arb(3)/10))


def main():
    ctx.prec = 188
    p=Path('previous');out=Path('world');out.mkdir(exist_ok=True)
    load=lambda k:json.loads((p/k).read_text())
    binding=load('bound_complete_physical_parent.json')
    strict=load(cover.OUT);proof=load(parent.OUT)
    if binding['run']!=ID or binding['sha256']!=ZIP or not strict['all_332_proved']:
        raise ArithmeticError('missing proof of the true all-time tube')
    model,view=portable.load(p/cover.PAR)
    if strict['world']!=proof['world'] or fit.digest(model.K)!=strict['world']:
        raise ArithmeticError('different physical world')
    ts=model.ts
    knots=np.unique(np.r_[ts[[0,1,2,3,4,7,12,19,37,59,81,109,140,164,193,219,245,270,294,307,315,321,327,330,332]],
                          view['actual_hotspots'][:8,0]])
    extra=np.unique(np.r_[view['actual_hotspots'][:,0],(np.arange(172)+.483)/172])
    times=np.unique(np.r_[ts,(ts[1:]+ts[:-1])/2,view['price_times'],view['geometry_times'],extra,knots])
    q=view['price_material'];white=np.linalg.inv(np.linalg.cholesky(view['held_reference_tensor']))
    atom=atoms();na=len(atom);nv=1+na*len(knots)+2
    eps=nv-2;hvar=nv-1
    S=dict(world=strict['world'],target=view['reference_sha'],times=len(times),sites=len(q),time_nodes=knots.tolist(),
           inherited_signed=strict['signed'],iterations=[],selected=None,finished=False)
    def save():fit.report(out,OUT,S)
    save()
    tsx=[interpolate(t,knots) for t in times]
    sheet=np.memmap('whole-actual-tangents.bin',dtype=np.float64,mode='w+',shape=(len(times),len(q),2,3))
    for j,t in enumerate(times):
        st=model.state(float(t))
        sheet[j]=white @ model.jets(float(t),q,st,1)
    hq=(31,35);hqmat=fit.points(hq)
    ht=np.unique(np.r_[knots,ts[[0,164,315,327,332]],ts[::9]])
    Hbase=[];HJ=[];HT=[]
    for t in ht:
        T=model.jets(float(t),hqmat,model.state(float(t)),1).reshape(*hq,2,3)
        h,J=marked_jet(T,atom);Hbase.append(h);HJ.append(J);HT.append(T)
    Hbase=np.asarray(Hbase);HJ=np.asarray(HJ)
    diff=2**-15
    T=HT[-1];htest=[]
    for k in (0,7,13):
        a,b=[parent.coordinates(aff.Periods(T@root(I+s*diff*atom[k])).H) for s in (1,-1)]
        htest.append(float(np.max(abs((a-b)/(2*diff)-HJ[-1,:,k]))))
    if max(htest)>2.e-7:raise ArithmeticError(('post-affine period response',htest))
    S['period_derivative_errors']=htest
    rr=[];bb=[]
    def put(v,rhs):rr.append(csr_matrix(v[None]));bb.append(float(rhs))
    def block(vec,k,x,w):
        start=1+k*na;vec[start:start+na]+=w*x
    terminal_limit=0.
    for x in (0.,.0005,.001,.002,.003,.004,.005,.0075,.01,.015,.02):
        ticks=np.zeros(na,np.int64);ticks[0]=round(DEN*x)
        if signed_bound(proof,strict,model,round(.78*DEN),ticks)['valid']:
            terminal_limit=x
    for k in range(len(knots)):
        v=np.zeros(nv);block(v,k,np.ones(na),1)
        put(v,0 if k==0 else (terminal_limit if k==len(knots)-1 else .24))
    for t,h,J in zip(ht,Hbase-Hbase[0],HJ):
        for a in range(2):
            for s in (-1.,1.):
                row=np.zeros(nv);row[hvar]=-1.
                for k,w in interpolate(float(t),knots):block(row,k,J[a],s*w)
                put(row,-s*h[a])
    def price(ctrl, make_rows):
        b=ctrl[0];C=ctrl[1:eps].reshape(-1,na)
        M=b*I+np.einsum('ka,aij->kij',C,atom)
        peak=np.zeros(2);loc=np.zeros((2,3));groups={}
        for j,(t,weights) in enumerate(zip(times,tsx)):
            P=sum(w*M[k] for k,w in weights)
            T=np.asarray(sheet[j]);G=(T@P)@T.swapaxes(-1,-2)
            val,vec=np.linalg.eigh(G)
            idx=[int(np.argmin(val[:,0])),int(np.argmax(val[:,1]))]
            for a,s in enumerate((-1.,1.)):
                i=idx[a];cost=s*(val[i,a]-1)
                if cost>peak[a]:peak[a]=cost;loc[a]=[t,*q[i]]
                group=(weights[0][0],a)
                if make_rows and (group not in groups or cost>groups[group][0]):
                    groups[group]=(cost,j,i,vec[i,:,a],s)
        for cost,j,i,v,s in groups.values():
            u=v @ sheet[j,i];vrow=np.zeros(nv);vrow[0]=s*(u@u);vrow[eps]=-1
            coef=s*np.einsum('i,aij,j->a',u,atom,u)
            for k,w in tsx[j]:block(vrow,k,coef,w)
            put(vrow,s)
        return peak,loc,M
    from scipy.sparse import vstack
    base=np.zeros(nv);base[0]=1.
    pv,loc,_=price(base,True);S.update(baseline=pv.tolist(),baseline_sites=loc.tolist(),
        baseline_period_spans=np.ptp(Hbase,axis=0).tolist(),terminal_weight_budget=terminal_limit)
    best=max(pv);save()
    for iteration in range(5):
        for hw in (.025,.16):
            cost=np.zeros(nv);cost[eps]=1.;cost[hvar]=hw
            ans=linprog(cost,A_ub=vstack(rr),b_ub=bb,bounds=[(.78,1.08)]+[(0.,.24)]*(eps-1)+[(0.,1.),(0.,2.)],method='highs')
            if not ans.success:raise ArithmeticError(ans.message)
            ticks=np.rint(ans.x[:eps]*DEN).astype(np.int64)
            x=np.r_[ticks/DEN,0.,0.];C=ticks[1:].reshape(-1,na)
            if (C<0).any() or C[0].any():raise ArithmeticError('invalid nonnegative dyadic mixture')
            y,where,M=price(x,True)
            marks=signed_bound(proof,strict,model,int(ticks[0]),C[-1])
            h=np.array([parent.coordinates(aff.Periods(T@root(sum(w*M[k] for k,w in interpolate(float(t),knots)))).H)
                        for t,T in zip(ht,HT)])
            rec=dict(iteration=iteration,harmonic_weight=hw,model_spectral=ans.x[eps],true_sides=y.tolist(),
                     sites=where.tolist(),initial_square=int(ticks[0])/DEN,marked_spans=np.ptp(h,axis=0).tolist(),
                     marked_initial_peaks=np.max(abs(h-h[0]),axis=0).tolist(),bounds=marks)
            S['iterations'].append(rec);save()
            if max(y)<best-1.e-8 and marks['valid']:
                best=float(max(y));S['selected']=len(S['iterations'])-1
                np.savez_compressed(out/PAR,parent=strict['world'],clock=knots,square_scale=ticks[0],
                    nonnegative_weights=C,atom=atom,denominator=DEN,tensor=str(view['reference_sha']))
                save()
    S['finished']=True;save()
    print('genuine all-time thickness-preserving post-affinities of the changed all-knot world',S,flush=True)


if __name__=='__main__':main()
