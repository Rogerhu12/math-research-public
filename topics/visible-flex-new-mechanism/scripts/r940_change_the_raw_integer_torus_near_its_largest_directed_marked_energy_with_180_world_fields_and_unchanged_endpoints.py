"""Change the original integer spline net around its separated marked class and certify the changed harmonic matrix."""
import inspect
import json
from pathlib import Path

import numpy as np
from flint import arb,ctx

import registered_world_fourier_correction_on_the_closed_second_torus as saved
import convex_registered_time_mixtures as cone
import directed_energy_pairs as directed
from affine_conformal_rows import Periods

fit=saved.fit
reg=saved.reg
DEN=2**31
WAVES=np.array([(i,j) for i in range(6) for j in range(-5,6)
                if (i>0 or (i==0 and j>0)) and abs(i)+abs(j)<=5],int)
OUT='a_physical_change_at_the_separated_marked_class_of_the_original_second_torus_spline.json'
PAR='the_changed_integer_spline_knots_and_mode_coefficients_around_the_large_marked_torus_class.npz'


def wave_coefficients():
    n,m=reg.SH;q=np.stack(np.meshgrid(np.arange(n)/n,np.arange(m)/m,indexing='ij'),axis=-1)
    k=2*np.pi*WAVES
    z=np.exp(1j*(q@k.T))/np.sum(k*k,axis=1)
    return np.concatenate((z.real,z.imag),axis=-1)


def analytic_map():
    src=inspect.getsource(reg.rational_jets)
    if src.count('if w.min()<.4')!=1:raise ArithmeticError('changed physical rational map')
    env=reg.__dict__.copy()
    exec(compile(src.replace('if w.min()<.4','if w.real.min()<.4'),'differentiated-actual-closed-torus-map','exec'),env)
    return env['rational_jets']


def chain(F,J,U):
    T=J@F[:,1:3]
    if len(F[0])==3:return T
    H=np.einsum('pia,pabk,pjb->pijk',J,F[:,[3,4,4,5]].reshape(-1,2,2,3),J)
    H+=np.einsum('pija,pak->pijk',U,F[:,1:3])
    return np.concatenate((F[:,:1],T,H[:,[0,0,1],[0,1,1]]),axis=1)


class Section:
    def __init__(self,movie,t,q,qg,qh,L,modes,need_fields):
        self.L=L;self.g=movie.g;self.func=analytic_map()
        c=fit.context_at(movie.g,movie.ts,t,movie.layers)
        z,J,U=movie.material(np.vstack((q,qg)),t,c);self.J=J;self.U=U;self.n=len(q)
        self.material=reg.Basis(z,*reg.SH,2);self.mass=movie.area
        self.harm=reg.Basis(qh,*reg.SH,1);self.P=reg.mix(movie.ts,t,movie.K)/reg.DEN
        org=movie.g['maps'];k,b=reg.time_row(org['knots'],t)
        self.pole=b@(org['centers'][k:k+2]/int(org['denominator']))
        self.parts=[self.material.jets(self.P),self.mass.jets(self.P),self.harm.jets(self.P)[:,1:3]]
        if need_fields:self.shapes=[self.material.jets(modes),self.mass.jets(modes),self.harm.jets(modes)[:,1:3]]

    def evaluate(self,X,A,H):
        physical=self.func(X,self.pole);a=self.func(A,self.pole)
        cross=np.cross(a[:,1],a[:,2])
        # The analytic continuation of the real area is sqrt(sum(cross**2)).
        scale=np.sqrt(self.g['astar']/np.sqrt((cross*cross).sum(axis=1)).mean())
        F=scale*chain(physical,self.J,self.U)
        return self.L@F[:self.n,1:3],F[self.n:],H

    def at(self,P=None):
        if P is None:return self.evaluate(*self.parts)
        return self.evaluate(self.material.jets(P),self.mass.jets(P),self.harm.jets(P)[:,1:3])

    def linearize(self):
        out=self.at();n=self.shapes[0].shape[-1]
        grids=[np.empty((3*n,*v.shape)) for v in out]
        step=2.**-36
        for j in range(n):
            for k in range(3):
                z=[]
                for base,d in zip(self.parts,self.shapes):
                    v=base.astype(complex);v[:,:,k]+=1j*step*d[:,:,j];z.append(v)
                v=self.evaluate(*z)
                for i in range(3):grids[i][3*j+k]=v[i].imag/step
        return out,grids

    def check(self,U,modes):
        a=np.sin(np.arange(U[0].shape[0])+.13).reshape(-1,3)*.007
        v=modes@a;h=2.**-14
        left=self.at(self.P-h*v);right=self.at(self.P+h*v);err=0.
        for x,y,Z in zip(left,right,U):
            d=np.einsum('a,a...->...',a.ravel(),Z);fd=(y-x)/(2*h)
            err=max(err,float(np.max(abs(d-fd)/(1+abs(d)+abs(fd)))))
        return err


def spectrum(T,H0):
    P=Periods(T.reshape(*H0[1],2,3))
    L=np.linalg.inv(np.linalg.cholesky(H0[0]))
    a=np.linalg.eigvalsh(L@P.H@L.T)
    return max(float(a[-1]),float(1/a[0]))


def update(K,ts,ids,bank,modes,gain):
    Y=K.copy();nodes=ts[ids]
    for j in range(ids[0]+1,ids[-1]):
        k,w=reg.time_row(nodes,ts[j]);h=w[1]**2*(3-2*w[1])
        a=(1-h)*bank[k]+h*bank[k+1]
        delta=np.rint((gain*reg.DEN/DEN)*(modes@a)).astype(np.int64)
        Y[j]+=delta
    if np.any(Y[:ids[0]+1]!=K[:ids[0]+1]) or np.any(Y[ids[-1]:]!=K[ids[-1]:]):
        raise ArithmeticError('physical change outside its selected slabs')
    return Y


def main():
    ctx.prec=186;out=Path('world');out.mkdir(exist_ok=True)
    K,ts,g,layers,ref,ep,heldq,held,gt,spots=saved.restore();movie=saved.Movie(K,ts,g,layers)
    if fit.digest(K)!=saved.WORLD or len(ts)!=333:raise ArithmeticError('different tube-proved physical baseline')
    orig=json.loads((Path('previous')/'directed_marked_energies_of_the_second_accepted_one_thirty_second_world.json').read_text())
    matrices={k:list(map(arb,x)) for k,x in zip(orig['knots'],orig['matrices'])}
    if orig['world']!=saved.WORLD:raise ArithmeticError('different original marked matrix')
    ratio=directed.distance(matrices[0],matrices[315])
    ids=np.array([302,306,311,315,319,323,327])
    modes=wave_coefficients();assert modes.shape[-1]==60
    q=fit.unique_rows(np.vstack((fit.points((37,41),.391),spots[:,1:3],heldq[::11])))
    qg=fit.unique_rows(np.vstack((fit.points((37,43),.591),g['BG'].x[::4],spots[:,1:3])))
    shape=(31,35);qh=fit.points(shape)
    ini=movie.state(0.);start=movie.jets(0.,q,ini,1);L=np.linalg.inv(np.linalg.cholesky(start@start.swapaxes(-1,-2)))
    H0=Periods(reg.Basis(qh,*reg.SH,1).jets(K[0]/reg.DEN)[:,1:3].reshape(*shape,2,3)).H
    r=np.nextafter(float((arb(ep['initial_physical_diameter'])/10).upper()),np.inf)
    tables=np.zeros((2,len(ids),60,3),np.int64)
    S=dict(source=saved.WORLD,baseline_marked_bounds=list(map(str,ratio)),selected=-1,finished=False,
        affected_raw_slabs=[int(ids[0]),int(ids[-1])-1],nodes=ids.tolist(),work=[],unchanged_endpoint_proof=ep)
    changed={}
    def save():
        fit.report(out,OUT,S)
        np.savez_compressed(out/PAR,source=saved.WORLD,indices=ids,mode_fields=tables,
            denominator=DEN,wave_numbers=WAVES,selected=S['selected'],**changed)
    save()
    for j,k in enumerate(ids[1:-1],1):
        phase=Section(movie,float(ts[k]),q,qg,qh,L,modes,True)
        (T,F,TH),(E,B,EH)=phase.linearize()
        if k==315:
            err=phase.check([E,B,EH],modes);S['actual_world_derivative_error']=err
            if err>2e-6:raise ArithmeticError('raw-to-registered world chain derivative')
        ev=np.linalg.eigvalsh(T@T.swapaxes(1,2));base=max(1-ev[:,0].min(),ev[:,1].max()-1)
        h0=spectrum(TH,(H0,shape))
        for method in range(2):
            bound=.9999*base if method and 0.<base<1. else None
            fields=cone.register_at_time(T,E,F,B,TH,EH,shape,H0,r,g['fun'],np.full(180,.055),None,bound,bool(method),1.5)
            best=[float(base),float(h0)];w=np.zeros((60,3),np.int64)
            candidates=sorted(set([0,len(fields)//2,len(fields)-1]),reverse=True) if len(fields) else []
            for n in candidates:
                for gain in (1.,.5,.25,.125):
                    v=np.rint(gain*DEN*fields[n,:180]).astype(np.int64).reshape(60,3)
                    delta=np.rint((reg.DEN/DEN)*(modes@v)).astype(np.int64)
                    V,G,A=phase.at((K[k]+delta)/reg.DEN)
                    eig=np.linalg.eigvalsh(V@V.swapaxes(-1,-2));e=float(max(1-eig[:,0].min(),eig[:,1].max()-1))
                    if e>base+1e-9 or saved.shape_rows(G,r,g['fun']).max()>=1.:continue
                    h=spectrum(A,(H0,shape))
                    if h<h0-1.e-9 and e+1.5*h<best[0]+1.5*best[1]-1e-9:best=[e,h];w=v
            tables[method,j]=w;S['work'].append([int(k),method,float(base),float(h0),best])
        save()
    qfine=fit.unique_rows(np.vstack((heldq,q,fit.points((49,53),.563))))
    gfine=fit.unique_rows(np.vstack((qg,g['BG'].x,fit.points((45,53),.591),fit.points((61,67),.749))))
    hshape=(43,47);qh=fit.points(hshape)
    start=movie.jets(0.,qfine,ini,1);W=np.linalg.inv(np.linalg.cholesky(start@start.swapaxes(-1,-2)))
    Wold=np.linalg.inv(np.linalg.cholesky(ref.at(qfine)))
    # A registered tangent whitened by g0 is converted back only to price the other frozen target.
    transform=Wold@np.linalg.inv(W)
    H0=Periods(reg.Basis(qh,*reg.SH,1).jets(K[0]/reg.DEN)[:,1:3].reshape(*hshape,2,3)).H
    scenarios=[(0,0.)]+[(j,a) for j in range(2) for a in (1.,.5,.25,.125)]
    worlds=[update(K,ts,ids,tables[j],modes,a) for j,a in scenarios]
    times=np.unique(np.r_[held,gt,ts,(ts[1:]+ts[:-1])/2,ts[ids[0]]+(ts[ids[-1]]-ts[ids[0]])*(np.arange(61)+.391)/61])
    times=times[(times>=ts[ids[0]])&(times<=ts[ids[-1]])]
    scores=np.zeros((len(worlds),8));ratio315=np.zeros(len(worlds))
    for i,t in enumerate(times):
        phase=Section(movie,t,qfine,gfine,qh,W,modes,False)
        for n,Y in enumerate(worlds):
            V,F,T=phase.at(reg.mix(ts,t,Y)/reg.DEN)
            a=np.linalg.eigvalsh(V@V.swapaxes(1,2));U=transform@V;b=np.linalg.eigvalsh(U@U.swapaxes(1,2))
            v=[1-a[:,0].min(),a[:,1].max()-1,1-b[:,0].min(),b[:,1].max()-1]
            h=spectrum(T,(H0,hshape));z=saved.shape_rows(F,r,g['fun'])
            scores[n]=np.maximum(scores[n],np.r_[v,z,h])
            if t==ts[315]:ratio315[n]=h
        if (i+1)%15==0:S.update(priced=i+1,finite=scores.tolist());save()
    S.update(grid=[len(times),len(qfine),len(gfine),*hshape],finite=scores.tolist(),
             marked_315=ratio315.tolist(),variants=scenarios)
    eligible=[n for n in range(1,len(worlds)) if max(scores[n,:2])<=max(scores[0,:2])+1e-9
        and np.max(scores[n,4:7])<1. and ratio315[n]<ratio315[0]-1e-6]
    simultaneous=[n for n in eligible if scores[n,7]<=scores[0,7]+1e-7]
    ok=simultaneous or eligible;S['all_phase_period_candidates']=simultaneous;S['improved_315_candidates']=eligible
    if ok:
        best=min(ok,key=lambda n:(ratio315[n],max(scores[n,:2])));Y=worlds[best]
        S.update(selected=best,world_sha=fit.digest(Y));changed['affected_integer_world']=Y[ids[0]:ids[-1]+1]
        save()
        H,leaves=directed.integrate([Y[315]],out)
        l,u=directed.distance(matrices[0],H[0])
        S.update(new_certified_315=list(map(str,H[0])),directed_counts=leaves,new_marked_range=[str(l),str(u)],
                 strict_315_improvement=bool(u<ratio[0]),common_error_floor=str(((l-1)/(l+1)).lower()))
    S['finished']=True;save()
    print('original local integer torus slabs after full physical and marked-energy corrections',
          {s:S.get(s) for s in ('grid','selected','world_sha','marked_315','new_marked_range','strict_315_improvement','finite')},flush=True)


if __name__=='__main__':main()
