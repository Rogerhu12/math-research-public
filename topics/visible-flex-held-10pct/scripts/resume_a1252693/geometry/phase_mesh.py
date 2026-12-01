"""Export five consistently material-labelled R152 q151 closed-surface meshes.

Usage: python phase_mesh.py --tensor tensor.npz --field cap-field.npz
       --basis cartesian-cap-basis.npz --out DIRECTORY

The analytic surface position is (x,y,z+marker_z_offset). The two vertical
components are stored independently because the offset is sub-ULP near |z|=1.23.
"""
import argparse
import hashlib
import json
from pathlib import Path
import sys

import numpy as np

SCRIPTS = Path(__file__).resolve().parents[2]
Q20 = SCRIPTS / 'resume_605683e0/q20'
sys.path[:0] = [str(Q20), str(SCRIPTS)]
from regular_closed_mesh import topology
from regular_tensor_cap import polynomials
from regular_tensor_certificate import convert
from smallcut_c2_representative import SharedJetQuintic
from smallcut_center_lift import H as HERMITE

RADIUS = .295
SLOPE = .06395095586840946
INNER, OUTER = 1e-9, 1e-5
SHA = ('8a22e8937614ee28c619a33ca5a3c5afa95e1cb581bdb6c92a9a315a01decc07',
       '0f843b2eff12fefc130f98cb6086d5b57ae8ae403507a7413e7007e49b2cbf77',
       '96e791d463e1a2a6647ceccb3ffe1ea1f1303bfdcb2e1ae09f806cc14654958e')
METRIC = '5458177c31c8ef1fb522b349ec4c27723be15da036ed19292850b141bc38a17b'


def digest(path):
    return hashlib.sha256(path.read_bytes()).hexdigest()


def smooth(t):
    return t**3 * (10 + t*(-15+6*t))


def inverse_chart(target, warp):
    psi = target + .5*warp*np.sin(2*target)
    for _ in range(8):
        psi -= (psi-.5*warp*np.sin(2*psi)-target)/(1-warp*np.cos(2*psi))
    if np.max(np.abs(psi-.5*warp*np.sin(2*psi)-target)) > 4e-15:
        raise ValueError('Material chart inversion failed')
    return psi


def core(theta, frequencies, coefficients):
    f = frequencies
    weight = (1-f*f)*coefficients
    phi = theta.copy()
    for _ in range(14):
        phase = phi[...,None]*f
        phi -= (phi + np.sin(phase)@(weight/f)-theta)/(1+np.cos(phase)@weight)
    phase = phi[...,None]*f
    residual = phi+np.sin(phase)@(weight/f)-theta
    if np.max(abs(residual)) > 4e-15:
        raise ValueError('Equatorial material arclength inversion failed')
    h = 1+np.cos(phase)@coefficients
    hp = -np.sin(phase)@(f*coefficients)
    return np.stack((h*np.cos(phi)-hp*np.sin(phi),h*np.sin(phi)+hp*np.cos(phi),
                     np.zeros_like(phi)),axis=-1)


def fourier(c, psi, odd, even):
    n=len(odd)
    x=np.einsum('rm,rum->ru',c[:n].T,np.cos(psi[...,None]*odd))
    y=np.einsum('rm,rum->ru',c[n:2*n].T,np.sin(psi[...,None]*odd))
    z=c[2*n,:,None]+np.einsum('rm,rum->ru',c[2*n+1:].T,np.cos(psi[...,None]*even))
    return np.stack((x,y,z),axis=-1)


def shoulder(data, rep, s, u):
    end,warp,width=(float(data[k]) for k in ('physical_end','chart_warp','lift_width'))
    e = warp*(1-smooth(np.clip(4*s/end-3,0,1)))
    psi = inverse_chart(u[None,:],e[:,None])
    odd,even=data['odd'],data['even']
    points=fourier(rep(s),psi,odd,even)
    rows=np.nonzero(s<=width)[0]
    if not len(rows):
        return points
    psi=psi[rows]
    theta=psi-.5*float(data['chart_E0'])*np.sin(2*psi)
    target0=core(theta,data['core_frequencies'],data['core_coefficients'])
    targets=[target0,np.zeros_like(target0),np.zeros_like(target0)]
    targets[1][...,2]=1.
    assert float(data['chart_Epp'])==0.
    t=s[rows]/width
    for order in range(3):
        original=fourier(np.repeat(rep.jets[order,:,:1],len(rows),axis=1),psi,odd,even)
        weight=width**order*np.polynomial.polynomial.polyval(t,HERMITE[order])
        points[rows]+=weight[:,None,None]*(targets[order]-original)
    points[rows[s[rows]==0]]=target0[s[rows]==0]
    return points


def cap_radial_coefficients(polys, radii):
    degree=max(map(len,polys.values()))-1
    radial={}
    x=radii/RADIUS
    for tag,row in polys.items():
        if not any(row):
            continue
        c,_=convert(row,tag[1],tag[0],'position',degree,radius=RADIUS)
        vals=np.polynomial.chebyshev.chebval(2*x-1,c)
        near=radii<=OUTER
        vals[near]=np.polynomial.polynomial.polyval(x[near],np.asarray(row,float))
        radial[tag]=vals
    return radial


def rotate(points, alpha):
    c,s=np.cos(alpha),np.sin(alpha)
    x,y=points[...,0].copy(),points[...,1].copy()
    points[...,0]=c*x-s*y
    points[...,1]=s*x+c*y
    return points


def cap_surface(polys, radial, radii, material, alpha):
    # The cut uses the exact physical material angle u, since E vanishes at the rim.
    u=material-alpha
    p=np.zeros((len(radii),len(u),3))
    for (axis,mode),vals in radial.items():
        angular=(np.sin if axis==1 else np.cos)(mode*u)
        p[...,axis]+=vals[:,None]*angular
    pole=float(polys[2,0][0])
    rotate(p,alpha)
    planar=np.stack((radii[:,None]*np.cos(material),radii[:,None]*np.sin(material),
                     np.full(p.shape[:2],pole)),axis=-1)
    transition=(radii>INNER)&(radii<OUTER)
    t=np.log(radii[transition]/INNER)/np.log(OUTER/INNER)
    p[transition]=planar[transition]+smooth(t)[:,None,None]*(p[transition]-planar[transition])
    # Identical material points in the planar disks even in floating arithmetic.
    p[radii<=INNER]=planar[radii<=INNER]
    return p


def marker(points, side, indices):
    offset=np.zeros(points.shape[:-1])
    radius=INNER/16
    d=INNER/3
    centers=[(d,0),(0,d),(-d,0),(0,0)]
    for j in indices:
        cx,cy=centers[j-1]
        r=np.hypot(points[...,0]-cx,points[...,1]-cy)/radius
        support=r<1
        local=r[support]
        offset[support]+=side*2.**-17*radius**2*local**(2+j/5)*(1-local**2)**4
    return offset


def write_ply(path,coords,offset,faces):
    n=len(coords)
    vertices=np.empty(n,dtype=[('xyz','<f8',(3,)),('offset','<f8'),('id','<u4')])
    vertices['xyz']=coords
    vertices['offset']=offset
    vertices['id']=np.arange(n,dtype=np.uint32)
    records=np.empty(len(faces),dtype=[('n','u1'),('v','<u4',(3,))])
    records['n']=3
    records['v']=faces
    header=('ply\nformat binary_little_endian 1.0\n'
            'comment R152 analytic z is the sum of z and marker_z_offset\n'
            'comment material_id is identical across all five phases\n'
            f'element vertex {n}\nproperty double x\nproperty double y\nproperty double z\n'
            'property double marker_z_offset\nproperty uint material_id\n'
            f'element face {len(faces)}\nproperty list uchar uint vertex_indices\nend_header\n')
    with path.open('wb') as stream:
        stream.write(header.encode('ascii'));stream.write(vertices.tobytes());stream.write(records.tobytes())
    if path.stat().st_size>=5_000_000:
        raise ValueError('Display PLY exceeds per-file limit')
    # Read back the documented encoding, IDs and the sub-ULP residual.
    with path.open('rb') as stream:
        stream.seek(len(header.encode('ascii')))
        recovered=np.fromfile(stream,dtype=vertices.dtype,count=n)
        face_check=np.fromfile(stream,dtype=records.dtype,count=len(faces))
        assert stream.read()==b''
    assert np.array_equal(vertices,recovered) and np.array_equal(face_check,records)


def main():
    parser=argparse.ArgumentParser(description=__doc__)
    for k in ('tensor','field','basis','out'):
        parser.add_argument('--'+k,type=Path,required=True)
    args=parser.parse_args()
    inputs=[args.tensor,args.field,args.basis]
    if tuple(map(digest,inputs))!=SHA:
        raise ValueError('R152 tensor, cap field or joined basis identity differs')
    args.out.mkdir(parents=True,exist_ok=True)
    polys,definition=polynomials(*inputs,radius=RADIUS,slope=SLOPE,metric_sha=METRIC)
    assert definition['exact_common_cartesian_twojet']
    data=dict(np.load(args.tensor))
    rep=SharedJetQuintic(data['knots'],data['jets'])
    u=2*np.pi*np.arange(160)/160
    s=np.linspace(0,rep.x[-1],105)
    # Resolve the supported bumps and the entire fixed logarithmic transition.
    # Use one material chart/ring set for every time, including marker peak radii.
    d=INNER/3
    peaks=(INNER/16)*np.sqrt(np.arange(11,15)/(40+np.arange(11,15)))
    peak_radii=np.concatenate((peaks,[d],d+peaks[:3],d-peaks[:3]))
    radii=np.unique(np.r_[0.,np.linspace(0,INNER,37),peak_radii,
                          np.geomspace(INNER,OUTER,17),np.linspace(OUTER,RADIUS,33)])
    # Avoid multiple floating representations of a nominal material radius.
    radii=radii[np.r_[True,np.diff(radii)>1e-20]]
    assert radii[0]==0 and radii[-1]==RADIUS
    radial=cap_radial_coefficients(polys,radii)
    results=[];reference=None
    for level in range(5):
        alpha=level*np.pi/8
        sh=rotate(shoulder(data,rep,s,u-alpha),alpha)
        cap=cap_surface(polys,radial,radii,u,alpha)
        seam=float(np.max(np.linalg.norm(cap[-1]-sh[-1],axis=-1)))
        if seam>=2e-12:
            raise ValueError('Material phase/shoulder-cap seam mismatch')
        desired=rotate(core(u-alpha,data['core_frequencies'],data['core_coefficients']),alpha)
        assert np.max(np.abs(sh[0]-desired))<3e-14
        upper=np.concatenate((cap[1:-1],sh[:0:-1]))
        refl=np.array([1.,1.,-1.]); rings=np.concatenate((upper,sh[:1],upper[::-1]*refl))
        coords,faces,stats=topology(rings,cap[0,0],cap[0,0]*refl)
        upper_off=np.zeros(upper.shape[:2]); lower_off=np.zeros_like(upper_off)
        flat=(radii[1:-1]<=INNER)
        upper_off[:len(flat)][flat]=marker(cap[1:-1][flat],1,[1,2,3])
        lower_off[:len(flat)][flat]=marker(cap[1:-1][flat],-1,[4])
        offsets=np.r_[0.,upper_off.ravel(),np.zeros(len(u)),lower_off[::-1].ravel(),0.]
        assert 0<offsets.max()<2.087e-27 and offsets.min()<0
        if reference is None:
            reference=(cap[radii<=INNER].copy(),offsets.copy(),faces.copy(),sh[0].copy())
        assert np.array_equal(reference[0],cap[radii<=INNER])
        assert np.array_equal(reference[1],offsets) and np.array_equal(reference[2],faces)
        path=args.out/f'q151-r152-t{level:02d}-of-04.ply'
        write_ply(path,coords,offsets,faces)
        stats.update(t=level/4,name=path.name,bytes=path.stat().st_size,sha256=digest(path),
                     seam_max=seam,nonzero_marker_offsets=int(np.count_nonzero(offsets)))
        if level==4:
            initial=reference[3]; chord0=np.linalg.norm(initial[0]-initial[len(u)//2])
            chord1=np.linalg.norm(sh[0,0]-sh[0,len(u)//2])
            stats['material_half_chord_change']=(chord0-chord1)/2
            assert abs(stats['material_half_chord_change']-.3016921599314173)<3e-15
        results.append(stats)
    report=dict(source_sha256=SHA,angular=len(u),shoulder_rings=len(s),cap_rings=len(radii),
                position_convention='x, y, z plus marker_z_offset; identical material_id and topology',meshes=results)
    text=json.dumps(report,indent=2)+'\n'
    (args.out/'mesh-summary.json').write_text(text)
    print(text)

if __name__=='__main__':
    main()

