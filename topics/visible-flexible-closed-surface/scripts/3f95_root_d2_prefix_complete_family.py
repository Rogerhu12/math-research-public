"""Actual D2 closed position family, all six original material charts.

The native phase a in [0, pi/2] is fixed as a=3h/2 on the root solver's
h in [0, pi/3]. The original complete R395 metric and material labels remain
fixed. Every table is regenerated from the actual finite source and 91
controls, with both prefix and coefficient hashes checked by the producer.
"""
import argparse
import hashlib
import importlib.util
import json
import os
from pathlib import Path
import subprocess
import tempfile
import types

import numpy as np
import scipy


def module(name):
    p=Path(__file__).with_name(name+'.py')
    spec=importlib.util.spec_from_file_location(name,p)
    out=importlib.util.module_from_spec(spec)
    spec.loader.exec_module(out)
    return out


W=module('3f95_short_waist_complete_metric_jets')
JET=((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))
END=np.pi/3
NATIVE_SCALE=1.5
ORDER=40


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def canonical(obj):
    return json.dumps(obj,sort_keys=True,separators=(',',':'))


def source_closure(root):
    """Hash the local module objects actually used by the original g."""
    here=Path(__file__).resolve().parent
    found,seen={},set()
    def walk(value):
        if id(value) in seen:
            return
        seen.add(id(value))
        p=getattr(value,'__file__',None)
        if p is None or Path(p).resolve().parent!=here:
            return
        p=Path(p).resolve()
        found[p.name]=digest(p)
        for child in vars(value).values():
            if isinstance(child,types.ModuleType):
                walk(child)
    walk(root)
    return dict(sorted(found.items()))


def reference_record(original):
    return dict(version=1,kind='original-complete-R395-metric-definition',
        metric_id=original.metric_id,roots=[float(v).hex() for v in original.m.bs],
        source_sha256=source_closure(W),numpy=np.__version__,scipy=scipy.__version__,
        metric_parameters='original angular mean and exact four static material marks')


class Family:
    def __init__(self,parent,reference,manifest):
        self.parent_path=Path(parent).resolve()
        self.reference_path=Path(reference).resolve()
        self.manifest_path=Path(manifest).resolve()
        self.manifest=json.loads(self.manifest_path.read_text())
        if self.manifest.get('kind')!='D2-216-first-position-independently-bound':
            raise ValueError('unregistered actual 91-control complete parent')
        raw=np.fromfile(self.parent_path,dtype='<f8')
        if len(raw)!=91 or not np.isfinite(raw).all():
            raise ValueError('actual 91 finite control values required')
        if digest(self.parent_path)!=self.manifest['coefficient_sha256']:
            raise ValueError('physical controls differ from the manifest')
        self.original=W.Waist()
        self.m=self.original.m
        expected=reference_record(self.original)
        if json.loads(self.reference_path.read_text())!=expected:
            raise ValueError('original complete metric definition changed')
        self.table_program=Path(__file__).with_name('3f95_short_waist_d2_prefix_six.cjs')
        self.manifest_program=Path(__file__).with_name('3f95_short_waist_d2_prefix_manifest.cjs')
        for name,sha in self.manifest['source_sha256'].items():
            if Path(name).name!=name or digest(Path(__file__).with_name(name))!=sha:
                raise ValueError('literal physical producer differs: '+name)
        self.identity=dict(kind='complete-D2-prefix-position-six-world-jets',
            metric=expected,coefficient_archive=digest(self.parent_path),
            actual_prefix=self.manifest['prefix_sha256'],
            native_manifest=digest(self.manifest_path),
            table_source=digest(self.table_program),
            manifest_verifier_source=digest(self.manifest_program),
            factory_source=digest(__file__),
            time_map='native a=3*h/2; root h in [0,pi/3]',
            fixed_material_charts=6,angular_order=ORDER,
            static_marks='world vertical, original material polar labels')
        self.physical=hashlib.sha256(canonical(self.identity).encode()).hexdigest()
        self._tables={}

    def _node(self,mode,query):
        query=dict(query,expected=self.manifest['coefficient_sha256'],
                   expected_prefix=self.manifest['prefix_sha256'],mode=4,radial=12)
        with tempfile.TemporaryDirectory(prefix='d2-six-jets-') as directory:
            root=Path(directory)
            request,output=root/'queries.json',root/'values.bin'
            request.write_text(canonical(query))
            env={k:v for k,v in os.environ.items()
                 if k not in ('MR_TOKEN','PUBLIC_WRITE_TOKEN','GH_TOKEN','GITHUB_TOKEN')}
            cmd=['node',str(self.table_program),mode,str(self.parent_path),
                 str(request),str(output),'--manifest',str(self.manifest_path)]
            p=subprocess.run(cmd,capture_output=True,text=True,env=env,check=False)
            if p.returncode:
                raise RuntimeError('actual D2 table failed: '+p.stderr[-3000:])
            receipt=json.loads(p.stdout.splitlines()[-1])
            if receipt['field']!=self.manifest['coefficient_sha256'] or receipt['prefix']!=self.manifest['prefix_sha256']:
                raise ValueError('table receipt is for a different physical field')
            values=np.fromfile(output,dtype='<f8')
            if not np.isfinite(values).all():
                raise ArithmeticError('nonfinite actual physical table')
            return values

    def table(self,j,x):
        x=np.atleast_1d(np.asarray(x,dtype='<f8'))
        if j not in range(6) or x.ndim!=1 or np.any((x<0)|(x>1)):
            raise ValueError('invalid original material chart query')
        key=(int(j),x.tobytes())
        if key not in self._tables:
            query=dict(charts=[[int(j),float(v)] for v in x])
            data=self._node('--table',query).reshape(len(x),3,3,ORDER+1)
            data.setflags(write=False)
            self._tables[key]=data
        return self._tables[key]

    @staticmethod
    def mark(j,x,u):
        out=np.zeros((6,len(x),len(u),3))
        if j not in (1,4):
            return out
        r=(1.12-.12*x if j==1 else 1+.12*x)[:,None]
        dr=-.12 if j==1 else .12
        marks=((0.,1),(2*np.pi/3,2),(4*np.pi/3,3)) if j==1 else ((0.,4),)
        rad=.003**2
        for anchor,rank in marks:
            ca,sa=np.cos(u[None,:]-anchor),np.sin(u[None,:]-anchor)
            q=((r-1.01*ca)**2+(1.01*sa)**2)/rad
            use=(q>0)&(q<1)
            safe=np.where(use,q,.5)
            w=1-safe
            g=1+rank/12
            z=1e-7*safe**g*w**6
            p=1e-7*safe**(g-1)*w**5*(g*w-6*safe)
            pp=1e-7*safe**(g-2)*w**4*(g*(g-1)*w*w-12*g*safe*w+30*safe*safe)
            qt=2*dr*(r-1.01*ca)/rad
            qu=2*1.01*r*sa/rad
            vals=(z,p*qt,p*qu,pp*qt*qt+p*2*dr*dr/rad,
                  pp*qt*qu+p*2*1.01*dr*sa/rad,
                  pp*qu*qu+p*2*1.01*r*ca/rad)
            for k,value in enumerate(vals):
                out[k,...,2]+=np.where(use,value,0.)
        return out

    def six(self,j,x,u,h=0.):
        x=np.atleast_1d(np.asarray(x,float))
        u=np.atleast_1d(np.asarray(u,float))
        h=float(h)
        if u.ndim!=1 or not np.isfinite(u).all() or not 0<=h<=END:
            raise ValueError('invalid material angle or fixed physical time')
        rows=self.table(j,x)
        a=NATIVE_SCALE*h
        k=np.arange(ORDER+1)
        co,si=np.cos(a),np.sin(a)
        values=[]
        for d,b in JET:
            theta=(u[:,None]-a)*k+b*np.pi/2
            cc=np.cos(theta)*k**b
            ss=np.sin(theta)*k**b
            xx=rows[:,d,0]@cc.T
            yy=rows[:,d,1]@ss.T
            zz=rows[:,d,2]@cc.T
            values.append(np.stack((co*xx-si*yy,si*xx+co*yy,zz),axis=-1))
        return np.stack(values)+self.mark(j,x,u)

    def fixture(self):
        # Native CJS sums each physical Fourier coefficient independently.
        # Include nonzero marker jets as well as the arbitrary curved charts.
        xs=np.array([.071,.313,.627,(1.12-1.0104)/.12,(1.0104-1)/.12])
        u=np.array([.0007,.177,2*np.pi/3+.0009,1.7,4*np.pi/3-.0011])
        hs=np.array([0.,.137,END])
        charts=[[j,float(x)] for j in range(6) for x in xs]
        actual=self._node('--batch',dict(charts=charts,u=u.tolist(),
            h=(NATIVE_SCALE*hs).tolist(),mark=True))
        actual=actual.reshape(6,len(xs),len(u),len(hs),6,3)
        error=0.
        for j in range(6):
            for ih,h in enumerate(hs):
                expected=np.moveaxis(self.six(j,xs,u,h),0,-2)
                error=max(error,float(np.max(abs(expected-actual[j,:,:,ih]))))
        if error>3e-10:
            raise ArithmeticError(('native arbitrary six-jet mismatch',error))
        seams=0.
        us=np.array([.177,.419,1.113,2.77])
        for j in range(6):
            for h in hs:
                values=[]
                for chart,x in ((j,1.),((j+1)%6,0.)):
                    y=self.six(chart,[x],us,h).copy()
                    data=self.original._data(chart,np.array([x]))
                    speed=float(np.hypot(data[4],data[5])[0])
                    speed_prime=float(((data[4]*data[8]+data[5]*data[9])/speed)[0])
                    y[3]=y[3]/speed**2-y[1]*speed_prime/speed**3
                    y[1]/=speed
                    y[4]/=speed
                    values.append(y)
                seams=max(seams,float(np.max(abs(values[0]-values[1]))))
        if seams>3e-8:
            raise ArithmeticError(('actual six-chart arclength seam mismatch',seams))
        marks=float(np.max(abs(self.mark(1,xs,u))))
        if marks==0:
            raise ArithmeticError('fixture omitted physical material mark derivatives')
        return dict(physical=self.physical,coefficient=self.identity['coefficient_archive'],
            prefix=self.identity['actual_prefix'],actual_queries=len(charts)*len(u)*len(hs),
            maximum_native_six_jet_error=error,maximum_closed_arclength_seam_error=seams,
            maximum_nonzero_marker_jet=marks,time_map=self.identity['time_map'],
            fixed_metric=self.original.metric_id,whole_continuous_proof=False)


def load_family(parent,reference,manifest):
    return Family(parent,reference,manifest)


def main():
    p=argparse.ArgumentParser()
    p.add_argument('--reference-out',type=Path)
    p.add_argument('--fixture',nargs=3,type=Path,metavar=('PARENT','REFERENCE','MANIFEST'))
    o=p.parse_args()
    if bool(o.reference_out)==bool(o.fixture):
        raise ValueError('choose one actual reference creation or physical fixture')
    if o.reference_out:
        value=reference_record(W.Waist())
        o.reference_out.write_text(canonical(value)+'\n')
        print(json.dumps(dict(stage='actual-original-R395-reference-record',
            archive=digest(o.reference_out),reference=value)),flush=True)
    else:
        family=load_family(*o.fixture)
        print(json.dumps(dict(stage='actual-D2-complete-six-jet-fixture',
            **family.fixture())),flush=True)


if __name__=='__main__':
    main()
