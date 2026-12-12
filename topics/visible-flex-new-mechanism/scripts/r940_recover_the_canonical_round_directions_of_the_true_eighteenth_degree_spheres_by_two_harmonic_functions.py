"""Mixed harmonic coordinates on an actual T18 lune and physical great-circle lengths."""
import ast
import json
from math import comb
from pathlib import Path

import numpy as np
from scipy import sparse
from scipy.sparse.linalg import spsolve


def material_positions(cfg, raw, root, radial, azimuth):
    source = (root/'joint-time-position-source.py').read_text()
    names = {'spline','C0','waist','oval_points','waist_angles','drift','dot','cross',
             'gram','pencil','Nodes','Image','Joint','interpolation'}
    definitions = [v for v in ast.parse(source).body if isinstance(v,(ast.ClassDef,ast.FunctionDef)) and v.name in names]
    if len(definitions) != len(names):
        raise ValueError('physical position evaluator changed')
    from scipy.interpolate import BSpline
    env = dict(np=np, sp=sparse, BSpline=BSpline, comb=comb)
    exec(compile(ast.Module(body=definitions,type_ignores=[]),'<pinned T18 positions>','exec'),env)
    rows = raw['rows'].copy()
    rows[18] = rows[9]
    stage = dict(sites=np.linspace(0,1,radial+1), off=[0.], az=azimuth, shift=.5)
    obj = env['Joint'](cfg, stage, rows, float(raw['K']))
    physical = []
    for model,packed in zip(obj.ims,obj.unpack(raw['x'])):
        header = model.header(packed)
        xyz = model.map(packed)[0].transpose(1,2,0)
        height = np.exp(header[0])*header[obj.N.ns+obj.N.nw]
        physical.append((xyz,height))
    first_half = physical[1:]+physical[:1]
    second_half = [(q[:,::-1][:,:,[1,0,2]],h) for q,h in first_half[-2::-1]]
    rings = np.stack([q for q,h in first_half+second_half])
    heights = np.array([h for q,h in first_half+second_half])
    return rings, heights, env['interpolation']


def lune(rings, height):
    nr, width = rings.shape[:2]
    # Rows run north pole to equator to south pole. End rows have one vertex each.
    upper = rings[::-1].copy()
    lower = rings[1:].copy()
    lower[:,:,2] *= -1.
    strip = np.concatenate([upper,lower])
    points = np.vstack(([0.,0.,height],strip.reshape(-1,3),[0.,0.,-height]))
    bands = np.arange(1,len(points)-1).reshape(len(strip),width)
    north,south = 0,len(points)-1
    triangles = []
    for j in range(width-1):
        triangles.append([north,bands[0,j],bands[0,j+1]])
        triangles.append([bands[-1,j],south,bands[-1,j+1]])
    for i in range(len(bands)-1):
        for j in range(width-1):
            a,b = bands[i,j:j+2]
            c,d = bands[i+1,j:j+2]
            # Reflect the diagonals across the equator along with the vertices.
            parity = (i if i < nr-1 else len(bands)-1-i)+j
            if parity % 2:
                triangles.extend(([a,c,b],[b,c,d]))
            else:
                triangles.extend(([a,c,d],[a,d,b]))
    west = np.r_[north,bands[:nr,-1]]
    east = np.r_[bands[nr-1:,0],south]
    bottom = np.r_[north,bands[:nr,0]]
    top = np.r_[bands[nr-1:,-1],south]
    return points,np.array(triangles),[(west,east),(bottom,top)],bands


def harmonic_square(points, triangles, boundary):
    vertices = points[triangles]
    area2 = np.linalg.norm(np.cross(vertices[:,1]-vertices[:,0],vertices[:,2]-vertices[:,0]),axis=1)
    if area2.min() <= 0:
        raise ValueError('degenerate physical triangle')
    indices, columns, weights = [], [], []
    for i in range(3):
        j,k = (i+1)%3,(i+2)%3
        a,b = triangles[:,j],triangles[:,k]
        w = np.einsum('ij,ij->i',vertices[:,j]-vertices[:,i],vertices[:,k]-vertices[:,i])/(2*area2)
        indices.extend((a,b,a,b)); columns.extend((a,b,b,a)); weights.extend((w,w,-w,-w))
    matrix = sparse.coo_matrix((np.concatenate(weights),(np.concatenate(indices),np.concatenate(columns))),
                               shape=(len(points),len(points))).tocsr()
    coordinates, energy = [], []
    for zero,one in boundary:
        fixed = np.r_[zero,one]
        free = np.setdiff1d(np.arange(len(points)),fixed)
        value = np.zeros(len(points)); value[one]=1.
        value[free] = spsolve(matrix[free][:,free],-(matrix@value)[free])
        coordinates.append(value)
        energy.append(float(value@(matrix@value)))
    return np.column_stack(coordinates), energy


def round_reference(radial, azimuth):
    v = np.arange(radial)/radial*np.pi/2
    phi = np.linspace(0,np.pi/2,azimuth+1)
    q = np.zeros((radial,azimuth+1,3))
    q[:,:,0] = np.cos(v[:,None])*np.cos(phi)
    q[:,:,1] = np.cos(v[:,None])*np.sin(phi)
    q[:,:,2] = np.sin(v[:,None])
    return lune(q,1.)


def circle_samples(normals,count):
    t = np.arange(count)*2*np.pi/count
    circles = []
    for n in normals:
        axis = np.eye(3)[np.argmin(abs(n))]
        u = np.cross(n,axis); u /= np.linalg.norm(u)
        v = np.cross(n,u)
        circles.append(np.cos(t[:,None])*u+np.sin(t[:,None])*v)
    return np.stack(circles)


def reference_queries(directions, subdivisions, radial, azimuth):
    from scipy.interpolate import RegularGridInterpolator
    round_points,triangles,boundary,bands = round_reference(radial,azimuth)
    square,energy = harmonic_square(round_points,triangles,boundary)
    circles = circle_samples(directions,subdivisions)
    n = abs(circles)
    v = np.clip(2*np.arcsin(np.clip(n[:,:,2],0,1))/np.pi,0,1)
    a = np.clip(2*np.arctan2(n[:,:,1],n[:,:,0])/np.pi,0,1)
    nodes = np.concatenate((square[bands[:radial][::-1]],np.tile(square[0],(1,azimuth+1,1))))
    interp = RegularGridInterpolator((np.linspace(0,1,radial+1),np.linspace(0,1,azimuth+1)),nodes)
    query = interp(np.stack((v,a),axis=-1))
    return query,np.sign(circles),energy


def physical_lengths(points, tri, boundary, bands, query, signs, radial):
    square,energy = harmonic_square(points,tri,boundary)
    north = np.r_[0,bands[:radial].ravel()]
    # Remove roundoff from the physical mirror edges of the Dirichlet solutions.
    square[bands[radial-1],1] = 1.-square[bands[radial-1],0]
    square[0] = 0.
    from scipy.spatial import cKDTree
    faces = tri[np.isin(tri,north).all(axis=1)]
    uv = square[faces]
    edge = np.stack([uv[:,1]-uv[:,0],uv[:,2]-uv[:,0]],axis=-1)
    determinants = np.linalg.det(edge)
    if min(determinants)*max(determinants) <= 0:
        raise ValueError('folded harmonic square on the upper lune')
    inverse = np.linalg.inv(edge)
    tree = cKDTree(uv.mean(axis=1))
    samples = query.reshape(-1,2).copy()
    # Keep a mathematical boundary point in the closed upper half of the
    # numerically computed square during the point-location operation.
    over = samples.sum(axis=1)>1
    samples[over] /= samples[over].sum(axis=1)[:,None]
    xyz = np.empty((len(samples),3))
    unresolved = np.arange(len(samples))
    for count in (12,48,192):
        if len(unresolved)==0:
            break
        _,ids = tree.query(samples[unresolved],k=min(count,len(faces)))
        diff = samples[unresolved,None,:]-uv[ids,0]
        alpha = np.einsum('nkij,nkj->nki',inverse[ids],diff)
        bary = np.concatenate((1.-alpha.sum(axis=2,keepdims=True),alpha),axis=2)
        inside = (bary.min(axis=2)>=-2.e-8)
        found = inside.any(axis=1)
        pos = np.flatnonzero(found)
        col = np.argmax(inside[found],axis=1)
        xyz[unresolved[pos]] = np.einsum('ni,nij->nj',bary[pos,col],points[faces[ids[pos,col]]])
        unresolved = unresolved[~found]
    if len(unresolved):
        raise ValueError(f'{len(unresolved)} uncovered canonical direction samples')
    xyz = xyz.reshape(signs.shape)
    xyz *= signs
    lengths = np.linalg.norm(xyz-np.roll(xyz,1,axis=1),axis=2).sum(axis=1)
    return lengths, energy


def run(options,root,out,cfg,raw):
    settings = options['joint_time_sections']['canonical_circle_lengths']
    directions = np.asarray(settings['directions'],float)
    directions /= np.linalg.norm(directions,axis=1)[:,None]
    records = []
    for radial,azimuth,count in settings['meshes']:
        query,signs,round_energy = reference_queries(directions,count,radial,azimuth)
        rings,heights,interpolation = material_positions(cfg,raw,root,radial,azimuth)
        family, energies, objects = [], [], []
        for i in settings['clock_indices']:
            physical_time = (1.-np.cos(np.pi*i/36))/2
            weights = interpolation(19,physical_time)[0]
            points,tri,bd,bands = lune(np.einsum('i,iraj->raj',weights,rings),weights@heights)
            lengths,energy = physical_lengths(points,tri,bd,bands,query,signs,radial)
            family.append(lengths); energies.append(energy); objects.append(points)
        family = np.stack(family)
        baseline = family[0]
        if settings['clock_indices'][0]!=0 or not 6.20<baseline[2]<6.40 or np.max(abs(np.array(energies)-1))>.12:
            raise AssertionError('physical equator or square normalization')
        corrected = []
        perturbations = []
        for i,points,lengths in zip(settings['clock_indices'],objects,family):
            relative = lengths/baseline-1
            coef = np.zeros(3)
            selected = lengths
            if i not in (0,36):
                step = 1.e-5
                jac = []
                for j in range(3):
                    diag = np.ones(3); diag[j]=np.exp(step)
                    measured,_ = physical_lengths(points*diag,tri,bd,bands,query,signs,radial)
                    jac.append((measured-lengths)/(baseline*step))
                search = np.linalg.lstsq(np.array(jac).T,-relative,rcond=None)[0]
                search *= min(1.,3.e-5/max(np.max(abs(search)),1.e-100))
                for amount in (1.,.5,.25):
                    trial = amount*search
                    measured,_ = physical_lengths(points*np.exp(trial),tri,bd,bands,query,signs,radial)
                    if np.linalg.norm(measured/baseline-1)<np.linalg.norm(selected/baseline-1):
                        coef,selected = trial,measured
            perturbations.append(coef)
            corrected.append(selected)
        np.savez(out/f'canonical-circle-lengths-{radial}-{azimuth}.npz',directions=directions,
                 clock=settings['clock_indices'],lengths=family,corrected=np.stack(corrected),
                 log_affine_scales=perturbations,capacity=energies,round_capacity=round_energy)
        report = dict(radial=radial,azimuth=azimuth,normals=len(directions),circle_samples=count,
                      clocks=settings['clock_indices'],initial_lengths=baseline.tolist(),
                      circle_range=np.ptp(family,axis=0).tolist(),
                      rms_before=float(np.linalg.norm(family/baseline-1)),
                      rms_after=float(np.linalg.norm(np.stack(corrected)/baseline-1)),
                      maximum_log_scale=float(np.max(np.abs(perturbations))),
                      square_capacity=np.asarray(energies).tolist(),round_capacity=round_energy)
        records.append(report)
        (out/'true-lune-canonical-circle-prices.json').write_text(json.dumps(records,indent=2)+'\n')
        print('TRUE T18 MIXED HARMONIC SQUARE AND GREAT CIRCLE LENGTHS',json.dumps(report),flush=True)
