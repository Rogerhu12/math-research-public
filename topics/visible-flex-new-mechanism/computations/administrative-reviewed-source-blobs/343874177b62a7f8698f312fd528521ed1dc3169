"""One shared restoration of the actual H88 projective tensor, two legs and saved fields."""
import hashlib
import json
import numpy as np
from r935_two_distinct_first_bendings_and_their_actual_cubic_quartic_and_quintic_positions import Jacobi
from r935_ambient_projective_polar_jets_and_whole_endpoint_supports import charts


class ProjectiveWorld:
    def __init__(self,original):
        self.original=original
        self.descriptor=original['descriptor']
        self.digest=hashlib.sha256(json.dumps(self.descriptor,sort_keys=True,separators=(',',':')).encode()).hexdigest()
        if self.digest!=original['fixed_metric_sha256']:
            raise ValueError('the archived projective metric digest does not match its exact source descriptor')
        self.model=self.descriptor['profile']
        self.axis=np.asarray(self.descriptor['axes'],float)
        self.modes=[tuple(v) for v in original['mode_labels']]
        # AllParities.solve_both explicitly returns Jacobi polynomials for every angular channel.
        self.fields=[{int(k):[Jacobi(x['alpha'],x['co']) for x in rows] for k,rows in f.items()}
                     for f in original['selected_polar_fields']]
        self.dimension=1+3*len(self.modes)+9*len(self.fields)
        self._charts={}
        self.available=[]
        for i,branch in enumerate(original['branches']):
            if branch.get('status')=='returned':
                self.powers(i)
                self.available.append(i)
        if not self.available:
            raise ValueError('the actual H88 archive contains no completed physical branch')

    def chart(self,rule):
        key=tuple(rule)
        if key not in self._charts:
            self._charts[key]=charts(self.model,self.axis,self.modes,self.fields,key)
        return self._charts[key]

    def powers(self,index):
        p=np.asarray(self.original['branches'][index]['power_controls'],float)
        if p.ndim!=2 or p.shape!=(8,self.dimension) or np.any(p[0]) or not np.isfinite(p).all():
            raise ValueError('the actual position path must have eight finite powers and its frozen middle')
        return p.copy()
