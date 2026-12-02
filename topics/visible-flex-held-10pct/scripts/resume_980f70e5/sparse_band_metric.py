"""Exchange genuine directional Gram rows on an extended fixed-g collar with a sparse shell design."""
import argparse,json,math
from pathlib import Path
import numpy as np
from scipy.interpolate import BSpline, BPoly
from scipy.optimize import linprog
from scipy.sparse import csr_matrix
from cartesian_band_domain import sha,read


def dot(x,y):return np.einsum('...k,...k->...',x,y)


def main():
    p=argparse.ArgumentParser(description=__doc__)
    for s in ('band','out'):p.add_argument('--'+s,type=Path,required=True)
    p.add_argument('--history-directory',type=Path);p.add_argument('--warm',type=Path);p.add_argument('--cap-bend',type=Path);p.add_argument('--shoulder-bend',type=Path);p.add_argument('--free-spans',type=int);p.add_argument('--newton',type=int,default=2);p.add_argument('--radial',type=int,default=18);p.add_argument('--modes',type=int,default=4);p.add_argument('--rounds',type=int,default=20);p.add_argument('--amplitude',type=float,default=150.);p.add_argument('--vertical',action='store_true');a=p.parse_args()
    rec=read(a.band.with_suffix('.json'));assert sha(a.band)==rec['arrays']
    with np.load(a.band) as z:
        th=z['theta'];n=len(th)//4+1;th=th[:n];rk=z['knots'];g=z['target_Gram'][:n].copy();v=(z['source_s'][:n]+z['ds'][:n]);w=(z['source_theta'][:n]+z['dtheta'][:n]);pos=z['source_position'][:n]+z['displacement'][:n]
        hess=[z['source_'+s][:n]+z['d'+s][:n] for s in ('ss','st','tt')]
    h=np.sqrt(g[...,0]-g[...,1]**2/g[...,2]);radius=np.sqrt(g[...,2]);gamma=g[...,1]/g[...,2];th=th[:,None]
    er=np.concatenate([np.cos(th),np.sin(th),0*th],axis=1);et=np.concatenate([-np.sin(th),np.cos(th),0*th],axis=1);ez=np.tile([0.,0.,1.],(len(th),1))
    A=[];At=[];Att=[]
    for l in range(a.modes+1):
        k=2*l;c=np.cos(k*th);s=np.sin(k*th)
        A.extend((c*er,c*ez));At.extend((-k*s*er+c*et,-k*s*ez));Att.extend((-(k*k+1)*c*er-2*k*s*et,-k*k*c*ez))
        if k:A.append(s*et);At.append(k*c*et-s*er);Att.append(-(k*k+1)*s*et-2*k*c*er)
    A,At,Att=[np.stack(z,axis=1) for z in (A,At,Att)]
    left=rk[-a.free_spans-1] if a.free_spans else rk[0];inside=rk>=left
    grid=np.linspace(0,1,a.radial+1);kn=np.r_[np.repeat(left,5),left+grid*(rk[-1]-left),np.repeat(rk[-1],5)]
    kn[-6:]=rk[-1];kn[:6]=left;S=BSpline(kn,np.eye(len(kn)-6),5)
    def sb(j):
        r=np.zeros((len(rk),len(kn)-12));r[inside]=S(rk[inside],j)[:,3:-3];return r
    B,Bs,Bss=(sb(j) for j in range(3))
    assert all(np.max(abs(b[[0,-1]]))==0 for b in (B,Bs,Bss))
    width=rk[-1]-left;t=np.clip((rk-left)/width,0,1)
    if a.vertical:B=np.c_[B,t**3*(10-15*t+6*t*t)];Bs=np.c_[Bs,30*t*t*(1-t)**2/width];Bss=np.c_[Bss,60*t*(1-t)*(1-2*t)/width**2]
    mask=np.ones((B.shape[1],A.shape[1]),bool)
    if a.vertical:mask[-1]=False;mask[-1,1]=True
    nshoulder=len(rk);nc=0;nm=0
    if a.cap_bend:
        spec=read(a.cap_bend.with_suffix('.json'));assert spec['arrays']==sha(a.cap_bend) and spec['field']==rec['field'] and spec['tensor']==rec['tensor']
        with np.load(a.cap_bend) as c:
            assert np.max(abs(c['theta']-th[:,0]))<1e-15
            cr=c['r'];nc=len(cr);nm=c['dr'].shape[2];hs=c['edge'];ht=c['edge_theta'];cut=rk[-241]
            # Three independently valued Hermite basis functions share the new actual cap position, first and second s jets at the common material circle.
            P=BPoly.from_derivatives([cut,rk[-1]],[np.zeros((3,3)),np.eye(3)])
            def lifts(j):
                out=np.zeros((len(rk),3));inside=rk>=cut;out[inside]=P(rk[inside],j);return out
            P0,P1,P2=(lifts(j) for j in range(3));vs=np.einsum('rj,tjmc->trmc',P1,hs);vt=np.einsum('rj,tjmc->trmc',P0,ht)
            vsp=np.einsum('rj,tjmc->trmc',P0,hs);vss=np.einsum('rj,tjmc->trmc',P2,hs);vst=np.einsum('rj,tjmc->trmc',P1,ht)
            # Angle second derivative of a translated cylindrical Fourier vector is exact on the full reflected circle.
            def even_second(z):
                ext=np.concatenate([z,z[-2:0:-1]],0);freq=np.fft.fftfreq(len(ext),1/len(ext))*2
                return np.fft.ifft(np.fft.fft(ext,axis=0)*(-freq**2)[:,None,None],axis=0).real[:len(z)]
            # Mixed parity of the fixed Cartesian vector is handled using its actual analytic three-mode factor in the cap generator.
            # The curvature diagnostic below is restricted to the unbent base or to the solver's explicitly evaluated metric.
            vs=np.concatenate([vs,c['dr']],axis=1);vt=np.concatenate([vt,c['dt']],axis=1)
            v=np.concatenate([v,c['vr']],axis=1);w=np.concatenate([w,c['vt']],axis=1)
            h=np.concatenate([h,np.broadcast_to(np.sqrt(c['E']),(len(th),nc))],axis=1);radius=np.concatenate([radius,np.broadcast_to(cr,(len(th),nc))],axis=1);gamma=np.c_[gamma,np.zeros((len(th),nc))]
        B=np.r_[B,np.zeros((nc,B.shape[1]))];Bs=np.r_[Bs,np.zeros((nc,Bs.shape[1]))]
    ncap=nm;nsh=0
    if a.shoulder_bend:
        srec=read(a.shoulder_bend.with_suffix('.json'));assert srec['arrays']==sha(a.shoulder_bend) and srec['band']==sha(a.band) and rec['fixed_target']==srec['fixed_target']
        with np.load(a.shoulder_bend) as zz:
            assert np.array_equal(zz['knots'],rk) and np.array_equal(zz['theta'],th[:,0]);shs=zz['ds'];sht=zz['dt'];shpos=zz['v'];nsh=shs.shape[2]
        zero=np.zeros((len(th),nc,nsh,3));shs=np.concatenate([shs,zero],axis=1);sht=np.concatenate([sht,zero],axis=1)
        if nm:vs=np.concatenate([vs,shs],axis=2);vt=np.concatenate([vt,sht],axis=2);vsp=np.concatenate([vsp,shpos],axis=2)
        else:vs=shs;vt=sht;vsp=shpos
        nm+=nsh
    def bend(hess,coef):return np.einsum('trmc,m->trc',hess,coef,optimize=True)
    def field(Q,b,ar):return np.einsum('rb,bm,tmc->trc',b,Q,ar,optimize=True)
    def strain(u,f):
        t0=(u-gamma[...,None]*f)/h[...,None];t1=f/radius[...,None];x=dot(t0,t0)-1;y=dot(t0,t1);z=dot(t1,t1)-1
        angle=.5*np.arctan2(2*y,x-z);d=np.hypot((x-z)/2,y);tr=(x+z)/2;return tr-d,tr+d,angle
    def cut(u,f,i,j,ang,sig):
        ds=np.cos(ang)/h[i,j];dt=np.sin(ang)/radius[i,j]-gamma[i,j]*ds
        X=ds[:,None]*u[i,j]+dt[:,None]*f[i,j];res=dot(X,X)-1
        scr=2*sig[:,None]*(ds[:,None]*np.einsum('tk,tmk->tm',X,A[i]));sct=2*sig[:,None]*(dt[:,None]*np.einsum('tk,tmk->tm',X,At[i]));data=Bs[j,:,None]*scr[:,None,:]+B[j,:,None]*sct[:,None,:]
        data=data.reshape(len(i),-1)[:,mask.ravel()]
        if nm:
            new=2*sig[:,None]*(ds[:,None]*np.einsum('ik,imk->im',X,vs[i,j])+dt[:,None]*np.einsum('ik,imk->im',X,vt[i,j]));data=np.c_[data,new]
        return data,-sig*res*1e6
    nvar=mask.sum()+nm;Q=np.zeros(mask.shape);capq=np.zeros(nm);best=np.inf;bestQ=None;bestcap=None;hist=[];nall=nshoulder+nc
    if a.warm:
        with np.load(a.warm) as old:
            assert np.array_equal(old['knots'],kn) and old['coefficients'].shape==Q.shape and old['cap_amplitudes'].shape==capq.shape
            Q=old['coefficients'].copy();capq=old['cap_amplitudes'].copy()
    progress_best=np.inf
    def checkpoint(score,Q0,amplitudes):
        nonlocal progress_best
        if score>=progress_best:return
        progress_best=score;out=a.out.with_name(a.out.stem+'-incumbent.npz');tmp=out.with_suffix('.tmp')
        with tmp.open('wb') as f:np.savez_compressed(f,coefficients=Q0,cap_amplitudes=amplitudes,knots=kn,radial_degree=5,angular_modes=a.modes,vertical=a.vertical,max_original_grid=score,shoulder_band=rec['arrays'],cap_source=sha(a.cap_bend) if nm and a.cap_bend else '',shoulder_source=sha(a.shoulder_bend) if nsh else '')
        tmp.replace(out)
        if a.history_directory:
            # Each strict improvement is small and independently reconstructs the exact optimizer state.
            # Preserve prior steps across process and host failures.
            from shutil import copyfile
            a.history_directory.mkdir(parents=True,exist_ok=True)
            suffix=f'{newton:02}-{step:02}'
            dest=a.history_directory/('control-'+suffix+'.npz')
            temp=dest.with_suffix('.tmp')
            copyfile(out,temp)
            temp.replace(dest)
            hexrow=lambda row:[float(v).hex() for v in row]
            record=dict(training_max=score,optimizer_npz=sha(dest),source=sha(Path(__file__)),
                        band=rec['arrays'],cap=sha(a.cap_bend) if a.cap_bend else None,
                        shoulder=sha(a.shoulder_bend) if a.shoulder_bend else None,
                        radial_degree=5,angular_modes=a.modes,vertical=a.vertical,
                        knots=hexrow(kn),coefficients=[hexrow(row) for row in Q0],
                        amplitudes=hexrow(amplitudes))
            payload=dest.with_suffix('.json')
            temp.write_text(json.dumps(record,separators=(',',':'))+'\n')
            temp.replace(payload)
    for newton in range(a.newton):
        u=v+field(Q,Bs,A);f=w+field(Q,B,At)
        if nm:u+=bend(vs,capq);f+=bend(vt,capq)
        lo,hi,ang=strain(u,f);current=np.maximum(hi,-lo)
        if np.max(current)<best:best=np.max(current);bestQ=Q.copy();bestcap=capq.copy()
        ni=max(4,n//8);nj=max(8,nall//25);i,j=np.meshgrid(np.unique(np.r_[np.arange(0,n,ni),n-1]),np.unique(np.r_[np.arange(0,nall,nj),nshoulder-1,nall-1]),indexing='ij');i=i.ravel();j=j.ravel()
        # Directions are fixed during each convex exchange step. The nonlinear candidate is evaluated on every true returned knot.
        cuts=[(i,j,np.full_like(i,x,dtype=float),np.full_like(i,sg)) for x in (0.,np.pi/4,np.pi/2,3*np.pi/4) for sg in (-1,1)]
        Jlist=[];rlist=[];bestline=(np.max(current),Q.copy(),capq.copy())
        from scipy.sparse import vstack,hstack
        for step in range(a.rounds):
            for ci,cj,ca,cs in cuts:
                row,r=cut(u,f,ci,cj,ca,cs);Jlist.append(csr_matrix(row));rlist.append(r)
            J=vstack(Jlist,format='csr');rhs=np.concatenate(rlist)
            J=hstack([J,-np.ones((len(rhs),1))],format='csc')
            fit=linprog(np.r_[np.zeros(nvar),1.],A_ub=J,b_ub=rhs,bounds=[(-a.amplitude,a.amplitude)]*nvar+[(0,None)],method='highs-ds',options={'threads':1,'presolve':True})
            assert fit.success,fit.message
            q=np.zeros_like(Q);q[mask]=fit.x[:nvar-nm]*1e-6;dq=fit.x[nvar-nm:-1]*1e-6;du=field(q,Bs,A);df=field(q,B,At)
            if nm:du+=bend(vs,dq);df+=bend(vt,dq)
            for fac in (1.,.5,.25):
                l1,h1,_=strain(u+fac*du,f+fac*df);val=float(np.max(np.maximum(h1,-l1)))
                if val<bestline[0]:bestline=(val,Q+fac*q,capq+fac*dq)
            checkpoint(*bestline)
            l1,h1,an=strain(u+du,f+df);e=np.maximum(h1,-l1);sign=np.where(h1> -l1,1,-1);angle=an+np.where(sign>0,0.,np.pi/2)
            hist.append([newton,step,len(rhs),float(fit.fun),float(e.max()*1e6),float(bestline[0]*1e6)]);print(json.dumps(hist[-1]),flush=True)
            if e.max()*1e6<fit.fun+.035:break
            # Collect one worst direction in each angular/radial macrocell to avoid redundant adjacent cuts.
            selected=[]
            for ii in range(0,n,3):
                for jj in range(0,nall,20):
                    aa=e[ii:ii+3,jj:jj+20];bestidx=np.unravel_index(np.argmax(aa),aa.shape)
                    if aa[bestidx]*1e6>fit.fun+.005:selected.append((ii+bestidx[0],jj+bestidx[1]))
            if not selected:break
            it,jt=np.array(selected).T;cuts=[(it,jt,angle[it,jt],sign[it,jt])]
        Q,capq=bestline[1:]
        if bestline[0]<best:best,bestQ,bestcap=bestline
    Q=bestQ;capq=bestcap;s=v+field(Q,Bs,A);t=w+field(Q,B,At)
    if nm:s+=bend(vs,capq);t+=bend(vt,capq)
    ese,esg,_=strain(s,t);ee=np.maximum(-ese,esg);parts=[float(np.max(ee[:,:nshoulder])),float(np.max(ee[:,nshoulder:])) if nm else None]
    s=s[:,:nshoulder];t=t[:,:nshoulder];B=B[:nshoulder];Bs=Bs[:nshoulder];x=pos+field(Q,B,A)
    if nm:x+=bend(vsp,capq)
    normal=np.cross(t,s);normal/=np.linalg.norm(normal,axis=-1)[...,None];sup=dot(x,normal)
    hs=[d+field(Q,b,c) for d,b,c in zip(hess,(Bss,Bs,B),(A,At,Att),strict=True)];L,M,N=[dot(normal,h) for h in hs];E,F,G=dot(s,s),dot(s,t),dot(t,t);de=E*G-F**2;tr=(G*L+E*N-2*F*M)/de;kd=(L*N-M**2)/de
    K=float(np.max(abs(tr)/2+np.sqrt(np.maximum(0.,tr**2/4-kd))));out=a.out;out.parent.mkdir(parents=True,exist_ok=True);raw=out.with_suffix('.npz');np.savez_compressed(raw,coefficients=Q,cap_amplitudes=capq,knots=kn,radial_degree=5,angular_modes=a.modes,vertical=a.vertical)
    result=dict(source=sha(Path(__file__)),parent=sha(a.band),fixed_target=rec['fixed_target'],parameters=rec.get('frozen_parameter_source'),coefficients=sha(raw),extended_spans=len(rk)-1,grid=[n,len(rk)],radial_intervals=a.radial,modes=a.modes,unknowns=int(nvar),max_grid_relative_Gram=float(best),grid_principal_curvature_upper=K if not nm else None,cap_bend_source=sha(a.cap_bend) if nm else None,cap_amplitudes=capq[:ncap].tolist(),shoulder_amplitudes=capq[ncap:].tolist(),shoulder_bend_source=sha(a.shoulder_bend) if nsh else None,free_spline_spans=a.free_spans,region_relative_Gram=parts,minimum_grid_support=float(sup.min()),pole_vertical_offset=float(Q[-1,1]) if a.vertical else 0.,iterations=hist,scope='Numerical same-target shell correction. The sampled field has exactly clamped boundary two-jets, apart from the reported uniform vertical cap placement. No continuum or fixed-target convergence acceptance.')
    out.write_text(json.dumps(result,indent=2,allow_nan=False)+'\n')
if __name__=='__main__':main()
