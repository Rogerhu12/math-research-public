"""Finite closest-ball and inverse-radius witnesses on both sides of a measured surface."""
import ctypes
import hashlib
from pathlib import Path
import subprocess
import tempfile
import time
import numpy as np


def open_kernel():
    source=Path(__file__).with_name('r940_search_all_eligible_finite_spindle_rolling_pairs_with_oriented_target_boxes.cpp')
    with tempfile.TemporaryDirectory(prefix='spindle-rolling-boxes-') as folder:
        so=Path(folder)/'rolling.so'
        subprocess.run(['g++','-O3','-std=c++17','-ffp-contract=off','-shared','-fPIC',str(source),'-o',str(so)],check=True)
        library=ctypes.CDLL(str(so))
    proc=library.spindle_all_rolling_pairs
    def array(dtype,ndim):return np.ctypeslib.ndpointer(dtype=dtype,ndim=ndim,flags='C_CONTIGUOUS')
    proc.argtypes=[ctypes.c_int,array(np.float64,2),array(np.float64,2),ctypes.c_double,ctypes.c_double,
                   array(np.int32,2),ctypes.c_int,array(np.int32,2),array(np.float64,1),array(np.int64,1)]
    proc.restype=ctypes.c_int
    return proc,hashlib.sha256(source.read_bytes()).hexdigest()


class RollingPairs:
    def __init__(self):
        self.proc,self.source_sha256=open_kernel()

    def read(self,P,N,radius,minimum_chord=1.e-4,seed=()):
        tic=time.perf_counter()
        P=np.ascontiguousarray(P,dtype=np.float64)
        N=np.ascontiguousarray(N,dtype=np.float64)
        if P.shape!=N.shape or P.ndim!=2 or P.shape[1]!=3:raise ValueError('Every physical point needs one normal')
        seed=np.ascontiguousarray(seed,dtype=np.int32).reshape(-1,2)
        indices=np.zeros((4,2),np.int32);values=np.empty(4);counts=np.empty(4,np.int64)
        status=self.proc(len(P),P,N,radius,minimum_chord,seed,len(seed),indices,values,counts)
        if status:raise ArithmeticError('The full signed rolling-pair traversal did not complete')
        unit=N/np.linalg.norm(N,axis=1)[:,None]
        results=[]
        for j,sign in enumerate((-1,1)):
            def witness(k):
                i,p=indices[k];d=P[p]-P[i]
                square=float(d@d);a=2*sign*float(unit[i]@d)
                if square<minimum_chord**2*(1.-2.e-13):raise ArithmeticError('Selected pair falls inside the coincidence exclusion')
                gap=radius*a-square
                return dict(source=int(i),target=int(p),chord=float(np.sqrt(square)),inverse=a/square,
                            penetration=gap/(radius+np.linalg.norm(d-sign*radius*unit[i])),
                            source_point=P[i].tolist(),normal=unit[i].tolist(),target_point=P[p].tolist())
            q=witness(2*j);g=witness(2*j+1)
            if abs(values[2*j]-q['inverse'])>2.e-9*(1+abs(q['inverse'])):raise ArithmeticError('Inverse-radius replay failed')
            results.append(dict(sign=sign,maximum_inverse_radius=float(values[2*j]),maximum_squared_gap=float(values[2*j+1]),
                                maximum_penetration=g['penetration'],ratio_witness=q,gap_witness=g))
        return dict(signs=results,points=len(P),ordered_pair_count_before_exclusion=len(P)*(len(P)-1),radius=radius,
                    minimum_chord=minimum_chord,visited_oriented_boxes=int(counts[0]),excluded_oriented_boxes=int(counts[1]),
                    eligible_pair_comparisons_including_seed=int(counts[2]),target_boxes=int(counts[3]),
                    compiled_source_sha256=self.source_sha256,seconds=time.perf_counter()-tic)

    def fixture(self):
        data=[]
        for n in (43,147,179):
            rng=np.random.default_rng(11*n)
            P=rng.normal(size=(n,3));N=rng.normal(size=(n,3));N/=np.linalg.norm(N,axis=1)[:,None]
            if n==147:
                P[:,2]*=.002;N[:,0]*=.003;N[:,1]*=.008
            if n==179:
                P[:20]=P[20:40]+1.e-6*N[:20];P[40:44]=P[44:48]
            r=.41;delta=1.e-4;actual=self.read(P,N,r,delta)
            N/=np.linalg.norm(N,axis=1)[:,None]
            d=P[None,:,:]-P[:,None,:];ds=(d*d).sum(2);eligible=ds>=delta*delta
            prod=np.einsum('ijk,ik->ij',d,N)
            err=0.
            for one in actual['signs']:
                sign=one['sign'];ratio=float(np.max(2*sign*prod[eligible]/ds[eligible]))
                violation=float(np.max((2*r*sign*prod-ds)[eligible]))
                err=max(err,abs(ratio-one['maximum_inverse_radius']),abs(violation-one['maximum_squared_gap']))
            if err>5e-10:raise ArithmeticError(('Oriented target boxes disagree with exhaustive signed pairs',err))
            data.append(dict(points=n,error=err,boxes=actual['target_boxes']))
        return data
