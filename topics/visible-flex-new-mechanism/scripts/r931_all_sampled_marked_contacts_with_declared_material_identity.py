"""Compare the failed R931 binary samples by their declared material labels and retain each spatial collision."""
from fractions import Fraction as Q
import numpy as np

from r851_native_paid_book import aid
from r859_material_two_jets_with_variations import variable
from r931_alternating_two_mode_spatial_bridge_and_positive_clock import EPS,L,SHAPES,chain,field,read_table


def radial_grid(widths):
    wl,wr=map(float,widths);a,b=map(Q.from_float,(wl,wr))
    e=Q(1,2048);length=Q(47,40)
    mark={}
    def keep(x,exact,source):
        mark.setdefault(float(x),[]).append((str(exact),source))
    for x,v,tag in [(0,0,'hard-left'),(EPS,e,'left-collar'),(2*EPS,2*e,'left-twice'),
                    (L-2*EPS,length-2*e,'right-twice'),(L-EPS,length-e,'right-collar'),(L,length,'hard-right')]:
        keep(x,v,tag)
    for j,x in enumerate(EPS+wl*np.arange(1,13)/12,1):
        keep(x,e+a*j/12,'left-turn-'+str(j))
    for j,x in enumerate(np.linspace(EPS+wl,L-EPS-wr,13)):
        keep(x,((12-j)*(e+a)+j*(length-e-b))/12,'middle-'+str(j))
    for j,x in enumerate(L-EPS-wr*np.arange(1,13)/12,1):
        keep(x,length-e-b*j/12,'right-turn-'+str(j))
    legacy=np.asarray(sorted(mark));semantic=sorted({Q(v) for tags in mark.values() for v,_ in tags})
    if any(len({v for v,_ in tags})!=1 for tags in mark.values()):
        raise ArithmeticError('two declared radii already round to one legacy parameter')
    canonical=np.asarray([float(v) for v in semantic])
    if len(np.unique(canonical))!=len(semantic):raise ArithmeticError('distinct rational marks have indistinguishable parameters')
    records=[dict(binary=x.hex(),parameter=str(mark[x][0][0]),sources=[p for _,p in mark[x]]) for x in legacy]
    return legacy,canonical,records,list(map(str,semantic))


def angular_grid():
    # Each literal denotes a symbolic element of the material circle. There are no spatial tolerances.
    edges=np.arange(4)*(np.pi/2);tags={}
    def keep(x,tag):tags.setdefault(float(x),[]).append(tag)
    for j,x in enumerate(np.arange(32)*(2*np.pi/32)):keep(x,'pi*'+str(Q(j,16)))
    for j,x in enumerate(np.mod(edges-.25,2*np.pi)):keep(x,'pi*'+str(Q(j,2) if j else 2)+'-1/4')
    for j,x in enumerate(edges+.25):keep(x,'pi*'+str(Q(j,2))+'+1/4')
    for k in (-1,1):keep(np.pi/2+k*np.arcsin(.110),'pi/2'+('+' if k>0 else '-')+'asin(11/100)')
    vals=np.asarray(sorted(tags));labels=[tags[x] for x in vals]
    if any(len(z)!=1 for z in labels):raise ValueError('unexpected shared angular grid representation')
    return vals,[z[0] for z in labels]


def measure(book,values,n,widths,tau):
    values=np.asarray(values,float)
    if values.shape!=(len(SHAPES),) or not np.all(np.isfinite(values)):raise ValueError('invalid R931 shape')
    legacy,xc,old_labels,slabels=radial_grid(widths);angles,plabels=angular_grid()
    zero=np.zeros_like(values);table=read_table(book,angles,values,zero,n,widths)
    def sample(nodes,derivatives):
        x=variable(nodes[:,None],(1,0,0));phi=variable(angles[None,:],(0,1,0))
        xyz,bump=field(x,phi,values,zero,widths);xyz[2]+=bump*chain(table['b'])
        shape=(len(nodes),len(angles))
        return [np.stack([np.broadcast_to(z.at(i,j,0),shape) for z in xyz],axis=-1) for i,j in derivatives]
    def collisions(p,radial_names):
        pts=p.reshape(-1,3)
        if not np.all(np.isfinite(pts)):raise ValueError('nonfinite sampled world positions')
        unique,inv,count=np.unique(pts,axis=0,return_inverse=True,return_counts=True);inv=inv.reshape(-1)
        result=[]
        for group in np.flatnonzero(count>1):
            rows=[]
            for k in np.flatnonzero(inv==group):
                i,j=divmod(int(k),len(angles))
                rows.append(dict(radial_index=i,angular_index=j,radial=radial_names[i],angle=plabels[j]))
            ids={(r['radial'],r['angle']) for r in rows}
            result.append(dict(position=unique[group].tolist(),labels=rows,distinct_material_count=len(ids),
                               classification='same_declared_material_point' if len(ids)==1 else 'distinct_material_points_same_binary_world'))
        return result
    def calculate():
        original=sample(legacy,[(0,0)])[0]
        archived=collisions(original,[v['parameter'] for v in old_labels])
        p,ps,pa,pss,psa,paa=sample(xc,[(0,0),(1,0),(0,1),(2,0),(1,1),(0,2)])
        contact=collisions(p,slabels)
        cross=np.cross(ps,pa);area=np.linalg.norm(cross,axis=-1)
        if np.any(~np.isfinite(area)) or np.any(area<=0):raise ValueError('degenerate sampled R931 connector')
        nu=cross/area[...,None];dot=lambda a,b:np.einsum('...j,...j->...',a,b)
        E,F,G=dot(ps,ps),dot(ps,pa),dot(pa,pa)
        e,f,g=dot(nu,pss),dot(nu,psa),dot(nu,paa)
        half=(G*e+E*g-2*F*f)/(2*area**2);gauss=(e*g-f*f)/area**2
        disk=np.sqrt(np.maximum(0.,half**2-gauss))
        principal=np.stack((half-disk,half+disk),axis=-1)
        pts=p.reshape(-1,3);normals=nu.reshape(-1,3)
        i,j=np.searchsorted(xc,[EPS,2*EPS]);k=int(np.flatnonzero(angles==np.pi/2)[0])
        marked=int(i)*len(angles)+k
        witness=[None,None];counts=[0,0];marked_rows=None
        for idx in range(len(pts)):
            delta=pts-pts[idx]
            size=np.max(np.abs(delta),axis=1);nonzero=size>0
            scaled=np.zeros_like(delta);scaled[nonzero]=delta[nonzero]/size[nonzero,None]
            denom=np.ones(len(delta));denom[nonzero]=dot(scaled[nonzero],scaled[nonzero])
            forward=np.zeros(len(delta));forward[nonzero]=(2*tau*(scaled[nonzero]@normals[idx])/denom[nonzero])/size[nonzero]
            if not np.all(np.isfinite(forward)):raise ArithmeticError('nonfinite separated-point normal ratio')
            for t,sign in enumerate((1,-1)):
                y=sign*forward;y[~nonzero]=-np.inf
                at=int(np.argmax(y));entry=(float(y[at]),idx,at);counts[t]+=int(np.sum(y>1))
                if witness[t] is None or entry[0]>witness[t][0]:witness[t]=entry
            if idx==marked:
                reverse=np.zeros(len(delta))
                reverse[nonzero]=(-2*tau*dot(scaled[nonzero],normals[nonzero])/denom[nonzero])/size[nonzero]
                marked_rows={}
                for label,z in (('from_fixed_source',forward),('to_fixed_target',reverse)):
                    marked_rows[label]=[]
                    for sign in (1,-1):
                        y=sign*z;y[~nonzero]=-np.inf;at=int(np.argmax(y))
                        marked_rows[label].append(dict(sign=sign,other_grid_label=at,worst=float(y[at]),violating_labels=int(np.sum(y>1))))
        delta=p[j,k]-p[i,k];rr=float(delta@delta)
        probes=[[rr-2*sign*tau*float(n@d) for sign in (1,-1)] for n,d in ((nu[i,k],delta),(nu[j,k],-delta))]
        return dict(raw_parameter=xc,material_angle=angles,radial_label=slabels,angular_label=plabels,old_radial_labels=old_labels,
                    legacy_exact_position_groups=archived,canonical_exact_position_groups=contact,
                    distinct_contact_count=sum(v['distinct_material_count']*(v['distinct_material_count']-1)//2 for v in contact),
                    position=p,normal=nu,area_density=area,gaussian=gauss,principal_curvatures=principal,
                    maximum_absolute_principal=float(np.max(np.abs(principal))),ordered_ball_worst=witness,violations_by_sign=counts,
                    fixed_source_label=marked,marked_pair_diagnostics=marked_rows,former_pair_reserves=probes,
                    former_R924_pair_indices=[int(i),int(j),k],complete_continuous_geometry=False)
    key=['R931-declared-radial-marks-and-actual-spatial-identity-v1',aid(values),int(n),list(widths),float(tau),slabels,plabels]
    return book.unit('R931_named_declared_marks_and_all_separate_ordered_normal_ratios',key,calculate)
