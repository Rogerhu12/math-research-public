"""Use attained whole-cap focal and chord sites to build actual finite ambient changes."""
import json
from fractions import Fraction
from itertools import combinations_with_replacement
from pathlib import Path
import numpy as np

SIG=np.array([1.,1.,-1.])

def measures(Z,Z0,r,cylinder,return_rows=False):
    X,T=Z[:,0],Z[:,1:3]
    N=np.cross(T[:,0],T[:,1]);N/=np.linalg.norm(N,axis=1)[:,None]
    G=T@T.swapaxes(1,2);G0=Z0[:,1:3]@Z0[:,1:3].swapaxes(1,2)
    B=np.einsum('nki,ni->nk',Z[:,3:],N)[:,[0,1,1,2]].reshape(-1,2,2)
    u=np.linalg.inv(np.linalg.cholesky(G));u0=np.linalg.inv(np.linalg.cholesky(G0))
    spec,V0=np.linalg.eigh(u0@G@u0.swapaxes(1,2))
    kap,V=np.linalg.eigh(u@B@u.swapaxes(1,2))
    g=np.max(abs(spec-1.),axis=1);k=r*np.max(abs(kap),axis=1)
    allx=np.vstack([X,X*SIG]);dscore=np.zeros(len(X));ends=np.zeros(len(X),int)
    for lo in range(0,len(X),64):
        dd=allx[None]-X[lo:lo+64,None]
        sq=np.einsum('ijk,ijk->ij',dd,dd);dot=np.einsum('ijk,ik->ij',dd,N[lo:lo+64])
        sq[np.arange(len(dd)),lo+np.arange(len(dd))]=np.inf
        # The mesh has one actual pole. Every distinct material pair is checked.
        if np.any(sq<=0):raise ValueError('distinct complete-sphere points have zero distance')
        p=2*r*abs(dot)/sq
        ends[lo:lo+len(dd)]=p.argmax(axis=1);dscore[lo:lo+len(dd)]=p.max(axis=1)
    cyl,site=cylinder(np.vstack((Z,Z*SIG)))
    values=np.array([g.max(),k.max(),dscore.max(),cyl])
    if not return_rows:return values
    tang1=T.swapaxes(1,2)@(u.swapaxes(1,2)@V)
    tang0=T.swapaxes(1,2)@(u0.swapaxes(1,2)@V0)/np.sqrt(spec)[:,None,:]
    return values,dict(N=N,curvature=kap,gram=spec,curve_frame=tang1,gram_frame=tang0,
                endpoint=ends,dscore=dscore,gram_error=g,focal=k,space=allx,where=site)

def make_rows(Z,A,field,r,initial,width):
    X=Z[:,0];n=len(X);rows=[]
    allowed=X[:,2]>field.H+.08*r
    if initial:allowed&=np.linalg.norm(X,axis=1)<field.L[0]-.08*r
    for kind,score in (('focal',A['focal']),('chord',A['dscore']),('gram',A['gram_error'])):
        used=[]
        for i in np.argsort(-score):
            if not allowed[i]:continue
            if (kind!='gram' and score[i]<.96) or (kind=='gram' and score[i]<.20):break
            x=X[i];normal=A['N'][i];rad=min(width*r,.86*(x[2]-field.H))
            if initial:rad=min(rad,.86*(field.L[0]-np.linalg.norm(x)))
            if rad<.06*r or any(np.linalg.norm(x-q)<.48*rad for q in used):continue
            L=np.zeros((3,3));U=np.zeros((3,3));b=np.zeros(3)
            if kind=='focal':
                eig=A['curvature'][i];frame=A['curve_frame'][i]
                U=(frame*(np.clip(eig,-.94/r,.94/r)-eig))@frame.T
            if kind=='gram':
                eig=A['gram'][i];frame=A['gram_frame'][i]
                # Initial stretching has the opposite sign in the relative Gram.
                L=(frame*np.clip(1/np.sqrt(eig)-1.,-.12,.12))@frame.T
                if initial:continue
            if kind=='chord':
                d=A['space'][A['endpoint'][i]]-x;nd=normal@d;den=d@d
                direction=np.sign(nd)*normal-2*abs(nd)*d/den
                b=direction*min(.018*rad,.08*abs(nd))
            rows.append(dict(kind=kind,center=x.tolist(),radius=float(rad),normal=normal.tolist(),
                        linear=L.tolist(),quadratic=U.tolist(),shift=b.tolist(),site=int(i),raw_peak=float(score[i])))
            used.append(x)
            if len(used)>=4:break
    return rows

def displacement(Z,rows):
    X,T=Z[:,0],Z[:,1:3];ans=np.zeros_like(Z)
    for v in rows:
        x,N,L,U,b=[np.asarray(v[k]) for k in ('center','normal','linear','quadratic','shift')]
        R=v['radius'];h=X-x;mask=(h*h).sum(axis=1)<R**2
        if not np.any(mask):continue
        d=h[mask];cut=1.-(d*d).sum(axis=1)/R**2;chi=cut**4
        grad=-8*cut[:,None]**3*d/R**2
        hcut=48*cut[:,None,None]**2*d[:,:,None]*d[:,None,:]/R**4-8*cut[:,None,None]**3*np.eye(3)/R**2
        ud=d@U.T;F=b+d@L.T+.5*(d*ud).sum(axis=1)[:,None]*N
        J=L+N[None,:,None]*ud[:,None,:];M=chi[:,None,None]*J+F[:,:,None]*grad[:,None,:]
        S=Z[mask];D=T[mask];ans[mask,0]+=chi[:,None]*F
        ans[mask,1:]+=S[:,1:]@M.swapaxes(1,2)
        for l,(i,j) in enumerate(combinations_with_replacement(range(2),2),3):
            a,bj=D[:,i],D[:,j]
            actual=(chi*np.einsum('ni,ij,nj->n',a,U,bj))[:,None]*N
            actual+=np.einsum('ni,nij,nj->n',a,hcut,bj)[:,None]*F
            actual+=(a*grad).sum(1)[:,None]*np.einsum('nij,nj->ni',J,bj)
            actual+=(bj*grad).sum(1)[:,None]*np.einsum('nij,nj->ni',J,a)
            ans[mask,l]+=actual
    return ans

def cap_lip(rows):
    q=lambda x:Fraction.from_float(float(x))
    norm=lambda x:sum(abs(q(v)) for v in np.ravel(x))
    return sum(2*norm(a['shift'])/q(a['radius'])+3*norm(a['linear'])+
               2*q(a['radius'])*norm(a['quadratic'])*norm(a['normal']) for a in rows)

def main(registered,cylinder,times,r,field,output):
    times=np.asarray(times);audit=np.unique(np.r_[times,(times[:-1]+times[1:])/2])
    def mesh(n,m,offset):
        yy,vv=np.meshgrid(np.unique(np.r_[.001,.012,.065,.125,.42,.715,.954,.988,.9974,
              (np.arange(n)+offset)/n]),(np.arange(m)+offset)/m,indexing='ij')
        return np.vstack([np.c_[yy.ravel(),vv.ravel()],[1.,0.]])
    sites=np.vstack([mesh(13,31,.379)[:-1],mesh(17,39,.693)])
    ZA=[registered(float(t),sites) for t in audit]
    cylinders=[cylinder(float(t),sites) for t in audit]
    coeff_path=Path(output)/'actual-curvature-and-chord-repairs-at-the-restored-fifth-sphere-pole.json'
    prefix=[];history=[];parents=[v.copy() for v in ZA]
    def score(V):
        return float(V[0]+1.8*max(V[1]-1.,0)+1.3*max(V[2]-1.,0)+1.6*max(V[3],0.))
    def check(P):
        sections=np.stack([measures(z,P[0],r,cy) for z,cy in zip(P,cylinders)])
        return sections.max(axis=0),sections
    best,ss=check(parents)
    def save():
        tmp=coeff_path.with_suffix('.tmp');tmp.write_text(json.dumps({'times':times.tolist(),'initial_and_late_sections':'full physical XYZ with spatially protected lower collar','material':sites.tolist(),'source_input':'16511835721','accepted_world_layers':prefix,'independent_combined_mesh_max':best.tolist(),'sections':ss.tolist(),'trials':history},separators=(',',':')));tmp.replace(coeff_path)
    save();print('COMPLETE FIFTH AMBIENT BASE',best,flush=True)
    for epoch in range(4):
        rows_at=[measures(parents[2*i],parents[0],r,cylinders[2*i],True)[1] for i in range(len(times))]
        found=False
        for width in (1.0,.52,1.75):
            allrows=[make_rows(parents[2*i],a,field,r,i==0,width) for i,a in enumerate(rows_at)]
            for kinds in (('focal','chord','gram'),('focal','chord'),('gram',)):
                rows=[[v for v in batch if v['kind'] in kinds] for batch in allrows]
                bound=max(map(cap_lip,rows),default=Fraction())
                if not bound:continue
                # The coefficient is an exact power of two. Each actual layer is a
                # global diffeomorphism and fixes the protected waist and D0 ball boundary.
                start=0
                while bound/2**start>=Fraction(3,4):start+=1
                loads=[]
                for j,z in enumerate(parents):
                    a=displacement(z,rows[j//2])
                    if j%2:a=(a+displacement(z,rows[j//2+1]))/2
                    loads.append(a)
                for k in range(start,start+4):
                    gain=2.**-k;trial=[z+gain*d for z,d in zip(parents,loads)]
                    peak,section=check(trial);accept=score(peak)<score(best)-1e-9
                    history.append({'epoch':epoch,'width':width,'kinds':kinds,'gain':gain,'actual_max':peak.tolist(),'accepted':accept})
                    if accept:
                        parents=trial;best=peak;ss=section;prefix.append({'gain':gain,'knots':rows,'lip_upper':float(bound/2**k)+1e-15})
                        found=True;save();print('ATTAINED COMPLETE FIFTH AMBIENT WORLD',len(prefix),best,flush=True);break
                if found:break
            if found:break
        save()
        if not found:break

    if prefix:
        hold=mesh(21,49,.527);unseen=np.unique(np.r_[np.linspace(0.,1.,19),.041,.582,.839])
        allz=[];cys=[]
        for t in unseen:
            t=float(t);z=registered(t,hold);j=max(0,min(len(times)-2,np.searchsorted(times,t,side='right')-1))
            s=(t-times[j])/(times[j+1]-times[j])
            for layer in prefix:
                a=displacement(z,layer['knots'][j]);b=displacement(z,layer['knots'][j+1])
                z=z+layer['gain']*((1-s)*a+s*b)
            allz.append(z);cys.append(cylinder(t,hold))
        result=np.stack([measures(z,allz[0],r,cy) for z,cy in zip(allz,cys)])
        f=coeff_path.with_name('independent-spacetime-sites-after-broad-fifth-sphere-world-repairs.json')
        f.write_text(json.dumps({'times':unseen.tolist(),'sites':hold.tolist(),'physical_maxima':result.tolist(),
                    'complete_sample_peak':result.max(0).tolist(),'accepted_layers':len(prefix)}))
        print('INDEPENDENT COMPLETE FIFTH AMBIENT WORLD',len(prefix),result.max(0),flush=True)
