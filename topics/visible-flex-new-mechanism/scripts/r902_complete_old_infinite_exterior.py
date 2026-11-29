"""Read the original paid deep-cell integrals and expose the genuine infinite exterior of R902."""
import hashlib
import json
from bisect import bisect_right
from fractions import Fraction as Q
from functools import lru_cache
from zipfile import ZipFile
from r871_enneper_interval_equations import DEN,I,val,union
from r874_certified_first_parabolic_circle import raw
from r874_true_infinite_outer_meridian import cuts,level,log_q,slope
from r879_registered_full_arclength_material import TC
from r902_registered_two_ramp_meridian_and_exact_primitive import C,RB,SIGMA,ZT

RATE=SIGMA*C/(1-TC)
OLD_ID='c190b00ae9144feafc7daed56f21fabf5060dedf09ffdbb7c4e9e1c0aef226db'
PARENT_TERMINAL_SHA='34eeb0d2e33d506e5e9a7d710d74eef394d43e8ca1ce096ef924817902a4e868'


def sha(x):
    return hashlib.sha256(x).hexdigest()


def plain(v):
    return json.dumps(v,sort_keys=True,separators=(',',':'),ensure_ascii=True,allow_nan=False).encode()


class DeepExterior:
    def __init__(self,staged):
        with ZipFile(staged/'original.zip') as z:
            names=z.namelist()
            hits=[n for n in names if n.endswith('original-r874/state/outer-deep.json')]
            if len(hits)!=1:raise ValueError('unique retained R874 physical exterior required')
            base=hits[0][:-len('outer-deep.json')]
            final=z.read(base+'final.json')
            if not final.endswith(b'\n') or sha(final[:-1])!=PARENT_TERMINAL_SHA:
                raise ValueError('different original R874 terminal')
            checksum=json.loads((staged/'full-original-file-hashes.json').read_bytes())
            def get(n):
                body=z.read(n)
                if checksum[n]!={'bytes':len(body),'sha256':sha(body)}:raise ValueError('different retained source '+n)
                return json.loads(body)
            summary=get(hits[0])
            rows=summary['first_finite_turns'];N=len(rows)
            if [r['n'] for r in rows]!=list(range(N)) or N==0:raise ValueError('noncontiguous original dyadic shells')
            self.rest=C/(1<<N)
            self.cap=raw(summary['unbounded_depth_uniform_geometry']['Wprime_abs'])
            self.total=raw(summary['integral_W_dd'])
            if self.cap.hi>=Q(13,100)*DEN or Q(summary['infinite_unintegrated_remainder_upper'])!=2*self.rest**4:
                raise ArithmeticError('incorrect inherited infinite-cell bound')
            journal_name=base+'events.jsonl'
            journal=z.read(journal_name)
            if checksum[journal_name]!={'bytes':len(journal),'sha256':sha(journal)}:
                raise ValueError('different R874 paid-event journal')
            events=(json.loads(line) for line in journal.splitlines())
            tokens=[e['unit'] for e in events if e['status']=='saved' and e['kind']=='new_physical_outer_height_integral']
            if len(set(tokens))!=len(tokens):raise ValueError('repeated source scientific transaction')
            self.cells=[];self.tokens=[]
            # Reopen only genuinely paid height objects selected by the original entire ledger.
            for tok in tokens:
                rec=get(base+'units/'+tok+'.json')
                n,j,count=rec['key'];z0=rec['value']
                if (rec['identity'],rec['kind'])!=(OLD_ID,'new_physical_outer_height_integral') or \
                        sha(plain([OLD_ID,rec['kind'],rec['key']]))!=tok or sha(plain(z0))!=rec['value_sha256']:
                    raise ValueError('different signed original integral object')
                if not 0<=n<N or not 0<=j<7 or count<=0:raise ValueError('unexpected inherited cell')
                _,edge=cuts(n)
                self.cells.append((edge[j],edge[j+1],n,j,raw(z0),tok))
            self.cells.sort(key=lambda c:c[0])
            if len(self.cells)!=7*N:raise ValueError('incomplete original physical height integrals')
            self.prefix=[union(0,2*self.rest**4)]
            point=self.rest
            for a,b,n,j,v,tok in self.cells:
                if point!=a or b<=a:raise ValueError('old height cell partition has a gap')
                self.prefix.append(self.prefix[-1]+v);point=b;self.tokens.append(tok)
            if point!=C:raise ValueError('old height integrals do not reach the original cut')
            self.total=self.total.meet(self.prefix[-1])
            self.starts=[x[0] for x in self.cells]
            self.summary_identity=sha(plain(summary))

    def bound(self,lo,hi):
        if not TC<=lo<=hi<=1:raise ValueError('registered exterior range required')
        a=C*(1-hi)/(1-TC);b=C*(1-lo)/(1-TC)
        return RATE*union(1,(val(1)+val(8*b**3).sq()).sqrt()),union(RB-SIGMA*b,RB-SIGMA*a)

    @lru_cache(maxsize=4096)
    def height_mass(self,x):
        if not 0<=x<=C:raise ValueError('radius outside the infinite exterior')
        if x==0:return val(0)
        if x<=self.rest:return union(0,2*x**4)
        if x==C:return self.total
        k=bisect_right(self.starts,x)-1
        a,b,n,j,mass,_=self.cells[k]
        if x==a:return self.prefix[k]
        if x==b:return self.prefix[k+1]
        # A new prefix inside one original cell is bounded from both endpoints,
        # since each possibly nonmonotone W has 0 <= W <= 8*b^3.
        sub=union(0,(x-a)*8*b**3)
        tail=union(0,(b-x)*8*b**3)
        return (self.prefix[k]+sub.meet(mass-tail)).meet(union(0,2*x**4))

    def point_slope(self,x):
        if x==0:return val(0),val(0)
        if not 0<x<=C:raise ValueError('exterior radius outside material')
        n=max(0,(C/x).numerator.bit_length()-(C/x).denominator.bit_length())
        while x>C/(1<<n):n-=1
        while x<C/(1<<(n+1)):n+=1
        _,edge=cuts(n);j=min(6,bisect_right(edge,x)-1)
        a,b=edge[j:j+2];y=(x-a)/(b-a);h=level(j,y)
        hp=([0,Q(-1,2),0,1,0,Q(-1,2),0][j])*30*y*y*(1-y)**2/(b-a)
        w=slope(x,h).meet(union(0,8*x**3))
        wp=w*(val((5-2*h)/x)+hp*log_q(256/x**2))
        return w,wp.meet(I(-self.cap.hi,self.cap.hi))

    def material_jet(self,t):
        if not TC<=t<=1:raise ValueError('original exterior material coordinate needed')
        x=C*(1-t)/(1-TC);w,wp=self.point_slope(x)
        d=val(RB-SIGMA*x);z=val(ZT)+SIGMA*self.height_mass(x)
        m=RATE*(1+w.sq()).sqrt();wp_t=-C*wp/(1-TC)
        mt=RATE*w*wp_t/(1+w.sq()).sqrt()
        return dict(radius=d,height=z,m=m,mt=mt,rt=val(RATE),zt=-RATE*w,
                    rtt=val(0),ztt=-RATE*wp_t,slope=w,physical_x_derivative=wp)

    def receipt(self):
        return dict(ancestor=OLD_ID,original_outer_summary=self.summary_identity,actual_consumed_cells=self.tokens,
                    remaining_true_dyadic_interval=['0',str(self.rest)],height_mass_at_cut=self.total.pack(),
                    all_depth_abs_slope_derivative=self.cap.pack(),original_scientific_replays=0)
