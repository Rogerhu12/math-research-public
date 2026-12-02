"""Cover whole rational ribbon rulings by exact mixed faces of the returned corrected regular complex."""
import argparse
from collections import defaultdict
from fractions import Fraction as Q
from hashlib import sha256
from itertools import combinations
import json
from pathlib import Path
import time
import numpy as np
import torsion_helix_true_local_skin_graph as local_arithmetic
from torsion_helix_true_local_skin_graph import upper_sqrt

NAMES=('graft-return','regular-state','local-return','finite-archive','cloud','support-return','core-return')


def sha(path):
    return sha256(Path(path).read_bytes()).hexdigest()


def dy(v):
    return Q.from_float(float(v))


def dot(a,b):
    return sum((v*w for v,w in zip(a,b)),Q(0))


def add(a,b):
    return tuple(v+w for v,w in zip(a,b))


def sub(a,b):
    return tuple(v-w for v,w in zip(a,b))


def mul(k,a):
    return tuple(k*v for v in a)


def cross(a,b):
    return (a[1]*b[2]-a[2]*b[1],a[2]*b[0]-a[0]*b[2],a[0]*b[1]-a[1]*b[0])


def solve_inverse(M):
    n=len(M);A=[[M[i][j] for j in range(n)]+[Q(i==j) for j in range(n)] for i in range(n)]
    for j in range(n):
        d=A[j][j]
        if d<=0:raise ArithmeticError('Invalid Gram matrix for a simplex of the verified complex')
        A[j]=[v/d for v in A[j]]
        for i in range(n):
            if i!=j:
                h=A[i][j];A[i]=[p-h*q for p,q in zip(A[i],A[j])]
    return tuple(tuple(r[n:]) for r in A)


def poly(f):
    a=f(Q(0));p=f(Q(1));m=f(Q(-1))
    return a,(p-m)/2,(p+m)/2-a


def extrema(q,l,h):
    a,b,c=q
    xx=[l,h]
    if c and l<=-b/(2*c)<=h:xx.append(-b/(2*c))
    vv=[a+x*(b+c*x) for x in xx]
    return min(vv),max(vv)


class Faces:
    def __init__(self,sites,weights,tets):
        self.cf=np.asarray(sites);self.df=np.sum(self.cf*self.cf,axis=1)/2-weights
        self.c=[tuple(dy(v) for v in row) for row in sites]
        self.d=[dot(q,q)/2-dy(w) for q,w in zip(self.c,weights)]
        self.neighbors=[set() for _ in self.c]
        blocks=[set() for _ in range(5)]
        for t in tets:
            v=tuple(sorted(map(int,t)))
            if len(set(v))!=4:raise ArithmeticError('Repeated site index in a tetrahedron')
            for n in (1,2,3,4):blocks[n].update(combinations(v,n))
            for i,j in combinations(v,2):self.neighbors[i].add(j);self.neighbors[j].add(i)
        if len(blocks[1])!=len(self.c) or {v[0] for v in blocks[1]}!=set(range(len(self.c))):
            raise ArithmeticError('This neighbor-only certificate requires every supplied site in the verified regular mesh')
        self.all=sorted(s for b in blocks for s in b)
        self.exact={};self.proposers=[]
        for m in (1,2,3,4):
            ss=sorted(blocks[m]);ids=np.asarray(ss,dtype=int);c=self.cf[ids];base=c[:,0]
            if m==1:
                op=np.zeros((len(ids),0,3));bias=np.empty((len(ids),0));V=op
            else:
                V=c[:,1:]-c[:,:1];diff=self.df[ids[:,1:]]-self.df[ids[:,:1]]
                # Approximate ranking only. Every proposed face is independently checked as rational.
                inv=np.linalg.pinv(V@V.transpose(0,2,1),rcond=2.e-14,hermitian=True)
                op=inv@V;bias=-np.einsum('nij,nj->ni',op,base)-np.einsum('nij,nj->ni',inv,diff)
            self.proposers.append((ss,ids[:,0],base,V,op,bias))
        self.nb=[np.array(sorted(a),int) for a in self.neighbors]
    def propose(self,x,count):
        out=[]
        for faces,baseid,base,V,op,bias in self.proposers:
            tt=np.einsum('nij,j->ni',2*op,x)+bias
            y=base+np.einsum('ni,nij->nj',tt,V)
            a=2*x-y
            lower=1-tt.sum(axis=1)
            if tt.shape[1]:lower=np.minimum(lower,tt.min(axis=1))
            loss=np.maximum(0.,-lower)
            # Pseudoinverse degeneracies can miss a face. A deterministic lexical
            # fallback covers that case without making correctness depend on this ranking.
            cand=np.flatnonzero(loss<=1.e-6)
            for i in np.unique(baseid[cand]):
                jj=cand[baseid[cand]==i];nn=self.nb[i]
                err=np.max((a[jj]@(self.cf[nn]-self.cf[i]).T)-(self.df[nn]-self.df[i]),axis=1)
                loss[jj]+=np.maximum(err,0.)
            if len(cand):
                order=cand[np.argsort(loss[cand],kind='stable')[:count]]
                out.extend((float(loss[k]),faces[k]) for k in order)
        out.sort()
        return [s for _,s in out[:count]]
    def fixed(self,sigma):
        if sigma in self.exact:return self.exact[sigma]
        base=sigma[0];c0=self.c[base];V=[sub(self.c[i],c0) for i in sigma[1:]]
        inv=solve_inverse([[dot(i,j) for j in V] for i in V])
        entry=(base,c0,V,inv);self.exact[sigma]=entry
        return entry
    def interval(self,sigma,b,v,l,h):
        i,c0,V,inv=self.fixed(sigma)
        def parameters(x,linear):
            rhs=[dot(w,x)-(0 if linear else self.d[j]-self.d[i]) for w,j in zip(V,sigma[1:])]
            return tuple(dot(row,rhs) for row in inv)
        t0=parameters(sub(mul(2,b),c0),False);t1=parameters(mul(2,v),True)
        def vtimes(t):
            return tuple(sum((w[j]*a for w,a in zip(V,t)),Q(0)) for j in range(3))
        a0=sub(mul(2,b),add(c0,vtimes(t0)));a1=sub(mul(2,v),vtimes(t1))
        inequalities=list(zip(t0,t1))+[(1-sum(t0),-sum(t1))]
        for j in self.neighbors[i]:
            d=sub(self.c[j],c0)
            inequalities.append((self.d[j]-self.d[i]-dot(d,a0),-dot(d,a1)))
        for p,q in inequalities:
            if q>0:l=max(l,-p/q)
            elif q<0:h=min(h,-p/q)
            elif p<0:return None
            if h<=l:return None
        def value(u):
            x=add(b,mul(u,v));a=add(a0,mul(u,a1))
            return -dot(x,x)+2*dot(x,a)-dot(a,a)/2-dot(a,c0)+self.d[i]
        G0=mul(2,sub(a0,b));G1=mul(2,sub(a1,v))
        return l,h,poly(value),G0,G1


class Frames:
    def __init__(self,cloud,cf,ss,fs):
        with np.load(cloud,allow_pickle=False) as z:
            if str(z['core_summary_sha256'])!=cf or str(z['finite_input_sha256'])!=fs:raise ArithmeticError('Cloud ancestry mismatch')
            self.ns=int(z['ns']);nu=int(z['nu']);self.den=int(z['grid_denominator'])
            self.r=dy(z['support_radius']);self.w0=Q(*map(int,z['halfwidth_fraction']));self.L=4*dy(z['quarter_length'])
            parents={cf,str(z['core_spec_sha256']),fs}
            if set(ss['source_sha256'].values())!=parents or nu%2!=1:
                raise ArithmeticError('Require the addressed true center and two edge labels')
            self.C=z['centers_grid'].reshape(self.ns,nu,3)[:,[0,nu//2,nu-1]].copy()
            self.N=z['normals_grid'].reshape(self.ns,nu,3)[:,[0,nu//2,nu-1]].copy()
            d=int(z['error_denominator']);ec=Q(int(z['center_node_error_numerator']),d)
            self.eN=Q(int(z['normal_node_error_numerator']),d);self.eP=ec+self.r*self.eN
        self.eB=self.eP/self.w0;self.eT=self.eB+self.eN+self.eB*self.eN
        self.cache={}
    def node(self,i):
        i%=self.ns
        if i in self.cache:return self.cache[i]
        def vec(a):return tuple(Q(int(v),self.den) for v in a)
        nn=[vec(a) for a in self.N[i]];pp=[add(vec(c),mul(self.r,n)) for c,n in zip(self.C[i],nn)]
        B=mul(1/(2*self.w0),sub(pp[2],pp[0]));N=nn[1];T=cross(N,B);v=(pp[1],B,N,T)
        self.cache[i]=v
        return v

def decide_line(fr,K,tau,z,sl,sr,ft):
    ul,ur,Sp,g0,g1=ft;idx=round((sl+sr)/2);h=max(abs(sl-idx),abs(sr-idx))*fr.L/fr.ns
    _,_,N,T=fr.node(idx);wm=max(abs(ul),abs(ur));ep=fr.eP+wm*fr.eB
    speed=upper_sqrt(1+wm*wm);curv=K*speed+wm;delta=ep+speed*h
    def g(u):return add(g0,mul(u,g1))
    gnorm=upper_sqrt(max(dot(g(u),g(u)) for u in (ul,ur)))
    tp=poly(lambda u:dot(g(u),sub(T,mul(u,N))))
    lt,ut=extrema(tp,ul,ur);tang=max(abs(lt),abs(ut))
    e=gnorm*ep+h*(tang+gnorm*(fr.eT+wm*fr.eN))+gnorm*curv*h*h/2+delta*delta
    lower,upper=extrema(Sp,ul,ur)
    nlow=min(dot(g(u),N) for u in (ul,ur))-gnorm*(fr.eN+upper_sqrt(1+K*K)*h)-2*delta
    el=max(upper+e,-lower+e);mt=nlow-2*z-2*upper_sqrt(14*tau)
    # The one-sided entropy value displacement is between -7*tau and zero.
    Et=max(upper+e,-lower+e+7*tau)
    ok=bool(mt>0 and 2*Et<mt*z)
    return dict(passed=ok,finite_abs_S=str(el),finite_min_vertical_over_tube=str(nlow-2*z),
                entropy_abs_upper=str(Et),entropy_vertical_lower=str(mt),bracket_ratio=(str(2*Et/mt) if mt>0 else None),
                rational_line_S_limits=[str(lower),str(upper)],true_label_value_transfer=str(e),
                arclength_half_radius=str(h),anchor_index=idx%fr.ns)


def freeze(R):
    return [str(a) for a in R]


def rectangle(row):
    return tuple(map(Q,row[:4]))


def check_cover(ns,w,regions):
    events=defaultdict(list)
    for rec in regions:
        a,b,u,v=rectangle(rec)
        if not (0<=a<b<=ns and -w<=u<v<=w):raise ArithmeticError('Invalid closed cover rectangle')
        events[a].append((u,v,1));events[b].append((u,v,-1))
    active=defaultdict(int);prev=Q(0)
    for x in sorted(events):
        if x>prev:
            y=-w
            for (a,b),n in sorted(active.items()):
                if n!=1 or a!=y:raise ArithmeticError('Missing or overlapping positive-area proof boxes')
                y=b
            if y!=w:raise ArithmeticError('Transverse interval was not fully covered')
        for a,b,d in events[x]:
            active[a,b]+=d
            if not active[a,b]:del active[a,b]
        prev=x
    if prev!=ns or active:raise ArithmeticError('Missing longitudinal coverage')


def load_input(o):
    paths={k:getattr(o,k.replace('-','_')) for k in NAMES}
    hashes={k:sha(v) for k,v in paths.items()}
    if hashes!=json.loads(Path(o.addresses).read_text()):raise ArithmeticError('The per-input SHA manifest differs')
    read=lambda k:json.loads(Path(paths[k]).read_text())
    gr=read('graft-return');loc=read('local-return');sup=read('support-return');core=read('core-return')
    reg=gr['new_weight_regular_geometry'];soft=gr['whole_entropic_analytic_skin']
    aliases={'local':'local-return','cloud':'cloud','finite_archive':'finite-archive','support_return':'support-return','core_return':'core-return'}
    if any(gr['input_addresses'][a]!=hashes[b] for a,b in aliases.items()) or reg['state_sha256']!=hashes['regular-state']:
        raise ArithmeticError('Corrected graft ancestry differs')
    if loc['source']!={a:hashes[b] for a,b in aliases.items() if a!='local'}:
        raise ArithmeticError('The saved local true chart has different source addresses')
    if not core['true_band_embedding']['embedded_ribbon_proved'] or Q(loc['K_upper'])!=4:
        raise ArithmeticError('Missing the accepted true Frenet curvature and embedding bounds')
    with np.load(paths['regular-state'],allow_pickle=False) as z:
        q=z['squared_radii'];ts=z['tetrahedra']
        if str(z['finite_parent_sha256'])!=hashes['finite-archive']:raise ArithmeticError('Wrong regular parent')
        if (sha256(np.ascontiguousarray(q).tobytes()).hexdigest()!=reg['new_weight_blob'] or
                sha256(np.ascontiguousarray(ts).tobytes()).hexdigest()!=reg['tetrahedra_blob']):
            raise ArithmeticError('Regular weights or tetrahedra differ from the separately recorded raw digests')
    with np.load(paths['finite-archive'],allow_pickle=False) as z:
        c=z['centers'];old=z['squared_radii'].copy();n0=int(z['original_site_count'])
    caps=sorted(sup['auxiliary_caps'],key=lambda b:b['site'])
    if n0+12!=len(c) or len(caps)!=12:raise ArithmeticError('Wrong finite input length')
    for j in range(0,12,4):
        old[n0+j:n0+j+4]=min(list(old[n0+j:n0+j+4])+[float(Q(x['certified_q2_floor'])) for x in caps[j:j+4]])
    if not np.array_equal(q,old):raise ArithmeticError('Squared weights differ from the verified cap correction')
    if not 0<len(c)<1024 or Q(soft['tau'])<=0:
        raise ArithmeticError('The directed seven-tau envelope requires a positive scale and fewer than 1024 sites')
    F=Faces(c,q,ts);fr=Frames(paths['cloud'],hashes['core-return'],sup,hashes['finite-archive'])
    if fr.L!=4*Q(core['quarter_length']):raise ArithmeticError('Quarter length does not match the genuine curve')
    return hashes,gr,loc,F,fr,Q(soft['tau'])


def atomic(path,obj):
    tmp=path.with_suffix('.new');tmp.write_text(json.dumps(obj,sort_keys=True,allow_nan=False,separators=(',',':'))+'\n');tmp.replace(path)


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    for k in NAMES+('addresses','output'):ap.add_argument('--'+k,required=True)
    ap.add_argument('--width',default='3/50');ap.add_argument('--zcap',default='1/50')
    ap.add_argument('--stride',type=int,default=32);ap.add_argument('--budget',type=int,default=12)
    ap.add_argument('--proposals',type=int,default=12);ap.add_argument('--lexical',type=int,default=16)
    ap.add_argument('--max-bisections',type=int,default=14);ap.add_argument('--resume');ap.add_argument('--resume-sha')
    o=ap.parse_args();begin=time.perf_counter_ns();folder=Path(o.output);folder.mkdir(parents=True,exist_ok=True)
    hashes,gr,loc,faces,fr,tau=load_input(o);w=Q(o.width);z=Q(o.zcap);K=Q(loc['K_upper'])
    if not (0<w<=8*fr.w0 and 0<z<=Q(1,10) and 0<o.stride<=fr.ns and fr.ns%o.stride==0 and
            0<=o.budget<=6000 and 1<=o.proposals<=120 and 1<=o.lexical<=1024 and 0<=o.max_bisections<=40):
        raise ValueError('Invalid finite first or continuation budget')
    if bool(o.resume)!=bool(o.resume_sha):raise ValueError('A resumed frontier needs its independently expected SHA')
    parentrow=next((a for a in loc['rows'] if Q(a['width'])==w),None)
    if not loc['rows']:raise ArithmeticError('No certified nonlocal core separation')
    fd=Q(loc['rows'][0]['nonlocal_curve_center_distance_lower']['exact'])
    # Existing local certificate uses the fixed physical arclength threshold 1/4.
    pool=upper_sqrt(w*w+z*z);tube=bool(1-K*K/(16*6)-K*pool>0 and fd>2*pool and 1-K*z>0)
    sig=dict(inputs=hashes,source=sha(__file__),arithmetic_source=sha(local_arithmetic.__file__),width=str(w),zcap=str(z),tau=str(tau),stride=o.stride)
    if o.resume:
        if sha(o.resume)!=o.resume_sha:raise ArithmeticError('Unaddressed previous frontier')
        state=json.loads(Path(o.resume).read_text())
        if state['signature']!=sig:raise ArithmeticError('Changed source, width or parent geometry')
    else:
        priority=[]
        for item in (parentrow or {}).get('worst_s_index_u',[]):
            node=(int(item[0])%fr.ns)//o.stride*o.stride
            if node not in priority:priority.append(node)
        first=set(priority);priority.extend(j for j in range(0,fr.ns,o.stride) if j not in first)
        state=dict(signature=sig,pending=[freeze((j,j+o.stride,-w,w))+[0,0] for j in priority],
                   passed=[],held=[],visits=0)
    def validate():
        check_cover(fr.ns,w,state['pending']+[q[0] for q in state['passed']]+[q[0] for q in state['held']])
        for rect,face,metrics in state['passed']:
            if (not metrics['passed'] or not 0<=Q(metrics['bracket_ratio'])<z or Q(metrics['entropy_vertical_lower'])<=0
                or not 1<=len(face)<=4 or min(face)<0 or max(face)>=len(faces.c)):
                raise ArithmeticError('Inconsistent accepted rectangle in previous proof')
        for q in state['pending']+[v[0] for v in state['held']]:
            if len(q)!=6 or q[4]<0 or not 0<=q[5]<=len(faces.all):raise ArithmeticError('Invalid continuation cursor')
    validate()
    if o.resume:
        # Depth-limited areas may be revisited only if the new limit admits a split.
        remain=[]
        for rec in state['held']:
            q,reason=rec
            if q[4]<o.max_bisections and reason=='depth_limit':
                state['pending'].append(q)
            else:remain.append(rec)
        state['held']=remain
    def save():
        atomic(folder/'frontier.json',state)
        ok=not state['pending'] and not state['held']
        m=[v[2] for v in state['passed']]
        def mm(k,rule):
            return str(rule(Q(v[k]) for v in m)) if m else None
        report=dict(inputs=hashes,source_graft_return=hashes['graft-return'],actual_corrected_face_count=len(faces.all),
                    width=str(w),zcap=str(z),tau=str(tau),true_normal_tube_injective=tube,
                    all_label_column_margins_proved=ok,true_graft_vertical_bracket_proved=bool(ok and tube),
                    pending=len(state['pending']),held=len(state['held']),passed=len(m),total_visits=state['visits'],
                    accepted_rectangles_max_entropy_height=mm('entropy_abs_upper',max),
                    accepted_rectangles_min_entropy_vertical=mm('entropy_vertical_lower',min),
                    accepted_rectangles_max_twoE_over_m=mm('bracket_ratio',max),
                    earlier_single_graph_flag=(parentrow['all_true_columns_single_corrected_finite_skin_graph'] if parentrow else None),
                    frontier_sha256=sha(folder/'frontier.json'),science_ns=time.perf_counter_ns()-begin,
                    scope='Every listed passed rectangle has full transverse and longitudinal coverage. Global extrema are limited to passed rectangles unless every frontier is empty. A positive graft bracket still needs separate diameter, topology, reach and material metric checks.')
        atomic(folder/'return.json',report)
        return report
    save()
    for step in range(o.budget):
        if not state['pending']:break
        rec=state['pending'][0];sl,sr,ul,ur=rectangle(rec);depth,offset=rec[4:]
        idx=round((sl+sr)/2);b,v,_,_=fr.node(idx);um=(ul+ur)/2;x=add(b,mul(um,v))
        seeds=faces.propose(np.asarray(list(map(float,x))),o.proposals) if offset==0 else []
        extra=faces.all[offset:offset+o.lexical];seeds=list(dict.fromkeys(seeds+extra))
        found=[]
        for sigma in seeds:
            hit=faces.interval(sigma,b,v,ul,ur)
            if hit is not None and hit[0]<=um<=hit[1]:found.append((hit[1]-hit[0],sigma,hit))
        if not found:
            noff=min(len(faces.all),offset+o.lexical);state['pending'].pop(0);rec[5]=noff
            if noff==len(faces.all):state['held'].append([rec,'all_faces_scanned_without_positive_interval'])
            else:state['pending'].append(rec)
            message=dict(status='candidate_search',lexical_offset=noff)
        else:
            _,sigma,hit=max(found,key=lambda t:t[0]);l,h=hit[:2]
            val=decide_line(fr,K,tau,z,sl,sr,hit)
            state['pending'].pop(0)
            new=[]
            if ul<l:new.append(freeze((sl,sr,ul,l))+[depth,0])
            if h<ur:new.append(freeze((sl,sr,h,ur))+[depth,0])
            whole=freeze((sl,sr,l,h))+[depth,0]
            if val['passed']:
                state['passed'].append([whole,list(sigma),val])
            elif depth>=o.max_bisections:
                state['held'].append([whole,'depth_limit'])
            else:
                sm=(sl+sr)/2
                new.extend([freeze((sl,sm,l,h))+[depth+1,0],freeze((sm,sr,l,h))+[depth+1,0]])
            state['pending'].extend(new)
            message=dict(status='exact_regular_ruling',actual_face=list(sigma),rectangle=whole,value=val)
        state['visits']+=1
        save();print('ACTUAL_REGULAR_RULING_CHECKPOINT '+json.dumps(message,sort_keys=True),flush=True)
    validate();ret=save();print('ACTUAL_REGULAR_RULING_RETURN '+json.dumps(ret,sort_keys=True),flush=True)


if __name__=='__main__':
    start=time.perf_counter_ns()
    try:main()
    finally:print('ACTUAL_REGULAR_RULING_SCIENCE_NS',time.perf_counter_ns()-start,flush=True)
