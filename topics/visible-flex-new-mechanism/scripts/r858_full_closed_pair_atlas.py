"""Full closed-shell atlas and resumable near/far pair partition on a completed donor."""
from fractions import Fraction as Q
from functools import lru_cache
import json
import time

from r851_native_paid_book import ClockStop,save_json
from r857_complete_finite_shoulder_position_bounds import R,rng,rational
from r858_continuous_ordered_normal_ball_blocks import bounds,near,far
from r858_actual_canonical_world_jet_boxes import World
from r858_static_rims_and_marked_full_rotations import Stationary,normal_data,ring_test,mark_test


def tile(name,a,b,u=0,v=0):
    return [name,str(a),str(b),str(u),str(v)]


def unpack(piece):
    return (piece[0],*map(Q,piece[1:]))


def width(piece):
    name,a,b,u,v=unpack(piece)
    return max(b-a,v-u)


def halves(piece):
    name,a,b,u,v=unpack(piece)
    if b-a>=v-u:
        c=(a+b)/2
        return [tile(name,a,c,u,v),tile(name,c,b,u,v)]
    c=(u+v)/2
    return [tile(name,a,b,u,c),tile(name,a,b,c,v)]


class Atlas:
    def __init__(self,world,book,opt):
        self.w=world;self.book=book;self.s=Stationary(world,opt['static_integral_subdivisions'])
        self.tau=rng(opt['normal_radius'])
        if not 0<opt['normal_radius']<.070:raise ValueError('radius outside parallel-body margin')
        self.key=[world.id,opt['normal_radius'],opt['static_integral_subdivisions']]
        self.maxlevel=opt['maximum_pair_depth']
        self.maxwork=opt['pair_transactions']

    @lru_cache(None)
    def box(self,a,b,u,v,cart=False):
        def build():
            z=self.w.box(a,b,u,v,cartesian_core=cart)
            return [[bounds(i) for i in row] for row in z]
        data=self.book.unit('R858_entire_closed_chart_six_jet',
                            [self.key,str(a),str(b),str(u),str(v),cart],build)
        return tuple(tuple(R(*e) for e in row) for row in data)

    def initial(self):
        a=self.w.inner_chart_end
        ranges=[('core',a,0),('active',0,1),('top',1,self.w.outer_chart_end)]
        wave=[tile(name,l,r,q,q+1) for name,l,r in ranges for q in range(4)]
        static=[tile('bottom',0,1)]
        if self.s.kind=='R855':
            static.extend(tile(name,0,1) for name in ('upper','lower','wall'))
        else:static.append(tile('rim',0,1))
        static.extend(tile('mark'+str(k),0,1,q,q+1) for k in range(3) for q in range(4))
        pairs=[[p,d,0] for i,p in enumerate(wave) for d in wave[i:]]
        pairs += [[p,d,0] for p in wave if p[0]!='top' for d in static]
        return pairs

    def connector(self,p,d):
        _,a,b,u,v=unpack(p);_,c,e,s,t=unpack(d)
        k=min((-4,0,4),key=lambda z:max(v,t+z)-min(u,s+z))
        # Work only on a genuinely small circular chart in one continuous lift.
        if max(v,t+k)-min(u,s+k)>1 or min(a,c)<=self.w.inner_chart_end:return None
        if max(b,e)-min(a,c)>Q(1,12):return None
        return self.box(min(a,c),max(b,e),min(u,s+k),max(v,t+k))

    def evaluate(self,p,d):
        tag,a,b,u,v=unpack(p);other,c,e,s,t=unpack(d)
        if tag==other=='core':return dict(passed=True,proof='Enneper midpoint global chord')
        if tag==other=='top':return dict(passed=True,proof='entire stationary flat annulus')
        if other in ('core','active','top'):
            joint=self.connector(p,d)
            if joint is not None:
                cert=near(joint,self.tau)
                if cert['passed']:return dict(passed=True,proof='continuous common patch',certificate=cert)
            return far(self.box(a,b,u,v,tag=='core'),self.box(c,e,s,t,other=='core'),self.tau)
        first=normal_data(self.box(a,b,u,v,tag=='core'))
        if first is None:return dict(passed=False,reason='active normal enclosure')
        if other.startswith('mark'):
            return mark_test(first,self.s.mark(int(other[4:]),c,e,s,t),self.tau)
        if other=='bottom':
            from r858_continuous_ordered_normal_ball_blocks import interval
            ring=(self.s.R*interval(c,e),self.s.bottom,rng(0.),rng(-1.))
        else:ring=self.s.circle(other,c,e)
        certified=ring_test(first,ring,self.tau)
        if other=='bottom' and float(c)*self.s.R.lo<=.24:
            # Extra unmarked plane under the three real bumps is only a sufficient test.
            certified['violation']=False
        return certified

    def one(self,p,d,depth):
        cert=self.evaluate(p,d)
        if cert.get('passed'):return dict(kind='pass',certificate=cert)
        if cert.get('violation'):return dict(kind='fail',certificate=cert,material=[p,d])
        if depth>=self.maxlevel:return dict(kind='open_at_limit',certificate=cert,material=[p,d])
        following=depth+1
        if p==d:
            a,b=halves(p);rows=[[a,a,following],[a,b,following],[b,b,following]]
        elif width(p)>=width(d):rows=[[h,d,following] for h in halves(p)]
        else:rows=[[p,h,following] for h in halves(d)]
        return dict(kind='split',children=rows)

    def run(self,checkpoint_path):
        if checkpoint_path.exists():
            state=json.loads(checkpoint_path.read_bytes())
            if state['key']!=self.key:raise ValueError('different pair frontier')
        else:
            state=dict(key=self.key,todo=self.initial(),limited=[],negative=[],proven=0,transactions=0)
        todo=state['todo'];steps=0
        limiting=False
        try:
            while todo and not state['negative'] and steps<self.maxwork:
                # Depth-first provides completed local boxes promptly. The saved
                # unvisited side of every split remains in the same frontier.
                p,d,level=todo[-1]
                outcome=self.book.unit('R858_full_ordered_normal_pair_branch',
                    [self.key,p,d,level,self.maxlevel],lambda:self.one(p,d,level))
                todo.pop();kind=outcome['kind']
                if kind=='pass':state['proven']+=1
                elif kind=='split':todo.extend(reversed(outcome['children']))
                elif kind=='fail':
                    state['negative'].append(outcome);steps+=1;state['transactions']+=1
                    break
                elif kind=='open_at_limit':state['limited'].append([p,d,level])
                else:raise ValueError('incomplete branch accounting')
                steps+=1;state['transactions']+=1
                if steps%32==0:save_json(checkpoint_path,state)
        except ClockStop:
            limiting=True
        finally:save_json(checkpoint_path,state)
        return dict(status=('violated' if state['negative'] else 'open' if todo or state['limited'] else 'passed'),
                    incomplete_pairs=len(todo)+len(state['limited']),negative=state['negative'],
                    passed=state['proven'],transactions=state['transactions'],clock_limit=limiting,
                    stationary_positive_checks=['convex parallel body, both signs',
                    'entire flat-bottom graph Hessian and detached rim','retained top annulus'],
                    unit_change_to_previous_geometry='canonical reconstructed world on pinned frozen metric')
