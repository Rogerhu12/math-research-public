#!/usr/bin/env python3
"""Three conforming numerical STL samples of the exact identified R338 position family."""
import argparse
from collections import defaultdict, deque
from fractions import Fraction
import hashlib
import importlib.util
import json
import math
import os
from pathlib import Path
import struct
import subprocess
import sys

for key in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[key] = "1"
import numpy as np

ROOT = Path(__file__).resolve().parent
TAU = 2 * np.pi
HEIGHT = 1.55
PHASE = 1.035
M = 12     # M intervals per side of each square-to-circular-root transition
WIDTH = .25
ARRAYS = (
    '1088e72efd4c0c430a03fd3d4dae6b7875a8b227b3ae725f6f6028a6bf2c76cf',
    'd5f358acd72fa0481304edfcf88202f10dbf0991a668d8618b1b655b8254f28d',
    '749a493f0596b8d5abff01dedb1d682ee286a6f1472195354bcc48cc40223508',
    '1724aff6d280f13688fbe7575529513cc53f56290d772e6389400ff4cd8ddc2c')
COLLAR = 'acd211cb7d54fd40a1237e1271481f502db052852b727b30f79ac382c28052fd'
H24 = '34ed75bd1bc650377de8a2d646637a17e6217adc627c74fd03cf5ae4b8cfc859'
LOCAL = 'c22f9b8eef3a729bf8ccbc9e3b5acedb21eb0d621483b57b19572aa47259b7a2'
PORT = '648b98fba148a52242d23a42d2fd5179c25f5287e8e35c45e3f282e130bfea65'

def load(name, file):
    spec = importlib.util.spec_from_file_location(name, ROOT/file)
    m = importlib.util.module_from_spec(spec)
    sys.modules[name] = m
    spec.loader.exec_module(m)
    return m

def digest(path):
    with Path(path).open('rb') as stream:
        return hashlib.file_digest(stream, 'sha256').hexdigest()

def require(condition, text):
    if not condition:
        raise ValueError(text)

def cylinder(rtz, angle):
    r, t, z = np.moveaxis(rtz, -1, 0)
    c, s = np.cos(angle), np.sin(angle)
    return np.stack((r*c-t*s, r*s+t*c, z), axis=-1)

def exact_port(ep, knots, fields):
    # The exact material mouth is 27/20, even though binary64's 1.35 lies to its right.
    ep.iv.dps = 70
    endpoint = Fraction(27, 20)
    delta = ep.exact_correction(knots, fields, endpoint)
    h, w, u, f = ep.native(ep.ivf(endpoint))
    coeff = np.zeros(delta.shape)
    for d, c, k in np.ndindex(coeff.shape):
        value = ep.ivf(delta[d,c,k])
        if (c,k) == (0,0):
            value += h[d]
        if (c,k) == (2,0):
            value = ep.ivf(Fraction(31,10)) if d == 0 else value + w[d]
        if k == 1:
            value += u[d] if c == 0 else (-u[d]/3 if c == 1 else f[d])
        value *= ep.ivf(Fraction(1,2)**(1-d))
        coeff[d,c,k] = float(value.mid)
    return coeff, float(delta[0,2,0])

def fine_height_grid():
    # Return actual nonlinear mean-slope samples only. The position correction
    # remains the original R329 M15 quintic on its original 13161 knots.
    source = """
import {pathToFileURL} from 'node:url';
const {d3Samples}=await import(pathToFileURL(process.env.R338_M15_NODES));
const {pruferPackets}=await import(pathToFileURL(process.env.R338_M15_PACKETS));
const pk=pruferPackets({cuff:1,Z:0,shrink:1.5,prefix:0,delta:.018,slope:.000055,levels:46});
const cuff=Math.exp(-pk.cells.reduce((s,c)=>s+c.xlen,0)/Math.sqrt(72));
const rows=d3Samples(20,24,0,8192).rows;
const out=Buffer.alloc(8+16*rows.length);
out.writeDoubleLE(cuff,0);
for(let i=0;i<rows.length;i++){
  out.writeDoubleLE(rows[i][3],8+16*i);out.writeDoubleLE(rows[i][4]+rows[i][15],16+16*i);
}
process.stdout.write(out);
"""
    modules = (ROOT/'2ecf-prufer-d3-normalized-nodes.mjs', ROOT/'2ecf-slow-prufer-packet-tail.mjs')
    expected = ('6e2eae62d8f6ef80c7aece733ef7c535259c38b09bf46a16b65d9d82532fe6cf',
                '7c200e062b2b00036050930dc68dad556e3b4b6c9bb51d8b76b7ae52961fde11')
    require(tuple(map(digest,modules)) == expected, 'Unexpected M15 sampling source')
    # Original modules recognize their CLI entry from argv[1] and may then
    # write argv[2]. Keep both input paths out of argv and pass no output path.
    env = dict(os.environ, R338_M15_NODES=str(modules[0]), R338_M15_PACKETS=str(modules[1]))
    packed = subprocess.check_output(['node','--input-type=module','-e',source,
                                      'r338-mean-quadrature'],env=env)
    require(tuple(map(digest,modules)) == expected, 'M15 sampling source changed')
    data = np.frombuffer(packed, dtype='<f8')
    return data[0], data[1:].reshape(-1,2).T

class Disk:
    def __init__(self, grid, file, ep):
        g = json.loads(grid.read_text())
        self.rows = np.array(g['rows'])
        knots = self.rows[:,3]
        with np.load(file) as z:
            fields = tuple(z[k] for k in ('delta','derivative','second'))
        ids = tuple(hashlib.sha256(v.astype('<f8').tobytes()).hexdigest() for v in (knots,*fields))
        require(ids == ARRAYS, 'The native R329 M15 position arrays differ')
        self.delta = fields[0]
        self.port, outer_delta = exact_port(ep, knots, fields)
        self.cuff, (r,w) = fine_height_grid()
        require(np.all(np.diff(r)>0) and r[0] == knots[0] and r[-1] == knots[-1],
                'Mismatch between the original and refined normalized mean grids')
        dr = np.diff(r)
        integral = np.r_[np.cumsum((dr*(w[1:]+w[:-1])*.5)[::-1])[::-1],0.]
        self.mean = 2*HEIGHT-outer_delta-np.interp(knots,r,integral)
        # Select four samples per actual oscillatory layer (including the ends
        # present in the registered array) plus the original macro rows.
        selected = []
        for layer in range(20):
            jj = np.flatnonzero((self.rows[:,0] == layer)&(self.rows[:,1] != 5))
            selected.extend(jj[np.linspace(0,len(jj)-1,4).round().astype(int)])
        jj = np.flatnonzero(self.rows[:,1] == 5)
        selected.extend(jj[np.linspace(0,len(jj)-1,12).round().astype(int)])
        # Adjacent rows on either side of a layer transition can be closer
        # than STL float32. Keep the actual boundary and interior samples.
        self.selected = []
        for j in sorted(set(selected), reverse=True):
            if not self.selected or knots[self.selected[-1]]-knots[j] >= 1.5e-6:
                self.selected.append(j)
        require(self.selected[-1] == 0 and self.selected[0] == len(knots)-1,'Uncovered disk extent')
        self.stats = dict(phaseLayersSampled=20, originalRadialSamples=len(knots),
            retainedOriginalRings=len(self.selected),normalizedCuffApproximation=float(self.cuff),
            normalizedFirstCorrectionKnot=float(knots[0]),physicalInnerFlatRingRadius=.419,
            heightQuadratureSamples=len(r),sumSquaredNormalizedPanelWidths=float(dr@dr),
            physicalHeightTrapezoidLipschitzBound=float(.5*3.723/4*(dr@dr)),
            omittedNormalizedLogRadiusBound=27.6*.018*1.5**(-46)/(1-1/1.5)/np.sqrt(72))
    def rings(self,u):
        modes=3*np.arange(self.delta.shape[-1])
        c,s=np.cos(u[:,None]*modes),np.sin(u[:,None]*modes)
        def xyz(a):
            rt=np.stack((c@a[0],s@a[1],c@a[2]),axis=1)
            return cylinder(rt,u)
        out=[xyz(self.port[0])]
        for j in self.selected[1:]:
            a=self.delta[j].copy()
            row=self.rows[j]
            a[0,0]+=row[3]+row[12]
            a[2,0]+=self.mean[j]
            a[0,1]+=row[9]
            a[1,1]-=row[9]/3
            a[2,1]+=row[6]
            out.append(.5*xyz(a))
        flat_z=.5*self.mean[0]
        for r in (.5*self.cuff,.419):
            out.append(np.column_stack((r*np.cos(u),r*np.sin(u),np.full(len(u),flat_z))))
        return np.array(out),np.array([0.,0.,flat_z])

class Mesh:
    def __init__(self):
        self.vertices=[]
        self.faces=[]
        self.seams={}
    def points(self,arr):
        n=len(self.vertices); a=np.atleast_2d(arr)
        self.vertices.extend(a)
        return np.arange(n,n+len(a))
    def strip(self,a,b):
        # The original M12/R262 consecutive-ring quad diagonal.
        for j in range(len(a)):
            k=(j+1)%len(a)
            self.faces.extend(((a[j],a[k],b[j]),(a[k],b[k],b[j])))
    def fan(self,a,p):
        self.faces.extend((a[j],a[(j+1)%len(a)],p) for j in range(len(a)))
    def seam(self,key,a,b):
        self.seams[key]=float(np.linalg.norm(a-b,axis=-1).max())
        require(self.seams[key]<1.e-10,'Wrong physical seam '+key)

def grids(ports):
    v=np.linspace(-WIDTH,WIDTH,M+1)
    u=[0.]
    port_nodes={}
    for i,p in sorted(enumerate(ports),key=lambda item:item[1].u%TAU):
        core=p.u%TAU+np.arcsin(p.k*v)/p.k
        n=math.ceil((core[0]-u[-1])/.068)
        u.extend(np.linspace(u[-1],core[0],n+1)[1:])
        port_nodes[i]=len(u)-1
        u.extend(core[1:])
    u.extend(np.linspace(u[-1],TAU,math.ceil((TAU-u[-1])/.068)+1)[1:-1])
    z=np.r_[[-.350,-.335,-.315,-.29,-.265],v,[.265,.29,.315,.335,.350]]
    return np.array(u),z,port_nodes

def mother(arms,body,geo,ports,phase,u,z):
    p=geo.at(u-phase,np.pi/3)[0]
    xyz=arms.rotation(np.column_stack((p.real,p.imag,z)),phase)
    for port in ports:
        off,x=port.local_offset(u)
        use=abs(off)<=np.arcsin(port.k*port.width)/port.k
        x=x[use]
        origin,n,t=port.frame(phase)
        old=port.old(x)
        xu,inv=np.unique(x,return_inverse=True)
        bevel=np.array([port.bevel(a) for a in xu])[inv]
        h=old+body.axial_gate((.335-abs(z[use]))/.100)*(bevel-old)
        xyz[use]=origin+x[:,None]*t+h[:,None]*n+z[use,None]*port.axes
    return xyz

def central(mesh,arms,body,geo,ports,specs,phase):
    u,z,port_nodes=grids(ports)
    nu=len(u); ul,zl=np.meshgrid(u,z)
    used=np.ones(ul.shape,bool); z0=5
    for left in port_nodes.values():
        used[z0+1:z0+M,left+1:left+M]=False
    ids=np.full(ul.shape,-1,int)
    ids[used]=mesh.points(mother(arms,body,geo,ports,phase,ul[used],zl[used]))
    for j in range(len(z)-1):
        for i in range(nu):
            k=(i+1)%nu
            if z0<=j<z0+M and any(left<=i<left+M for left in port_nodes.values()):
                continue
            a,b,c,d=ids[j,i],ids[j,k],ids[j+1,i],ids[j+1,k]
            require(min(a,b,c,d)>=0,'Hole perimeter indexing')
            mesh.faces.extend(((a,b,c),(b,d,c)))
    pairs=[(i,j) for i in range(M+1) for j in range(M+1) if i in (0,M) or j in (0,M)]
    pairs.sort(key=lambda ij:math.atan2(2*ij[1]-M,2*ij[0]-M))
    x,zs=np.array([(WIDTH*(2*i/M-1),WIDTH*(2*j/M-1)) for i,j in pairs]).T
    chi=np.arctan2(zs,x)
    c,s=np.cos(chi),np.sin(chi)
    held=[]; target=[]
    for i,(port,(omega,last,law)) in enumerate(zip(ports,specs)):
        left=port_nodes[i]
        outer=np.array([ids[z0+b,left+a] for a,b in pairs])
        annulus=outer
        for f in (.5,1.):
            xp=(1-f)*x+f*arms.A_ROOT*c
            zp=(1-f)*zs+f*arms.A_ROOT*s
            q=port.u+np.arcsin(port.k*xp)/port.k
            ring=mesh.points(mother(arms,body,geo,ports,phase,q,zp))
            mesh.strip(annulus,ring);annulus=ring
        ax=arms.surface_rings(i,law,omega,.24,last,16)
        points=arms.points(port,phase,ax,chi)
        mesh.seam('arm%dRoot'%i,np.array(mesh.vertices)[annulus],points[0])
        rows=[annulus]
        for pp in points[1:-1]:
            ring=mesh.points(pp);mesh.strip(rows[-1],ring);rows.append(ring)
        pole=mesh.points(points[-1,:1]);mesh.fan(rows[-1],pole[0])
        if i==1:
            held=np.concatenate([*rows,pole])
            printed=arms.points(port,PHASE,ax,chi)
            target=np.concatenate((printed[:-1].reshape(-1,3),printed[-1,:1]))
    return u,ids[-1],ids[0],held,target

def closure(collar,br,ends,rp,loc,global_state,local,disk,u):
    x=np.linspace(0.,br.upper.L,19)
    k=np.arange(collar.spectrum.shape[2])
    wt=np.full(len(k),2.);wt[[0,-1]]=1.
    e=np.exp(1j*u[:,None]*k)*wt
    base=br.upper.own_central(collar.geo,u)[0]
    sleeve=[]
    for r in x:
        a=base+(e@collar.coefficients([r],0)[0]).real
        a[:,2]+=.350+r
        sleeve.append(a)
    # All 24 global and all 60 localized span intervals are present in the
    # position evaluator; display vertices resolve both smooth joining regions.
    test=rp.Replay(br,ends,u)
    t=np.unique(np.r_[np.linspace(0.,.36,25),np.linspace(.36,1.,25),.095])
    xyz=test.jets(global_state,t,[(0,0)])[0]
    region,m,C=local
    xyz+=next(loc.extension(br,region,m,C,t,u,[(0,0)],global_state[0]))
    bridge=cylinder(xyz,u)
    cap,pole=disk.rings(u)
    return np.array(sleeve),bridge,cap,pole

def orient(faces,vertices):
    # Establish orientation and connectedness from the actual triangle graph.
    faces=np.asarray(faces,dtype=np.int32)
    contacts=defaultdict(list)
    for j,tri in enumerate(faces):
        for a,b in zip(tri,np.roll(tri,-1)):
            contacts[(min(a,b),max(a,b))].append((j,a<b))
    adj=[[] for _ in faces]
    link_neigh=[defaultdict(list) for _ in vertices]
    for edge,rows in contacts.items():
        require(len(rows)==2,'Edge incidence '+str(edge))
        (a,sa),(b,sb)=rows
        adj[a].append((b,sa==sb));adj[b].append((a,sa==sb))
    for a,b,c in faces:
        for i,j,k in ((a,b,c),(b,c,a),(c,a,b)):
            link_neigh[i][j].append(k);link_neigh[i][k].append(j)
    for link in link_neigh:
        require(link and all(len(row)==2 for row in link.values()),'Pinched vertex link')
        start=next(iter(link));seen=set();stack=[start]
        while stack:
            i=stack.pop()
            if i not in seen:
                seen.add(i);stack.extend(link[i])
        require(len(seen)==len(link),'Disconnected vertex link')
    state={0:False};q=deque([0])
    while q:
        i=q.popleft()
        for j,flip in adj[i]:
            want=state[i]^flip
            if j in state:
                require(state[j]==want,'Inconsistent orientation')
            else:
                state[j]=want;q.append(j)
    require(len(state)==len(faces),'Disconnected closed mesh')
    sel=np.array([state[i] for i in range(len(faces))])
    faces[sel]=faces[sel,::-1]
    tri=vertices[faces]
    v=np.einsum('ij,ij->i',tri[:,0],np.cross(tri[:,1],tri[:,2])).sum()
    return faces if v>0 else faces[:,::-1].copy()

def main(a):
    want=(COLLAR,H24,LOCAL,PORT)
    got=tuple(digest(v) for v in (a.collar,a.h24,a.local,a.port))
    require(want==got,'Different physical R338 inputs')
    arms=load('arms302','2ecf-r299-actual-thick-arms-and-tapered-central-belt-v3.py')
    body=load('belt327','2ecf-r327-k617-0350-complete-physical-belt.py')
    loc=load('local338','3f95_strong_local_bridge.py')
    stream=load('inlet338','3f95_strong_streamed_inlet.py')
    ep=load('port336','3f95_short_exact_port.py')
    stl=load('stl_m12','6a65-m12-entire-half-closed-stl.py')
    rp=loc.replay
    br,mat,ends=stream.physical_ports(rp,a.collar,a.port,HEIGHT)
    disk=Disk(a.grid,a.m15,ep)
    # Replace all printed endpoint jets BEFORE evaluating the actual bridge.
    ends.rc=np.stack([disk.port[:,c,n//3] for c,n in ends.rm],axis=1)
    tag=hashlib.sha256(f"{PORT}/{HEIGHT.hex()}/{digest(ROOT/'3f95_strong_raised_bridge.py')}".encode()).hexdigest()
    state=rp.read_state(a.h24,COLLAR,tag)
    with np.load(a.local) as z:
        require(str(z['seedSHA'])==H24 and str(z['effectiveMouthSHA'])==tag,'Wrong local bridge')
        local=z['region'],int(z['modes']),z['C']
    geo=mat.NormalCurve();ports,specs=body.setup(arms,mat,None,.617,np.pi/3,.350)
    with np.load(a.collar) as z:
        sleeve=br.upper.Collar(geo,z['mesh'],z['deltaSpectrum'])
    result=dict(family='R338',materialInputSHA256=dict(zip(('R334','h24','s60m42','printedM15'),got)),
        nativeDiskArraySHA256=ARRAYS,rawM15GridSHA256=digest(a.grid),rawM15FileSHA256=digest(a.m15),
        disk=disk.stats,frames=[])
    a.out.mkdir(parents=True,exist_ok=True)
    base_h=None;shared_faces=None
    for phase,label in [(PHASE,'tight'),(PHASE/2,'middle'),(0.,'expanded')]:
        mesh=Mesh()
        u,top,bottom,held,ref=central(mesh,arms,body,geo,ports,specs,phase)
        collar,bridge,cap,pole=closure(sleeve,br,ends,rp,loc,state,local,disk,u-phase)
        mesh.seam('collarBridge',collar[-1],bridge[0])
        mesh.seam('bridgeDisk',bridge[-1],cap[0])
        rotated=arms.rotation(np.concatenate((collar,bridge[1:],cap[1:])),phase)
        pole=arms.rotation(pole,phase)
        for sense,rim in [(1,top),(-1,bottom)]:
            sign=np.array((1.,1.,float(sense)))
            mesh.seam('beltCollar'+str(sense),np.array(mesh.vertices)[rim],rotated[0]*sign)
            for row in rotated[1:]:
                r=mesh.points(row*sign);mesh.strip(rim,r);rim=r
            p=mesh.points(pole*sign)[0];mesh.fan(rim,p)
        v=arms.holding_frame(np.array(mesh.vertices),ports[1],phase,initial=PHASE)
        held_error=float(np.linalg.norm(v[held]-ref,axis=1).max())
        require(held_error<1e-14,'Held rigid material labels fail')
        # Round once in the common held chart, after verifying the raw
        # independently evaluated phase position of every held label.
        v[held]=ref
        if shared_faces is None:
            original=np.array(mesh.faces,np.int32)
            shared_faces=orient(original.copy(),v)
        else:
            require(np.array_equal(original,np.array(mesh.faces)),'Phase material topology changed')
        topol=stl.topology(shared_faces,len(v))
        topol.pop('connectedBySuccessiveRingStripsAndBothPoleFans')
        topol.update(connectedFaceDual=True,allVertexLinksSingleCycles=True)
        out=a.out/f'r338-{label}.stl'
        log,v32=stl.write_stl(out,v,shared_faces,label)
        header=f'R338 R327 belt arms R334 sleeve h24+c22f M15. held arm 2. eta={phase:.8g}'
        with out.open('r+b') as handle:
            handle.write(header.encode().ljust(80,b' '))
        raw=out.read_bytes()
        require(raw[:80]==header.encode().ljust(80,b' '),'Incorrect STL identity')
        dt=np.dtype([('n','<f4',(3,)),('xyz','<f4',(3,3)),('attribute','<u2')])
        parsed=np.frombuffer(raw,dtype=dt,offset=84)
        require(struct.unpack('<I',raw[80:84])[0]==len(shared_faces) and
                np.array_equal(parsed['xyz'],v32[shared_faces]),'Final serialization failure')
        if base_h is None: base_h=v32[held].copy()
        require(np.array_equal(base_h,v32[held]),'Serialized held block moved')
        log.update(sha256=digest(out),phase=phase,seamDiscrepancies=mesh.seams,
            maximumIndependentHeldDiscrepancy=held_error,meanRadiusXY=float(np.linalg.norm(v[:,:2],axis=1).mean()),
            fixedVertices=len(held),fixedFloat32SHA256=hashlib.sha256(base_h.astype('<f4').tobytes()).hexdigest())
        result['topology']=topol;result['materialAngles']=len(u)
        result['materialConnectivitySHA256']=hashlib.sha256(shared_faces.astype('<i4').tobytes()).hexdigest()
        result['frames'].append(log)
        print(json.dumps(log),flush=True)
    result['positionSourceSHA256']={file:digest(ROOT/file) for file in (
        '2ecf-r327-k617-0350-complete-physical-belt.py','2ecf-r262-material-curvature-k617-cut.py',
        '2ecf-r299-actual-thick-arms-and-tapered-central-belt-v3.py','3f95_strong_replay_raised.py',
        '3f95_strong_local_bridge.py','3f95_short_recovered_primitive.py','3f95_short_curvature_bridge.py',
        '3f95_short_exact_port.py','2ecf-prufer-d3-normalized-nodes.mjs','2ecf-slow-prufer-packet-tail.mjs')}
    result['meshGeneratorSHA256']=digest(__file__)
    (a.out/'r338-three-frame-result.json').write_text(json.dumps(result,indent=2)+'\n')

if __name__=='__main__':
    ap=argparse.ArgumentParser(description=__doc__)
    for k in ('collar','h24','local','port','grid','m15','out'):
        ap.add_argument(k,type=Path)
    main(ap.parse_args())
