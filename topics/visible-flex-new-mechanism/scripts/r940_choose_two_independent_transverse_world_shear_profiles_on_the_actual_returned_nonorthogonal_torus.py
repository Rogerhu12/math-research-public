"""Fit integral, volume-preserving ambient shear movies to the returned registered torus and its frozen tensor."""
from pathlib import Path
import json
import numpy as np
from flint import arb,ctx
from scipy.optimize import linprog
from scipy.sparse import csr_matrix,vstack

import nonorthogonal_spatial_worlds_after_the_certified_affine_torus as prior
import true_two_component_transverse_shear as sh
from signed_directed_quaternion_support import quadratic as signed_quadratic
from selected_actual_potential_ridge_parent_for_the_volume_preserving_shear import ID,ZIP

area=prior.area;parent=prior.parent;reg=prior.reg;fit=prior.fit
DEN=2**25
OUT='both_transverse_world_shear_components_on_the_returned_registered_torus.json'
PAR='the_accepted_transverse_shear_fields_and_their_actual_parent_coordinates.npz'


def main(joint=None,only_inputs=False):
    if only_inputs and joint is None:raise ValueError("an input consumer is required")
    ctx.prec=184;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    read=lambda n:json.loads((p/n).read_text())
    bd=read('bound_complete_physical_parent.json');prev=read(prior.OUT);aff=read(parent.OUT);original=read(parent.parent.OUT)
    if bd['run']!=ID or bd['sha256']!=ZIP or not prev['finished'] or aff['selected'] is None:raise ArithmeticError('different physical parent')
    ep=original['endpoint'];model,view=parent.portable.load(p/parent.cover.PAR);ts=model.ts
    with np.load(p/parent.PAR) as z:
        if str(z['parent'])!=fit.digest(model.K) or str(z['tensor'])!=view['reference_sha']:raise ArithmeticError('different physical controls')
        oldt=z['clock'].copy();atoms=z['atom'].copy();oldC=z['nonnegative_weights'].copy();cden=int(z['denominator']);beta=int(z['square_scale'])
    priorC=None
    if prev['selected'] is not None:
        with np.load(p/prior.PAR) as z:
            if str(z['target'])!=view['reference_sha'] or not np.array_equal(z['base_affine_coefficients'],oldC):
                raise ArithmeticError('different nonlinear parent controls')
            priorC=z['coefficients'].copy();priort=z['knots'].copy();pden=int(z['denominator'])
    coef=lambda C,t,kn:sum(w*C[k] for k,w in parent.interpolate(float(t),kn))
    def mat(t):return np.linalg.cholesky(np.eye(3)*beta/cden+np.einsum('a,aij->ij',coef(oldC,t,oldt)/cden,atoms))
    def field(t,B,ord=2):
        env,P,b,s=model.state(float(t))
        F=reg.rational_jets(B.jets(P),b)@mat(t)
        if priorC is not None:
            # The previous world uses the same six true raw jets at the parent material point.
            F=prior.ridge.jets(F,coef(priorC,t,priort)/pden)
        return F,s
    labels,marks,_=area.endpoints(model,ep);tail=[arb(int(v))/int(model.g['maps']['denominator']) for v in model.g['maps']['centers'][-1]]
    ends=np.array([area.epcheck.transformed(area.epcheck.at(model.K[-1],q,reg.DEN),tail) for q in ep['terminal_chord_labels']],object)
    for k in (0,-1):
        P=np.array([[arb(int(beta))*int(i==j)/cden for j in range(3)] for i in range(3)],object)
        for a,v in enumerate(oldC[k]):
            if v:P+=np.array([[arb(int(round(2*x)))*int(v)/(2*cden) for x in row] for row in atoms[a]],object)
        L=area.directed_cholesky(P);marks[k]=marks[k]@L
        if k==-1:ends=ends@L
        if priorC is not None:
            marks[k]=np.array([prior.ridge.directed_xyz(x,priorC[k],pden) for x in marks[k]],object)
            if k==-1:ends=np.array([prior.ridge.directed_xyz(x,priorC[-1],pden) for x in ends],object)
    Draw=(arb(beta)/cden).sqrt()*arb(ep['raw_diameter']);s0=arb(ep['physical_s0'][1]);sl,su=map(arb,ep['relative_scales'])
    def motion(C,frame):
        x=[np.array([sh.directed_xyz(a,C[k],DEN,frame) for a in marks[k]],object) for k in (0,-1)]
        # The total variation of B along the complete real line bounds its full vector oscillation.
        osc=sum(((arb(int(a))**2+arb(int(b))**2).sqrt() for a,b in C[0].T),arb(0))/(6*DEN)
        D=Draw+osc;sb=[]
        for row,sg in zip(ep['signed'],(1,-1)):
            ids=[labels.index(j) for j in row['labels']]
            A,B,T=signed_quadratic(x[0][ids].tolist(),x[1][ids].tolist(),dict(labels=list(range(len(ids))),weights=row['weights'],sign=sg))
            t=T/B;V=A+B*sl**2-2*T*sl if t<sl else (A+B*su**2-2*T*su if t>su else A-T*T/B)
            sb.append((V.sqrt()/D).lower() if V>0 else arb(0))
        yy=np.array([sh.directed_xyz(z,C[-1],DEN,frame) for z in ends],object);d=yy[1]-yy[0]
        img=(arb(ep['physical_s0'][0])*(sl*(d@d).sqrt()-D)/2).lower()
        return dict(valid=bool(min(sb)>arb(3)/10 and img>0),signed=list(map(str,sb)),image=str(img),initial_upper=str((D*s0).upper()))
    knots=ts[[0,1,2,4,8,20,46,80,125,164,210,265,298,315,327,330,332]]
    times=np.unique(np.r_[view['price_times'],view['geometry_times'],ts,(ts[1:]+ts[:-1])/2,(np.arange(153)+.471)/153])
    q=view['price_material'];W=np.linalg.inv(np.linalg.cholesky(view['held_reference_tensor']))
    pos=np.memmap('shear-parent-positions.bin',dtype='f8',mode='w+',shape=(len(times),len(q),3))
    tang=np.memmap('shear-parent-tangents.bin',dtype='f8',mode='w+',shape=(len(times),len(q),2,3))
    for j,t in enumerate(times):
        env,P,b,s=model.state(float(t));z,J,_=model.material(q,float(t),env)
        F,_=field(t,reg.Basis(z,*reg.SH,2));pos[j]=F[:,0];tang[j]=W@(s*(J@F[:,1:3]))
    nt=len(knots);block=2*sh.N;dim=nt*block;size=2*dim+3
    allq=np.arange(len(q));alld=np.arange(len(times));zero=np.zeros((nt,2,sh.N));zeros=zero.astype(np.int64)
    def scan(C,frame,jj,ii):
        axis=sh.FRAMES[frame][0][0]/sh.FRAMES[frame][1];peak=np.zeros(2);feet=[None,None];cuts={}
        for j in jj:
            t=times[j];T=np.asarray(tang[j])[ii];x=np.asarray(pos[j])[ii];B=sh.values(frame,x,coef(C,t,knots),1)
            Z=T+((T@axis)[:,:,None])*B[:,None,:];G=Z@Z.swapaxes(-1,-2)
            ev,Q=np.linalg.eigh(G);seg=parent.interpolate(t,knots)[0][0]
            for k,sg in [(0,-1),(1,1)]:
                cost=sg*(ev[:,k]-1);i=int(np.argmax(cost));v=float(cost[i]);site=int(ii[i])
                if v>peak[k]:peak[k]=v;feet[k]=[float(t),*q[site]]
                if (seg,k) not in cuts or v>cuts[seg,k][0]:cuts[seg,k]=(v,j,site,k,Q[i,:,k])
        return peak,feet,list(cuts.values())
    geoT=np.unique(np.r_[ts,view['geometry_times'],(np.arange(101)+.371)/101])
    geoQ=fit.unique_rows(np.vstack((fit.points((63,71),.297),view['actual_hotspots'][:,1:3])));gb=reg.Basis(geoQ,*reg.SH,2)
    hg=(25,29);hb=reg.Basis(fit.points(hg),*reg.SH,2);sample=reg.Basis(fit.points((37,41),.23),*reg.SH,2)
    ht=np.unique(np.r_[knots,ts[::15],ts[[164,315,327]]])
    hdata=[];h0=[];ge=[]
    for t in ht:
        F,_=field(t,hb);T=F[:,1:3].reshape(*hg,2,3);x=F[:,0].reshape(*hg,3)
        H=parent.aff.Periods(T);h0.append(parent.parent.coordinates(H.H));hdata.append((T,x,H))
        G,s=field(t,sample);ge.append((G,s))
    def inputs():
        from types import SimpleNamespace
        return SimpleNamespace(model=model, view=view, times=times, q=q, pos=pos, tang=tang, knots=knots, ht=ht,
            hdata=hdata, ge=ge, geoT=geoT, gb=gb, field=field, marks=marks, ends=ends, Draw=Draw, s0=s0, sl=sl, su=su,
            labels=labels, ep=ep, hg=hg, fit=fit, parent=parent, area=area, read=read, output=o, previous=p)
    if only_inputs:return joint(inputs())
    base,feet,cuts=scan(zero,0,alld,allq);best=float(max(base))
    h0=np.asarray(h0);Dold=float(arb(motion(zeros,0)['initial_upper']).upper())
    S=dict(source=prev['world'],prior_nonlinear_selection=prev['selected'],held=view['reference_sha'],baseline=base.tolist(),baseline_sites=feet,
        baseline_marks=motion(zeros,0),time_count=len(times),material_count=len(q),baseline_period_ranges=np.ptp(h0,axis=0).tolist(),trials=[],selected=None,finished=False)
    # The already directed old initial grid supplies a true chord, with no new spatial search.
    tree=ep['diameter_tree'];draw=arb(ep['raw_diameter'])
    chord=(arb(int(tree['sq'])).sqrt()/2**24-2*arb(float(tree['rounding']))).lower()
    if not 0<chord<=draw:raise ArithmeticError('old directed initial chord')
    c=(draw/chord).upper();rho=arb('1.1072979804923')
    w=(2*rho.log()/3).exp();lower=((w-c*c)/(w+c*c)).lower()
    S['all_positive_transfer_layers_with_free_initial_affinity']=dict(raw_chord=str(chord),raw_cap=str(draw),
        cap_to_chord=str(c),marked_ratio_lower=str(rho),joint_error_lower=str(lower))
    print('existing all-knot initial chord and any number of reach-transferred affine layers',
          S['all_positive_transfer_layers_with_free_initial_affinity'],flush=True)
    if joint is not None:return joint(inputs())
    proposals=[]
    def save():
        fit.report(o,OUT,S)
        if proposals:np.savez_compressed(o/'all_actual_tested_shear_coefficients.npz',fields=np.array(proposals),denominator=DEN,knots=knots,frames=np.array([z['frame'] for z in S['trials'] if 'coefficients' in z]))
    save()
    if not S['baseline_marks']['valid']:raise ArithmeticError('lost certified endpoint witness')
    def invariant_floor(frame,jj,ii):
        num,den=sh.FRAMES[frame];a=num[0]/den
        floor=0.;where=None;small=0
        for j in jj:
            T=np.asarray(tang[j])[ii];z=T@a;zz=np.einsum('ni,ni->n',z,z);ok=zz>1.e-24
            small+=int(np.sum(~ok));v=z[:,0,None]*T[:,1]-z[:,1,None]*T[:,0]
            ell=np.ones(len(ii));np.divide(np.einsum('ni,ni->n',v,v),zz,where=ok,out=ell)
            # Discard the potentially inaccurate invariant-line evaluation near a zero height gradient.
            x=np.maximum(abs(ell-1),np.maximum(0.,zz-1));k=int(np.argmax(x))
            if x[k]>floor:floor=float(x[k]);where=[float(times[j]),*q[ii[k]]]
        return dict(frame=frame,floor=floor,site=where,omitted_line_count=small)
    jt=np.unique(np.r_[alld[::13],[z[1] for z in cuts]]);iq=np.unique(np.r_[allq[::11],[z[2] for z in cuts]])
    rough_axes=sorted((invariant_floor(i,jt,iq) for i in range(len(sh.FRAMES))),key=lambda x:x['floor'])
    full_axes=sorted((invariant_floor(x['frame'],alld,allq) for x in rough_axes[:8]),key=lambda x:x['floor'])
    S.update(rough_axis_invariants=rough_axes,full_axis_invariants=full_axes);save()
    for item in full_axes:
        frame=item['frame']
        if item['floor']>=best-1.e-7:continue
        num,dd=sh.FRAMES[frame];a=num[0]/dd;axes=num[1:]/dd;hd=[]
        for T,x,H in hdata:
            av=T@a;bv=T@axes.T;bb=sh.basis(x@a,1)
            dg=np.einsum('...i,...jb->b...ij',av,bv)+np.einsum('...ib,...j->b...ij',bv,av)
            tr=np.einsum('...ij,b...ji->b...',H.inverse,dg)
            dc=.5*tr[...,None,None]*H.C-H.density[...,None,None]*(H.inverse@dg@H.inverse)
            dh=H.D.swapaxes(-1,-2)@dc@H.D
            half=.5*np.trace(np.linalg.inv(H.H)@dh,axis1=-2,axis2=-1)
            eff=np.stack((dh[...,0,0]/H.H[0,0]-half,(dh[...,0,1]-H.H[0,1]*half)/np.sqrt(np.linalg.det(H.H))))
            hd.append(np.einsum('cbij,ijn->cbn',eff,bb)/np.prod(hg))
        probe=np.zeros((2,sh.N));probe[0,3:8]=np.linspace(.1,.5,5);probe[1,9:13]=-.25
        T,x,_=hdata[-1];B=sh.values(frame,x,probe,1);h=2**-16
        dirT=(T@a)[...,None]*B[...,None,:];v=np.array([parent.parent.coordinates(parent.aff.Periods(T+sg*h*dirT).H) for sg in (-1,1)])
        err=float(max(abs((v[1]-v[0])/(2*h)-np.einsum('cbn,bn->c',hd[-1],probe))))
        if err>5e-7:raise ArithmeticError(('actual transverse harmonic response',err))
        for allow in [0.,.0015]:
            trust=.13;rows=[];rhs=[]
            def add(groups,b):
                ids=[];vv=[]
                for start,w in groups:
                    w=np.atleast_1d(w).ravel();nz=np.flatnonzero(w)
                    ids.extend((start+nz).tolist());vv.extend(w[nz].tolist())
                rows.append(csr_matrix((vv,([0]*len(ids),ids)),shape=(1,size)));rhs.append(float(b))
            def parts(t,x,ab=False):
                return [((dim if ab else 0)+k*block,w*x) for k,w in parent.interpolate(float(t),knots)]
            for i in range(dim):
                for sg in (-1,1):add([(i,[sg]),(dim+i,[-1])],0)
            add([(dim,np.ones(block)/6)],allow*float(Draw.lower()))
            for k in (0,1):
                i=int(np.argmax(h0[:,k]));j=int(np.argmin(h0[:,k]));span=h0[i,k]-h0[j,k]
                for l,t in enumerate(ht):
                    add(parts(t,hd[l][k])+parts(ht[j],-hd[j][k])+[(2*dim+1+k,[-1])],h0[j,k]-h0[l,k])
                    add(parts(ht[i],hd[i][k])+parts(t,-hd[l][k])+[(2*dim+1+k,[-1])],h0[l,k]-h0[i,k])
            r=Dold*(1+allow)/10
            for t,(F,s) in zip(ht,ge):
                for c,v in sh.geometry(frame,F,r/s):add(parts(t,c),v)
            roughids=np.unique(np.r_[allq[::9],[z[2] for z in cuts]])
            roughdates=np.unique(np.r_[alld[::6],[z[1] for z in cuts]])
            active=cuts
            for stage in range(3):
                for _,j,i,k,e in active:
                    t=times[j];d=e@tang[j,i];B=sh.basis(pos[j,i]@a,1);v=d@a
                    grad=2*v*(axes@d)[:,None]*B[None,:];sg=2*k-1
                    # Jensen and |coefficient|<=trust bound each component's squared derivative.
                    extra=parts(t,(v*v*trust)*np.broadcast_to(B,(2,sh.N)),True) if k else []
                    add(parts(t,sg*grad)+extra+[(2*dim,[-1])],sg*(1-d@d))
                obj=np.r_[np.zeros(2*dim),1,.07,.07];bounds=[(-trust,trust)]*dim+[(0,trust)]*dim+[(0,1),(0,1),(0,1)]
                sol=linprog(obj,A_ub=vstack(rows),b_ub=rhs,bounds=bounds,method='highs')
                if not sol.success:S['trials'].append(dict(frame=frame,allow=allow,solver=sol.message));save();break
                C=np.rint(DEN*sol.x[:dim].reshape(nt,2,sh.N)).astype(np.int64)
                if allow==0 and np.any(C[0]):raise ArithmeticError('unexpected initial shear')
                p0,_,active=scan(C/DEN,frame,roughdates,roughids)
                rr=dict(frame=frame,allow=allow,stage=stage,coefficients=len(proposals),rough=p0.tolist(),energy_derivative_error=err,
                        predicted=sol.x[-3:].tolist());S['trials'].append(rr);proposals.append(C.copy());save()
                if max(p0)>=best-1e-7:continue
                rr['marks']=motion(C,frame);save()
                if not rr['marks']['valid']:continue
                pp,fs,newcuts=scan(C/DEN,frame,alld,allq);rr.update(held=pp.tolist(),sites=fs);save()
                if max(pp)>=best-1e-7:active+=newcuts;continue
                radius=float(arb(rr['marks']['initial_upper']).upper())/10;prices=np.zeros(3);count=0
                for t in geoT:
                    F,s=field(t,gb);F=sh.jets(frame,F,coef(C/DEN,t,knots))
                    prices=np.maximum(prices,area.contact_price(s*F,radius));count+=1
                    if max(prices)>=1:break
                rr.update(geometry=prices.tolist(),geometry_times=count);save()
                if count!=len(geoT) or max(prices)>=1:continue
                hs=[]
                for t,(T,x,H) in zip(ht,hdata):
                    B=sh.values(frame,x,coef(C/DEN,t,knots),1)
                    hs.append(parent.parent.coordinates(parent.aff.Periods(T+(T@a)[...,None]*B[...,None,:]).H))
                rr['actual_period_ranges']=np.ptp(hs,axis=0).tolist()
                best=float(max(pp));S['selected']=len(S['trials'])-1
                np.savez_compressed(o/PAR,frame=frame,knots=knots,denominator=DEN,coefficients=C,parent=prev['world'],ridge=prev['selected'] if prev['selected'] is not None else -1,target=view['reference_sha'])
                save()
            if S['selected'] is not None:break
        if S['selected'] is not None:break
    S['finished']=True;save();print('actual two-component transverse shear on the returned physical torus',S,flush=True)


if __name__=='__main__':main()
