"""Reconstruct the q151 source-only F5 extension and stream its native-rank audit."""
import argparse
import hashlib
import json
import os
import resource
import sys
import tempfile
import time
from pathlib import Path

for key in ('OPENBLAS_NUM_THREADS','OMP_NUM_THREADS','MKL_NUM_THREADS','BLIS_NUM_THREADS'):
    os.environ[key]='1'

import numpy as np
import scipy


def sha(path):
    with Path(path).open('rb') as f:
        return hashlib.file_digest(f,'sha256').hexdigest()


def save(path,data):
    temp=path.with_name(path.name+'.tmp')
    temp.write_text(json.dumps(data,allow_nan=False,indent=2)+'\n')
    temp.replace(path)


def groups(shell):
    for side in (-1,1):
        for chart in ('shoulder','cap'):
            idx=np.flatnonzero((shell.grid.side==side)&((shell.grid.dq<0)==(chart=='shoulder')))
            yield chart,side,idx


def old_columns(extra,rows=None):
    if rows is None:
        return np.column_stack([m.ravel() for m in extra])
    return np.column_stack([m[:,rows].ravel() for m in extra])


def qr_add(compact,block):
    part=np.linalg.qr(block,mode='r')
    return part if compact is None else np.linalg.qr(np.vstack((compact,part)),mode='r')


def relative_operator(target,error):
    _,s,vt=np.linalg.svd(target,full_matrices=False)
    cutoff=s[0]*max(target.shape)*np.finfo(float).eps
    rank=int(np.sum(s>cutoff))
    val=(float(np.linalg.norm((error@vt.T)/s,ord=2)) if rank==target.shape[1] else None)
    return dict(rank=rank,relative_operator_norm=val,min_target_singular=float(s[-1]),
                max_column_absolute=float(np.max(np.linalg.norm(error,axis=0))))


class Spectrum:
    """Positive even source frequencies plus NumPy's single negative Nyquist mode."""
    def __init__(self,geometry,components):
        self.geometry=geometry
        self.components=components
        self.count=256
        self.k=np.r_[np.arange(2,128,2),-128]
        self.ncol=2*len(self.k)
        self.source_angles=np.arange(self.count)*2*np.pi/self.count

    def weights(self,alpha_deg):
        a=self.k*np.deg2rad(alpha_deg)
        return np.stack((np.cos(a)-1,np.sin(a)),axis=1).ravel()

    def spectra(self,chart,q,side):
        rings=[]
        for z in q:
            y=np.asarray(self.geometry.jets(chart,[z],self.source_angles,side=side,markers=False))*150/self.geometry.height
            rings.append(np.fft.fft(self.components(y,self.source_angles),axis=2)/self.count)
        return np.concatenate(rings,axis=1)

    def columns(self,spec,u,native=False):
        n=len(u)
        out=np.empty((6,spec.shape[1],n,3,self.ncol))
        for j,k in enumerate(self.k):
            coeff=spec[:,:,k%self.count:k%self.count+1]
            if native:
                folded=np.zeros((6,spec.shape[1],n,3),complex)
                folded[:,:,k%n]=coeff[:,:,0]
                wave=np.fft.ifft(folded,axis=2)*n
            else:
                wave=coeff*np.exp(1j*k*u)[None,None,:,None]
            wave=self.components(wave,u,True)
            scale=1. if k<0 else 2.
            out[...,2*j]=scale*wave.real
            out[...,2*j+1]=scale*wave.imag
        return out.reshape(-1,self.ncol)


def fit_factor(shell,sp):
    g=shell.grid
    compact=None
    area=0.
    for chart,side,rows in groups(shell):
        for idx in np.array_split(rows,max(1,(len(rows)+3)//4)):
            q=g.q[idx]
            spec=sp.spectra(chart,q,side)
            for shift in (0.,.375):
                u=g.u+shift*2*np.pi/g.nt
                if shift==0:
                    old=old_columns(shell.basis.extra,idx)
                    jac=np.linalg.norm(np.cross(g.y0[1,idx],g.y0[2,idx]),axis=-1)
                else:
                    view=shell.sample(chart,q,u,side)
                    old=old_columns(view.basis.extra)
                    jac=np.linalg.norm(np.cross(view.grid.y0[1],view.grid.y0[2]),axis=-1)
                weight=jac*g.w[idx,None]*np.pi/g.nt
                area+=weight.sum()
                raw=sp.columns(spec,u)
                block=np.column_stack((old,raw)).reshape(6,len(q),len(u),3,-1)
                block*=np.sqrt(weight/shell.area)[None,:,:,None,None]
                compact=qr_add(compact,block.reshape(-1,block.shape[-1]))
    return compact,float(area/shell.area)


class Completion:
    def __init__(self,legacy,f,sp,extra,threshold):
        self.sp=sp
        angles=np.arange(2.5,180.,2.5)
        snapshots=np.column_stack([sp.weights(a) for a in angles])
        _,s,vr=np.linalg.svd(f@snapshots,full_matrices=False)
        if np.sum(s>s[0]*max(f.shape[0],71)*np.finfo(float).eps)!=71:
            raise ValueError('Sampled source rank differs')
        self.unit=(snapshots@vr.T)/s
        self.sample_coeff=s[:,None]*vr
        sampled=f@self.unit
        proj=sampled.T@f
        _,s2,v2=np.linalg.svd(f-sampled@proj,full_matrices=False)
        ext=(np.eye(f.shape[1])-self.unit@proj)@v2[:extra].T/s2[:extra]
        initial=np.column_stack((self.unit,ext))
        _,s3,v3=np.linalg.svd(f@initial,full_matrices=False)
        white=v3.T/s3
        fields=f@(initial@white)
        old_fit=np.linalg.lstsq(legacy,fields,rcond=None)[0]
        _,self.sines,v4=np.linalg.svd(fields-legacy@old_fit,full_matrices=False)
        change=white@v4.T
        self.modes=initial@change
        self.r=int(np.sum(self.sines>threshold))
        self.old_tail=old_fit@v4[self.r:].T
        self.any_coeff=np.linalg.lstsq(f@self.modes,f,rcond=None)[0]
        exact=np.zeros((len(s3),71))
        exact[:71]=np.eye(71)
        self.exact=np.linalg.solve(change,exact)
        self.unit_old=self.old_tail@self.exact[self.r:]
        self.unit_new=self.exact[:self.r]
        self.train_error=relative_operator(sampled,legacy@self.unit_old+f@self.modes[:,:self.r]@self.unit_new-sampled)

    def coefficients(self,angle):
        a=angle%180.
        j=int(round(a/2.5))
        if abs(a-2.5*j)<1.e-10:
            if j in (0,72): return np.zeros(self.old_tail.shape[0]),np.zeros(self.r)
            w=self.exact@self.sample_coeff[:,j-1]
        else:
            w=self.any_coeff@self.sp.weights(a)
        return self.old_tail@w[self.r:],w[:self.r]


def material_check(shell,en,plan,L,R,extra_probes):
    sp=en.sp
    geom=sp.geometry
    qfrac=([.029,.177,.411,.731,.972] if extra_probes else plan['probe_q_fractions'])
    u=np.array([.191,.741,1.437,2.399,3.913,4.821,5.701] if extra_probes else plan['probe_u_rad'])
    phases=list(np.arange(2.5,180.,2.5))+plan['heldout_angles_deg']
    raw_error=[0.,0.]
    target=[]
    error=[]
    charts=[]
    max_adjoint=0.
    old_padded_equal=True
    rng=np.random.default_rng(151)
    for chart,side,_ in groups(shell):
        q=np.asarray(qfrac)*(L if chart=='shoulder' else R)
        view=shell.sample(chart,q,u,side)
        old=old_columns(view.basis.extra)
        f=sp.columns(sp.spectra(chart,q,side),u)
        added=f@en.modes[:,:en.r]
        for j,angle in enumerate(phases):
            left,right=en.coefficients(angle)
            x=np.zeros(shell.size)
            x[shell.basis.size:]=left
            approx=view.basis.apply(x).ravel()+added@right
            real=(np.asarray(geom.jets(chart,q,u,alpha=np.deg2rad(angle),side=side))*150/geom.height-view.grid.y0).ravel()
            err=float(np.linalg.norm(approx-real)/np.linalg.norm(real))
            raw_error[int(j>=71)]=max(raw_error[int(j>=71)],err)
        ideal=f@en.unit
        diff=old@en.unit_old+added@en.unit_new-ideal
        target.append(ideal);error.append(diff)
        charts.append(dict(chart=chart,side=side,**relative_operator(ideal,diff)))
        xo=rng.normal(size=shell.size); xn=rng.normal(size=en.r); load=rng.normal(size=view.grid.y0.shape)
        previous=view.basis.apply(xo).ravel()
        old_padded_equal &= np.array_equal(previous+added@np.zeros(en.r),previous)
        l=np.r_[view.jet_adjoint(load),added.T@load.ravel()]@np.r_[xo,xn]
        r=load.ravel()@(previous+added@xn)
        max_adjoint=max(max_adjoint,float(abs(l-r)/max(1.,abs(l),abs(r))))
    return dict(q_fractions=list(qfrac),u_rad=u.tolist(),source_71_max_relative=raw_error[0],
        ten_heldout_max_relative=raw_error[1],adjoint_max_relative=max_adjoint,
        old_zero_padding_exact=bool(old_padded_equal),joint=relative_operator(np.vstack(target),np.vstack(error)),single_charts=charts)


def native_check(shell,en,orders,factor):
    g=shell.grid
    base=shell.basis
    sp=en.sp
    nt=g.nt*factor
    u=np.arange(nt)*2*np.pi/nt
    size=shell.size+en.r
    compact=None
    num=np.zeros(en.r);den=np.zeros(en.r)
    width=max(1,min(4,256//nt))
    for chart,side,rows in groups(shell):
        check_u=np.unique(np.linspace(0,nt-1,11,dtype=int))
        check_q=rows[np.unique(np.linspace(0,len(rows)-1,4,dtype=int))]
        for idx in np.array_split(rows,max(1,(len(rows)+width-1)//width)):
            q=g.q[idx]
            if factor==1:
                old=old_columns(base.extra,idx)
                harmonics=base.H
                weights=shell.weights[idx]
            else:
                view=shell.sample(chart,q,u,side)
                harmonics=view.basis.H
                old=old_columns(view.basis.extra).reshape(6,len(q),nt,3,-1)
                old[:,:,::factor]=old_columns(base.extra,idx).reshape(6,len(q),g.nt,3,-1)
                old=old.reshape(-1,len(base.extra))
                jac=np.linalg.norm(np.cross(view.grid.y0[1],view.grid.y0[2]),axis=-1)
                weights=jac*g.w[idx,None]*2*np.pi/nt
            f=sp.columns(sp.spectra(chart,q,side),u,True)
            new=f@en.modes[:,:en.r]
            check=np.isin(idx,check_q)
            if np.any(check):
                l=new.reshape(6,len(q),nt,3,en.r)[:,check][:,:,check_u].reshape(-1,en.r)
                r=sp.columns(sp.spectra(chart,q[check],side),u[check_u])@en.modes[:,:en.r]
                num+=np.sum((l-r)**2,axis=0);den+=np.sum(l**2,axis=0)
            block=np.zeros((6,len(q),nt,3,size+71))
            matrix=block.reshape(-1,size+71)
            matrix[:,base.size:shell.size]=old
            matrix[:,shell.size:size]=new
            matrix[:,size:]=f@en.unit
            for jet,(qi,ui) in enumerate(orders):
                sep=np.einsum('qmk,um->qumk',base.B[qi][idx],harmonics[ui]).reshape(len(q),nt,-1)
                for component in range(3):
                    block[jet,:,:,component,component:base.size:3]=sep
            block*=np.sqrt(weights/shell.area)[None,:,:,None,None]
            compact=qr_add(compact,matrix)
            del block,matrix,old,f,new
    left,s,_=np.linalg.svd(compact[:,:size],full_matrices=False)
    nr=len(g.q)*nt*18
    cutoff=s[0]*nr*np.finfo(float).eps
    rank=int(np.sum(s>cutoff))
    target=compact[:,size:]
    residual=target-left[:,:rank]@(left[:,:rank].T@target)
    return dict(angular_nodes=nt,frozen_source_grid=[g.nr,g.nt],old_embedded_nodes_exact=True,
        rows=nr,columns=size,numerical_rank=rank,rank_cutoff=float(cutoff),largest_singular=float(s[0]),smallest_singular=float(s[-1]),
        new_normalized_native_to_independent_max=float(max(np.sqrt(num/np.maximum(den,1.e-60)))),
        source_unit_span=relative_operator(target,residual),rank_full=(rank==size))


def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--model-dir',type=Path,default=Path(__file__).resolve().parent)
    p.add_argument('--plan',type=Path,required=True)
    p.add_argument('--cache',type=Path,required=True)
    p.add_argument('--grid-dir',type=Path,required=True)
    p.add_argument('--out',type=Path,required=True)
    p.add_argument('--nt',type=int,nargs='+',default=[64,128,256])
    p.add_argument('--extra-continuous',type=int,default=24)
    a=p.parse_args()
    root=a.model_dir.resolve()
    plan=json.loads(a.plan.read_bytes())
    for folder,required in ((root,plan['script_sha256']),(root.parents[1]/'scripts',plan['upstream_geometry_imports_sha256']),
                            (a.cache,plan['input_sha256'])):
        if any(sha(folder/k)!=v for k,v in required.items()):raise ValueError('Input/source mismatch at '+str(folder))
    if any(nt not in (64,128,256) for nt in a.nt): p.error('Use a nested 64, 128 or 256 angular rule')
    sys.path.insert(0,str(root))
    from free_shell_4f20805d import FreeShell
    from phase_enrichment_4f20805d import sampler_audit,phase_angles
    from q151_geometry import Q151Geometry
    from q151_ritz import ORD,L,R,components
    started=time.monotonic()
    a.grid_dir.mkdir(parents=True,exist_ok=True)
    a.out.parent.mkdir(parents=True,exist_ok=True)
    with tempfile.TemporaryDirectory(dir=a.grid_dir) as scratch:
        shell=FreeShell(a.cache,*plan['common_grid'],plan['K'],plan['M'],plan['h_mm'],angles=phase_angles(5.),grid_dir=scratch)
        sp=Spectrum(Q151Geometry.from_cache(a.cache),components)
        compact,area=fit_factor(shell,sp)
        nold=len(shell.basis.extra)
        en=Completion(compact[:,:nold],compact[:,nold:],sp,a.extra_continuous,plan['relative_tolerance'])
        doc=dict(schema='q151-streamed-source-subspace-v1',stage='fit',code_sha256=sha(__file__),
            plan_sha256=sha(a.plan),model_sha256=plan['script_sha256'],upstream_sha256=plan['upstream_geometry_imports_sha256'],
            inputs_sha256=plan['input_sha256'],source_model_commit=plan['origin_commit'],native_grid=plan['common_grid'],
            K=plan['K'],M=plan['M'],h_mm=plan['h_mm'],original_dofs=shell.size,retained_new=en.r,
            principal_sines=en.sines.tolist(),source_samples=sp.count,extra_continuous=a.extra_continuous,
            material_tolerance=plan['relative_tolerance'],area_ratio=area,training_error=en.train_error,
            legacy_sampler=sampler_audit(shell),stage_equilibria=0,numpy=np.__version__,scipy=scipy.__version__,
            source_python=sys.version,working_path='one radial block of at most 256 material nodes, incremental QR',
            levels=[])
        save(a.out,doc)
        doc['material']=[material_check(shell,en,plan,L,R,v) for v in (False,True)]
        save(a.out,doc)
        for nt in a.nt:
            doc['levels'].append(native_check(shell,en,ORD,nt//shell.grid.nt))
            save(a.out,doc)
        doc.update(stage='completed',elapsed_seconds=time.monotonic()-started,peak_rss_kib_linux=resource.getrusage(resource.RUSAGE_SELF).ru_maxrss)
        save(a.out,doc)


if __name__=='__main__':
    main()
