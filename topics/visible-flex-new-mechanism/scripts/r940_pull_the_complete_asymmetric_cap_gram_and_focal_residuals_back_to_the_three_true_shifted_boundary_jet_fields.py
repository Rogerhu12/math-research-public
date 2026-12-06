"""Condensed actual membrane and focal residual actions on the full hard-rim jet.

These are coefficient-space least-squares virtual works. The focal functional
is not a free membrane equilibrium stress. All native boundary weights are
saved with their even and odd parts and tested by direct duality.
"""
import json,sys
from pathlib import Path
import numpy as np
from scipy import sparse as sp
from scipy.sparse.linalg import spsolve
import full,curved,spatial,belt
from rounding import per

def jetstress(work,z,dual,use_k):
    F,N,eq,err,eig,dirs,G,e,f,area,ch=z
    X,P,Q,PP,PQ,QQ=F.transpose(1,0,2);n=len(X)
    dst=np.zeros_like(F);wa=1+3*np.sqrt(err/max(max(err),1.e-12))
    a,b,c=dual[:3*n].reshape(3,n)*wa
    dst[:,1]+=2*a[:,None]*e+2**.5*b[:,None]*f
    dst[:,2]+=2*c[:,None]*f+2**.5*b[:,None]*e
    j=3*n
    if not use_k:return dst
    for mode in range(2):
        mask=np.flatnonzero(abs(eig[:,mode])>1.043);nn=len(mask)
        if not nn:continue
        w=np.zeros(n);w[mask]=.32*np.sign(eig[mask,mode])*dual[j:j+nn];j+=nn
        a,b=dirs[:,:,mode].T;k=eig[:,mode]
        d=a[:,None]*P+b[:,None]*Q;h=a[:,None]**2*PP+(2*a*b)[:,None]*PQ+b[:,None]**2*QQ
        h1,h2=np.linalg.solve(G,np.stack((per(h,P),per(h,Q)),axis=1)[:,:,None]).squeeze(-1).T
        terms=[-h1[:,None]*N-2*(k*a)[:,None]*d,-h2[:,None]*N-2*(k*b)[:,None]*d,
              (a*a)[:,None]*N,(2*a*b)[:,None]*N,(b*b)[:,None]*N]
        for i,t in enumerate(terms,1):dst[:,i]+=w[:,None]*t
    if j!=len(dual):raise ValueError(('unaccounted force row',j,len(dual)))
    return dst

def native_pull(gradient,A,con):
    out=np.zeros_like(gradient);out[:,0]=gradient[:,0]
    ij=((0,0),(0,1),(1,1));first=gradient[:,1:3].copy()
    for k,(a,b) in enumerate(ij):
        g=gradient[:,3+k];first-=con[:,a,b,:,None]*g[:,None,:]
        v=A[:,a];w=A[:,b]
        for j,d in enumerate((v[:,0]*w[:,0],v[:,0]*w[:,1]+v[:,1]*w[:,0],v[:,1]*w[:,1])):
            out[:,3+j]+=d[:,None]*g
    out[:,1:3]=np.einsum('nai,nak->nik',A,first)
    return out
def ds(x,k):
    n=len(x);w=(2j*np.pi*np.fft.fftfreq(n,d=belt.PERIOD/n))**k;w[n//2]=0.
    return np.fft.ifft(np.fft.fft(x,axis=0)*w[:,None],axis=0).real
def native_boundary(nall,ids,grad,name,outdir):
    saved=np.load('earlier/held-complete-return-and-variable-width-side.npz')
    y=saved['y'][:,0];s=saved['s'];n=len(s)
    keep=np.flatnonzero(y<=1.340000001);count=len(keep)*n
    A=curved.Return('retained/d180-phase0-whole-upper.npz',n,40)
    weights=np.zeros((3,3,nall,3));forward=[]
    for j,i in enumerate(keep):
        mask=(ids>=j*n)&(ids<(j+1)*n)
        if not np.any(mask):continue
        ind=ids[mask]-j*n;indn=ind*(nall//n)
        if nall%n:raise ValueError('native grids must agree exactly')
        v=float(y[i]);X,P,Q,N,p,q,b,c,PP,PQ,QQ,_=A.at(v)
        J=np.stack((X,P,Q,PP,PQ,QQ),axis=1)[ind]
        T,E,ii,con=full.to_frame(J,-N[ind])
        gn=native_pull(grad[mask],T,con)
        h,hp,hpp=full.step(np.array(v),.44,1.30)
        for w,(c,cp,cpp) in enumerate(spatial.radial_lifts(np.array(v-.30))):
            b0=(1-h)*c;b1=(1-h)*cp-hp*c;b2=(1-h)*cpp-2*hp*cp-hpp*c
            a0,a1,a2,a3,a4,a5=gn.transpose(1,0,2)
            np.add.at(weights[w,0],indn,b0*a0+b1*a2+b2*a5)
            np.add.at(weights[w,1],indn,b0*a1+b1*a4)
            np.add.at(weights[w,2],indn,b0*a3)
            forward.append((w,indn,b0,b1,b2,grad[mask],T,con))
    impulses=np.stack([row[0]-ds(row[1],1)+ds(row[2],2) for row in weights])
    H=np.array([-1.,1.,-1.])
    odd=(impulses-np.roll(impulses,nall//2,axis=1)*H)/2
    even=impulses-odd;s0=np.arange(nall)*belt.PERIOD/nall
    rng=np.random.default_rng(320095)
    w=sum(rng.normal(size=(3,2,3))[:,0,None,:]*np.cos(k*2*np.pi*s0/belt.PERIOD)[None,:,None]+
        rng.normal(size=(3,2,3))[:,1,None,:]*np.sin(k*2*np.pi*s0/belt.PERIOD)[None,:,None] for k in range(1,8))
    w1=np.stack([ds(row,1) for row in w]);w2=np.stack([ds(row,2) for row in w])
    work=0.
    for k,ind,b,bp,bpp,g,T,con in forward:
        ww,w_s,w_ss=w[k,ind],w1[k,ind],w2[k,ind]
        nat=np.stack([b*ww,b*w_s,bp*ww,b*w_ss,bp*w_s,bpp*ww],axis=1)
        work+=np.sum(g*full.frame_field(nat,T,con))
    wp=float(np.sum(impulses*w));error=abs(work-wp)
    assert error<2.e-8*(1+abs(wp))
    np.savez_compressed(outdir/(name+'-full-material-rim-loads.npz'),s=s0,
        discrete_weight=impulses,odd=odd,even=even,angular_jet_weights=weights,
        density=impulses*nall/belt.PERIOD)
    ans=dict(duality_error=float(error),virtual_work=wp,all_norm=float(np.linalg.norm(impulses)),
             odd_norm=float(np.linalg.norm(odd)),even_norm=float(np.linalg.norm(even)),
             totals=impulses.sum(axis=1).tolist())
    epsfile=Path('odd-input.npz')
    if epsfile.exists():
        z=np.load(epsfile);d=z['delta_jets'][-1]
        # Fermi source order X,v,s,vv,vs,ss; the three independent boundary fields are X,v,vv.
        delta=d[:,[0,1,3]].transpose(1,0,2)
        if delta.shape!=impulses.shape:raise ValueError(('boundary derivative shape',delta.shape,impulses.shape))
        vals=z['true_jets'][:,-1][:,:,[0,1,3],:]
        f=np.einsum('ksj,eskj->e',impulses,vals)
        ans.update(epsilon_derivative=float(np.sum(impulses*delta)),
            odd_part_work=float(np.sum(odd*delta)),centered_002=float((f[2]-f[1])/.004),
            centered_004=float((f[3]-f[0])/.008),eps_axis=[-.004,-.002,.002,.004])
    return ans

def physical_trial_data(z,reference,phase,n,area):
    # z uses the actual Fermi order X,v,s,vv,vs,ss. Differences at this rim
    # are taken between the four actual nonplanar shapes and the actual zero.
    val=np.load(reference)['jets'][-1]
    val=curved.shift(val,.32*phase/.95)
    ff=z[:,::len(z[0])//n]-val[None,::len(val)//n]
    nn=ff.shape[1]
    def jets(A):
        # Evaluate extra angular derivatives on the native nonplanar grid.
        return [[A[:,0],A[:,2],A[:,5]],[A[:,1],A[:,4],ds(A[:,4],1)],
                [A[:,3],ds(A[:,3],1),ds(A[:,3],2)]]
    return [np.asarray(jets(f)) for f in ff]

def full_correction(raw,diff):
    e=np.load('earlier/held-complete-return-and-variable-width-side.npz')
    n=len(e['s']);A=curved.Return('retained/d180-phase0-whole-upper.npz',n,40)
    ys=e['y'][:,0];out=np.zeros_like(raw[1]);idx=np.arange(n)*(diff.shape[2]//n)
    for i,y in enumerate(ys):
        if y>1.3400000001:break
        X,P,Q,N,p,q,b,c,PP,PQ,QQ,area=A.at(float(y))
        T,E,ii,con=full.to_frame(np.stack((X,P,Q,PP,PQ,QQ),axis=1),-N)
        hd=np.zeros((n,6,3));a,ap,app=full.step(y,.44,1.30)
        for k,(f,fp,fpp) in enumerate(spatial.radial_lifts(y-.30)):
            c=(1-a)*f;cp=(1-a)*fp-ap*f;cpp=(1-a)*fpp-2*ap*fp-app*f
            w,ws,wss=diff[k][:,idx,:]
            hd+=np.stack((c*w,c*ws,cp*w,c*wss,cp*ws,cpp*w),axis=1)
        out[i*n:(i+1)*n]=full.frame_field(hd,T,con)
    return out

def response(work,state,delta):
    F,N,eq,err,eig,dirs,G,e,f,area,ch=state
    X,P,Q,PP,PQ,QQ=F.transpose(1,0,2);d0,dP,dQ,dPP,dPQ,dQQ=delta.transpose(1,0,2)
    w=1+3*np.sqrt(err/max(max(err),1e-12))
    out=[w*2*per(e,dP),w*2**.5*(per(f,dP)+per(e,dQ)),w*2*per(f,dQ)]
    for j in range(2):
        mask=np.flatnonzero(abs(eig[:,j])>1.043)
        if not len(mask):continue
        a,b=dirs[:,:,j].T;k=eig[:,j];d=a[:,None]*P+b[:,None]*Q
        h=a[:,None]**2*PP+(2*a*b)[:,None]*PQ+b[:,None]**2*QQ
        h1,h2=np.linalg.solve(G,np.stack((per(h,P),per(h,Q)),axis=1)[:,:,None]).squeeze(-1).T
        dh=a[:,None]**2*dPP+(2*a*b)[:,None]*dPQ+b[:,None]**2*dQQ
        dv=per(N,dh-h1[:,None]*dP-h2[:,None]*dQ)-2*k*per(d,a[:,None]*dP+b[:,None]*dQ)
        out.append(.32*np.sign(k[mask])*dv[mask])
    return np.concatenate(out)

def true_trials(raw,mask,work,C,parameters,z,M,penalty,phase,index):
    o=np.load('odd-input.npz')
    fields=physical_trial_data(o['true_jets'][:,-1],f'retained/d180-phase{index}-negative-belt.npz',phase,1024,None)
    ii=np.flatnonzero(mask);ids=np.array_split(np.arange(len(mask)),8)
    held=[full.Complete(raw,ix,parameters['centers'],parameters['scales']) for ix in ids]
    K=(M.T@M+penalty).tocsc();rows=[]
    for eps,d in zip((-.004,-.002,.002,.004),fields):
        delta=full_correction(raw,d);h=response(work,z,delta[ii])
        dc=-spsolve(K,M.T@h).reshape(3,-1).T
        work.base+=delta[ii]
        for part,ix in zip(held,ids):part.base+=delta[ix]
        trial=[]
        for a in (0.,.5,1.):
            cc=C+a*dc;W=work.view(cc);H=[part.view(cc) for part in held]
            trial.append(dict(alpha=a,work=W,held_gram=max(i['gram'] for i in H),
                held_peak=max(i['peak'] for i in H),support=min(i['support_min'] for i in H)))
        np.savez_compressed(f'out/real-nonplanar-trial-{eps}.npz',eps=eps,coefficient0=C,
            coefficient_response=dc,hard_delta=d)
        rows.append(dict(eps=eps,trial=trial))
        work.base-=delta[ii]
        for part,ix in zip(held,ids):part.base-=delta[ix]
    return rows

def main():
    raw,mask=full.dataset();ids=np.flatnonzero(mask);inputs=np.load('accepted/accepted-actual-full-return-and-cap.npz')
    C=inputs['coeff'];work=full.Complete(raw,ids,inputs['centers'],inputs['scales'])
    z=work.geometry(C);M,res=work.linear(z);_,_,_,SS,SV,VV=work.ops
    nr=SS.shape[1];regularizer=1.e-4*(SS.T@SS+2*SV.T@SV+VV.T@VV)+1.e-6*sp.eye(nr)
    penalty=sp.block_diag([regularizer]*3,format='csr')
    p=Path('out');p.mkdir(exist_ok=True);result={}
    for name,use in [('membrane',False),('membrane-and-focal',True)]:
        nr=len(res) if use else 3*len(ids)
        A=M[:nr];r=res[:nr]
        solve=spsolve((A.T@A+penalty).tocsc(),A.T@r)
        dual=r-A@solve
        gradient=jetstress(work,z,dual,use)
        g0=native_boundary(1024,ids,gradient,name,p)
        # This residual belongs to a discrete regularized projection. Report the
        # remaining interior coefficient work instead of identifying it as an equilibrated membrane stress.
        # A uniform translation on the entire hemisphere is exactly the complement
        # of a constant hard displacement in the two-jet partition. This gives
        # an independent identity even when interior coefficient work is nonzero.
        aforce=(A.T@dual).reshape(3,-1)[:,-4]
        translation_error=np.asarray(g0['totals'][0])+aforce
        rotational_error=np.sum(np.cross(z[0],gradient),axis=(0,1))
        g0.update(translation_complement_error=translation_error.tolist(),
            complete_rigid_rotation_work=rotational_error.tolist(),virtual_residual=float(np.linalg.norm(r)),condensed_residual=float(np.linalg.norm(dual)),
            remaining_coefficient_work=float(np.linalg.norm(A.T@dual)),regularized_stationarity=float(np.linalg.norm(A.T@dual-penalty@solve)))
        result[name]=g0
    if Path('odd-input.npz').exists():
        index=int(sys.argv[1]);phase=float(sys.argv[2])
        result['true_nonplanar_trials']=true_trials(raw,mask,work,C,inputs,z,M,penalty,phase,index)
    (p/'actual-condensed-rim-load-summary.json').write_text(json.dumps(result,indent=2))
    print('WHOLECAP_CONDENSED_RIM_LOADS',json.dumps(result),flush=True)
if __name__=='__main__':main()
