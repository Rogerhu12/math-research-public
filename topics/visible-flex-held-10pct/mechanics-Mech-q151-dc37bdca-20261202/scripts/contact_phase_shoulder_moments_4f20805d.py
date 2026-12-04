"""Exact finite trigonometric moment contraction for the bulk shoulder part of a held-shell material Hessian."""
from time import monotonic
import resource
import numpy as np
from scipy.special import sph_harm_y


def cardinal(delta,count):
    """Periodic cardinal functions on an odd, equispaced lattice for degree (count-1)/2."""
    wrapped=(delta+np.pi)%(2*np.pi)-np.pi
    return np.sinc(count*wrapped/(2*np.pi))/np.sinc(wrapped/(2*np.pi))


def periodic_basis(K,M):
    count=4*(M+K-1)+1
    angle=2*np.pi*(np.arange(count)+.25)/count
    reflected=angle>np.pi
    polar=np.where(reflected,2*np.pi-angle,angle)
    powers=np.r_[0,np.repeat(np.arange(1,M+1),2)]
    radial=np.empty((3,count,M+1,K))
    for m in range(M+1):
        for j in range(K):
            f,g,h=sph_harm_y(m+j,m,polar,0.,diff_n=2)
            for d,v in enumerate((f.real,g.real[:,0],h.real[:,0,0])):
                radial[d,:,m,j]=np.where(reflected,(-1)**(m+d)*v,v)
    return angle,[v[:,powers,:] for v in radial],powers


def harmonics(u,modes):
    sine=np.r_[False,np.tile([False,True],(len(modes)-1)//2)]
    return [np.where(sine[None,:],np.sin(u[:,None]*modes+j*np.pi/2),
                     np.cos(u[:,None]*modes+j*np.pi/2))*modes**j for j in range(3)]


def bulk_matrix(weights,radial,angular,derivatives,working_bytes):
    """Full matrix in the original (harmonic, radial, Cartesian) coefficient order."""
    nr,nt=weights.shape[:2];nm,K=radial[0].shape[1:];bulk=3*nm*K
    h=np.zeros((nm,nm,3,3,K,K));products={}
    width=max(1,min(nm,working_bytes//max(1,nm*9*nr*K*8)))
    for i,(di,ui) in enumerate(derivatives):
        left=radial[di].transpose(1,2,0)[:,None,None,None,:,:]
        for j,(dj,uj) in enumerate(derivatives):
            key=(ui,uj)
            if key not in products:
                products[key]=(angular[ui][:,:,None]*angular[uj][:,None,:]).reshape(nt,nm*nm)
            node=weights[:,:,3*i:3*i+3,3*j:3*j+3].transpose(0,2,3,1).reshape(nr*9,nt)
            moment=(node@products[key]).reshape(nr,3,3,nm,nm).transpose(3,4,1,2,0)
            right=radial[dj].transpose(1,0,2)[None,:,None,None,:,:]
            for start in range(0,nm,width):
                band=slice(start,min(start+width,nm))
                h[band]+=left[band]@(moment[band,...,None]*right)
    return h.transpose(0,4,2,1,5,3).reshape(bulk,bulk)


def enrichment(block,L):
    """All mixed and extra-extra contributions on the actual source nodes; retain both matrix orientations."""
    b=block.basis;nr,nt=L.shape[:2];na=len(b.extra);nb=b.size
    f=np.stack([v[1:].transpose(1,2,0,3).reshape(nr,nt,15) for v in b.extra],axis=-1)
    right=L@f;left=L.swapaxes(-1,-2)@f
    columns=np.empty((nb,na));rows=np.empty((na,nb))
    for k in range(na):
        columns[:,k]=b.adj(right[:,:,:,k].reshape(nr,nt,5,3).transpose(2,0,1,3))[:nb]
        rows[k]=b.adj(left[:,:,:,k].reshape(nr,nt,5,3).transpose(2,0,1,3))[:nb]
    return columns,rows,f.reshape(-1,na).T@right.reshape(-1,na)


def checked_matrix(H,reference,W):
    diff=H-reference
    def errors(a,b):
        return (float(np.linalg.norm(a)/max(np.linalg.norm(b),np.finfo(float).tiny)),float(np.max(abs(a))))
    rel,absolute=errors(diff,reference);rr,aa=errors(W.T@diff@W,W.T@reference@W)
    if not np.isfinite([rel,absolute,rr,aa]).all() or (rel>2.e-11 and absolute>1.e-11) or (rr>2.e-8 and aa>1.e-11):
        raise ValueError('Shoulder moment contraction differs from complete original physical or allowed matrix')
    return dict(physical_relative_Frobenius=rel,physical_max_abs=absolute,allowed_relative_Frobenius=rr,allowed_max_abs=aa)


class ShoulderMomentTangent:
    """All source tiles still evaluate their current weighted nonlinear 15x15 local material derivative."""
    def __init__(self,stream,record,working_mib=64):
        self.stream,self.record=stream,record
        self.working_bytes=int(working_mib*2**20);self.calibrated=set();self.disabled=False

    def __getattr__(self,name):return getattr(self.stream,name)

    def tangent(self,x,W):
        if self.disabled:return self.stream.tangent(x,W)
        try:return self._tangent(x,W)
        except TimeoutError:raise
        except (ValueError,ArithmeticError,RuntimeError,IndexError,TypeError,MemoryError) as e:
            self.disabled=True
            self.record(dict(status='shoulder moment tangent rejected; original stream used',
                             error=type(e).__name__,message=str(e)[:360]))
        return self.stream.tangent(x,W)

    def _tangent(self,x,W):
        from q151_ritz import ORD,HALF
        from contact_grouped_material_tangent_4f20805d import checked_action
        from koiter_block_tangent_kernel_4f20805d import local_material_tangent,cartesian_tangent
        start=monotonic();s=self.stream;K,M=s.old.K,s.old.M;nt=len(s.u);nu=4*M+1
        if s.en is not None or s.rule['kind']!='source' or nt<nu or nt%2 or K<2 or M<1:
            raise ValueError('Expected an explicit enriched spherical-harmonic source stream')
        az=harmonics(s.u,np.r_[0,np.repeat(np.arange(1,M+1),2)])
        t,B,m=periodic_basis(K,M);u=2*np.pi*np.arange(nu)/nu
        angles=harmonics(u,m);nr=len(t);nb=3*len(m)*K
        if x.shape!=(nb+27,) or W.shape[0]!=len(x) or len(s.old.basis.extra)!=27:
            raise ValueError('Expected all 15 old and 12 added phase enrichments')
        derivatives=ORD[1:];degrees=np.repeat([v[0] for v in derivatives],3)
        shape=(nr,nu,15,15);moments=np.zeros(shape)
        full=np.zeros((len(x),len(x)));probe=W@np.cos(.713*np.arange(W.shape[1]))/np.sqrt(W.shape[1])
        direct_sum=np.zeros_like(x);cal_key=(K,M,nt,W.shape[1],s.rule['order']);need=cal_key not in self.calibrated
        old_ref=np.zeros_like(full) if need else None;cal_tail=np.zeros_like(full) if need else None
        cal_weights=np.zeros(shape) if need else None;cal_ids=[];calibration=None
        max_basis=0.;max_hvp=0.;counts={'shoulder':0,'cap':0}
        for index,(chart,side,q,_) in enumerate(s.schedule):
            s.guard();block,_=s.explicit_block(index);bs=block.basis;counts[chart]+=len(q)
            direct=block.hessian_action(x)(probe);direct_sum+=direct
            if chart=='cap':
                H=cartesian_tangent(block,x)
                max_hvp=max(max_hvp,checked_action(H@probe,direct,'original polar cap'))
                full+=H
                continue
            if chart!='shoulder':raise ValueError('Unexpected shell chart')
            if any(not np.array_equal(h,a) for h,a in zip(bs.H,az)):raise ValueError('Loaded angular functions differ')
            L=local_material_tangent(block,x)
            if L.shape!=(len(q),nt,15,15):raise ValueError('Different local material derivative layout')
            y=bs.apply(probe)[1:].transpose(1,2,0,3).reshape(len(q),nt,15)
            hvp=bs.adj((L@y[...,None])[...,0].reshape(len(q),nt,5,3).transpose(2,0,1,3))
            max_hvp=max(max_hvp,checked_action(hvp,direct,'original shoulder tile'))
            slope=-side*np.pi/(2*HALF);polar=np.pi/2+slope*q
            interp=cardinal(polar[:,None]-t[None,:],nr)
            for k in range(3):
                recon=(interp@B[k].reshape(nr,-1)).reshape(bs.B[k].shape)*slope**k
                err=float(np.max(abs(recon-bs.B[k]))/max(1.,np.max(abs(bs.B[k]))))
                if not np.isfinite(err) or err>2.e-11:raise ValueError('Actual shoulder trial derivative is outside the registered finite span')
                max_basis=max(max_basis,err)
            # Products of two retained angular harmonics need frequencies up to 2M. Preserve their
            # original nodal DFT moments, including any contribution aliased on that original rule.
            weighted=np.fft.irfft(np.fft.rfft(L,axis=1)[:,:2*M+1],n=nu,axis=1)
            scale=slope**degrees
            weighted*=scale[None,None,:,None]*scale[None,None,None,:]
            projection=(interp.T@weighted.reshape(len(q),-1)).reshape(shape)
            moments+=projection
            cc,rr,ee=enrichment(block,L)
            full[:nb,nb:]+=cc;full[nb:,:nb]+=rr;full[nb:,nb:]+=ee
            if need:
                cal_weights+=projection
                cal_tail[:nb,nb:]+=cc;cal_tail[nb:,:nb]+=rr;cal_tail[nb:,nb:]+=ee
                old_ref+=cartesian_tangent(block,x);cal_ids.append(index)
                if len(cal_ids)==2:
                    cal_tail[:nb,:nb]=bulk_matrix(cal_weights,B,angles,derivatives,self.working_bytes)
                    calibration=checked_matrix(cal_tail,old_ref,W)
                    self.record(dict(status='initial complete shoulder matrices checked',source_tiles=cal_ids,calibration=calibration))
                    old_ref=cal_tail=cal_weights=None;need=False;self.calibrated.add(cal_key)
        if need:raise ValueError('Missing two shoulder tiles for actual matrix calibration')
        full[:nb,:nb]+=bulk_matrix(moments,B,angles,derivatives,self.working_bytes)
        whole=checked_action(full@probe,direct_sum,'all physical shoulder and cap nodes')
        allowed=W.T@full@W
        self.record(dict(status='complete',physical_dimension=len(x),allowed_dimension=W.shape[1],source_rule=s.rule,
                         original_rings=counts,original_angular=nt,shoulder_moment_shape=[nr,nu],max_actual_basis_error=max_basis,
                         max_original_tile_HVP_relative=max_hvp,whole_HVP_relative=whole,first_actual_full_matrix=calibration,
                         elapsed_s=monotonic()-start,peak_process_rss_KiB=float(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss),
                         scope='Signed finite nodal moment contraction on shoulders only. All 27 enrichment fields and both polar caps are integrated at their original material nodes.'))
        return allowed,max(max_hvp,whole)
