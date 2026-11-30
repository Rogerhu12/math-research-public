"""Provide every original outer BVP call with the nonlinear regular threefold polar disk."""
import gzip
import inspect
import json
from pathlib import Path
import sys
import numpy as np
from reach10_m3_native_dn import dump,hashfile,publish,read

HERE=Path(__file__).resolve().parent
Q20=HERE.parent/'q20'
sys.path.insert(0,str(Q20))
import threefold_regular_cap as cap

CONFIG=Q20/'threefold_cap_config.json'
METRIC_SHA='e02c8bc3c7006f4c68e3c7ba74786aba342dba55cf870291512f0984a2cc0caa'
PARENT_SHA='baeef44a982f744e7e385ae9203e7f3da976a3e8c3ab2e9b6dd99bcf703489a1'
SLOPES=[54.53990948715009,519.0766950014918,-235.1592302538583,-109.242963879962,-52.10466819244949,3.3510907405156707,77.05830759225086,200.30503010708352,498.07944566778474,3966.7432373160805,-857.2797967903784,-354.5459633076709,-161.0887417512621,-16.32007098382168,140.19332226728264,368.74207581154405,869.6631211926336,5007.517556500892,-1650.437922730819,-638.4452422185477,-290.41678513403065,-51.96376534762052,186.23983828458944,511.58050480764996]


def physical_port(active_modes=24):
    if hashfile(CONFIG)!=METRIC_SHA:raise ValueError('Different physical disk')
    w,wp,wpp=[float(v) for v in cap.profile(cap.R)]
    if not np.allclose([w,wp,wpp],[.04,-14/15,224/9],rtol=3e-15,atol=0):
        raise ValueError('Unexpected physical cut derivatives')
    slopes=list(SLOPES)
    if active_modes<24 or active_modes>40:raise ValueError('Unsupported active rim dimension')
    if active_modes>24:
        from threefold_cap_jacobi import solve
        from types import FunctionType
        # The proved contraction estimate exceeds .9 at N=1200 for m>=114.
        # Keep the original recurrence and tail test with a longer exact series.
        large=FunctionType(solve.__code__,dict(solve.__globals__,N=1600,P=6144,ONE=1<<6144))
        for m in range(75,3*active_modes+1,3):
            bounds=(large if m>=114 else solve)(m)
            slopes.append((bounds['lower']+bounds['upper'])/2)
    return dict(parameters=read(CONFIG),modes=list(range(3,3*active_modes+1,3)),linearSlope=slopes,
        cut=dict(radius=cap.R,backgroundSlope=w,backgroundSecond=wp,E=1+w*w,Ep=2*w*wp),
        source=dict(metric_sha256=METRIC_SHA,linear_equation="(wH')'=m²w'H/r",
            full_nonlinear_disk_modes=36 if active_modes==24 else 48 if active_modes==32 else 64,
            full_nonlinear_disk_radial=30 if active_modes==24 else 36 if active_modes==32 else 44))


def complete_evaluator(active_modes=24):
    source=inspect.getsource(cap.evaluate)
    marker='    fine=grid(M,n,32);'
    add="""    D2=np.einsum('mj,mjh->mh',e.drr[:,0,:],V)+e.lift[:,2,0,None]*np.eye(M+1)[:,1:25]
"""
    if source.count(marker)!=1 or source.count('slope_J=S.tolist(),')!=1:
        raise ValueError('Reviewed threefold disk evaluator changed')
    source=source.replace(marker,add+marker).replace('slope_J=S.tolist(),','slope_J=S.tolist(),second_J=D2.tolist(),')
    if source.count('[:,1:25]')!=3 or source.count('V.reshape(M+1,n,24)')!=1:
        raise ValueError('Different active Dirichlet columns')
    source=source.replace('[:,1:25]','[:,1:ACTIVE+1]').replace('V.reshape(M+1,n,24)','V.reshape(M+1,n,ACTIVE)')
    namespace=dict(cap.__dict__,ACTIVE=active_modes)
    exec(compile(source,str(Path(cap.__file__))+' extended radial jet readback','exec'),namespace)
    return namespace['evaluate']


def provider(parent,source,events,*,active_modes=24,disk_modes=36,radial=30,parent_sha=PARENT_SHA,parent_shape=(37,30),parent_active_modes=24):
    if hashfile(parent)!=parent_sha:raise ValueError('Different predecessor disk field')
    with np.load(parent,allow_pickle=False) as z:
        b0=z['b'].copy();h0=z['H'].copy()
        if str(z['metric'].item())!=METRIC_SHA or b0.shape!=parent_shape or h0.shape!=(parent_shape[0],):raise ValueError('Different initial field')
    if h0[1:parent_active_modes+1].tolist()!=source.get('prior_physical_height',source['height']) or np.any(h0[parent_active_modes+1:]):
        raise ValueError('Initial disk did not use the original complete height vector')
    evaluate=complete_evaluator(active_modes)
    port=physical_port(active_modes)
    class Disk:
        def __init__(self,config,source_root,record_prefix,node_heap=None):
            if read(Path(config))!=read(CONFIG):raise ValueError('Different regular disk metric')
            self.record_prefix=Path(record_prefix)
            self.ready=dict(parameters=port['parameters']);self.cut=port['cut']
            self.linearD=np.asarray(port['linearSlope']);self.calls=0;self.previous=b0
            self.key=None;self.value=None
        def solve(self,height,jacobian=True,audit=False):
            h=np.asarray(height,float)
            if h.shape!=(active_modes,) or not np.isfinite(h).all():raise ValueError('Incomplete physical height')
            if self.key is not None and np.array_equal(h,self.key):return self.value
            self.calls+=1
            if self.calls==1 and h.tolist()!=source['height']:
                raise ValueError('First outer affine center does not bind the recovered true disk')
            b,H,r=evaluate(h,disk_modes,radial,self.previous)
            J=np.asarray(r['slope_J']);J2=np.asarray(r['second_J'])
            M=active_modes;w=port['cut']['backgroundSlope'];wp=port['cut']['backgroundSecond']
            S=np.asarray(r['cut_slope']);T=np.asarray(r['cut_second'])
            fullJ=np.vstack((J[1:M+1],J2[1:M+1],J[0],J2[0],np.eye(M)))
            if (fullJ.shape!=(3*M+2,M) or not np.isfinite(fullJ).all()
                    or r['history'][-1]>=3e-13 or min(r['min_A'],r['min_D'])<=0):
                raise ValueError('Nonlinear disk residual, derivative or domain gate failed')
            jets=dict(E=port['cut']['E'],Ep=port['cut']['Ep'],height=h.tolist(),
                slope=S[1:M+1].tolist(),second=T[1:M+1].tolist(),
                meanSlope=w+S[0],meanSecond=wp+T[0],
                meanSlopeCorrection=S[0],meanSecondCorrection=T[0])
            result=dict(converged=True,residual=r['full_unprojected_sampled'],jets=jets,
                heightJetJacobian=fullJ.ravel().tolist(),scope='Regular disk with smooth origin',
                audit=dict(full_Darboux=r['full_unprojected_sampled'],min_A=r['min_A'],min_D=r['min_D'],
                    K=r['formal_curvature'],implicit_DN_residual=r['implicit_DN_residual'],
                    high_slope=float(abs(S[M+1:]).max()),high_second=float(abs(T[M+1:]).max())))
            folder=events/f'disk-{self.calls:04d}';folder.mkdir()
            state=folder/'state.npz';np.savez_compressed(state,b=b,H=H,metric=METRIC_SHA)
            req=dict(height=h.tolist(),jacobian=True,audit=True)
            row=dict(request=req,response=result,metric_sha256=METRIC_SHA,source=source,
                field_sha256=hashfile(state))
            row['full_'+str(disk_modes)+'_mode_return']=r
            path=self.record_prefix.with_name(self.record_prefix.name+f'_{self.calls:04d}.json.gz')
            path.write_bytes(gzip.compress((json.dumps(row,separators=(',',':'),allow_nan=False)+'\n').encode(),mtime=0))
            (folder/'packet.json.gz').hardlink_to(path)
            dump(folder/'return.json',dict(call=self.calls,state_sha256=hashfile(state),metric_sha256=METRIC_SHA,
                packet_sha256=hashfile(path),height=h.tolist(),full_Darboux=r['full_unprojected_sampled'],
                original_projected_residual=r['history'][-1],warm_projected_newton_corrections=len(r['history'])-1,
                audit=result['audit'],full_74_by_24=M==24,full_height_jet_jacobian_shape=list(fullJ.shape),disk_modes=disk_modes,disk_radial=radial))
            publish(folder);self.previous=b;self.key=h.copy();self.value=result
            return result
        def close(self):
            pass
    return Disk
