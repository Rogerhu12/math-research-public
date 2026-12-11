"""Move the proved second torus directly in the registered material, against its fixed induced initial metric."""
import inspect
import json
from pathlib import Path

import numpy as np
from flint import arb,ctx
from scipy.optimize import linprog

import finite_physical_knot_graph as knots
import selected_embedded_reference as reg
import physical_fourier_bend_fields as fourier
from affine_conformal_rows import Periods
from selected_closed_second_world import ID,ZIP

fit=knots.fit
OUT='complete_three_component_world_corrections_on_the_proved_second_torus_against_its_actual_initial_metric.json'
PAR='spatial_fourier_xyz_coefficients_of_the_proved_torus_with_fixed_initial_metric_and_a_changed_terminal_image.npz'
WORLD='6066425ec406d16f26eb038b8a27889c66fe72b4a1eb0ea14915014b55f04ec4'


def restore():
    p=Path('previous');knots.ID,knots.ZIP=ID,ZIP
    K,ts,g,layers,ref,_,proj,spots=knots.recover()
    rec=json.loads((p/knots.incoming.OUT).read_text());choice=rec['trials'][rec['selected']]
    with np.load(p/knots.incoming.PAR) as z:
        stages=[z[k].copy() for k in ('selected_ticks','material_ticks','held_material','held_time','geometry_time')]
    C,M,q,held,gt=stages
    if fit.digest(K)!=rec['source'] or np.min(fit.det_margin(M,g['locks'].radius))<=0:
        raise ArithmeticError('changed accepted physical ancestor')
    Y=proj.world(K,C)
    with np.load(p/'second_accepted_one_thirty_second_world_and_rational_pole_map.npz') as a:
        if not np.array_equal(Y,a['integer_world']) or not np.array_equal(ts,a['clock']):
            raise ArithmeticError('different geometric world or time')
        if not np.array_equal(g['maps']['centers'],a['pole_centers']) or not np.array_equal(g['maps']['knots'],a['pole_knots']):
            raise ArithmeticError('different actual pole map')
        if g['maps']['denominator']!=int(a['pole_denominator']):raise ArithmeticError('different pole ticks')
    if fit.digest(Y)!=WORLD or rec['world_sha']!=WORLD or rec['target']!=ref.sha or choice['gain']!=1/32:
        raise ArithmeticError('wrong selected closed movie')
    return Y,ts,g,layers+[M],ref,rec['endpoint'],q,held,gt,np.vstack((np.asarray(spots)[:,:3],np.asarray(choice['held_sites'])[:,:3]))


def full_material_jet():
    src=inspect.getsource(reg.material)
    ret="return (z+mix(g['f']['shift_time'],t,g['f']['registered_shift']))%1.,J"
    if src.count(ret)!=1:raise ArithmeticError('different original registered two-jet')
    env=reg.__dict__.copy()
    exec(compile(src.replace(ret,ret+',U'),'full-material-registration-through-second-order','exec'),env)
    return env['material']


class Movie:
    def __init__(self,K,ts,g,layers):
        self.K=K;self.ts=ts;self.g=g;self.layers=layers;self.material=full_material_jet()
        self.area=reg.Basis(fit.points((97,109),.437),*reg.SH,1)

    def state(self,t):
        c=fit.context_at(self.g,self.ts,t,self.layers)
        P=reg.mix(self.ts,t,self.K)/reg.DEN
        origin=self.g['maps'];j,a=reg.time_row(origin['knots'],t)
        b=a@(origin['centers'][j:j+2]/int(origin['denominator']))
        raw=reg.rational_jets(self.area.jets(P),b)
        scale=np.sqrt(self.g['astar']/np.linalg.norm(np.cross(raw[:,1],raw[:,2]),axis=1).mean())
        return c,P,b,scale

    def jets(self,t,q,st,order):
        c,P,b,scale=st
        z,J,U=self.material(q,t,c)
        F=scale*reg.rational_jets(reg.Basis(z,*reg.SH,order).jets(P),b)
        T=J@F[:,1:3]
        if order==1:return T
        H=np.einsum('pia,pabk,pjb->pijk',J,F[:,[3,4,4,5]].reshape(-1,2,2,3),J)
        H+=np.einsum('pija,pak->pijk',U,F[:,1:3])
        return np.concatenate((F[:,:1],T,H[:,[0,0,1],[0,1,1]]),axis=1)


def shape_rows(F,r,fun):
    T=F[:,1:3];V=np.cross(T[:,0],T[:,1]);length=np.linalg.norm(V,axis=1)
    if length.min()<=1e-11:return np.full(3,np.inf)
    n=V/length[:,None]
    L=np.linalg.inv(np.linalg.cholesky(T@T.swapaxes(1,2)))
    b=np.einsum('nic,nc->ni',F[:,[3,4,4,5]],n).reshape(-1,2,2)
    k=np.linalg.eigvalsh(L@b@L.swapaxes(1,2));X=np.ascontiguousarray(F[:,0])
    scores=np.empty((len(X),2));ind=np.empty((len(X),2),np.int32)
    fun(len(X),X,np.ascontiguousarray(n),scores,ind)
    d=X[ind]-X[:,None];dd=np.einsum('nsc,nsc->ns',d,d)
    if dd.min()<=0:return np.full(3,np.inf)
    c=2*np.einsum('nc,nsc->ns',n,d)/dd
    return r*np.array([np.max(abs(k)),np.max(-c),np.max(c)])


def spectral(T,L):
    A=L@T;v=np.linalg.eigvalsh(A@A.swapaxes(1,2))
    lo=np.argmin(v[:,0]);hi=np.argmax(v[:,1])
    return np.array([1-v[lo,0],v[hi,1]-1]),[lo,hi]


def node(t,T,F,TH,W,G,H,hshape,htarget,r,func,limit):
    dims=W.U.shape[2]*3;A=[];b=[]
    def row(z,c,k=None):
        p=np.zeros(2*dims+2);p[:dims]=z.ravel()
        if k is not None:p[-2+k]=-1.
        A.append(p);b.append(float(-c))
    vals,V=np.linalg.eigh(T@T.swapaxes(1,2))
    for k,sign in enumerate((-1,1)):
        score=sign*(vals[:,k]-1);ids=np.argsort(score)[-36:];v=V[ids,:,k]
        Y=np.einsum('pi,pij->pj',v,T[ids]);d=np.einsum('pi,pim->pm',v,W.U[ids])
        for n,z in zip(ids,2*sign*d[:,:,None]*Y[:,None,:]):row(z,score[n],0)
    hr=fourier.harmonic(TH,H.U,hshape,htarget)
    for v,z,_ in hr:
        for s in (-1,1):row(s*z,s*(v-1),1)
    contacts=fourier.focal_and_pair(F,G.U,r,func)
    for v,z,_ in contacts:row(z,v-1.)
    if t==1.:
        bound=np.repeat(1/(4*np.pi**2*np.tile(np.sum(fourier.WAVES**2,axis=1),2)),3)
        g=np.zeros(2*dims+2);g[dims:2*dims]=bound;A.append(g);b.append(limit*.995)
    for k in range(dims):
        for s in (-1,1):
            g=np.zeros(2*dims+2);g[k]=s;g[dims+k]=-1.;A.append(g);b.append(0.)
    candidates=[];checks=[]
    for hw in (.05,.40):
        cost=np.r_[np.zeros(dims),np.full(dims,2.e-5),1.,hw]
        opt=linprog(cost,A_ub=np.asarray(A),b_ub=np.asarray(b),
            bounds=[(-.1,.1)]*dims+[(0.,.1)]*dims+[(0.,2.),(0.,2.)],method='highs')
        if opt.success:
            candidates.append(np.rint(fourier.CDEN*opt.x[:dims].reshape(-1,3)).astype(np.int64))
            checks.append([float(opt.x[-2]),float(opt.x[-1])])
        else:
            candidates.append(np.zeros((dims//3,3),np.int64));checks.append([None,None])
    return np.stack(candidates),checks,hr,contacts


def terminal_proof(C,ep):
    w=np.tile(np.sum(fourier.WAVES**2,axis=1),2)
    d=sum(arb(sum(int(i)**2 for i in row)).sqrt()/int(k) for row,k in zip(C,w))/(4*arb.pi()**2*fourier.CDEN)
    tr=ep['diameter_tree']
    D=(arb(ep['physical_s0'][0])*(arb(int(tr['sq'])).sqrt()/2**24-2*arb(float(tr['rounding'])))).lower()
    marks=[(arb(v['lower'])-d/D).lower() for v in ep['signed']]
    img=(arb(ep['image_motion'])-d).lower()
    return dict(uniform_terminal_displacement=str(d.upper()),actual_initial_diameter_lower=str(D),
                signed=list(map(str,marks)),image=str(img),valid=bool(min(marks)>arb(3)/10 and img>0))


def write(out,summary,nodes,bank):
    fit.report(out,OUT,summary)
    np.savez_compressed(out/PAR,clock=nodes,integer_fields=bank,denominator=fourier.CDEN,
        wave_numbers=fourier.WAVES,selected=summary['selected'],source=WORLD)


def main():
    ctx.prec=180;out=Path('world');out.mkdir(exist_ok=True)
    K,ts,g,layers,ref,ep,held_q,held,gt,spots=restore();model=Movie(K,ts,g,layers)
    grid=(31,35);qh=fit.points(grid)
    trainq=fit.unique_rows(np.vstack((fit.points((39,43),.219),spots[:,1:3],held_q[::12])))
    qg=fit.unique_rows(np.vstack((g['BG'].x,fit.points((37,41),.287),spots[:,1:3])))
    init=model.state(0.);T0=model.jets(0.,trainq,init,1)
    L=np.linalg.inv(np.linalg.cholesky(T0@T0.swapaxes(1,2)))
    W=fourier.Field([],trainq,'white',L);G=fourier.Field([],qg,'geometry');H=fourier.Field([],qh,'tangent')
    htarget=Periods(model.jets(0.,qh,init,1).reshape(*grid,2,3)).H
    r=float(np.nextafter(float((arb(ep['initial_physical_diameter'])/10).upper()),np.inf))
    nodes=np.unique(np.r_[0.,1.,ts[[0,1,2,3,4,7,23,140,164,193,292,315,-1]],
        spots[:,0],np.linspace(0.,1.,22),np.linspace(0.,.011,13)])
    oldpar=terminal_proof(np.zeros((2*len(fourier.WAVES),3),int),ep)
    lowerD=float(arb(oldpar['actual_initial_diameter_lower']).lower())
    limit=.95*min(float(arb(ep['image_motion']).lower()),
            float(min(arb(v['lower']) for v in ep['signed'])-arb(3)/10)*lowerD)
    bank=np.zeros((2,len(nodes),2*len(fourier.WAVES),3),np.int64)
    S=dict(source=WORLD,target='induced registered initial tensor of the proved second torus',
        other_frozen_target=ref.sha,initial_diameter_upper=ep['initial_physical_diameter'],marked_sides=ep['signed'],
        weights=[.05,.40],working=[],selected=-1,finished=False);write(out,S,nodes,bank)
    for j,t in enumerate(nodes[1:],1):
        st=model.state(t);T=L@model.jets(t,trainq,st,1);F=model.jets(t,qg,st,2);TH=model.jets(t,qh,st,1)
        bank[:,j],checks,hr,contact=node(t,T,F,TH,W,G,H,grid,htarget,r,g['fun'],limit)
        S['working'].append([float(t),checks])
        if j in (1,len(nodes)-1):
            err=fourier.check(F,TH,H.U,G.U,hr,contact,grid,r)
            S.setdefault('independent_shape_derivative_checks',[]).append([float(t),err])
            if not np.isfinite(err) or err>3.e-4:raise ArithmeticError('actual energy or contact derivative')
        if j%6==0:write(out,S,nodes,bank)
    variants=[np.zeros_like(bank[0])]
    for U in bank:
        for a in (1.,.375,.125):variants.append(np.rint(a*U).astype(np.int64))
    variants=np.stack(variants);assert not np.any(variants[:,0])
    endpoint=[terminal_proof(U[-1],ep) for U in variants]
    S['endpoint_bounds']=endpoint
    fullq=fit.unique_rows(np.vstack((held_q,trainq,fit.points((41,49),.733))))
    fg=fit.unique_rows(np.vstack((qg,fit.points((45,53),.591),fit.points((61,67),.749))))
    T0=model.jets(0.,fullq,init,1);L=np.linalg.inv(np.linalg.cholesky(T0@T0.swapaxes(1,2)))
    Lold=np.linalg.inv(np.linalg.cholesky(ref.at(fullq)))
    D=fourier.basis(fullq)[:,1:3];B=fourier.basis(fg)
    ht=np.unique(np.r_[nodes,(nodes[1:]+nodes[:-1])/2,held,gt,0.,1.])
    ft=set(np.unique(np.r_[nodes,(nodes[1:]+nodes[:-1])/2,gt,0.,1.]))
    ph=set(np.unique(np.r_[nodes,(nodes[1:]+nodes[:-1])/2,ts[::12],0.,1.]))
    ht=np.unique(np.r_[ht,list(ph)])
    peak=np.zeros((len(variants),2));old=np.zeros_like(peak);contacts=np.zeros((len(variants),3))
    harmonics=np.zeros(len(variants));energy=np.zeros(len(variants));hot=np.zeros((len(variants),2,3))
    baseHlog0=None
    for j,t in enumerate(ht):
        k=min(len(nodes)-2,max(0,np.searchsorted(nodes,t,'right')-1))
        a=(t-nodes[k])/(nodes[k+1]-nodes[k]);a=a*a*(3-2*a)
        Z=((1-a)*variants[:,k]+a*variants[:,k+1])/fourier.CDEN
        st=model.state(t);T=model.jets(t,fullq,st,1)
        F=model.jets(t,fg,st,2) if t in ft else None
        TH=model.jets(t,qh,st,1) if t in ph else None
        for z,U in enumerate(Z):
            V=T+D@U;value,idx=spectral(V,L);old[z]=np.maximum(old[z],spectral(V,Lold)[0])
            for side in (0,1):
                if value[side]>peak[z,side]:hot[z,side]=[t,*fullq[idx[side]]]
            peak[z]=np.maximum(peak[z],value)
            if F is not None:contacts[z]=np.maximum(contacts[z],shape_rows(F+B@U,r,g['fun']))
            if TH is not None:
                P=Periods((TH+H.U@U).reshape(*grid,2,3))
                harmonics[z]=max(harmonics[z],float(fit.distances(P.H[None],htarget)[0]))
                if j==0:baseHlog0=np.log(float(P.density.mean()))
                energy[z]=max(energy[z],abs(np.log(P.density.mean())-baseHlog0))
        if (j+1)%35==0:
            S.update(compared_times=j+1,current_peaks=peak.tolist(),current_old=old.tolist(),
                     current_harmonic=harmonics.tolist(),current_geometry=contacts.tolist(),current_locations=hot.tolist())
            write(out,S,nodes,variants)
    S.update(grid=[len(ht),len(fullq),len(ft),len(fg),len(ph)],peak=peak.tolist(),other_target=old.tolist(),
             full_finite_geometry=contacts.tolist(),peak_sites=hot.tolist(),marked_H=harmonics.tolist(),
             log_area_range=energy.tolist())
    ok=[j for j in range(1,len(variants)) if max(peak[j])<max(peak[0])-1e-8 and max(contacts[j])<1.
        and endpoint[j]['valid']]
    if ok:S['selected']=int(min(ok,key=lambda j:(max(peak[j]),harmonics[j])))
    S['finished']=True;write(out,S,nodes,variants)
    print('fixed induced initial metric and complete registered Fourier world',
          {key:S[key] for key in ('grid','selected','peak','full_finite_geometry','marked_H','other_target')},flush=True)


if __name__=='__main__':main()
