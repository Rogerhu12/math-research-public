"""All unchanged operands from the verified R879 journal remain available inside the new book."""
import hashlib
import json
from pathlib import Path
from fractions import Fraction as Q
from types import SimpleNamespace
import numpy as np
from r851_native_paid_book import aid,plain,sha,rebuild
from r858_book_and_completed_donor import Paid,digest_file
from r858_frozen_metric_and_all_material_jets import freeze_coefficients,one_metric
from r859_canonical_numerical_Enneper_world import FastCollar,CanonicalWorld,floating_shared
from r859_exact_completed_valley_on_both_real_bottom_planes import Footprint
from r864_actual_marked_harmonic_Enneper_continuation import sources
from r871_enneper_interval_equations import union,DEN
from r874_certified_first_parabolic_circle import raw
from r877_two_arc_and_long_negative_material import right_angle_kernel,cosine
from r879_positive_common_weight_Bernstein_clock import Material
from r879_actual_recovered_positive_clock import certified_reference
from r879_two_completed_physical_geometry_ledgers import Original,GeometryBook
from r884_two_full_shoulders_one_registered_position import ends,shoulder_clock,Joined


from r884_log_transverse_speed_closed_port import SlopeShoulders


class Ledger:
    def __init__(self,path):
        self.root=Path(path);self.state=json.loads((self.root/'checkpoint.json').read_bytes())
        self.fp=self.state['identity']
        self.pin=json.loads((self.root/'verified-original-R879-inventory.json').read_bytes())
        if self.pin['identity']!=self.fp:raise ValueError('wrong verified R879 ledger')
        self.table={};self.failed={};self.used=set()
        with (self.root/'cost.jsonl').open('rb') as stream:
            for row in map(json.loads,stream):
                if row['event']=='saved':self.table[row['file']]=row
                elif row['event']=='failed':self.failed[row['file']]=row
        if len(self.table)!=self.pin['saved']:raise ValueError('incomplete R879 operands')
        self.files=json.loads((self.root/'verified-native-file-hashes.json').read_bytes())

    def find(self,kind,key):
        name=kind+'-'+sha(plain([self.fp,kind,key]).encode())+'.npz'
        if name not in self.table:
            if name in self.failed:raise ValueError('previously retained R879 failure '+self.failed[name]['error'])
            return False,None
        prefix='units/'+name
        file=self.root/prefix;meta=self.files[prefix]
        if name not in self.used and digest_file(file)!=meta['sha256']:raise ValueError('changed paid R879 operand')
        with np.load(file,allow_pickle=False) as raw_data:
            src=json.loads(raw_data['meta'].tobytes())
            if src['id']!=self.fp or src['kind']!=kind or plain(src['key'])!=plain(key):
                raise ValueError('R879 semantic input does not match the new request')
            value=rebuild(src['data'],raw_data)
        self.used.add(name)
        return True,value


class JoinedBook(GeometryBook):
    def __init__(self,fresh,originals,older,native):
        super().__init__(fresh,originals,older);self.native=native

    def unit(self,kind,key,make):
        if not kind.startswith('R884_'):
            hit,value=self.native.find(kind,key)
            if hit:return value
        return super().unit(kind,key,make)


def height(book,design,right):
    """The right R877 radius increments are inherited. The oriented height uses its own sine integral."""
    _,_,A=map(raw,design['outer_cut_radius_and_derivatives'])
    _,dr,first,last,p=right_angle_kernel(A)
    if len(right)!=256:raise ValueError('missing actual original R877 signed radius cells')
    halfpi=union(Q(333,212),Q(355,226))
    def theta(x):return first+(last-first)*x*x*(3-2*x)+p*(dr*x*x*(x-1))
    def sine(v):
        lo,hi=ends(halfpi-v);m=(lo+hi)/2;e=(hi-lo)/2
        return (cosine(m)+union(-e,e)).meet(union(0,1))
    C=Q(1,512);sim=Q.from_float(1.02)/Q.from_float(.22)
    z=union(Q.from_float(-.61),Q.from_float(-.61)+2*sim*C**4)
    for i in range(256):
        def item():
            e=union(theta(Q(i,256)),theta(Q(i+1,256)))
            return (sine(e)*(dr/256)).pack()
        dz=book.unit('R884_reflected_right_target_signed_vertical_increment',
                     [design['original_outer_cut_unit'],i,256,right[i]],item)
        z=z+raw(dz)
    return z


def setup(req,opt,root,opening):
    native=Ledger('r884-original-r879')
    net,q0,ancestor,source,old=sources(opt,req['scope'])
    donors=[Original(Path('r879-completed-r'+i),i) for i in ('861','864')]
    mr=Path('r879-completed-r877')
    transfer=json.loads((mr/'complete-transfer.json').read_bytes())
    bits=json.loads((mr/'selected-original-material-primitives.json').read_bytes())
    candidate=opt.get('cone_input','log_transverse_speed')
    if candidate not in ('log_transverse_speed','small_oval'):
        raise ValueError('unknown complete cone input')
    order=opt.get('cone_half_order',64)
    if type(order) is not int or order<8 or order%2:
        raise ValueError('a positive even angular half-order is required')
    fp=dict(source=req['scope']['scientific_bindings'],cone_input=candidate,cone_half_order=order,
            original879=native.fp,native879=native.pin['official_whole'],
            R877=transfer['native'],R861=donors[0].identity,R864=donors[1].identity)
    fresh=Paid(root,fp,opt['science_seconds']);opening.update(fresh=fresh,native=native)
    book=JoinedBook(fresh,donors,old,native)
    modes=source.all_modes(book)
    knots,c,_=book.unit('R859_numerical_image_of_all_exact_shared_source_jets',source.fp,lambda:floating_shared(net,modes))
    coef=source.get('R858_missing_structural_constants_of_original_frozen_g',source.fp)
    if coef is None:
        coef=book.unit('R859_missing_structural_target_constants',source.fp,
             lambda:freeze_coefficients(SimpleNamespace(tail=SimpleNamespace(kind='R851'))))
    tail=FastCollar(book,old.id,opt['slope_order'],opt['slope_depth'],source)
    book.unit('R859_shared_exact_axial_parent_and_terminal_rounding',[old.id,opt['slope_depth']],tail.seam_debits)
    world=CanonicalWorld(knots,c,tail,opt['degree'],opt['design_degree']);world.initial_q=q0
    valley=Path(opt['completed_r857_valley'])
    if digest_file(valley)!=req['source_sha256'][str(valley)]:raise ValueError('changed retained R857 valley')
    world.footprint=Footprint(world,json.loads(valley.read_bytes()),source)
    world.footprint.tighten_bottom(book,opt['stationary_mass_quadrature'])
    w=SimpleNamespace(q=q0,design_degree=4,tail=SimpleNamespace(kind='R851'))
    def original_outer(a,b):
        kind='R861_fixed_material_point_speed_and_radius' if a==b else 'R861_positive_true_arc_increment_and_radius_range'
        key=[aid(q0[-10:]),float(a)] if a==b else [aid(q0[-10:]),float(a),float(b)]
        for donor in reversed(donors):
            if Q.from_float(float(a))==a and Q.from_float(float(b))==b:
                got=donor.fetch(kind,key)
                if got is not None:return [union(Q.from_float(float(x)),Q.from_float(float(y))) for x,y in got]
        m,d=one_metric(w,coef,a,b,'binary_source_lift')
        return [union(Q(np.asarray(v.lo).item()),Q(np.asarray(v.hi).item())) for v in (m,d)]
    law=Material(bits['design'],[(Q(a),Q(b),z) for a,b,z in bits['first']],bits['right'],original_outer)
    ref=certified_reference(book,law,np.r_[world.knots,world.cut,.63,.74,.78,opt['original_peak_radii']],opt['reference_cells'])
    clock=shoulder_clock(law,Q(1,20))
    z=height(book,bits['design'],bits['right'])
    h0,h1=ends(z);zcut=float((h0+h1)/2)
    joined=(SlopeShoulders(book,clock,zcut,order) if candidate=='log_transverse_speed' else Joined(clock,zcut))
    seeds=[(d.case,d.q) for d in donors]
    if native.state.get('q') is not None:
        q=np.asarray(native.state['q'],dtype='<f8')
        if aid(q)!=native.state['q_identity']:raise ValueError('unrecognized exact R879 current field')
        if all(not np.array_equal(q,v) for _,v in seeds):seeds.append(('879',q))
    return SimpleNamespace(book=book,native=native,donors=donors,q0=q0,world=world,coef=coef,law=law,
              ref=ref,joined=joined,zcut=[str(h0),str(h1)],seeds=seeds)
