"""Six-chart physical family rebuilt from the actual two local native archives."""
import hashlib
import importlib.util
import json
from pathlib import Path
import numpy as np
import scipy

path=Path(__file__).with_name('3f95_root_c493_complete_family.py')
spec=importlib.util.spec_from_file_location('original_waist_source',path)
native=importlib.util.module_from_spec(spec)
spec.loader.exec_module(native)

class Family:
    def __init__(self,parent,reference):
        for file,spans,degree in ((parent,128,49),(reference,32,16)):
            with np.load(file,allow_pickle=False) as data:
                if int(data['spans'])!=spans or not np.array_equal(data['ks'],np.arange(1,degree+1)):
                    raise ValueError('different regenerated native or whitening space')
        self.original=native.W.Waist(parent,reference)
        self.m=self.original.m
        sources=native.sources()
        sources[Path(__file__).name]=native.digest(__file__)
        self.identity=dict(schema='replayed-two-archive-complete-waist-1',
            native_coefficients=self.original.field_id,native_archive=native.digest(parent),
            whitening_coefficients=self.original.metric_id,whitening_archive=native.digest(reference),
            local_sources=sources,numerical_radial_roots=[float(v).hex() for v in self.m.bs],
            numerical_parameters={k:float(getattr(self.m,k)).hex() for k in ('width','flat','rf','ri','eps')},
            numpy=np.__version__,scipy=scipy.__version__,all_original_charts_and_material_labels=True,
            original_four_static_holder_marks=True)
        self.physical=hashlib.sha256(json.dumps(self.identity,sort_keys=True,separators=(',',':')).encode()).hexdigest()
    def six(self,chart,x,u,h=0.):
        return np.moveaxis(self.original.jets(chart,x,u,h),-2,0)

def load_family(parent,reference):
    return Family(parent,reference)
