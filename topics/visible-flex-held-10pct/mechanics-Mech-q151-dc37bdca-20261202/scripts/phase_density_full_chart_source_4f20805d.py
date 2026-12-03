"""Sample new phase-difference carriers in fixed material batches at their exact physical coordinates."""
from copy import copy
import shutil
from types import SimpleNamespace

import numpy as np
from scipy.fft import fft

import phase_density_F1p875_basis_4f20805d as legacy
import phase_density_sampler_precision_4f20805d as precision
from free_shell_4f20805d import Field
from q151_ritz import components
import amplitude_radial_equilibrium_4f20805d as radial

require=legacy.require
audit_family=legacy.audit_family
ANGLES=np.arange(256)*2*np.pi/256


def source(old,chart,q,u,side):
    return (np.asarray(old._geom.jets(chart,q,u,side=side))*150/old._geom.height)*old.scale


class MaterialTable:
    """One lookup per exact q, shared by both Gauss rules and their angular half steps."""
    def __init__(self,old,rules,root):
        self.old,self.root=old,root
        root.mkdir()
        self.batches={}
        self.lookup={}
        self.native={}
        self.native_proof={}
        self.axis_proof={}
        extras={}
        for chart,side,q,_,_ in legacy.probe_sets(old):
            extras.setdefault((chart,side),[]).extend(q)
        for side in (1,-1):
            for chart in ('shoulder','cap'):
                ids=np.flatnonzero((old.grid.side==side)&((old.grid.dq<0)==(chart=='shoulder')))
                native=old.grid.q[ids]
                self.native[chart,side]=ids
                points=np.unique(np.r_[rules[0].axes[chart][0],rules[1].axes[chart][0],extras[chart,side]])
                points=points[~np.isin(points,native)]
                # The natural chart is evaluated in its original complete group. Other exact
                # material coordinates have one fixed source group, independent of the call order.
                groups=[native]+[points[j:j+64] for j in range(0,len(points),64)]
                for group,rows in enumerate(groups):
                    key=(chart,side,group)
                    self.batches[key]=rows
                    for j,v in enumerate(rows):
                        self.lookup[chart,side,float(v)]=(key,j)
                self.axis_proof[f'{chart}/{side}']=dict(native=radial.digest(native),other=radial.digest(points),
                    native_rows=len(native),additional_rows=len(points),gauss_only_uses_registered_q=True)
        self.special_u=(radial.digest(ANGLES+np.pi/256),)

    def _block(self,key,u,spectrum):
        chart,side,group=key
        tag='spectrum' if spectrum else radial.digest(u)
        path=self.root/(f'{chart}_{side}_{group}_'+tag+'.npy')
        cache=spectrum or tag in self.special_u
        if cache and path.exists():
            return np.load(path,mmap_mode='r',allow_pickle=False)
        vals=source(self.old,chart,self.batches[key],ANGLES if spectrum else u,side)
        if spectrum:
            body=components(vals,ANGLES)
            if group==0:
                native=self.old.grid.samples[:,self.native[chart,side]]
                same=np.array_equal(body,native)
                self.native_proof[f'{chart}/{side}']=dict(same=bool(same),
                    original_sha256=radial.digest(native),recomputed_sha256=radial.digest(body))
                require(same,'Complete original chart failed to reproduce its material FFT input')
            vals=np.fft.fft(body,axis=2)/256
        if cache:
            tmp=path.with_suffix('.tmp')
            with tmp.open('wb') as f:
                np.save(f,vals,allow_pickle=False)
            tmp.replace(path)
        return vals

    def sample(self,chart,q,u,side,spectrum=False):
        out=np.empty((6,len(q),256 if spectrum else len(u),3),dtype=complex if spectrum else float)
        groups={}
        for i,v in enumerate(q):
            key=self.lookup.get((chart,side,float(v)))
            require(key is not None,'Unregistered source coordinate; refusing a substitute latitude')
            tag,j=key
            groups.setdefault(tag,[]).append((i,j))
        for tag,pairs in groups.items():
            dst,src=np.array(pairs).T
            out[:,dst]=self._block(tag,u,spectrum)[:,src]
        return out


class FixedBatchShell(legacy.NestedOrbitShell):
    def sample(self,chart,q,u,side):
        q,u=np.asarray(q),np.asarray(u)
        cache=getattr(self,'coarse_sample_cache',None)
        key=(chart,side,radial.digest(q),radial.digest(u))
        path=None
        if cache is not None and key in cache['safe']:
            path=cache['path']/('-'.join(map(str,key))+'.npz')
            if path.exists():
                with np.load(path,allow_pickle=False) as f:
                    basis=copy(self.basis)
                    basis.H=[f['H'+str(i)] for i in range(3)]
                    basis.B=[f['B'+str(i)] for i in range(3)]
                    basis.extra=list(f['extra'])
                    v=Field()
                    v.grid=SimpleNamespace(y0=f['y0'])
                    v.basis,v.size=basis,self.size
                    return v
        view=self.parent.sample(chart,q,u,side)
        spec=self.material_table.sample(chart,q,u,side,True)
        lattice=u*256/(2*np.pi)
        aligned=np.max(abs(lattice-np.rint(lattice)))<2e-12
        natural=view.grid.y0 if aligned else self.material_table.sample(chart,q,u,side)
        view.basis.extra.extend(legacy.evaluate(spec,natural,u,self.phase_masks,self.rest_weight))
        view.size=self.size
        if path is not None:
            data={'H'+str(i):v for i,v in enumerate(view.basis.H)}
            data.update({'B'+str(i):v for i,v in enumerate(view.basis.B)})
            data.update(y0=view.grid.y0,extra=np.stack(view.basis.extra))
            amount=sum(v.nbytes for v in data.values())+65536
            if cache['bytes']+amount<cache['budget'] and shutil.disk_usage(cache['path']).free>amount+2*1024**3:
                tmp=path.with_suffix('.tmp')
                with tmp.open('wb') as f:
                    np.savez(f,**data)
                tmp.replace(path)
                cache['bytes']+=path.stat().st_size
        return view


def build(old,rules,scratch):
    model,rep=legacy.build(old)
    if model is not None:
        model.__class__=FixedBatchShell
        model.material_table=MaterialTable(old,rules,scratch)
        rep=dict(rep,exact_material_q_groups=model.material_table.axis_proof,
                 material_sampling='Complete original native chart and a unique ordered union of remaining physical Gauss and audit coordinates. Native basis and normalized coordinate change are retained.')
    return model,rep


def independent_gauss(model,rules):
    """Recompute the same source coordinates in independent full-width, differently ordered groups."""
    table=model.material_table
    checks={}
    guards=[]
    for angular,indices,offset,denominator in [('aligned',[2,17,41,75,113,176,214],0.,256),
                                              ('half',[2,17,41,75,113,176,214],.5,512)]:
        full_u=rules[0].u if not offset else rules[0].u+np.pi/256
        require(np.array_equal(rules[0].u,rules[1].u),'G3 and G5 angular axes differ')
        u=full_u[indices]
        positions=np.asarray(indices)*(denominator//256)+int(2*offset)
        for order,rule in zip((3,5),rules,strict=True):
            # Aggregate per column and jet across both sides and both charts.
            err=np.zeros((48,6))
            norm=np.zeros_like(err)
            maxabs=np.zeros_like(err)
            rawgap=np.zeros(6)
            source_error=np.zeros(6)
            reconstructed_to_production_abs=np.zeros(6)
            chart_counts={}
            for side in (1,-1):
                for chart in ('shoulder','cap'):
                    allq=rule.axes[chart][0]
                    selected=np.unique(np.linspace(0,len(allq)-1,min(17,len(allq)),dtype=int))
                    q=allq[selected]
                    # Source values are recomputed, without reading this table, at the same q.
                    # Add physical neighbours to change the BLAS group and row index of each probe.
                    spread=np.unique(np.r_[selected,np.linspace(0,len(allq)-1,min(96,len(allq)),dtype=int)])
                    trial=allq[spread[::-1]]
                    index=np.array([int(np.flatnonzero(trial==v)[0]) for v in q])
                    independent=components(source(model.parent,chart,trial,ANGLES,side),ANGLES)[:,index]
                    independent_natural=source(model.parent,chart,trial,u,side)[:,index]
                    sp=fft(independent.astype(np.longdouble),axis=2)/np.longdouble(256)
                    direct=precision.synth(sp,u,model.phase_masks,model.rest_weight,independent_natural,
                                           (denominator,positions))
                    primary=table.sample(chart,q,u,side,True)
                    natural=table.sample(chart,q,u,side) if offset else independent_natural
                    # Use the exact production entry point for all 48 columns, on both angular lattices.
                    view=model.sample(chart,q,full_u,side)
                    require(len(view.basis.extra)==len(model.parent.basis.extra)+48,
                            'The full production angular grid omitted an added physical direction')
                    actual=(column[:,:,indices] for column in view.basis.extra[len(model.parent.basis.extra):])
                    reconstructed=legacy.evaluate(primary,natural,u,model.phase_masks,model.rest_weight)
                    source_error=np.maximum(source_error,np.max(abs(np.fft.ifft(primary,axis=2).real*256-
                        independent),axis=(1,2,3)))
                    _,_,weights,mask=legacy.interpolation()
                    raw0=legacy.evaluate(primary,natural,u,mask,weights[0])
                    raw1=precision.synth(sp,u,mask,weights[0],independent_natural,(denominator,positions))
                    for col,(p,b,t,v,aux) in enumerate(zip(actual,direct,raw0,raw1,reconstructed,strict=True)):
                        reconstructed_to_production_abs=np.maximum(reconstructed_to_production_abs,
                            np.max(abs(p-aux),axis=(1,2,3)))
                        dif=np.asarray(p,dtype=np.longdouble)-b
                        err[col]+=np.asarray(np.sum(dif*dif,axis=(1,2,3)),float)
                        norm[col]+=np.asarray(np.sum(b*b,axis=(1,2,3)),float)
                        maxabs[col]=np.maximum(maxabs[col],np.max(abs(dif),axis=(1,2,3)))
                        rawgap=np.maximum(rawgap,np.asarray(np.max(abs(t-v),axis=(1,2,3)),dtype=float))
                    chart_counts[f'{chart}/{side}']=len(q)
            rel=np.sqrt(err.sum(axis=1)/np.maximum(norm.sum(axis=1),1.e-300))
            worst=int(np.argmax(rel))
            passing=bool(rel[worst]<1e-7 and np.max(rawgap)<1e-7)
            checks[f'G{order}/{angular}']=dict(native_spectrum_source_reconstruction_abs_by_jet=source_error.tolist(),
                actual_source='True full G3/G5 256-azimuth production sample, then restriction of its 48 newly returned columns to the selected angular coordinates',
                reconstruction_to_actual_absolute_by_jet=reconstructed_to_production_abs.tolist(),
                independent_rows=chart_counts,angular_nodes=len(indices),raw_carrier_absolute_by_jet=rawgap.tolist(),
                normalized_sixjet_max=float(rel[worst]),worst_column=worst,absolute_normalized_by_jet=maxabs.max(axis=0).tolist(),
                original_gate=1e-7,passed=passing)
            guards.append(passing)
    return dict(checks=checks,all_normalized_sources_resolved=all(guards),
        scope='Independent changed material grouping and extended Fourier sums on selected G3/G5 source rows, on both angular rules. The original native four-row check, complete 48 raw-direction and natural-stiffness tests are separate.')
