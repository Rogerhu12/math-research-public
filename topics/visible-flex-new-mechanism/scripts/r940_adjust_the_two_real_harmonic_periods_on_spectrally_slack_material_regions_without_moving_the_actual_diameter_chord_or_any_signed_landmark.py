"""Use the true trace-free curvature response on spectrally slack torus patches and test its complete physical perturbation."""
from pathlib import Path
import json
import os
import time
import numpy as np
from scipy.ndimage import maximum_filter, map_coordinates
from scipy.optimize import linprog
import attained_joint_world_stresses as prev
from released_stress_identity import RUN,HASH

old=prev.old
early=prev.early
local=prev.local
OUT='two_independent_harmonic_period_responses_on_slack_parts_of_the_complete_attained_world.json'
PAR='new_mark_preserving_quintic_world_after_correcting_its_real_harmonic_periods_in_slack_regions.npz'


def main():
    p=Path('previous');o=Path('world');o.mkdir(exist_ok=True)
    data,rec,a0,end,axes,cut,a,K,joined,j0=prev.recover(p)
    d=json.loads((p/prev.OUT).read_text())
    if not d['finished'] or d['parent']!=prev.RUN or d['parent_zip']!=prev.HASH or d['initial_choice']!=j0:raise ValueError('unidentified physical stress parent')
    if d['selected'] is not None:
        with np.load(p/prev.PAR,allow_pickle=False) as z:
            if int(z['choice'])!=d['selected'] or not np.array_equal(z['initial_cap_coefficients'],a):raise ValueError('wrong attained world')
            K=z['net'].copy()
        ep0=d['trial'][d['selected']]['endpoint']
    else:ep0=dict(signed=joined['signed'][j0],image=joined['image'])
    if min(10*n-3*w for _,n,w in ep0['signed'])<=0 or ep0['image'][0]<=0:raise ArithmeticError('uncertified donor endpoint')
    _,tk,den,ep,R,cap,guards,cells,nodes,scales,_=data;nx,ny=K.shape[1:3];r=float(cap/10)
    def B(q,depth):return old.parent.core.parent.geom.Basis(q,nx,ny,depth)
    def supported(net,t,b,b2):
        if t>=end:return np.interp(t,nodes,scales)/old.UNIT*b.jets(old.source_at(net,t,tk)/den)[:,1:3]
        T,N,DN=early.raw(net,tk,den,scales,nodes,b2,t)
        return T+early.taper(t,end)*(np.tensordot(a0/early.UNIT,early.modes(N,DN,r),axes=1)+np.tensordot(a/local.UNIT,local.columns(N,DN,r,axes,cut),axes=1))
    def whiten(T):return np.linalg.inv(np.linalg.cholesky(T@T.swapaxes(1,2)))
    site=old.parent.core.parent.points
    mesh=np.stack(np.meshgrid(np.arange(nx)/nx,np.arange(ny)/ny,indexing='ij'),axis=-1)
    q=mesh.reshape(-1,2);b=B(q,1);b2=B(q,2);T0=supported(K,0.,b,b2);W=whiten(T0)
    marks=early.stored.marks(ep,guards);protect=np.ones((nx,ny),bool)
    for mark in marks:
        dist=abs((mesh-mark+.5)%1-.5)*[nx,ny]
        protect&=~np.all(dist<=3.001,axis=-1)
    hs=(nx|1,ny|1)
    hq=np.stack(np.meshgrid(np.arange(hs[0])/hs[0],np.arange(hs[1])/hs[1],indexing='ij'),axis=-1).reshape(-1,2)
    hb=B(hq,2);h1=B(hq,1);hi0=supported(K,0.,h1,hb);kset=old.wave.half_lattice(5)
    h0=old.wave.Section(hi0.reshape(*hs,2,3),hq,kset);H=np.linalg.inv(np.linalg.cholesky(h0.h.H))
    points=np.moveaxis(mesh*np.asarray(hs),-1,0)
    def controls(x):return map_coordinates(x.reshape(hs),points,order=1,mode='grid-wrap',prefilter=False)
    def diagnostics(T,shape,qq,ref,hw):
        h=old.wave.Section(T.reshape(*shape,2,3),qq,kset);Z=hw@h.h.H@hw.T
        tick=old.wave.price(h,ref)[0]['unsmoothed']
        return float(np.log(np.linalg.eigvalsh(Z)[-1])),float(tick),float(h.h.area)
    ids=np.unique(np.r_[0,np.searchsorted(tk,[.06,.13,.22,.34,.45,.55,.64,.72,.79,.85,.90,.94,.969,.989]),len(tk)-1])
    times=tk[ids];freq=(2*nx*np.sin(np.pi*np.fft.fftfreq(nx)))[:,None]**2+(2*ny*np.sin(np.pi*np.fft.fftfreq(ny)))[None,:]**2
    def smooth(f):return np.fft.ifft2(np.fft.fft2(f,axes=(0,1))/(1+.037**2*freq)**2,axes=(0,1)).real
    candidates=[(.05,0.),(.14,0.),(.05,.55),(.14,.55)]
    samples=np.zeros((len(candidates),len(ids),nx,ny,3),dtype=np.float32);notes=[]
    for iz,(idx,t) in enumerate(zip(ids,times)):
        if t<.05:continue
        sc=np.interp(t,nodes,scales)/old.UNIT;F=sc*b2.jets(K[idx].astype(float)/den);T=F[:,1:3]
        N=np.cross(T[:,0],T[:,1]);N/=np.linalg.norm(N,axis=1)[:,None]
        II=(F[:,[3,4,4,5]]@N[:,:,None])[...,0].reshape(-1,2,2)
        Fh=sc*hb.jets(K[idx].astype(float)/den);Th=Fh[:,1:3];nh=np.cross(Th[:,0],Th[:,1]);nh/=np.linalg.norm(nh,axis=1)[:,None]
        bhh=(Fh[:,[3,4,4,5]]@nh[:,:,None])[...,0].reshape(-1,2,2);ghh=Th@Th.swapaxes(1,2);gih=np.linalg.inv(ghh)
        b0h=bhh-.5*np.einsum('pij,pji->p',gih,bhh)[:,None,None]*ghh
        h=old.wave.Section(Th.reshape(*hs,2,3),hq,kset);S=H@h.h.H@H.T
        phase,ca,_=old.wave.price(h,h0);force=h.gradient(ca).reshape(-1,2,3)
        v=gih@h.h.forms.reshape(-1,2,2)@H.T;xx=v.swapaxes(1,2)@b0h@v
        # Exact normal-speed derivatives of (Z11-Z22)/2 and Z12 per unit material area.
        jac=h.h.jac.reshape(-1)
        c1=controls(jac*(xx[:,0,0]-xx[:,1,1]));c2=controls(2*jac*xx[:,0,1])
        stress=[]
        for i,j in ((0,0),(1,1),(0,1)):
            v1=h.h.forms@H[i];v2=h.h.forms@H[j]
            raw=2*h.h.energy_stress(v1,v2)@h.h.tangent/len(hq)
            stress.append(raw.reshape(-1,2,3))
        deriv=np.asarray([.5*(stress[0]-stress[1]),stress[2],force])
        wavegrad=(h1.b[1].T@force[:,0]+h1.b[2].T@force[:,1]).reshape(nx,ny,3)
        sig=np.linalg.eigvalsh((W@T)@(W@T).swapaxes(1,2));price=np.max(abs(sig-1),axis=1).reshape(nx,ny)
        m=whiten(T);foc=r*np.max(abs(np.linalg.eigvalsh(m@II@m.swapaxes(1,2))),axis=1).reshape(nx,ny)
        # Regions with strain near the donor's maximum and every protected terminal stencil receive zero controls.
        slack=np.clip((.716-maximum_filter(price,size=(7,7),mode='wrap'))/.16,0.,1.)
        near=np.clip((.991-maximum_filter(foc,size=(7,7),mode='wrap'))/.11,0.,1.)
        mask=protect*slack**2*(3-2*slack)*near**2*(3-2*near)
        normal=N.reshape(nx,ny,3);vc=(wavegrad*normal).sum(axis=2);w=[]
        for c in (c1,c2,vc):
            top=np.max(abs(c));z=c/max(top,1.e-18)
            for sign in (-1,1):
                # Separate spatial donors with opposite signed harmonic density.
                y=smooth(np.maximum(0.,sign*z));f=mask*y
                vv=f[:,:,None]*normal
                bound=max(nx*np.max(np.linalg.norm(vv-np.roll(vv,1,axis=0),axis=2)),ny*np.max(np.linalg.norm(vv-np.roll(vv,1,axis=1),axis=2)),1.e-15)
                w.append(vv/bound)
        w=np.asarray(w);jets=np.asarray([sc*b2.jets(vv) for vv in w])
        dh=np.asarray([sc*h1.jets(vv)[:,1:3] for vv in w]);A=np.einsum('kpij,mpij->km',deriv,dh)
        sing=np.linalg.svd(A[:2],compute_uv=False)
        err=np.array([.5*(S[0,0]-S[1,1]),S[0,1],phase['unsmoothed']])
        z=W@T;dz=W@jets[:,:,1:3];E,V=np.linalg.eigh(z@z.swapaxes(1,2))
        metric=[];limits=[]
        for k,sg in ((0,-1),(1,1)):
            f=sg*(E[:,k]-1);ix=np.argsort(f)[-140:];v=V[ix,:,k]
            l=np.einsum('pi,pij->pj',v,z[ix]);dl=np.einsum('pi,mpij->mpj',v,dz[:,ix])
            metric.extend(sg*2*np.einsum('pi,mpi->pm',l,dl));limits.extend(np.maximum(0.,.739-f[ix]))
        # The normal load is generally nonzero outside the previous true maximum. Pay actual differential curvature and foot inequalities.
        ig=np.arange(iz%3,len(q),3);C,cp=old.geometric_rows(F[ig],jets[:,ig],r)
        AA=np.c_[np.vstack([metric,C]),np.zeros((len(metric)+len(C),2))];bb=np.r_[limits,np.maximum(0.,.9995-cp)]
        Z=np.c_[np.vstack([A[:2],-A[:2]]),-np.ones(4),np.zeros(4)]
        Q=np.r_[A[2],0.,-1.][None,:]
        LP=np.vstack([AA,Z,Q]);rhs=np.r_[bb,-err[:2],err[:2],-err[2]]
        for j,(trust,weight) in enumerate(candidates):
            ans=linprog(np.r_[np.zeros(6),1.,weight],A_ub=LP,b_ub=rhs,bounds=[(-trust,trust)]*6+[(0.,5.)]*2,method='highs')
            if not ans.success:raise ArithmeticError(ans.message)
            samples[j,iz]=np.einsum('k,kija->ija',ans.x[:6],w)
        notes.append([float(t),int(np.count_nonzero(mask)),sing.tolist(),err.tolist()])
    def world(j,scale):
        Y=K.copy()
        for i,t in enumerate(tk):
            k,z=old.parent.at(t,times)
            V=(1-z)*samples[j,k].astype(float)+z*samples[j,k+1].astype(float)
            if t>.05:Y[i]+=np.rint(den*scale*V).astype(np.int64)
        if not np.array_equal(Y[:2],K[:2]) or np.max(abs(Y))>=2**53:raise ArithmeticError('changed initial tensor or escaped integer net')
        early.stored.assert_anchors(K,Y,den,ep,guards)
        return Y
    rows=[(j,f) for j in range(len(candidates)) for f in (1.,.5,.125,.03125)]
    qg=np.unique(np.vstack([site((65,71),.317),site((73,79),.713),marks,np.asarray(joined['worst'])[1,j0,:,1:]]),axis=0)
    bg=B(qg,1);gg=B(qg,2);wg=whiten(supported(K,0.,bg,gg));sh=(33,39);qh=site(sh,.591);bh=B(qh,1);gh=B(qh,2)
    hf=old.wave.Section(supported(K,0.,bh,gh).reshape(*sh,2,3),qh,kset);hh=np.linalg.inv(np.linalg.cholesky(hf.h.H))
    thin=np.unique(np.r_[times,tk[::13],(np.arange(51)+.431)/51,1.])
    def price(Y):
        peak=0.;audit=[]
        for t in thin:
            u,v=old.contraction.generalized(wg@supported(Y,t,bg,gg));peak=max(peak,float(1-u.min()),float(v.max()-1))
            if t in times:audit.append(diagnostics(supported(Y,t,bh,gh),sh,qh,hf,hh))
        return [peak,*np.max(np.asarray(audit)[:,:2],axis=0).tolist()]
    parentprice=price(K);prices=[];queue=[]
    for j,(k,f) in enumerate(rows):
        value=price(world(k,f));prices.append(dict(model=k,fraction=f,pre=value))
        if value[0]<=parentprice[0]+1.e-8 and value[1]<parentprice[1]-1.e-7:queue.append((value[1]+.2*value[2],j))
    D=dict(finished=False,source=RUN,source_zip=HASH,parent_choice=d['selected'],joined_choice=j0,initial_target='metric induced by the complete retained supported initial torus',initial_diameter=joined['diameter'],true_radius=joined['radius'],
           unchanged_terminal_witnesses=ep0,predicted_period_responses=notes,old_screen=parentprice,trial=prices)
    def save():(o/OUT).write_text(json.dumps(D))
    save();stop=int(os.environ['BOUR_SCIENCE_START'])+303*60;accepted={}
    if queue:
        cover=old.base.repair.cover;cover.OUT=o;cover.DEN=den;cover.prove(K,ep,[],stop,{},lambda:None)
    for _,idx in sorted(queue):
        if time.time()>stop-35*60:break
        k,f=rows[idx];Y=world(k,f);proof=old.certify(K,Y,den,ep,cap,cells,scales,stop-30*60,o);prices[idx]['tube']=proof;save()
        if proof['complete']:
            accepted[idx]=Y
            if len(accepted)>=2:break
    qf=np.unique(np.vstack([qg,site((79,83),.297),site((61,67),.553),site((71,73),.937)]),axis=0)
    bf=B(qf,1);gf=B(qf,2);wf=whiten(supported(K,0.,bf,gf));ts=np.unique(np.r_[tk,nodes,(tk[1:]+tk[:-1])/2,times,tk[::11],(np.arange(165)+.523)/165,(np.arange(131)+.821)/131])
    sh=(43,47);qh=site(sh,.443);bh=B(qh,1);gh=B(qh,2);hf=old.wave.Section(supported(K,0.,bh,gh).reshape(*sh,2,3),qh,kset);hh=np.linalg.inv(np.linalg.cholesky(hf.h.H))
    ht=set(np.r_[times,tk[::11],1.]);actual={}
    for idx,Y in {-1:K,**accepted}.items():
        lo=np.inf;hi=-lo;intr=[]
        for t in ts:
            z,u=old.contraction.generalized(wf@supported(Y,t,bf,gf));lo=min(lo,float(z.min()));hi=max(hi,float(u.max()))
            if t in ht:intr.append([float(t),*diagnostics(supported(Y,t,bh,gh),sh,qh,hf,hh)])
        val=np.amax(np.array(intr)[:,1:3],axis=0)
        actual[idx]=dict(lower=lo,upper=hi,peak=max(1-lo,hi-1),period=float(val[0]),wave=float(val[1]),time=intr)
        print('protected full physical period field',idx,lo,hi,val,flush=True)
    base=actual[-1];ok=[i for i in accepted if actual[i]['peak']<=base['peak']+1.e-9 and actual[i]['period']<base['period']-1.e-7]
    pick=min(ok,key=lambda i:actual[i]['period']+.2*actual[i]['wave'],default=None)
    if pick is not None:np.savez_compressed(o/PAR,source=RUN,choice=pick,clock=tk,denominator=den,net=accepted[pick],fixed_cap_coefficients=a)
    D.update(finished=True,selected=pick,independent=actual,grid=[len(ts),len(qf)],protected_count=len(marks));save()


if __name__=='__main__':main()
