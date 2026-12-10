"""Restore the selected physical world and the exact coordinate-frame definition before changing the initial shape."""
import hashlib,json
from types import SimpleNamespace
import numpy as np
from flint import arb

import new_whole_world_coordinate_fields as before
from selected_real_coordinate_hull_start import ID,ZIP


class Source:
    def __init__(self,path):
        b=json.loads((path/'bound_complete_physical_parent.json').read_text());r=json.loads((path/before.OUTPUT).read_text())
        if b['run']!=ID or b['sha256']!=ZIP or r['parent']!=before.ID:raise ArithmeticError('different coordinate-profile parent')
        class Previous:
            def __truediv__(self,k):
                if k=='bound_complete_physical_parent.json':
                    return SimpleNamespace(read_text=lambda:json.dumps({'run':before.ID,'sha256':before.ZIP}))
                return path/k
            def __getattr__(self,k):return getattr(path,k)
            def __fspath__(self):return str(path)
        self.parent=before.Source(Previous());self.__dict__.update(self.parent.__dict__)
        if self.world!=r['source'] or self.ref.sha!=r['target']:raise ArithmeticError('wrong true initial metric')
        h,i=r['selected']
        with np.load(path/before.COEFF) as z:
            if not np.array_equal(z['selected'],[h,i]) or int(z['denominator'])!=before.DEN or not np.array_equal(z['material_label'],self.peak):
                raise ArithmeticError('different integral coordinate controls')
            self.wclock=z['clock'].copy();self.wbank=z['field'+str(h)][i].copy()
            self.rot=before.Orientation(self.parent,z['material_axis'].copy() if h else None)
            if np.max(abs(self.rot.at(1.)-z['terminal_rotations'][h]))>1e-11:raise ArithmeticError('different material frame')
        self.active=i>0
        if self.active:
            self.world=hashlib.sha256(self.world.encode()+self.wclock.tobytes()+
                np.asarray(self.rot.coeff if self.rot.coeff is not None else [0,0],np.int64).tobytes()+self.wbank.tobytes()).hexdigest()
            data=r['independent'][h];idx=data['indices'].index(i);sign=int(np.argmax(data['values'][idx][:2]))
            feet=np.asarray(data['sites'][idx]);self.peak=feet[sign,1:].copy();self.hot=feet[:,1:];self.hot_times=feet[:,0]
        if self.world!=r['world']:raise ArithmeticError('wrong selected three-coordinate movie')
        self.mark=list(map(arb,r['signed']));self.image=arb(r['image'])
        self.atlas=before.Atlas(self.parent.mark_positions@self.rot.at(1.),float(self.D))
        self.clock=np.unique(np.r_[self.clock,self.wclock])

    def frame(self,t,q,registered):
        raw=self.parent.frame(t,q,registered)
        if not self.active:return raw
        R=self.rot.at(t);data=before.rotate(raw,R)
        a=before.blend(t,self.wclock,self.wbank)
        vals=self.atlas.apply(data[0],self.atlas.controls(a))
        return tuple(x@R.T for x in before.move(*data,*vals))
