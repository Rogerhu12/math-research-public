"""Read the actual swept-orbit operands, differentiate their attained addresses, and retest entire opposite triangles."""
from fractions import Fraction as Q
from io import BytesIO
from hashlib import sha256
import json
from pathlib import Path
from types import SimpleNamespace
from zipfile import ZipFile
import numpy as np
from scipy.optimize import linprog
from r851_native_paid_book import aid
from r910_entire_wider_stationary_shell_and_hard_jets import sample
from r929_actual_broadened_Enneper_connector_and_whole_world import unpack
from r938_cartesian_circumference_on_the_second_buffered_bridge import Candidate as Cartesian,MID
from r938_two_buffered_spaces_without_the_retired_R924_reference import CENTERS
from r938_vectorized_registered_angular_core_gram_variations import fixed_position_columns
from r938_swept_moving_triangles_against_the_entire_registered_reference import directed_sweep


class ConstantCandidate(Cartesian):
    def __init__(self,*args):
        super().__init__(*args);self.port_id=['R938-positive-constant-amplitude-orbit',self.port_id]
    def amplitude(self,q,a,phase):
        if float(q[self.endpoint_column])!=float(a) or not .075<=a<=.125:raise ValueError('different end amplitudes')
        return float(a)
    def phase_plan(self,q,a,scheduled):
        g=self.amplitude(q,a,0.)
        phases=list(scheduled)+[float(np.pi/8)]
        return phases,dict(end_amplitudes=[g,g],actual_amplitudes=[g]*len(phases),full_period=[0.,float(2*np.pi)],
                    continuous_range_contains_zero=False,exact_zero_cosine_squared=None,
                    full_insertion_required=True,stationary_field_fixed=True,conditional_smooth_orbit_formula=True)
    def limits(self):
        lo,hi=super().limits()
        for i in (self.endpoint_column,-2):lo[i]=.075;hi[i]=.125
        lo[-1]=hi[-1]=1.
        return lo,hi


def official(path):
    blob=Path(path).read_bytes()
    if len(blob)!=569590 or sha256(blob).hexdigest()!='795c5021760659df951d400b9a45c816979e8a70aca2ed88ca1ad65ca447a418':
        raise ValueError('different first whole-orbit official archive')
    with ZipFile(BytesIO(blob)) as z:
        def read(suffix):
            paths=[name for name in z.namelist() if name.rsplit('/',1)[-1]==suffix]
            if len(paths)!=1:raise ValueError('missing unique official member '+suffix)
            return z.read(paths[0])
        receipt=json.loads(read('constant-amplitude-orbit.json'));q=np.load(BytesIO(read('constant-amplitude-q.npy')),allow_pickle=False)
        if aid(q)!=receipt['constant_history_q'] or receipt['history_endpoint_amplitudes']!=[.08,.08]:
            raise ValueError('different constant-amplitude controls')
        grids=[]
        for j in (0,1):
            stats=receipt['meshes'][j]
            if Q(stats['PL_ratio_lower'])!=(Q(18435089,74220404),Q(876434,3631629))[j]:
                raise ValueError('different original swept lower and diameter')
            with np.load(BytesIO(read('registered-phase-zero-'+str(j)+'.npz')),allow_pickle=False) as p:
                g={k:p[k].copy() for k in ('vertices','faces','piece','normals','curvatures','t','phi','q')}
            if not np.array_equal(q,g.pop('q')):raise ValueError('base reference carries different controls')
            if aid(g['t'])!=stats['true_radial_labels'] or aid(g['phi'])!=stats['angular_labels']:
                raise ValueError('different original material nodes')
            g.update(stats=stats);grids.append(g)
    return q,grids,receipt


def renew(port,z,grid):
    q,g,b=unpack(z);g=port.amplitude(q,g,0.)
    if b!=1.:raise ValueError('full insertion required')
    v=port.split(q)[-1];t=grid['t'];p=grid['phi'];order=grid['stats']['rim_order']
    shape=port.meridians(t,p,g,v)['six']
    pts,normals,K,labels,faces=sample(SimpleNamespace(t=t,s=p),{'Y':shape},order,phase=0.,static_angles=p)
    if not np.array_equal(faces,grid['faces']) or not np.array_equal(labels,grid['piece']):
        raise ValueError('the real material incidences changed on an existing orbit grid')
    out=directed_sweep(pts,faces,labels,grid['stats']['subdivisions_per_quadrant'])
    out.update(rim_order=order,true_radial_labels=aid(t),angular_labels=aid(p),phase_zero_six=aid(shape))
    return dict(vertices=pts,normals=normals,curvatures=K,faces=faces,piece=labels,t=t,phi=p,stats=out)


def frozen_support(grid,pos):
    winner=grid['stats']['best'];co,si,den=winner['rotation_cos_sin_den']
    R=np.array([[co,-si,0],[si,co,0],[0,0,den]],float)/den
    ids=grid['faces'][winner['target_face']]
    wt=np.asarray(winner['barycentric_numerators'],float)/float(winner['barycentric_denominator'])
    isrc=int(winner['source_vertex']);da,db=grid['stats']['diameter_vertices']
    src=R@pos(isrc);face=sum(w*pos(int(i)) for i,w in zip(ids,wt,strict=True))
    gap=src-face;diam=pos(da)-pos(db)
    return gap,diam,dict(source=isrc,target_face=ids.tolist(),weights=wt.tolist(),diameter=[da,db],
                          yaw=winner['rotation_cos_sin_den'])


def linearize(port,z,grid,verify):
    q,a,b=unpack(z);values=port.split(q)[-1];P=grid['vertices'];lab=grid['piece'];tt,pp=grid['t'],grid['phi']
    first=int(np.flatnonzero(lab==1)[0]);memo={}
    def material(idx):
        i,j=divmod(idx-first,len(pp));return float(tt[i]),float(pp[j])
    def variation(i):
        if i not in memo:
            memo[i]=fixed_position_columns(*material(i),port,values,a) if lab[i]==1 else np.zeros((3,90))
        return memo[i]
    gap,diam,address=frozen_support(grid,lambda i:P[i])
    dgap,ddiam,_=frozen_support(grid,variation)
    L=float(np.linalg.norm(gap));D=float(np.linalg.norm(diam))
    if not np.isfinite([L,D]).all() or min(L,D)<=0.:raise ValueError('degenerate frozen support pair')
    dL=(gap/L)@dgap;dD=(diam/D)@ddiam
    rate=(dL-(L/D)*dD)/D;check=[]
    if verify:
        direction=np.cos(.63+np.arange(90));direction/=np.linalg.norm(direction)
        affected=np.r_[np.arange(36),[port.names.index(x) for x in CENTERS[:9]],
                        [port.names.index(x) for x in MID],
                        [port.names.index(x) for x in CENTERS[9:]]]
        def pair(eps):
            vv=values.copy();vv[affected]+=eps*direction;cache={}
            def pt(i):
                if lab[i]!=1:return P[i]
                if i not in cache:
                    t,p=material(i);cache[i]=port.meridians(np.array([t]),np.array([p]),a,vv)['six'][0,0,0]
                return cache[i]
            u,v,_=frozen_support(grid,pt);return float(np.linalg.norm(u)/np.linalg.norm(v)),cache
        val,base=pair(0.)
        if abs(val-L/D)>3.e-8 or max([float(np.linalg.norm(x-P[i])) for i,x in base.items()]+[0.])>3.e-7:
            raise ValueError('recorded physical locations and new registered shell disagree at an attaining operand')
        for h in (3.2e-5,8.e-6):
            fd=(pair(h)[0]-pair(-h)[0])/(2*h);dv=float(rate@direction)
            check.append(dict(h=h,fixed_address_fd=fd,analytic=dv,absolute_error=abs(fd-dv)))
        if check[-1]['absolute_error']>3.e-5*(1+abs(check[-1]['analytic'])):raise ArithmeticError('fixed-address PL variation mismatch')
    return rate,dD,dict(**address,pair=L,diameter_length=D,ratio=L/D,checks=check,
                        attaining_grid_lower=grid['stats']['PL_ratio_lower'])


def common_shape(J,r,z,lo,hi,macro,diam,world,trust,peak):
    grad=np.stack([x@y for x,y in zip(r,J,strict=True)])
    required=[*grad];names=['work material area','independent material area']
    for j in range(2):
        if Q(world[j]['stats']['PL_ratio_lower'])<Q(3,10) and np.linalg.norm(macro[j])>1.e-12:
            required.append(-macro[j]);names.append('increase frozen orbit ratio '+str(j))
    extras=[];extra_names=[]
    for j in range(2):
        if np.linalg.norm(peak[j])>1.e-12:
            extras.append(peak[j]);extra_names.append('reduce current extremal signed material eigenvalue '+str(j))
    peak_count=len(extras)
    for j in range(2):
        if Q(world[j]['stats']['reference_PL_D_lower'])>Q(399,100) and np.linalg.norm(diam[j])>1.e-12:
            extras.append(diam[j]);extra_names.append('reduce attaining diameter pair '+str(j))
    bounds=list(zip(np.maximum(lo-z,-trust),np.minimum(hi-z,trust),strict=True))
    attempts=[];prog=None
    for count in dict.fromkeys((len(extras),peak_count,0)):
        rows=np.asarray(required+extras[:count]);kinds=names+extra_names[:count]
        sizes=np.linalg.norm(rows,axis=1)
        if not np.all(np.isfinite(rows)) or np.min(sizes)<=1.e-14:
            return np.zeros_like(z),dict(reason='stationary required material objective',kinds=kinds)
        normed=rows/sizes[:,None]
        prog=linprog(np.r_[np.zeros(len(z)),-1.],A_ub=np.column_stack((normed,np.ones(len(rows)))),
                     b_ub=np.zeros(len(rows)),bounds=bounds+[(0.,None)],method='highs')
        attempts.append(dict(kinds=kinds,status=int(prog.status),margin=float(prog.x[-1]) if prog.success else None))
        if prog.success and prog.x[-1]>1.e-10:break
    else:return np.zeros_like(z),dict(reason='no simultaneous signed support direction',attempts=attempts)
    d=prog.x[:-1];slopes=grad@d
    curv=np.array([np.linalg.norm(y@d)**2 for y in J])
    t=min(1.,float(np.min(-slopes/np.maximum(curv,1.e-30))))
    d=d*max(0.,t)
    return d,dict(method='bounded common first-order merit, orbit and diameter program',kinds=kinds,
                  attempts=attempts,normalized_margin=float(prog.x[-1]),raw_slopes=(grad@d).tolist(),all_slopes=(rows@d).tolist())
