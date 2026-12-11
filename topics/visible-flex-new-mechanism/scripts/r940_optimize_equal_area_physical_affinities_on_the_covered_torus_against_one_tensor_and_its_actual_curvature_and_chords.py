"""Use area-normalized post-affinities, a shared initial scale and material, curvature and chord constraints."""
import json
from pathlib import Path

import numpy as np
from flint import arb,ctx
from scipy.optimize import linprog
from scipy.sparse import csr_matrix,vstack
from scipy.spatial import cKDTree

import genuine_all_knot_world_after_a_continuously_certified_affine_change as positive
import endpoint_conformal_proof as epcheck

reg=positive.portable.saved.reg
fit=positive.fit
DEN=positive.DEN;I=np.eye(3)
OUT='three_grams_periods_and_contact_response_of_equal_area_affine_images_of_the_covered_torus.json'
PAR='exact_spatial_affinities_of_the_accepted_area_normalized_torus_world.npz'


def directed_cholesky(P):
    A=np.array([[arb(0) for _ in range(3)] for _ in range(3)],object)
    for i in range(3):
        for j in range(i+1):
            d=P[i,j]-sum((A[i,k]*A[j,k] for k in range(j)),arb(0))
            A[i,j]=d.sqrt() if i==j else d/A[j,j]
    return A


def endpoints(movie,ep):
    chart=movie.g['chart'];C=movie.g['c'];mp=movie.g['maps']
    labels=sorted(set(sum(([int(i) for i in row['labels']] for row in ep['signed']),[])))
    if not set(labels).issubset(movie.g['locks'].labels):raise ArithmeticError('unprotected terminal mark')
    pts=epcheck.points((25,29));X=[]
    for k in (0,-1):
        mats=[y[k] for y in chart['layers']]+[C['chart'][0][k]]
        den=[int(chart['denominator'])]*len(chart['layers'])+[int(C['chart_denominator'])]
        b=[arb(int(v))/int(mp['denominator']) for v in mp['centers'][k]]
        X.append([epcheck.transformed(epcheck.mapped_endpoint(movie.K[k],pts[i],mats,den,movie.g['f']['registered_shift'][k]),b) for i in labels])
    labs=ep['terminal_chord_labels']
    d=np.array(epcheck.transformed(epcheck.at(movie.K[-1],labs[0],reg.DEN),b),object)-np.array(
        epcheck.transformed(epcheck.at(movie.K[-1],labs[1],reg.DEN),b),object)
    return labels,np.asarray(X,object),d


def motion(ticks,beta,ep,marks):
    # All dictionary deltas have denominator 16 and strictly positive absolute eigenvalues after adding I.
    labels,X,d=marks;s=np.asarray(ticks,dtype=np.int64)
    P=np.array([[arb(int(v))/(16*DEN) for v in row] for row in np.einsum('a,aij->ij',s,DI)+16*DEN*np.eye(3,dtype=np.int64)],object)
    L=directed_cholesky(P);delta=P-np.array(np.eye(3,dtype=np.int64),object)
    rad=sum((a*a for a in delta.flat),arb(0)).sqrt().upper()
    lo=1-rad;hi=1+rad
    if not lo>0:return dict(valid=False)
    D=arb(ep['raw_diameter']);sl,su=map(arb,ep['relative_scales'])
    # For every tangent plane the area multiplier lies between these two eigenvalue bounds.
    low=(sl/hi.sqrt()).lower();up=(su/lo.sqrt()).upper()
    signs=[]
    for row,sg in zip(ep['signed'],(1,-1)):
        ii=[labels.index(j) for j in row['labels']]
        A,B,T=epcheck.quadratic(X[0,ii].tolist(),(X[1,ii]@L).tolist(),
            dict(labels=list(range(len(ii))),sign=sg,weights=row['weights']))
        rat=T/B
        if rat<low:V=A+B*low**2-2*T*low
        elif rat>up:V=A+B*up**2-2*T*up
        else:V=A-T*T/B
        signs.append((V.sqrt()/D).lower() if V>0 else arb(0))
    chord=d@L
    image=(beta.sqrt()*arb(ep['physical_s0'][0])*(low*(chord@chord).sqrt()-D)/2).lower()
    return dict(valid=bool(min(signs)>arb(3)/10 and image>0),signed=list(map(str,signs)),image=str(image),
                initial_upper=str((beta.sqrt()*arb(ep['initial_physical_diameter'])).upper()),
                terminal_area_upper=str(hi),terminal_area_lower=str(lo))


def area_rows(T):
    n=np.cross(T[:,0],T[:,1]);j=np.linalg.norm(n,axis=1);n/=j[:,None];w=j/j.sum()
    x=np.einsum('ni,aij,nj->na',n,COFACTOR,n)
    lower=w@np.sqrt(x)
    norm=I-np.einsum('n,ni,nj->ij',w,n,n)
    upper=.5*np.einsum('ij,aji->a',norm,I+DELTA)
    return lower-1,upper-1,n,w


def theta(M,n,w):
    co=np.linalg.det(M)*np.linalg.inv(M)
    return float(w@np.sqrt(np.einsum('ni,ij,nj->n',n,co,n)))


def contact_rows(F,r):
    U=F[:,1:3];X=F[:,0];N=np.cross(U[:,0],U[:,1]);N/=np.linalg.norm(N,axis=1)[:,None]
    W=np.linalg.inv(np.linalg.cholesky(U@U.swapaxes(1,2)))
    B=np.einsum('nac,nc->na',F[:,[3,4,4,5]],N).reshape(-1,2,2)
    a,z=np.linalg.eigh(W@B@W.swapaxes(1,2));parts=[]
    for k in range(2):
        idx=np.argsort(abs(a[:,k]))[-15:]
        v=np.einsum('ni,nij->nj',z[idx,:,k],W[idx]@U[idx])
        parts.extend(zip(r*abs(a[idx,k]),v,N[idx]))
    tree=cKDTree(X)
    for sign in (-1.,1.):
        cc=[];ww=[];nn=[]
        for mul in (1.,1.04,1.25):
            ids=tree.query(X+sign*mul*r*N,k=3)[1]
            v=X[ids]-X[:,None,:];sq=np.einsum('nsi,nsi->ns',v,v)
            good=sq>1.e-16
            c=np.divide(2*r*sign*np.einsum('nsi,ni->ns',v,N),sq,where=good,out=np.zeros_like(sq))
            q,j=np.unravel_index(np.argsort(c.ravel())[-15:],c.shape)
            cc.extend(c[q,j]);ww.extend(v[q,j]/np.sqrt(sq[q,j])[:,None]);nn.extend(N[q])
        parts.extend(zip(cc,ww,nn))
    return parts


def contact_price(F,r):
    X=F[:,0];T=F[:,1:3];N=np.cross(T[:,0],T[:,1]);N/=np.linalg.norm(N,axis=1)[:,None]
    W=np.linalg.inv(np.linalg.cholesky(T@T.swapaxes(1,2)))
    B=np.einsum('nic,nc->ni',F[:,[3,4,4,5]],N).reshape(-1,2,2)
    peak=float(np.max(abs(np.linalg.eigvalsh(W@B@W.swapaxes(1,2))))*r)
    tree=cKDTree(X);out=[]
    for s in (-1.,1.):
        idx=tree.query(X+s*r*N,k=2)[1]
        d=X[idx]-X[:,None,:];dd=np.einsum('nsi,nsi->ns',d,d)
        other=idx!=np.arange(len(X))[:,None]
        if np.any(other & (dd==0)):return np.full(3,np.inf)
        z=np.divide(2*r*s*np.einsum('nsi,ni->ns',d,N),dd,where=other & (dd>0),out=np.zeros_like(dd))
        out.append(float(z.max()))
    return np.array([peak,*out])


# Each rank-one projector from positive.atoms has entries in halves.
# Use trace-free increments. Area normalization identifies all positive scalar multiples of P.
DIRECTIONS=positive.atoms()[:9]-I
DI=np.rint(16*np.concatenate(((3*DIRECTIONS-I)/8,-(3*DIRECTIONS-I)/8))).astype(np.int64)
DELTA=DI/16
COFACTOR=np.linalg.det(I+DELTA)[:,None,None]*np.linalg.inv(I+DELTA)


def main():
    from selected_positive_affinity_parent_for_an_equal_area_torus import ID,ZIP
    ctx.prec=185;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    read=lambda n:json.loads((p/n).read_text())
    binding=read('bound_complete_physical_parent.json');previous=read(positive.OUT)
    formal=read(positive.cover.OUT)
    if binding['run']!=ID or binding['sha256']!=ZIP or not previous['finished'] or not formal['all_332_proved']:
        raise ArithmeticError('different positive-affinity parent')
    original,view=positive.portable.load(p/positive.cover.PAR)
    cross=read('combined_early_and_terminal_strain_fields_on_the_two_actual_accepted_closed_physical_tori.json')
    if cross['selected'] is None or fit.digest(original.K)!=cross['world'] or previous['world']!=cross['world']:
        raise ArithmeticError('different previously covered world')
    with np.load(p/'the_attained_complete_spatial_torus_and_registered_control_fields_after_two_worlds_are_combined.npz') as z:
        Y=z['raw_world'].copy()
        if str(z['source'])!=cross['world'] or fit.digest(Y)!=cross['changed'] or not np.array_equal(z['material'],original.layers[-1]):
            raise ArithmeticError('different accepted two-world physical controls')
    model=positive.portable.saved.Movie(Y,original.ts,original.g,original.layers);ts=model.ts;q=view['price_material']
    proof=cross['endpoint']
    base=dict(world=cross['changed'],initial_diameter=proof['initial_physical_diameter'],signed=[e['lower'] for e in proof['signed']])
    marks=endpoints(model,proof)
    zero=np.zeros(len(DI),np.int64);test=motion(zero,arb(1),proof,marks)
    if not test['valid'] or max(abs(float(arb(a)-arb(b))) for a,b in zip(test['signed'],base['signed']))>2.e-7:
        raise ArithmeticError(('identity endpoint normalization',test,base['signed']))
    # Native fixed-target sample. Only the original initial diameter enters every radius.
    b0=1.
    if previous['selected'] is not None:
        b0=previous['iterations'][previous['selected']]['initial_square']
    fields=np.array([0,1,2,3,5,9,16,35,70,107,140,164,210,257,291,307,315,321,327,330,332])
    knots=ts[fields];n=len(knots);na=len(DI);nv=na*n+2
    L=np.linalg.inv(np.linalg.cholesky(view['held_reference_tensor']))
    held=np.unique(np.r_[view['price_times'],view['geometry_times'],ts,(ts[:-1]+ts[1:])/2,(np.arange(119)+.316)/119])
    rights=np.array([np.argmin(abs(held-t)) for t in knots]);geo_times=np.unique(np.r_[rights,np.arange(0,len(held),max(1,len(held)//91))])
    area=reg.Basis(fit.points((97,109),.437),*reg.SH,1)
    sdir=fit.unique_rows(np.vstack((fit.points((33,39),.327),view['actual_hotspots'][:,1:3])))
    hq=(27,31);hb=reg.Basis(fit.points(hq),*reg.SH,1)
    raw=np.memmap('quarter-reference-grams.bin',mode='w+',dtype=np.float64,shape=(len(held),len(q),2,3))
    az=np.memmap('area-normals.bin',mode='w+',dtype=np.float64,shape=(len(held),97*109,4))
    lower=[];upper=[];hr=[];hD=[];Ht=[];contact={};geo_idx=set(map(int,geo_times))
    for j,t in enumerate(held):
        st=model.state(float(t));c,P,b,scale=st;raw[j]=L@model.jets(float(t),q,st,1)
        Z=reg.rational_jets(area.jets(P),b)[:,1:3];m,M,N,w=area_rows(Z)
        lower.append(m);upper.append(M);az[j,:,:3]=N;az[j,:,3]=w
        if j in geo_idx:
            h=reg.rational_jets(hb.jets(P),b)[:,1:3].reshape(*hq,2,3)
            hh,dh=positive.marked_jet(h,DELTA)
            Ht.append(h);hr.append(hh);hD.append(dh)
            F=scale*reg.rational_jets(reg.Basis(sdir,*reg.SH,2).jets(P),b)
            contact[j]=contact_rows(F,float(arb(base['initial_diameter']))/10)
    lower=np.array(lower);upper=np.array(upper);hr=np.array(hr);hD=np.array(hD)
    S=dict(world=base['world'],target=view['reference_sha'],times=len(held),sites=len(q),
           contact_stations=len(geo_idx),initial_family=previous['selected'],baseline_endpoint=test,steps=[],selected=None,finished=False)
    proposal_rows=[]
    def checkpoint():
        if proposal_rows:
            np.savez_compressed(o/'all_area_normalized_affine_proposals_with_their_physical_coefficients.npz',
                scales=[x[0] for x in proposal_rows],weights=np.array([x[1] for x in proposal_rows]),
                knots=knots,denominator=DEN,dictionary=DI,world=base['world'])
    save=lambda:fit.report(o,OUT,S)
    save()
    def vals(C,beta,with_directions):
        worst=np.zeros(2);peaks=np.zeros((2,3));cuts={};matrices=[];areas=[]
        for j,t in enumerate(held):
            weights=positive.interpolate(float(t),knots)
            d=sum(w*C[i] for i,w in weights);P=I+np.einsum('a,aij->ij',d,DELTA)
            a=theta(P,az[j,:,:3].astype(float),az[j,:,3].astype(float))
            T=np.asarray(raw[j]);V,E=np.linalg.eigh((beta/a)*(T@P@T.swapaxes(1,2)))
            for k,sg in enumerate((-1.,1.)):
                i=int(np.argmax(sg*(V[:,k]-1)));value=float(sg*(V[i,k]-1))
                if value>worst[k]:worst[k]=value;peaks[k]=[t,*q[i]]
                group=(weights[0][0],k)
                if with_directions and (group not in cuts or value>cuts[group][0]):cuts[group]=(value,j,i,E[i,:,k],sg)
            matrices.append(P);areas.append(a)
        return worst,peaks,np.array(matrices),np.array(areas),list(cuts.values())
    def fit_once(beta,want,stages):
        rows=[];rhs=[]
        def newrow(j,d,cs,chs,r):
            v=np.zeros(nv);v[-2]=cs;v[-1]=chs
            for k,w in positive.interpolate(float(held[j]),knots):v[k*na:(k+1)*na]+=w*d
            rows.append(csr_matrix(v[None]));rhs.append(float(r))
        for k,j in enumerate(rights):
            newrow(j,np.ones(na),0.,0.,0 if k==0 else 1.)
        for a,j in enumerate(geo_times):
            for h in range(2):
                for sign in (-1.,1.):newrow(j,sign*hD[a,h],0.,-1.,-sign*(hr[a,h]-hr[0,h]))
            for c,v,n0 in contact[int(j)]:
                d=.5*c*(upper[j]+np.einsum('i,aij,j->a',n0,DELTA,n0))-np.einsum('i,aij,j->a',v,DELTA,v)
                newrow(j,d,0.,0.,1.-c)
        best=[]
        for stage in range(3):
            for _,j,i,v,s in stages:
                u=v@raw[j,i];d=beta*np.einsum('i,aij,j->a',u,DELTA,u)
                if s>0:newrow(j,d-(1+want)*lower[j],-1.,0.,1+want-beta*(u@u))
                else:newrow(j,(1-want)*upper[j]-d,-1.,0.,beta*(u@u)-(1-want))
            c=np.zeros(nv);c[-2]=1.;c[-1]=.075
            sol=linprog(c,A_ub=vstack(rows),b_ub=rhs,bounds=[(0.,1.)]*(nv-2)+[(-.15,.9),(0.,1.)],method='highs')
            if not sol.success:
                S['steps'].append(dict(beta=beta,stage=stage,model_status=sol.message));save();return best
            ticks=np.maximum(0,np.floor(sol.x[:-2].reshape(n,na)*DEN)).astype(np.int64)
            if ticks[0].any() or ticks.sum(axis=1).max()>DEN:raise ArithmeticError('dictionary convexity')
            ww,sites,ms,areas,stages=vals(ticks/DEN,beta,True)
            endpoints_true=motion(ticks[-1],arb(beta),proof,marks)
            h=np.array([positive.parent.coordinates(positive.aff.Periods(T@positive.root(ms[j])).H) for T,j in zip(Ht,geo_times)])
            rec=dict(beta=beta,want=want,stage=stage,true_sides=ww.tolist(),sites=sites.tolist(),marks=endpoints_true,
                     periods=np.ptp(h,axis=0).tolist(),quality=float(sol.x[-2]),focal_and_balls=None)
            rec['proposal_index']=len(proposal_rows);proposal_rows.append((beta,ticks.copy()));checkpoint()
            S['steps'].append(rec);save()
            if endpoints_true['valid'] and max(ww)<S['starting_on_fixed_target']-1.e-7:
                best.append((float(max(ww)),len(S['steps'])-1,ticks,ms,areas,beta))
        return best
    C=np.zeros((n,na));initial,sites,_,_,dirs=vals(C,1.,True)
    S['starting_on_fixed_target']=float(max(initial));S['starting_sides']=initial.tolist();S['starting_sites']=sites.tolist();save()
    choices=[]
    betas=sorted(set((1.,b0,float(np.clip(2/(2+initial[1]-initial[0]),.84,1.08)))))
    for beta in betas:
        best=fit_once(beta,max(.15,S['starting_on_fixed_target']-.022),dirs)
        choices.extend(best)
    # Actual transformed world six-jets, fresh spatial stations, both signs at every foot.
    xyz=fit.unique_rows(np.vstack((model.g['BG'].x,fit.points((47,53),.719),fit.points((61,67),.435))))
    qgeo=reg.Basis(xyz,*reg.SH,2);rg=float(arb(base['initial_diameter']))/10
    geometry=np.unique(np.r_[view['geometry_times'],knots,(knots[:-1]+knots[1:])/2])
    def validate(i,ticks,beta):
        check=np.zeros(3);num=0
        for t in geometry:
            st=model.state(float(t));c,P,b,scale=st
            rawT=reg.rational_jets(area.jets(P),b)[:,1:3]
            d=sum(w*ticks[k]/DEN for k,w in positive.interpolate(float(t),knots))
            M=I+np.einsum('a,aij->ij',d,DELTA);_,_,norm,wt=area_rows(rawT)
            ratio=theta(M,norm,wt)
            F=scale*reg.rational_jets(qgeo.jets(P),b)@positive.root(M)/np.sqrt(ratio)
            check=np.maximum(check,contact_price(F,rg));num+=1
            if max(check)>=1.:break
        S['steps'][i].update(focal_and_balls=check.tolist(),geometry_times=num,geometry_sites=len(xyz));save()
        if max(check)<1. and num==len(geometry):
            S['selected']=i
            np.savez_compressed(o/PAR,source=base['world'],knots=knots,coefficients=ticks,denominator=DEN,
                atom_deltas_times_sixteen=DI,initial_squared_scale=beta,target=view['reference_sha'])
            return True
        return False
    unique=[];seen=set()
    for choice in sorted(choices,key=lambda e:e[0]):
        stamp=(choice[-1],choice[2].tobytes())
        if stamp not in seen:unique.append(choice);seen.add(stamp)
    for _,i,ticks,_,_,beta in unique:
        if validate(i,ticks,beta):break
    if S['selected'] is None:
        for _,source,ticks,_,_,beta in unique[:3]:
            for den in (2,4,8,16):
                z=ticks//den;bnew=1+(beta-1)/den
                vv,sites,_,_,_=vals(z/DEN,bnew,False)
                mark=motion(z[-1],arb(bnew),proof,marks)
                rec=dict(source_step=source,divisor=den,beta=bnew,true_sides=vv.tolist(),sites=sites.tolist(),
                         marks=mark,proposal_index=len(proposal_rows),focal_and_balls=None)
                proposal_rows.append((bnew,z.copy()));checkpoint();S['steps'].append(rec);save()
                if mark['valid'] and max(vv)<S['starting_on_fixed_target']-1.e-7 and validate(len(S['steps'])-1,z,bnew):break
            if S['selected'] is not None:break
    if S['selected'] is not None:
        c=S['steps'][S['selected']];beta,ticks=proposal_rows[c['proposal_index']]
        sh=(39,43);hgrid=reg.Basis(fit.points(sh),*reg.SH,1);spans=[[],[]]
        for t in ts:
            _,P,b,scale=model.state(float(t));T=reg.rational_jets(hgrid.jets(P),b)[:,1:3].reshape(*sh,2,3)
            M=I+np.einsum('a,aij->ij',sum(w*ticks[k]/DEN for k,w in positive.interpolate(float(t),knots)),DELTA)
            for a,J in enumerate((I,positive.root(M))):spans[a].append(positive.parent.coordinates(positive.aff.Periods(T@J).H))
        c['independent_all_knot_period_ranges']=[np.ptp(z,axis=0).tolist() for z in spans]
    S['finished']=True;save()
    print('equal-area world affinities with the same actual target and all waist marks',S,flush=True)


if __name__=='__main__':main()
