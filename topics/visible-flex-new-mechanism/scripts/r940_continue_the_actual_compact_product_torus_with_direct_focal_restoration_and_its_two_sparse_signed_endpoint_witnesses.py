"""Continue the retained compact physical world with a focal-priority finite program and true endpoint feet."""
import hashlib,inspect,json
from pathlib import Path
from types import SimpleNamespace

import numpy as np
from flint import arb
import actual_compact_physical_gradient as oldsolver
import compact_after_scale as old
import equal_area_full_parallel_family as profile
from compact_endpoint_witnesses import Anchors
from selected_compact_continuation import ID,ZIP
from joint_period_physical_torus_step import points,unique_rows

CENTER_DEN=2**28


class Current:
    def __init__(self,p):
        got=json.loads((p/'bound_complete_physical_parent.json').read_text())
        rec=json.loads((p/'returned_compact_receipt.json').read_text())
        if got['run']!=ID or got['sha256']!=ZIP or rec['parent']!=old.ID:raise ArithmeticError('wrong compact parent')
        class Parent:
            def __truediv__(self,key):
                if key=='bound_complete_physical_parent.json':
                    return SimpleNamespace(read_text=lambda:json.dumps({'run':old.ID,'sha256':old.ZIP}))
                return p/key
            def __fspath__(self):return str(p)
            def __getattr__(self,key):return getattr(p,key)
        code=inspect.getsource(old.Actual)
        a=code.index('        found=None;known=');b=code.index('        self.seed_witness=',a)
        code=code[:a]+'        known,value,found=saved_witness\n'+code[b:]
        a=code.index('self.Dlo,self.lower_labels=initial_diameter_lower(A)')
        code=code[:a]+code[a:].replace('self.Dlo,self.lower_labels=initial_diameter_lower(A)','self.Dlo,self.lower_labels=saved_chord',1)
        env={**old.__dict__,'saved_witness':rec['seed_focal_witness'],'saved_chord':(arb(rec['initial_diameter_lower']),rec['diameter_lower_pair'])}
        exec(compile(code,'restore-compact-parent-with-stored-focal-foot','exec'),env)
        self.base=env['Actual'](Parent());A=self.base
        if A.world!=rec['previous_world'] or A.ref.sha!=rec['target']:raise ArithmeticError('different compact seed')
        chosen=rec['selected']
        with np.load(p/'returned_compact_controls.npz') as z:
            code_selected=int(z['selected'])
            if code_selected!=(chosen if chosen is not None else -1) or int(z['denominator'])!=oldsolver.DEN:
                raise ArithmeticError('wrong saved physical controls')
            self.oldclock=z['clock'].copy();raw=z['ticks'].copy()
            if not np.array_equal(z['anchors'],A.anchors) or float(z['radius'])!=A.radius:raise ArithmeticError('different actual support geometry')
        if chosen is None:
            tested=rec['independent_indices'];h=np.asarray(rec['independent']);admissible=[]
            for j,i in enumerate(tested):
                if i and h[j,2]<h[0,2]-1e-7 and h[j,:2].max()<A.peak_budget:
                    m,im=original_endpoint(A,raw[i,-1])
                    if min(m)>arb('.3') and im>0:admissible.append((h[j,2],i))
            origin=min(admissible)[1] if admissible else 0
        else:origin=chosen
        self.oldbank=raw[[origin]];self.ref=A.ref;self.D,self.Dlo,self.r=A.D,A.Dlo,A.r;self.ts=A.ts;self.g=A.g
        self.clock=self.oldclock;self.qh=A.qh;self.required_times=A.required_times;self.required_material=A.required_material
        self.lower_labels=A.lower_labels
        self.phase_one=chosen is None;self.incumbent=rec['world'];self.incumbent_marks=rec['terminal_signed'];self.incumbent_image=rec['image']
        idx=rec['independent_indices'].index(origin)
        self.peak_budget=A.peak_budget if self.phase_one else max(rec['independent'][idx][:2])
        self.peaks=np.asarray(rec['witnesses'][idx]);self.anchors=np.vstack((self.peaks[:,1:],A.peaks[[2],1:],[[.22,.43],[.51,.86],[.77,.13],[.90,.57]]))
        self.radius=float(A.D)*.29
        self.world=hashlib.sha256(A.world.encode()+A.anchors.tobytes()+np.float64(A.radius).tobytes()+self.oldclock.tobytes()+raw[origin].tobytes()).hexdigest() if origin else A.world
        if chosen is not None and self.world!=rec['world']:raise ArithmeticError('different selected physical field')
        self.mark,self.image=original_endpoint(A,raw[origin,-1])
        self.terminal_start=self.frame(1.,self.anchors,True)[0]
        self.terminal_ticks=np.rint(CENTER_DEN*self.terminal_start).astype(np.int64)
        total=arb(0)
        for v in raw[origin,-1]:
            a,b,c,h,k,l=[arb(int(z))/oldsolver.DEN for z in v]
            total+=max((abs(a)+abs(h)+abs(k)).upper(),(abs(b)+abs(h)+abs(l)).upper(),(abs(c)+abs(k)+abs(l)).upper())
        total=(total*arb(A.radius)*(arb(8)/9)**4/3).upper()
        self.feet=Anchors(A.base.original.a,[(A.base.bank[0,-1],profile.DEN),(A.bank[0,-1],profile.DEN)],
                           self.mark,self.image,self.Dlo,total)
        global LAST
        LAST=self
        self.seed_witness=dict(previous_index=int(origin),previous_was_accepted=chosen is not None,
            previous_geometry=rec['independent'][idx][2],original_normal_foot=rec['seed_focal_witness'])

    def frame(self,t,q,material=False):
        A=self.base;raw=A.frame(t,q,material);controls=oldsolver.interpolation(t,self.oldclock,self.oldbank)[0]
        return oldsolver.local.transform(*raw,A.centers(t),A.radius,controls) if np.any(controls) else raw

    def centers(self,t):
        ref=self.terminal_ticks.astype(float)/CENTER_DEN
        return ref if t==1. else self.frame(t,self.anchors,True)[0]+t**16*(ref-self.terminal_start)

    def endpoint_bounds(self,ticks):
        return self.feet.bounds(self.terminal_ticks,CENTER_DEN,self.radius,ticks,oldsolver.DEN)


def endpoint(A,controls):
    a,b=original_endpoint(A,controls);c,d=A.endpoint_bounds(controls)
    return [max(x,y) for x,y in zip(a,c)],max(b,d)


if __name__=='__main__':
    import finite_compact_world_cones as finite
    original_endpoint=oldsolver.endpoint
    code=inspect.getsource(oldsolver.build)
    key='cp,stat=active.solve(trust,guard,np.log(v/target),J,mix)'
    if code.count(key)!=1:raise ArithmeticError('unexpected compact finite solve')
    code=code.replace(key,"""if k==3:
                cp,stat=active.solve(trust,1.,np.log(v/target),J,0.,phase_tensor=A.peak_budget)
            else:cp,stat=active.solve(trust,guard,np.log(v/target),J,mix)""")
    env={**oldsolver.__dict__,'Finite':finite.Finite,'endpoint':endpoint}
    exec(compile(code,'localized-focal-restoration-at-fixed-full-tensor-budget','exec'),env)
    oldsolver.build=env['build'];oldsolver.ID=ID;oldsolver.Source=Current;oldsolver.endpoint=endpoint
    oldsolver.main()
    np.savez_compressed(Path('world')/'actual_dyadic_compact_end_centers_and_their_two_registered_motion_foot_sets.npz',
                        centers=LAST.terminal_ticks,denominator=CENTER_DEN,anchors=LAST.anchors)
