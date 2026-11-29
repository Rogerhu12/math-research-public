"""Resume the identical numerical batches while releasing clean mapped residual pages."""
import gc
import importlib.util
import mmap
import os
from pathlib import Path
import resource
import sys
import numpy as np
here=Path(__file__).resolve().parent
sp=importlib.util.spec_from_file_location('frontal_direct',here/'3f95_r262_frontal_lm.py')
front=importlib.util.module_from_spec(sp);sp.loader.exec_module(front)
oldmap=np.lib.format.open_memmap
class Released(np.memmap):
    def __setitem__(self,key,value):
        super().__setitem__(key,value)
        self.flush();self._mmap.madvise(mmap.MADV_DONTNEED)
def lowmap(name,*args,**kwargs):
    a=oldmap(name,*args,**kwargs)
    if Path(name).name=='physical-residual.npy':return a.view(Released)
    return a
np.lib.format.open_memmap=lowmap
oldload=front.load
def loader(path):
    m=oldload(path)
    if Path(path).name=='3f95_r262_external_training.py':
        old=m.class_for
        def cls(stream):
            source=old(stream);get=source.get
            def small(self,index):
                if self.which!=index:self.residual._mmap.madvise(mmap.MADV_DONTNEED)
                return get(self,index)
            source.get=small;return source
        m.class_for=cls
    return m
front.load=loader
front.main()
