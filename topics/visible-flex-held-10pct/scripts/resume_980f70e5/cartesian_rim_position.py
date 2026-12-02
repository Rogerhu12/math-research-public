"""Bound the Cartesian rim position by signed angular integration from its two physical symmetry rays."""
import argparse
from fractions import Fraction as Q
import json
from pathlib import Path
import numpy as np

from cartesian_rim_registration import (cosine, field_data, iv, mag, number, polar_shoulder,
                                         read, sha, table, vmax)


def product(x, y):
    return iv.sub(iv.mul(x[0],y[0]),iv.mul(x[1],y[1])), iv.add(iv.mul(x[0],y[1]),iv.mul(x[1],y[0]))


def integrate(start, rhs, step):
    """Enclose each whole cell by the initial value plus [0,h] times that cell's derivative."""
    n=len(rhs[0]);lo=np.empty(n);hi=np.empty(n);point=start
    for j in range(n):
        slope=rhs[0][j],rhs[1][j]
        lo[j],hi[j]=iv.add(point,iv.mul((0.,step[1]),slope))
        point=iv.add(point,iv.mul(step,slope))
    return lo,hi


def both_ends(first,last,rhs,width):
    forward=integrate(first,rhs,width)
    neg=iv.neg(rhs)
    rev=integrate(last,(neg[0][::-1],neg[1][::-1]),width)
    result=np.maximum(forward[0],rev[0][::-1]),np.minimum(forward[1],rev[1][::-1])
    assert np.all(result[0]<=result[1])
    return result


def main():
    ap=argparse.ArgumentParser(description=__doc__)
    for arg in ('field','geometry','tensor','registration','axis','out'):
        ap.add_argument('--'+arg,type=Path,required=True)
    ap.add_argument('--boxes',type=int,default=4096)
    a=ap.parse_args();reg=read(a.registration);axis=read(a.axis);n=a.boxes
    assert n>=64 and sha(a.registration)==axis['registration']
    assert reg['field']==axis['field']==sha(a.field) and reg['tensor']==axis['tensor']==sha(a.tensor)
    assert reg['cap']==axis['cap'] and reg['geometry']==axis['geometry']==sha(a.geometry)
    atlas=axis['symmetry_axes']
    assert [item['angle'] for item in atlas]==['0','pi/2']
    ends=[tuple(map(float,item['delta_xy_axis'])) for item in atlas]
    with np.load(a.tensor) as ds:
        sj=ds['jets'][:,:,-1];odd=ds['odd'];even=ds['even']
        rs=Q(ds['radius_jets'][1,0,-1])
        assert Q(ds['radius_jets'][2,0,-1])==0 and rs<0
    f,_,_,r,jets,means,hsha=field_data(a.field,a.geometry)
    assert hsha==reg['physical_height_jets'] and f['geometry'].item()==reg['metric']
    R=Q(r[-1]);W=Q(float(f['W']));E=number(1+W**2);values=table(n)
    width=iv.div((iv.dn(np.pi),iv.up(np.pi)),iv.exact(2.*n))
    zero=iv.exact(0.);one=iv.exact(1.);freq=[0,*even]
    def height(i,j):
        mean=[Q(0),W+Q(means[0][-1]),Q(means[1][-1])][i]
        return cosine([number(x) for x in [mean,*map(Q,jets[i][-1])]],freq,j,values)
    p=height(1,0);q=height(0,1);pr=height(2,0);pt=height(1,1)
    A=iv.sqrt(iv.sub(E,iv.square(p)))
    b=iv.div(iv.neg(iv.mul(p,q)),A)
    c=iv.sqrt(iv.sub(iv.sub(number(R**2),iv.square(q)),iv.square(b)))
    Ar=iv.div(iv.neg(iv.mul(p,pr)),A);At=iv.div(iv.neg(iv.mul(p,pt)),A)
    br=iv.div(iv.neg(iv.add(iv.add(iv.mul(pr,q),iv.mul(p,pt)),iv.mul(b,Ar))),A)
    cr=iv.div(iv.sub(iv.sub(number(R),iv.mul(q,pt)),iv.mul(b,br)),c)
    wr=iv.div(iv.sub(br,At),c);wt=iv.div(iv.add(cr,iv.mul(b,wr)),A)
    sr=number(1/rs)
    radial=polar_shoulder(sj,odd,1,0,sr,values);speed=mag(radial)
    assert np.min(speed[0])>0
    u=tuple(iv.div(z,speed) for z in radial)
    def body(pair):
        return product((u[0],iv.neg(u[1])),pair)
    st=body(polar_shoulder(sj,odd,0,1,one,values))
    mixed=body(polar_shoulder(sj,odd,1,1,sr,values))
    sw=iv.div(mixed[1],speed);chi=float(reg['cartan_rim_errors']['chi'])
    # The cap's rotated horizontal radial frame at each reflection ray agrees with that ray:
    # phi_r is odd on both rays, and the common fixed polar disk starts with phi=0.
    # The shoulder is also reflection equivariant with strictly positive outward projected speed.
    # Verify these signs on the exact physical shoulder coefficients at both axes.
    for j in range(2):
        nr=len(odd);row=sj[1,j*nr:(j+1)*nr]
        signs=[1 if j==0 else (-1)**((int(k)-1)//2) for k in odd]
        assert sum(Q(v)*sign for v,sign in zip(row,signs,strict=True))/rs>0
    diff=iv.add(iv.sub(wt,sw),(-chi,chi))
    alpha=both_ends(zero,zero,diff,width)
    ma=np.maximum(abs(alpha[0]),abs(alpha[1]));assert np.max(ma)<.1
    # sin(t)=t+e, |e|<=|t|^3/6; cos(t)-1 belongs to [-t^2/2,0].
    sq=iv.square((-ma,ma));cube=iv.div(iv.mul(sq,(-ma,ma)),iv.exact(6.))
    sin=iv.add(alpha,cube);cosminus=iv.neg((np.zeros_like(ma),iv.up(.5*sq[1])))
    correction=product((cosminus,sin),(b,c))
    local=iv.add(iv.sub(b,st[0]),correction[0]),iv.add(iv.sub(c,st[1]),correction[1])
    material_frame=product((values(1,0),values(1,1)),u)
    tangent=product(material_frame,local)
    V=reg['cartan_rim_errors']['V'];tangent=[iv.add(v,(-V,V)) for v in tangent]
    dx=both_ends(ends[0],zero,tangent[0],width)
    dy=both_ends(zero,ends[1],tangent[1],width)
    z=reg['vertical_difference_sup_lower_upper']['X'][1]
    norm=mag((dx,dy,(-z,z)))
    j=int(np.argmax(norm[1]))
    rec=dict(field=reg['field'],metric=reg['metric'],cap=reg['cap'],tensor=reg['tensor'],
             registration=sha(a.registration),axes=sha(a.axis),source=sha(Path(__file__)),
             quadrant_boxes=n,physical_axis_offsets=ends,relative_frame_angle_upper=vmax(alpha),
             cartesian_position_sup_upper=vmax(norm),worst_quadrant_box=j,
             bounding_fixed_coordinates_at_worst=[list(map(float,(h[0][j],h[1][j]))) for h in (dx,dy)],
             rigid_motion_independent_C0_lower=max(max(0.,p,-q) for p,q in ends),
             scope='Fixed Cartesian material registration for these actual cap and shoulder traces. The two antipodal material chord length differences give placement-independent lower bounds.')
    a.out.parent.mkdir(parents=True,exist_ok=True)
    a.out.write_text(json.dumps(rec,indent=2,allow_nan=False)+'\n');print(json.dumps(rec))


if __name__=='__main__':main()
