"""Close the saved signed-curvature common sleeve on a complete sphere at its actual material rim."""
from pathlib import Path
import json,sys
import numpy as np
from flint import arb
import chart,area,deep
from chart import J,arrays,ds,add,scale,un,cross,rt
from deep import rat
from scipy.spatial import ConvexHull
out=Path('closed');out.mkdir(exist_ok=True)
def proof_path():
    q=deep.Q;r=deep.R;rr=deep.S
    def axis(t):
        t=arb(t);l,m,h,cz,b=deep.parms(t);F,N=deep.up(t,q*q,arb.pi());D=[-N[2],arb(0),N[0]]
        A=[x-r*n-(cz if i==2 else 0) for i,(x,n) in enumerate(zip(F,N))]
        dd=deep.dot(A,D);L=-dd+(dd*dd+b*b-sum(deep.sq(x) for x in A)).sqrt()
        B=[(x+L*y)/b for x,y in zip(A,D)];return F,N,D,L,B
    F,N,D,L,A=axis(0);G,M,V,_,_=axis(1)
    upper=[x+L*y for x,y in zip(G,V)]
    # Lower square material angle u=116*2pi/256 has native (x,y)=(-.72,.28125).
    v=arb.atan2(rat(9,32),-rat(18,25));star,P,B,nn=area.lowroot(arb(0),v);B=area.vv(B);nn=area.vv(nn)
    lo_end,_=deep.neg(arb(1),star*v.cos(),star*v.sin(),96)
    ph=deep.rot(B,deep.spin(arb(0)));h=rat(-1,5).acos()
    az=(-ph[0]/(ph[0]*ph[0]+ph[1]*ph[1]).sqrt()).acos()
    act=rat(463,200)*(abs(A[2].acos()-h)+abs(B[2].acos()-h)+h.sin()*az)+r*(deep.dot(N,A).acos()+deep.dot(nn,B).acos())
    chord=deep.norm([x-y for x,y in zip(upper,lo_end)])
    assert act<rat(11,5) and chord>rat(39,10)
    return dict(initial_path_upper=str(act),terminal_chord_lower=str(chord),division_labels=[128,116],denominator=256,original_lower_native_radius=str(star))
def spectral(v,n=1):
    N=len(v);k=(1j*np.arange(N//2+1))**n
    if n%2:k[-1]=0
    return np.fft.irfft(k[:,None]*np.fft.rfft(v,axis=0),n=N,axis=0)
def axisjets(vec,which,u):
    n=len(vec);idx=np.rint((u.v%(2*np.pi))*n/(2*np.pi)).astype(int)%n
    if np.max(np.abs(np.exp(1j*u.v)-np.exp(2j*np.pi*idx/n)))>1e-10:raise ValueError('unaligned material sample')
    v=vec if which==0 else spectral(vec,which);a=spectral(vec,which+1);b=spectral(vec,which+2)
    return [u.un(v[idx,i],a[idx,i],b[idx,i]) for i in range(3)]
def outer_curve(F,N):
    def curve(t,u):
        X=axisjets(F,0,u);nn=axisjets(N,0,u);nin=axisjets(N,1,u)
        D=un(cross(nin,nn));A=add(X,nn,-.465);A[2]-=-1.12+.6*t
        z=ds(D,A);L=-z+rt(z*z+1.85**2-ds(A,A))
        P=add(A,D,L);B=scale(P,1/1.85);P[2]+=-1.12+.6*t
        return X,nn,D,L,P,B
    return curve
def donor(t,m):
    from evolve import hard
    u=J((np.arange(m)*2*np.pi/m)[None,:],u=np.ones((1,m)))
    r=J(np.linspace(0,.054,65)[:,None],x=np.ones((65,1)))
    F,N=hard(t,r,u);return arrays(F,(65,m))[...,0,:],arrays(N,(65,m))[...,0,:]
def saddle(t,m):
    z=np.linspace(-1,1,65)[:,None];u=J(np.arange(m)[None,:]*2*np.pi/m)
    # Same square boundary labels as the moving lower graph's final radial edge.
    a,b,_,_,_,_,_=chart.low(t,u)
    F,N=chart.bottom(t,b*chart.cs(a)*z,b*chart.sn(a)*z)
    return arrays(F,(65,m))[...,0,:],arrays(N,(65,m))[...,0,:]
def face_ring(x,flip=False):
    v,m=x.shape[:2];idx=np.arange(v*m).reshape(v,m);q=np.roll(idx,-1,axis=1)
    a,b,c,d=idx[:-1].ravel(),idx[1:].ravel(),q[:-1].ravel(),q[1:].ravel()
    return np.vstack((np.c_[a,b,c],np.c_[c,b,d]))
def main():
    case=sys.argv[1]
    if case=='oldpair':
        rep=proof_path();print(json.dumps(rep,indent=2));(out/'old-extended-pair-exact.json').write_text(json.dumps(rep));return
    t=float(case);file=next(Path('input').rglob(f'whole-common-sleeve-shoulder-{t:.2f}.npz'));raw=np.load(file)
    cert=[]
    for width in [.001,.002,.003]:
        ii=np.argmin(np.abs(raw['s']-width))
        if abs(raw['s'][ii]-width)>1e-8:continue
        F=raw['W'][ii,:,0];ns=raw['N'][ii];chart.curve=outer_curve(F,ns)
        for n,m in [(10,96),(20,192),(40,384)]:
            try:W,N,G,II,k,st=chart.patches(t,n,m)
            except (ValueError,np.linalg.LinAlgError) as err:
                cert.append(dict(sleeve_width=width,grid=[n,m],passes_all_sampled_geometry=False,failure=str(err)));continue
            HH,HN=donor(t,m);SH,SN=saddle(t,m);cen=np.array([0.,0.,-1.12+.60*t])
            sl0=raw['W'][:ii+1,::384//m];slF=sl0[...,0,:];slN=raw['N'][:ii+1,::384//m]
            parts=[(HH,HN),(slF,slN),(W[...,0,:],N),(SH,SN)]
            support=[float(np.sum((Y-cen)*A,axis=-1).min()) for Y,A in parts]
            radii=[float(np.linalg.norm(Y-cen,axis=-1).max()) for Y,A in parts]
            aeq=np.linalg.norm(slF-.465*slN-cen,axis=-1)
            ts=np.concatenate((HH[-1],slF[-1],W[0,0,:,0],W[-1,-1,:,0]));seams=[float(np.abs(HH[-1]-slF[0]).max()),float(np.abs(slF[-1]-W[0,0,:,0]).max()),
                float(np.abs(SH[-1]-W[-1,-1,:,0]).max())]
            inside=float(np.max(aeq));eig=float(np.linalg.eigvalsh(raw['II'][:ii+1]).__abs__().max())
            st.update(sleeve_width=width,cap_sleeve_outer_saddle_min_support=support,outer_bound_radii=radii,
                      two_true_hard_rim_and_sleeve_seams=seams,sleeve_core_radius_max=inside,whole_sample_kmax=max(eig,st['max_principal']),grid=[n,m])
            if not(max(seams)<2e-9 and min(support)>.464 and max(radii)<2.315000001 and inside<1.85 and st['whole_sample_kmax']<1/.464):
                st['passes_all_sampled_geometry']=False
            else:st['passes_all_sampled_geometry']=True
            if m==384 and width==.002:
                # A full triangulated sphere, ordered from one true pole to the other.
                # The rectangular saddle disk closes with homothetic copies of its boundary.
                uv=J((np.arange(m)*2*np.pi/m)[None,:]);a,b,_,_,_,_,_=chart.low(t,uv)
                j=J(np.linspace(1,0,65)[:,None]);Y,M=chart.bottom(t,j*b*chart.cs(a),j*b*chart.sn(a))
                Y=arrays(Y,(65,m))[...,0,:];M=arrays(M,(65,m))[...,0,:]
                whole=np.concatenate([HH,slF[1:],W[0,1:,:,0],*[p[1:,:,0] for p in W[1:]],Y[1:]])
                normals=np.concatenate([HN,slN[1:],N[0,1:],*[p[1:] for p in N[1:]],M[1:]])
                nr=whole.shape[0];vtx=np.vstack((whole[0,0],whole[1:-1].reshape(-1,3),whole[-1,0]));nrm=np.vstack((normals[0,0],normals[1:-1].reshape(-1,3),normals[-1,0]))
                ids=np.arange((nr-2)*m).reshape(-1,m)+1;nf=face_ring(whole[1:-1])+1
                nf=np.vstack((np.c_[np.zeros(m,dtype=int),ids[0],np.roll(ids[0],-1)],nf,np.c_[ids[-1],np.full(m,len(vtx)-1),np.roll(ids[-1],-1)]))
                A=vtx[nf[:,0]];B=vtx[nf[:,1]];C=vtx[nf[:,2]];dotprod=np.einsum('...i,...i->...',np.cross(B-A,C-A),nrm[nf[:,0]]+nrm[nf[:,1]]+nrm[nf[:,2]])
                nf[dotprod<0]=nf[dotprod<0,::-1]
                np.savez_compressed(out/'complete-new-signed-sleeve-upper-and-lower-patches-and-closed-exterior.npz',world=vtx,normals=nrm,faces=nf,
                    actual_exterior_two_jets=W,actual_exterior_normals=N,actual_exterior_G=G,actual_exterior_II=II,whole_sleeve_W=sl0,whole_sleeve_N=slN,radii=raw['s'][:ii+1],phase=t)
                st['complete_world_counts']=list(map(int,[len(vtx),len(nf)]))
            cert.append(st)
    print(json.dumps({'phase':t,'finest':[s for s in cert if s['grid'][1]==384]},indent=2))
    (out/'whole-changed-body-and-sleeve-checks.json').write_text(json.dumps(cert,indent=2))
if __name__=='__main__':main()
