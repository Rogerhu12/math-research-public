"""Group radial quadrature rings for the exact current Cartesian material tangent without changing its angular summation."""
from time import monotonic
import resource
import numpy as np


def checked_action(a,b,label):
    error=float(np.linalg.norm(a-b));reference=float(np.linalg.norm(b))
    relative=error/max(reference,np.finfo(float).tiny)
    if not np.isfinite(relative) or (relative>2.e-8 and error>1.e-11):
        raise ValueError('Material tangent action differs at '+label)
    return relative


class GroupedMaterialTangent:
    """Wrap one true StreamedShell. The first actual radial group is checked against a sum of complete original matrices."""
    def __init__(self,stream,record,group_rings=32,working_mib=64):
        if group_rings<2 or working_mib<8:raise ValueError('Invalid grouped material workspace')
        self.stream,self.record=stream,record
        self.group_rings,self.working_bytes=group_rings,int(working_mib*2**20)
        self.disabled=False
        self.calibrated=set()

    def __getattr__(self,name):
        return getattr(self.stream,name)

    def tangent(self,x,W):
        if self.disabled:return self.stream.tangent(x,W)
        try:return self._tangent(x,W)
        except TimeoutError:raise
        except (ArithmeticError,ValueError,RuntimeError,MemoryError,IndexError,TypeError) as exc:
            self.disabled=True
            self.record(dict(status='grouped tangent rejected; original implementation used',type=type(exc).__name__,message=str(exc)[:360]))
            return self.stream.tangent(x,W)

    def _tangent(self,x,W):
        from q151_ritz import ORD
        from koiter_block_tangent_kernel_4f20805d import local_material_tangent,cartesian_tangent
        start=monotonic();stream=self.stream;total=np.zeros((len(x),len(x)));derivatives=ORD[1:]
        probe=W@np.cos(.713*np.arange(W.shape[1]))/np.sqrt(W.shape[1])
        angular=None;products={};groups=0;max_local=0.;max_group=0.;calibration=None
        rows=[];number=0;direct_sum=np.zeros_like(x);cross=None;cross_t=None;tail=None
        def reset():
            nonlocal rows,number,direct_sum,cross,cross_t,tail
            rows=[];number=0;direct_sum=np.zeros_like(x);cross=None;cross_t=None;tail=None
        def matrix(entries,le,el,ee,pattern):
            nr=sum(a.shape[0] for a,b in entries)
            L=np.concatenate([v for v,b in entries],axis=0)
            B=[np.concatenate([b[j] for v,b in entries],axis=0) for j in range(len(entries[0][1]))]
            nt,nm=pattern[0].shape;K=B[0].shape[2];bulk_n=3*nm*K
            m=np.zeros((nm,nm,3,3,K,K))
            width=max(1,min(nm,self.working_bytes//max(1,nm*9*nr*K*8)))
            for i,(bi,hi) in enumerate(derivatives):
                left=B[bi].transpose(1,2,0)[:,None,None,None,:,:]
                for j,(bj,hj) in enumerate(derivatives):
                    key=(hi,hj)
                    if key not in products:products[key]=(pattern[hi][:,:,None]*pattern[hj][:,None,:]).reshape(nt,nm*nm)
                    mat=L[:,:,3*i:3*i+3,3*j:3*j+3].transpose(0,2,3,1).reshape(nr*9,nt)
                    moment=(mat@products[key]).reshape(nr,3,3,nm,nm).transpose(3,4,1,2,0)
                    right=B[bj].transpose(1,0,2)[None,:,None,None,:,:]
                    for off in range(0,nm,width):
                        sl=slice(off,min(off+width,nm))
                        m[sl]+=left[sl]@(moment[sl,...,None]*right)
            H=np.empty_like(total)
            H[:bulk_n,:bulk_n]=m.transpose(0,4,2,1,5,3).reshape(bulk_n,bulk_n)
            H[:bulk_n,bulk_n:]=le;H[bulk_n:,:bulk_n]=el;H[bulk_n:,bulk_n:]=ee
            return H
        size_key=(len(x),W.shape[1],len(stream.u))
        need_cal=size_key not in self.calibrated
        reference=None;reference_seconds=0.;reference_blocks=[]
        def flush():
            nonlocal groups,max_group,need_cal,calibration,reference,reference_seconds,reference_blocks
            if not rows:return
            tic=monotonic()
            H=matrix(rows,cross,cross_t,tail,angular)
            contraction_seconds=monotonic()-tic
            max_group=max(max_group,checked_action(H@probe,direct_sum,'grouped radial sum'))
            if need_cal and len(rows)>=2:
                diff=H-reference;absolute=float(np.max(abs(diff)))
                relative=float(np.linalg.norm(diff)/max(np.linalg.norm(reference),np.finfo(float).tiny))
                if not np.isfinite(relative) or (relative>2.e-11 and absolute>1.e-11):
                    raise ValueError('Grouped matrix differs from the sum of the complete original material matrices')
                allowed_reference=W.T@reference@W
                allowed_diff=W.T@diff@W
                allowed_abs=float(np.max(abs(allowed_diff)))
                allowed_rel=float(np.linalg.norm(allowed_diff)/max(np.linalg.norm(allowed_reference),np.finfo(float).tiny))
                if not np.isfinite(allowed_rel) or (allowed_rel>2.e-8 and allowed_abs>1.e-11):
                    raise ValueError('Complete allowed multi-block matrices disagree after the registered control projection')
                calibration=dict(blocks=reference_blocks.copy(),rings=number,dimension=len(x),allowed_dimension=W.shape[1],
                    allowed_full_relative_Frobenius=allowed_rel,allowed_full_max_absolute=allowed_abs,
                    full_relative_Frobenius=relative,full_max_absolute=absolute,original_full_s=reference_seconds,
                    grouped_cartesian_contraction_only_s=contraction_seconds,
                    scope='Identical complete current physical matrices before projection. The original timing includes local material derivatives. The grouped contraction timing excludes the local derivatives, enrichment contractions and action checks.')
                self.record(dict(status='initial complete multi-block matrix checked',calibration=calibration))
                self.calibrated.add(size_key);need_cal=False
            reference=None;reference_seconds=0.;reference_blocks=[]
            total[:]+=H;groups+=1;reset()
        for index in range(len(stream.schedule)):
            stream.guard();block,_=stream.explicit_block(index);basis=block.basis;pattern=basis.H
            if angular is None or len(angular)!=len(pattern) or any(not np.array_equal(v,w) for v,w in zip(angular,pattern)):
                flush();angular=tuple(np.array(v,copy=True) for v in pattern);products={}
            L=local_material_tangent(block,x);nr,nt=L.shape[:2];nb=basis.size;na=len(basis.extra)
            if L.shape!=(nr,nt,15,15) or nb+na!=len(x):raise ValueError('Unexpected Cartesian material or enrichment layout')
            direct=block.hessian_action(x)(probe)
            dv=basis.apply(probe)[1:].transpose(1,2,0,3).reshape(nr,nt,15)
            act=(L@dv[...,None])[...,0].reshape(nr,nt,5,3).transpose(2,0,1,3)
            max_local=max(max_local,checked_action(basis.adj(act),direct,'original physical block'))
            lc=np.empty((nb,na));cl=np.empty((na,nb));cc=np.empty((na,na))
            if na:
                enrich=np.stack([f[1:].transpose(1,2,0,3).reshape(nr,nt,15) for f in basis.extra],axis=-1)
                Le=L@enrich;eL=L.swapaxes(-1,-2)@enrich
                for j in range(na):
                    lc[:,j]=basis.adj(Le[:,:,:,j].reshape(nr,nt,5,3).transpose(2,0,1,3))[:nb]
                    cl[j,:]=basis.adj(eL[:,:,:,j].reshape(nr,nt,5,3).transpose(2,0,1,3))[:nb]
                cc=enrich.reshape(-1,na).T@Le.reshape(-1,na)
            if need_cal:
                tic=monotonic();old_matrix=cartesian_tangent(block,x);reference_seconds+=monotonic()-tic
                if reference is None:reference=old_matrix
                else:reference+=old_matrix
                del old_matrix
                reference_blocks.append(index)
            if cross is None:cross=lc;cross_t=cl;tail=cc
            else:cross+=lc;cross_t+=cl;tail+=cc
            rows.append((L,basis.B));number+=nr;direct_sum+=direct
            if number>=self.group_rings:flush()
        flush()
        if need_cal:raise ValueError('No group contained two compatible physical blocks for independent matrix calibration')
        projection=W.T@total@W
        met=dict(status='complete',source_rule=stream.rule,physical_blocks=len(stream.schedule),radial_groups=groups,
                 target_group_rings=self.group_rings,physical_dimension=len(x),allowed_dimension=W.shape[1],
                 maximum_original_block_HVP_relative=max_local,maximum_group_matrix_action_relative=max_group,
                 elapsed_s=monotonic()-start,peak_process_rss_KiB=float(resource.getrusage(resource.RUSAGE_SELF).ru_maxrss),
                 first_actual_matrix_calibration=calibration)
        self.record(met);return projection,max(max_local,max_group)
