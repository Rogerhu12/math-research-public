"""Finite two-sided ball constraints on current, raw and retained material grids."""
import numpy as np

from r932_common_closed_phase_flow_and_visible_stationary_caps import rotate
from r935_closed_r937_core_and_two_true_wings import MIRROR
from r935_shallow_shell_full_diameter_and_both_ordered_ball_gates import assembly,Phase,closest_signed,RATIO
from r935_disconnected_hard_grips_and_bidirectional_whole_image_separation import separation
from r935_actual_whole_image_witness_and_signed_restoration_columns import triangle_sites
from r935_ordered_ball_and_reference_diameter_convex_cuts import diameter_pair
from r935_two_material_coordinates_on_the_actual_broad_shoulder_height import (
    EarlierCloud, composition, identity, map_jet
)
from r935_bounded_signed_contact_rows_and_close_material_pairs import C, label


class Cloud:
    def __init__(self, surface, grid, beta, chart=None, forwards=()):
        self.phase=Phase(surface,grid,beta)
        P=self.phase
        o=grid.observer
        body=assembly(surface,o.y,o.p,beta,max(4,o.order+3))
        self.full=body['V'];self.faces=body['faces']
        y,p=np.meshgrid(P.y,P.p+beta,indexing='ij')
        y=y.ravel();p=p.ravel()
        if chart is not None:
            if forwards:
                raise ValueError('a fixed material grid cannot also be an earlier raw grid')
            jet=chart.inverse(y,p)
        else:
            jet=identity(y,p)
            for op in forwards:
                u,t=jet[:,0].T
                jet=composition(map_jet(op,u,t),jet)
        self.jet=jet
        # Obtain the actual spatial rotation on row vectors from the same common six-jet routine.
        axes=np.zeros((3,6,3));axes[:,0]=np.eye(3)
        self.R=rotate(axes,beta)[:,0]

    def value(self,field,co):
        j=self.jet;u,p=j[:,0].T
        z=field.value(u,p,co)
        core=composition(z,j)@self.R
        P=self.phase
        out=self.full.copy()
        out[P.upper]+=core
        out[P.lower]+=core*MIRROR
        return out

    def delta(self,modes,ids,count=3):
        P=self.phase
        idx=np.asarray(ids,int);moving=P.iy[idx]>=0
        out=np.zeros((len(idx),modes.size,count,3))
        if np.any(moving):
            ix=idx[moving];k=P.iy[ix]*len(P.p)+P.ip[ix]
            j=self.jet[k];u,p=j[:,0].T
            q=modes.jets(u,p,count=count)
            parts=[q[:,:,:1],np.einsum('nij,nkjc->nkic',j[:,1:3],q[:,:,1:3])]
            if count==6:
                h=q[:,:,[3,4,4,5]].reshape(len(ix),modes.size,2,2,3)
                for zrow,(l,r) in enumerate(((1,1),(1,2),(2,2))):
                    v=(np.einsum('ni,nj,nkijc->nkc',j[:,l],j[:,r],h)
                       +np.einsum('ni,nkic->nkc',j[:,3+zrow],q[:,:,1:3]))
                    parts.append(v[:,:,None])
            z=np.concatenate(parts,axis=2)@self.R
            z[:,:,:,2]*=P.sign[ix,None,None]
            out[moving]=z
        return out


class PhysicalDomain:
    def __init__(self,name,grid,phases,source=None,prior=()):
        self.name=name
        self.grid=grid
        self.source=source;self.prior=list(prior)
        self.clouds=phases
        if phases[0].phase.beta!=0:
            raise ValueError('a physical domain needs its own zero-phase diameter')
        self.scale=RATIO
        self.pi_index=next(i for i,p in enumerate(phases) if p.phase.beta==np.pi)
        zero,other=phases[0],phases[self.pi_index]
        D,_=diameter_pair(zero.full[:,0])
        self.reference_witness=separation(dict(V=zero.full,faces=zero.faces),
             dict(V=other.full,faces=other.faces),.30*D+.001)['witness']

    def genuine_replay_debit(self,build,field,modes,x):
        co=modes.coefficients(x)
        Y=build(co)
        target=Y if self.source is None else EarlierCloud(self.source,self.prior+[Y])
        ans=[]
        for c in (self.clouds[0],self.clouds[-1]):
            phase=c.phase
            pred=c.value(field,co)
            units=pred[phase.upper]-c.full[phase.upper]
            order=np.argsort(np.linalg.norm(units.reshape(len(units),-1),axis=1))
            ids=np.unique(np.r_[np.arange(len(order))[::max(1,len(order)//9)],order[-7:]])
            iy,ip=np.unravel_index(ids,(len(phase.y),len(phase.p)))
            true=target.orbit(phase.y[iy],phase.p[ip],phase.beta)['six']
            ans.append(dict(phase=phase.beta,count=len(ids),maximum_per_jet=np.max(abs(true-pred[phase.upper[ids]]),axis=(0,2)).tolist()))
        return ans

    def read(self,field,modes,x,safety,limit,want_derivative,curv_goal=.985):
        co=modes.coefficients(x)
        Y0=self.clouds[0].value(field,co);Ypi=None
        D,di=diameter_pair(Y0[:,0]);tau=self.scale*D
        e=(Y0[di[0],0]-Y0[di[1],0])/D
        if want_derivative:
            d=self.clouds[0].delta(modes,di)
            dD=(d[0,:,0]-d[1,:,0])@e
        else:
            dD=None
        data=[];mats=[];vals=[];held=[];coincident=[];curvature=[];km=[];kv=[];kheld=[];raw_rows=[]
        for jj,c in enumerate(self.clouds):
            Y=Y0 if jj==0 else c.value(field,co)
            if jj==self.pi_index:Ypi=Y
            P=Y[:,0];T=Y[:,1:3]
            normal=np.cross(T[:,0],T[:,1])
            area=np.linalg.norm(normal,axis=1)
            if not np.isfinite(Y).all() or np.any(area<=0):
                raise ArithmeticError('one complete ordered-ball grid became singular')
            normal/=area[:,None]
            g=T@T.swapaxes(1,2)
            inv=np.linalg.inv(np.linalg.cholesky(g))
            S=Y[:,3:]
            ii=np.einsum('nic,nc->ni',S,normal)[:,[0,1,1,2]].reshape(-1,2,2)
            ks,axes=np.linalg.eigh(inv@ii@inv.swapaxes(1,2))
            peak=np.unravel_index(np.argmax(abs(ks)),ks.shape)
            curvature.append(dict(beta=float(c.phase.beta),tau_maximum=float(tau*abs(ks[peak])),
                material=label(c.phase,int(peak[0])),source=int(peak[0]),signed_principal=float(ks[peak]),
                principal_values=ks[peak[0]].tolist(),xyz=P[peak[0]].tolist()))
            if want_derivative:
                for jjk in (0,1):
                    k=ks[:,jjk]
                    ids=np.flatnonzero(tau*abs(k)>curv_goal)
                    if len(ids)>limit:
                        ids=ids[np.argsort(abs(k[ids]))[-limit:]]
                    if not len(ids):
                        continue
                    eigv=np.einsum('ni,nij->nj',axes[ids,:,jjk],inv[ids])
                    v0,v1=eigv.T
                    w=np.stack((v0*v0,2*v0*v1,v1*v1),axis=1)
                    H=np.einsum('ni,nic->nc',w,S[ids])
                    V=np.einsum('ni,nic->nc',eigv,T[ids])
                    gamma=np.linalg.solve(g[ids],T[ids]@H[:,:,None])[:,:,0]
                    U=c.delta(modes,ids,6)
                    cov=(np.einsum('ni,nkic->nkc',w,U[:,:,3:])
                         -np.einsum('ni,nkic->nkc',gamma,U[:,:,1:3]))
                    dV=np.einsum('ni,nkic->nkc',eigv,U[:,:,1:3])
                    grad=(np.einsum('nc,nkc->nk',normal[ids],cov)
                          -2*k[ids,None]*np.einsum('nc,nkc->nk',V,dV))
                    rate=tau*abs(k[ids])
                    J=tau*np.sign(k[ids,None])*grad+self.scale*abs(k[ids,None])*dD
                    kv.append(rate-curv_goal);km.append(J)
                    a=int(np.argmax(rate))
                    kheld.append((jj,int(ids[a]),eigv[a].copy(),di,np.sign(k[ids[a]]),float(rate[a]),J[a].copy()))
            for sign,target,raw in closest_signed(Y,D):
                d=P[target]-P;dd=np.einsum('ic,ic->i',d,d)
                close=np.flatnonzero(dd<=1.e-26)
                for i in close:
                    coincident.append(dict(phase=c.phase.beta,source=label(c.phase,int(i)),
                        partner=label(c.phase,int(target[i])),xyz=P[i].tolist(),squared_chord=float(dd[i])))
                den=dd+C*tau*tau
                nd=np.einsum('ic,ic->i',normal,d)
                ratio=(2*sign*tau*nd-safety*dd)/den
                worst=int(np.argmax(raw));im=int(np.argmax(ratio))
                data.append(dict(beta=float(c.phase.beta),sign=int(sign),squared_debit=float(raw[worst]),
                     source=int(worst),target=int(target[worst]),source_label=label(c.phase,worst),
                     target_label=label(c.phase,int(target[worst])),source_xyz=P[worst].tolist(),target_xyz=P[target[worst]].tolist(),
                     worst_selected_normalized=float(ratio[im]),normalized_labels=[int(im),int(target[im])]))
                if not want_derivative:
                    continue
                ids=np.flatnonzero(ratio>0.)
                if len(ids)>limit:
                    ids=ids[np.argsort(ratio[ids])[-limit:]]
                ids=np.union1d(ids, [worst])
                # The raw maximizer is explicitly retained even if it is outside the buffer;
                # the active-set derivative check uses its own radius and its two fixed labels.
                t=T[ids];n=normal[ids];sep=d[ids];ds=den[ids];q=ratio[ids]
                a=c.delta(modes,ids);b=c.delta(modes,target[ids])
                delta=b[:,:,0]-a[:,:,0]
                proj=np.linalg.solve(t@t.swapaxes(-1,-2),(t@sep[:,:,None]))[:,:,0]
                dn_dot_d=-np.einsum('ni,nc,nkic->nk',proj,n,a[:,:,1:3])
                dnd=np.einsum('nc,nkc->nk',n,delta)+dn_dot_d
                ddd=2*np.einsum('nc,nkc->nk',sep,delta)
                grad=(2*sign*tau*dnd-(safety+q)[:,None]*ddd
                      +(self.scale*(2*sign*nd[ids]-2*C*tau*q))[:,None]*dD)/ds[:,None]
                raw_grad=(2*sign*tau*dnd-ddd
                          + (2*sign*self.scale*nd[ids])[:,None]*dD)
                raw_rows.append((jj,int(sign),raw[ids].copy(),raw_grad))
                j=int(np.flatnonzero(ids==worst)[0])
                held.append((jj,sign,int(worst),int(target[worst]),di,float(q[j]),grad[j].copy()))
                good=q>0.
                if np.any(good):
                    mats.append(grad[good]);vals.append(q[good])
        w0=self.reference_witness
        macro=dict(witness=w0,distance=None,required=.30*D);macro_rows=[];held_macro=None
        if w0 is not None:
            i=int(w0['index']);source,target=(0,self.pi_index) if w0['direction']==0 else (self.pi_index,0)
            u,v=(Y0,Ypi) if source==0 else (Ypi,Y0)
            cf=self.clouds[target];tri=cf.faces;dist,bary=triangle_sites(u[i,0],v[:,0],tri)
            best=int(np.argmin(dist));macro.update(distance=float(dist[best]),closest_face=int(best),
                vertices=tri[best].tolist(),weights=bary[best].tolist(),source_xyz=u[i,0].tolist())
            if want_derivative:
                choice=np.argsort(dist)[:12];choice=choice[dist[choice]<dist[best]+.006]
                a=self.clouds[source].delta(modes,[i])[0,:,0]
                for j in choice:
                    if dist[j]<=1.e-13:continue
                    verts=tri[j];b=bary[j];n=(u[i,0]-b@v[verts,0])/dist[j]
                    tangent=a-np.einsum('v,vkc->kc',b,cf.delta(modes,verts)[:,:,0])
                    row=.30*dD-tangent@n
                    macro_rows.append((float(.30*D-dist[j]),row))
                    if int(j)==best:
                        held_macro=(source,target,i,verts,b,di,row)
        out=dict(name=self.name,rows=data,diameter=float(D),diameter_labels=list(di),macro=macro,
                 worst_raw=max(d['squared_debit'] for d in data),suspect_coincidences=coincident,
                 curvature=curvature,tau_k=max(t['tau_maximum'] for t in curvature))
        return out,dD,mats,vals,held,km,kv,kheld,raw_rows,macro_rows,held_macro

    def fixed_macro(self,field,modes,x,record):
        source,target,i,vs,b,di,_=record
        co=modes.coefficients(x);V0=self.clouds[0].value(field,co);Vp=self.clouds[self.pi_index].value(field,co)
        D=np.linalg.norm(V0[di[0],0]-V0[di[1],0]);u,v=(V0,Vp) if source==0 else (Vp,V0)
        return .30*D-np.linalg.norm(u[i,0]-b@v[vs,0])

    def fixed_curvature(self,field,modes,x,record):
        jj,i,v,di,sg,_,_=record
        co=modes.coefficients(x);z=self.clouds[0].value(field,co)
        tau=self.scale*np.linalg.norm(z[di[0],0]-z[di[1],0])
        Y=z if jj==0 else self.clouds[jj].value(field,co)
        T=Y[i,1:3];n=np.cross(T[0],T[1]);n/=np.linalg.norm(n)
        w=np.array([v[0]**2,2*v[0]*v[1],v[1]**2]);t=v@T
        return sg*tau*np.dot(n,w@Y[i,3:])/np.dot(t,t)

    def fixed_value(self,field,modes,x,safety,record):
        jj,sign,i,k,di,_,_=record;co=modes.coefficients(x)
        z=self.clouds[0].value(field,co)
        tau=self.scale*np.linalg.norm(z[di[0],0]-z[di[1],0])
        Y=z if jj==0 else self.clouds[jj].value(field,co)
        d=Y[k,0]-Y[i,0];t=Y[i,1:3];n=np.cross(t[0],t[1]);n/=np.linalg.norm(n)
        dd=d@d
        return (2*sign*tau*(n@d)-safety*dd)/(dd+C*tau*tau)


def domains(S,chain,current,chart,grid,phases):
    if chain[-1] is not S:
        raise ValueError('the last actual connected surface must be the parent')
    beta=sorted(set(float(x) for x in phases))
    if not beta or beta[0]!=0.:
        raise ValueError('missing real phase-zero diameter')
    out=[]
    def attach(name,surface,chart=None,forward=(),source=None):
        q=[Cloud(surface,grid,b,chart,forward) for b in beta]
        out.append(PhysicalDomain(name,grid,q,source,forward))
    identity_chart=not np.any(chart.rr) and not np.any(chart.angular.q)
    if not identity_chart:
        attach('new fixed material',current,chart)
    for i,z in enumerate(chain):
        ops=chain[i+1:]
        old=EarlierCloud(z,ops) if ops else z
        attach('retained raw '+str(i),old,forward=ops,source=z)
    return out
