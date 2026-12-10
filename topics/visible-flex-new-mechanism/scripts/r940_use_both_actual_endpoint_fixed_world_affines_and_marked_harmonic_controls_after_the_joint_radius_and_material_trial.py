"""Apply full world affine tensor controls to the retained registered envelope profile."""
import hashlib
import inspect
import json
from pathlib import Path

from flint import arb,ctx
import numpy as np

import equal_area_full_parallel_family as profile
from affine_parallel_windows import Slice,transform,harmonic_rows,marked_rows,marked_coordinates,integral_rows,signed_quadratic_rows,combined_step
from selected_affine_parallel_input import ID,ZIP
from joint_period_physical_torus_step import points,unique_rows,report,distances
from affine_conformal_rows import Periods
from finite_cylindrical_world_cones import spectrum
from physical_conormal_world import focal

INPUT='the_actual_area_normalized_parallel_and_similarity_profiles_of_the_full_radius_torus.json'
COEFFICIENTS='the_equal_area_parallel_time_profiles_and_their_actual_selected_controls.npz'
OUTPUT='endpoint_fixed_affine_controls_on_the_true_signed_parallel_and_material_torus.json'
DEN=2**38


class Current:
    def __init__(self,p):
        got=json.loads((p/'bound_complete_physical_parent.json').read_text())
        rec=json.loads((p/INPUT).read_text())
        if got['run']!=ID or got['sha256']!=ZIP or rec['parent']!=profile.ID:raise ArithmeticError('different returned profile')
        env={**profile.__dict__,'ID':ID,'ZIP':ZIP}
        exec(compile(inspect.getsource(profile.Current),'restore-underlying-full-radius-envelope','exec'),env)
        self.raw=env['Current'](p);a=self.raw
        pickup=rec['saved_radius_trials']
        if pickup['parent']!=profile.ID or pickup['chosen_gain']!=pickup['gains'][pickup['indices'].index(pickup['selected_original_index'])]:
            raise ArithmeticError('wrong stored register and radius choice')
        a.gain=pickup['chosen_gain']
        sel=rec['selected'];self.clock=a.clock
        self.hot=np.asarray(rec['source_witness']);self.ts=a.ts;self.g=a.g;self.qh=a.qh;self.ref=a.ref
        with np.load(p/COEFFICIENTS) as z:
            if int(z['selected'])!=sel or int(z['denominator'])!=profile.DEN:raise ArithmeticError('different profile control net')
            self.clock=z['clock'].copy();self.bank=z['ticks'][[sel]].copy()
        self.D,self.r=a.D,a.r
        self.mark=rec['signed'][sel];self.image=rec['image'][sel]
        if min(map(arb,self.mark))<=arb('.3') or arb(self.image)<=0 or self.ref.sha!=rec['target']:
            raise ArithmeticError('incorrect endpoint motion or fixed target')
        self.world=hashlib.sha256((str(ID)+str(a.gain)+rec['world']).encode()+self.bank.tobytes()).hexdigest()

    def frame(self,t,q,registered=False):
        F,T,n,N,_=self.raw.frame(t,q,registered)
        d,s=profile.interpolate(t,self.clock,self.bank)[0]
        return s*(F+d*n),s*(T+d*N),n,N



def endpoint_bounds(A,ticks):
    Q=[arb(int(z))/DEN for z in ticks]
    a,b,c,h,k,l=Q
    centers=[1+a,1+b,1+c];radii=[abs(h)+abs(k),abs(h)+abs(l),abs(k)+abs(l)]
    low=min((x-y).lower() for x,y in zip(centers,radii)).sqrt().lower()
    high=max((x+y).upper() for x,y in zip(centers,radii)).sqrt().upper()
    inverse_error=max(abs(1/low-1).upper(),abs(1/high-1).upper())
    signed=[(low*(arb(x).lower()-inverse_error/arb(2).sqrt())).lower() for x in A.mark]
    image=(low*(arb(A.image).lower()-inverse_error*A.D)).lower()
    return signed,image


def fit(A,clock):
    q=unique_rows(np.vstack((points((35,39),.417),A.qh[::11],A.g['BG'].x[::7],A.hot[:,1:])))
    H=A.ref.at(q);shape=(33,37);hq=points(shape);Href=A.ref.period(shape)
    W=np.linalg.inv(np.linalg.cholesky(Href)).T
    probes=np.column_stack((W[:,0],(W[:,0]+W[:,1])/np.sqrt(2)))
    controls=np.zeros((10,len(clock),6),dtype=np.int64);audit=[];rows=[]
    _,T0,n0,N0=A.frame(0.,hq)
    original,_=integral_rows(T0,n0,N0)
    moments0,_=signed_quadratic_rows(T0,n0,N0)
    for j,t in enumerate(clock):
        if t==0.:continue
        F,T,n,N=A.frame(t,q,True)
        hF,hT,hn,hN=A.frame(t,hq)
        P=Periods(hT.reshape(*shape,2,3));J,v=harmonic_rows(P,Href)
        values0,extra=integral_rows(hT,hn,hN)
        M,c0=marked_rows(P);cstar=marked_coordinates(Href)
        fixed,_=harmonic_rows(P,Href,probes)
        moments,stress=signed_quadratic_rows(hT,hn,hN)
        if not audit or (t>.46 and len(audit)==1) or (t>.91 and len(audit)==2):
            from scipy.linalg import eigh
            _,dirs=eigh(P.H,Href);dx=np.array([.3,-.18,.1,.14,.21,-.09]);h=2**-15;res=[]
            for sign in (-1.,1.):
                _,U,nn,W=transform(hF,hT,hn,hN,sign*h*dx)
                HH=Periods(U.reshape(*shape,2,3)).H
                areas,_=integral_rows(U,nn,W)
                mom,_=signed_quadratic_rows(U,nn,W)
                res.append(np.r_[np.log(np.diag(dirs.T@HH@dirs)),marked_coordinates(HH),np.log(areas),np.log(mom)])
            error=float(abs((res[1]-res[0])/(2*h)-np.vstack((J,M,extra,stress))@dx).max())
            if error>2e-6:raise ArithmeticError(('marked energy affine derivative',t,error))
            audit.append([float(t),error])
        sl=Slice(F,T,n,N,H,A.r,np.vstack((J,M,extra)),np.r_[v,c0-cstar,np.log(values0/original)])
        record=[]
        for i,(trust,hweight,guard) in enumerate(((.009,0.,.9997),(.021,2.7,.9994),(.036,5.,.999)),start=1):
            step,stat=sl.fit(trust,hweight,guard)
            ticks=np.rint(DEN*step).astype(np.int64)
            if t!=1.:
                controls[i,j]=ticks
            else:
                for backtrack in range(18):
                    trial=np.rint(ticks/(2**backtrack)).astype(np.int64)
                    marks,image=endpoint_bounds(A,trial)
                    if min(marks)>arb('.3') and image>0:
                        ticks=trial;break
                else:ticks=np.zeros(6,dtype=np.int64)
            controls[i+3,j]=ticks;record.append(stat)
        seed=controls[5,j].astype(float)/DEN
        projected,history=combined_step((hF,hT,hn,hN),shape,Href,probes,original,seed)
        ticks=np.rint(DEN*projected).astype(np.int64)
        if t!=1.:
            controls[7,j]=ticks;controls[8,j]=ticks
        else:
            for depth in range(18):
                trial=np.rint(ticks/(2**depth)).astype(np.int64)
                marks,image=endpoint_bounds(A,trial)
                if min(marks)>arb('.3') and image>0:
                    controls[8,j]=trial;break
        six,six_history=combined_step((hF,hT,hn,hN),shape,Href,probes,original,projected,moments0)
        six_ticks=np.rint(DEN*six).astype(np.int64)
        if t!=1.:
            controls[9,j]=six_ticks
        else:
            for depth in range(18):
                trial=np.rint(six_ticks/(2**depth)).astype(np.int64)
                marks,image=endpoint_bounds(A,trial)
                if min(marks)>arb('.3') and image>0:
                    controls[9,j]=trial;break
        record.append(dict(actual_four_integrals=history,actual_six_integrals=six_history))
        orthonormal=np.array([1.,1.,1.,1/np.sqrt(2),1/np.sqrt(2),1/np.sqrt(2)])
        sigma=float(np.linalg.svd(np.vstack((fixed,extra))*orthonormal,compute_uv=False)[-1])
        rho=min(.125,sigma/(4*np.sqrt(87.25)))
        six_sigma=np.linalg.svd(np.vstack((fixed,extra,stress))*orthonormal,compute_uv=False)[-1]
        six_rho=min(.125,six_sigma/(4*np.sqrt(87.25+2*32.**2)))
        rows.append([sigma,rho*sigma/2,record,float(six_sigma),float(six_rho*six_sigma/2)])
    if np.max(abs(controls))/DEN*3>=.2:raise ArithmeticError('affine control diameter escaped positive window')
    return controls,rows,audit


def values(t,clock,bank):
    j=np.clip(np.searchsorted(clock,t,side='right')-1,0,len(clock)-2)
    a=(t-clock[j])/(clock[j+1]-clock[j])
    return ((1-a)*bank[:,j]+a*bank[:,j+1])/DEN


def assess(A,clock,bank,times,q,ids,kind,shape=None):
    H=A.ref.at(q)
    out=np.zeros((len(ids),5));where=np.zeros((len(ids),3,3));inv=[]
    if shape:href=A.ref.period(shape)
    for t in times:
        raw=A.frame(t,q,kind=='metric');pv=values(t,clock,bank)
        hrow=[]
        for j,i in enumerate(ids):
            F,T,n,N=transform(*raw,pv[i])
            if shape:
                hh=Periods(T.reshape(*shape,2,3));Aint=profile.integrals(T,N)
                mom,_=signed_quadratic_rows(T,n,N)
                hrow.append([distances(hh.H[None],href)[0],*Aint,*(marked_coordinates(hh.H)-marked_coordinates(href)),*mom]);continue
            ev=spectrum(T,H)[0];ke,idx=focal(T,N,limit=1)
            jj=np.r_[ev.argmax(0),idx[0]];vv=np.r_[ev[jj[:2],np.arange(2)],A.r*np.sqrt(ke[0])]
            for k in range(3):
                if vv[k]>out[j,k]:out[j,k]=vv[k];where[j,k]=[t,*q[jj[k]]]
            if kind=='feet':out[j,3:]=np.maximum(out[j,3:],profile.foot(F,n,A.r))
        if shape:inv.append(hrow)
    if shape:
        x=np.asarray(inv);return np.stack((x[:,:,0].max(0),abs(np.log(x[:,:,1]/x[0,0,1])).max(0),
            abs(x[:,:,4]-x[0,0,4]).max(0),abs(x[:,:,5]).max(0),abs(x[:,:,6]).max(0),abs(np.log(x[:,:,7]/x[0,0,7])).max(0),abs(np.log(x[:,:,8]/x[0,0,8])).max(0)),axis=1)
    return out,where


def main():
    ctx.prec=192;p=Path('previous');o=Path('world');o.mkdir(exist_ok=True);A=Current(p)
    clock=np.unique(np.r_[A.clock,A.ts[::10],A.hot[:,0],0.,1.])
    bank,models,audit=fit(A,clock)
    # Backtracks are actual additional controls; all material labels and endpoint embeddings are preserved.
    bank=np.concatenate((bank,np.rint(bank[1:]*.5).astype(np.int64),np.rint(bank[1:]*.25).astype(np.int64)))
    _,distinct=np.unique(bank.reshape(len(bank),-1),axis=0,return_index=True)
    bank=bank[np.sort(distinct)];ids=list(range(len(bank)))
    q=unique_rows(np.vstack((points((45,49),.367),A.qh[::5],A.hot[:,1:])))
    work,at=assess(A,clock,bank,np.unique(np.r_[clock,A.ts[::3],(np.arange(59)+.447)/59]),q,ids,'metric')
    times=np.unique(np.r_[A.ts,clock,(np.arange(97)+.647)/97])
    qh=unique_rows(np.vstack((A.qh,A.hot[:,1:],at.reshape(-1,3)[:,1:],points((59,61),.397))))
    held,wh=assess(A,clock,bank,times,qh,ids,'metric')
    eligible=[i for i in ids if i==0 or (held[i,2]<1 and held[i,:2].max()<held[0,:2].max())]
    gq=unique_rows(np.vstack((points((45,49),.487),A.g['BG'].x[::4],wh.reshape(-1,3)[:,1:])))
    feet,_=assess(A,clock,bank,times,gq,eligible,'feet')
    hgrid=(49,55);modes=assess(A,clock,bank,np.unique(np.r_[clock,A.ts[::3],0.,1.]),points(hgrid),ids,'h',hgrid)
    macro=[endpoint_bounds(A,row[-1]) for row in bank]
    valid=[i for i,v in zip(eligible,feet) if i and v[2:].max()<1. and min(macro[i][0])>arb('.3') and macro[i][1]>0]
    selected=min(valid,key=lambda i:held[i,:2].max()) if valid else 0
    identity=hashlib.sha256(A.world.encode()+clock.tobytes()+bank[selected].tobytes()).hexdigest() if selected else A.world
    num=bank[selected]
    low=min(int(np.min(num[:,i]-abs(num[:,j])-abs(num[:,k]))) for i,j,k in ((0,3,4),(1,3,5),(2,4,5)))
    high=max(int(np.max(num[:,i]+abs(num[:,j])+abs(num[:,k]))) for i,j,k in ((0,3,4),(1,3,5),(2,4,5)))
    if low<=-DEN:raise ArithmeticError('lost the whole-time ambient Cholesky chart')
    info=dict(parent=ID,input_world=A.world,world=identity,target=A.ref.sha,initial_D=str(A.D),
        all_time_affine_eigenvalue_numerators=[DEN+low,DEN+high],affine_denominator=DEN,signed=[str(z) for z in macro[selected][0]],image=str(macro[selected][1]),
        terminal_marks=[[list(map(str,sign)),str(im)] for sign,im in macro],
        minimum_six_integral_response_singular_value=min(z[3] for z in models),numerical_six_integral_log_target_radius=min(z[4] for z in models),
        minimum_four_integral_response_singular_value=min(z[0] for z in models),numerical_four_integral_log_target_radius=min(z[1] for z in models),
        selected=selected,independent=held.tolist(),working=work.tolist(),witnesses=wh.tolist(),geometry_indices=eligible,
        geometry=feet.tolist(),period_area_and_positive_mass=modes.tolist(),derivatives=audit,grid=[len(times),len(qh),len(gq)])
    report(o,OUTPUT,info)
    np.savez_compressed(o/'the_full_endpoint_fixed_affine_torus_world_controls.npz',clock=clock,ticks=bank,denominator=DEN,selected=selected)
    print('full physical affine and fixed material tensor after the parallel family',info,flush=True)


if __name__=='__main__':main()
