"""Export five consistently labeled binary PLY meshes of the exact R2118 finite sphere.

python mesh.py --state /path/to/coupled-state.npz --out mesh-output
python mesh.py --archive /path/to/original-actions.zip --out mesh-output
With no input path the script uses gh api and the original artifact ID.
"""
import argparse,bisect,csv,functools,hashlib,io,json,math,shutil,struct,subprocess,zipfile
from fractions import Fraction as Q
from pathlib import Path
import numpy as np
from flint import arb,ctx

REPO='Rogerhu12/math-research-public'
AID=16543322183
ZIP_SHA='ebbae2b69afa2132ad617b2dc6773b6df560281108322727570ef6e013d74f60'
STATE_SHA='99623fed03fa4cb0b78a59c644280d4961e297b03cecf613bbe167d6c8cd65e6'
TIMES=[Q(i,4) for i in range(5)]
SLABS=[Q(0),Q(1,4),Q(3,4),Q(1)]
NQ=128
SCALE=1<<44
ctx.prec=184
def sha(data):return hashlib.sha256(data).hexdigest()
def aq(x):
    z=Q(x);return arb(z.numerator)/z.denominator
def ff(x):return Q.from_float(float(x))
def digest(path):return sha(path.read_bytes())
def input_state(args):
    if args.state:raw=args.state.read_bytes()
    else:
        if args.archive:compressed=args.archive.read_bytes()
        else:compressed=subprocess.check_output(['gh','api','repos/'+REPO+'/actions/artifacts/'+str(AID)+'/zip'])
        if sha(compressed)!=ZIP_SHA:raise ValueError('wrong supplier ZIP')
        with zipfile.ZipFile(io.BytesIO(compressed)) as f:raw=f.read('coupled-state.npz')
    if sha(raw)!=STATE_SHA:raise ValueError('wrong finite surface state')
    with np.load(io.BytesIO(raw),allow_pickle=False) as f:return [np.ascontiguousarray(f[k]) for k in ('x','y','U','V','wt','seam')]
def trig(m,j,sine):
    k=(m*j)%NQ
    if k%(NQ//4)==0:
        return arb(([0,1,0,-1] if sine else [1,0,-1,0])[k//(NQ//4)])
    q=arb.pi()*(2*k)/NQ
    return q.sin() if sine else q.cos()
TR=[[[trig(m,j,k==1) for m in range(26)] for k in range(3)] for j in range(33)]
def quant(x):
    # Certify the exact integer word, including ties at a half-integer.
    b=x*SCALE+aq(Q(1,2)+Q(1,1<<30))
    if not b.is_finite():raise ValueError('indeterminate position')
    n=math.floor(float(b.mid()))
    for i in (n,n-1,n+1):
        if b>=arb(i) and b<arb(i+1):return i
    raise ArithmeticError('increase precision to resolve quantization')
def ring_words(coeff):
    quad=np.array([[quant(sum((v*w for v,w in zip(coeff[k],TR[j][k])),arb(0))) for k in range(3)] for j in range(33)],np.int64)
    ans=[]
    for j in range(NQ):
        t=j if j<=64 else NQ-j
        a=t if t<=32 else 64-t
        ans.append(quad[a]*np.array([1 if t<=32 else -1,1 if j<=64 else -1,1],np.int64))
    return np.asarray(ans)
def weights(wt,t):
    slab=min(2,bisect.bisect_right(SLABS,t)-1)
    u=(t-SLABS[slab])/(SLABS[slab+1]-SLABS[slab])
    bs=[Q(math.comb(25,i))*u**i*(1-u)**(25-i)*ff(wt[slab,i]) for i in range(26)]
    sw=sum(bs);assert sw>0
    return slab,u,[(i,aq(v/sw)) for i,v in enumerate(bs) if v]
def mix_float(body,wt,s,u):
    # An independent homogeneous de Casteljau evaluator for position and derivatives.
    a=body[s]*wt[s,:,None,None,None,None];w=wt[s].copy();t=float(u)
    if u==0:return body[s,0].copy()
    if u==1:return body[s,-1].copy()
    for _ in range(25):a=(1-t)*a[:-1]+t*a[1:];w=(1-t)*w[:-1]+t*w[1:]
    return a[0]/w[0]
def mesh_faces(nr):
    out=[]
    def vid(i,j):return 1+i*NQ+j%NQ
    end=1+nr*NQ
    for j in range(NQ):out.append([0,vid(0,j),vid(0,j+1)])
    for i in range(nr-1):
        for j in range(NQ):
            a,b,c,d=vid(i,j),vid(i+1,j),vid(i+1,j+1),vid(i,j+1)
            out.extend(((a,b,c),(a,c,d)))
    for j in range(NQ):out.append([vid(nr-1,j),end,vid(nr-1,j+1)])
    return np.array(out,dtype='<i4')
def write_ply(path,p,f):
    h=('ply\nformat binary_little_endian 1.0\ncomment R2118 fixed material ordering\n'
       f'element vertex {len(p)}\nproperty double x\nproperty double y\nproperty double z\n'
       f'element face {len(f)}\nproperty list uchar int vertex_indices\nend_header\n').encode()
    fs=np.empty(len(f),dtype=[('n','u1'),('idx','<i4',(3,))]);fs['n']=3;fs['idx']=f
    path.write_bytes(h+p.astype('<f8').tobytes()+fs.tobytes())
    # Parse the wire format again before running the geometric and combinatorial tests.
    b=path.read_bytes();i=b.index(b'end_header\n')+11
    pp=np.frombuffer(b,dtype='<f8',count=p.size,offset=i).reshape(-1,3)
    ff0=np.frombuffer(b,dtype=fs.dtype,offset=i+pp.nbytes)
    assert np.array_equal(pp,p) and np.all(ff0['n']==3) and np.array_equal(ff0['idx'],f)
    return pp,ff0['idx']
def topology(p,f):
    assert np.isfinite(p).all() and np.unique(p,axis=0).shape==p.shape
    e=np.concatenate((f[:,[0,1]],f[:,[1,2]],f[:,[2,0]]));k=np.sort(e,axis=1)
    u,inv,ct=np.unique(k,axis=0,return_inverse=True,return_counts=True)
    assert np.all(ct==2) and np.all(np.bincount(inv,weights=np.where(e[:,0]<e[:,1],1,-1))==0)
    root=list(range(len(p)))
    def find(i):
        while root[i]!=i:root[i]=root[root[i]];i=root[i]
        return i
    for a,b in u:root[find(int(a))]=find(int(b))
    assert len({find(i) for i in range(len(p))})==1 and len(p)-len(u)+len(f)==2
    assert len(np.unique(np.sort(f,axis=1),axis=0))==len(f)
    return len(u)
def geometry(p,f,normal,rim):
    e=p[f[:,1]]-p[f[:,0]];d=p[f[:,2]]-p[f[:,0]]
    cross=np.cross(e,d);area=np.linalg.norm(cross,axis=1);assert area.min()>0
    g=normal[f].sum(axis=1);align=np.sum(cross*g,axis=1)/(area*np.linalg.norm(g,axis=1))
    volume=np.einsum('ij,ij->',p[f[:,0]],cross)/6
    assert align.min()>.5 and volume>0
    return dict(volume=float(volume),area=float(area.sum()/2),smallest_double_face_area=float(area.min()),
                minimum_face_vs_vertex_normal=float(align.min()),waist_half_chord=float(np.linalg.norm(p[rim]-p[rim+64])/2))
def deterministic_zip(out,files):
    with zipfile.ZipFile(out,'w',compression=zipfile.ZIP_STORED) as f:
        for fn in sorted(files,key=lambda x:x.name):
            zi=zipfile.ZipInfo(fn.name,(1980,1,1,0,0,0));zi.compress_type=zipfile.ZIP_STORED;zi.external_attr=0o100644<<16
            f.writestr(zi,fn.read_bytes(),compress_type=zipfile.ZIP_STORED)
    assert out.stat().st_size<5000000
def main():
    par=argparse.ArgumentParser(description=__doc__);gr=par.add_mutually_exclusive_group()
    par.add_argument('--checker',type=Path,help='Optional compiled CGAL PLY checker supplied with this script');gr.add_argument('--state',type=Path);gr.add_argument('--archive',type=Path);par.add_argument('--out',required=True,type=Path)
    args=par.parse_args();args.out.mkdir(parents=True,exist_ok=True);out=args.out
    x,y,U,V,wt,sm=input_state(args)
    assert U.shape==(3,26,353,3,26,3) and V.shape==(3,26,225,3,26,3)
    assert np.all(wt>0) and np.array_equal(U[1:,0],U[:-1,-1]) and np.array_equal(V[1:,0],V[:-1,-1])
    assert not np.any(U[:,:,:,:,::2,:2]) and not np.any(V[:,:,:,:,::2,:2])
    assert not np.any(U[:,:,:,:,1::2,2]) and not np.any(V[:,:,:,:,1::2,2])
    xx=list(map(ff,x));yy=list(map(ff,y));rx,rxx=map(ff,sm)
    # Include the final quarter-meridian witness knot used by the sphere certificate.
    values=[]
    for row in U[-1,-1,:-1,0]:
        values.append(sum(sum(ff(row[m,k])*[1,0,-1,0][(m-int(k==1))%4] for m in range(26))**2 for k in range(3)))
    witness=max(range(len(values)),key=values.__getitem__)
    sr=[xx[-1]*i/42 for i in range(43)];target=xx[witness]
    if target not in sr:
        j=min(range(1,42),key=lambda j:abs(sr[j]-target))
        if abs(sr[j]-target)<xx[-1]/168:sr[j]=target
        else:sr.append(target);sr.sort()
    dr=[yy[-1]*i/30 for i in range(31)]
    half=[(1,v) for v in dr[1:]]+[(0,v) for v in reversed(sr[:-1])]
    rings=[('N' if r else 'W',s,r) for s,r in half]+[('S',s,r) for s,r in reversed(half[:-1])]
    faces=mesh_faces(len(rings));waisti=1+(len(half)-1)*NQ
    labels=out/'material-rings.csv'
    with labels.open('w',newline='') as f:
        wr=csv.writer(f,lineterminator='\n');wr.writerow(['ring','first_vertex_zero_based','hemisphere','chart','exact_material_coordinate'])
        for i,(hem,s,r) in enumerate(rings):wr.writerow([i,1+i*NQ,hem,'disk_radius' if s else 'shoulder_x',str(r)])
    tables=[];files=[labels];body=(U,V);grid=(xx,yy)
    for index,t in enumerate(TIMES):
        slab,u,tw=weights(wt,t);tf=[mix_float(a,wt,slab,u) for a in body]
        tf[0][-1,0]=tf[1][-1,0];tf[0][-1,1]=float(rx)*tf[1][-1,1]
        tf[0][-1,2]=float(rx**2)*tf[1][-1,2]+float(rxx)*tf[1][-1,1]
        @functools.lru_cache(None)
        def jet(s,i,l,m,k):
            if not s and i==len(xx)-1:
                if l==0:return jet(1,-1,0,m,k)
                if l==1:return aq(rx)*jet(1,-1,1,m,k)
                return aq(rx**2)*jet(1,-1,2,m,k)+aq(rxx)*jet(1,-1,1,m,k)
            return sum((w*aq(ff(body[s][slab,b,i,l,m,k])) for b,w in tw),arb(0))
        def sample(s,r):
            i=min(len(grid[s])-2,bisect.bisect_right(grid[s],r)-1);h=grid[s][i+1]-grid[s][i];u0=(r-grid[s][i])/h
            v=aq(u0);ha=aq(h);coeff=[]
            for k in range(3):
                vals=[]
                for m in range(26):
                    a,ad,add=(jet(s,i,j,m,k) for j in range(3));b,bd,bdd=(jet(s,i+1,j,m,k) for j in range(3))
                    v0=ha*ad;v1=ha*ha*add/2;I=b-a-v0-v1;J=ha*bd-v0-2*v1;K=ha*ha*bdd/2-v1
                    vals.append(a+v*(v0+v*(v1+v*((10*I-4*J+K)+v*((-15*I+7*J-2*K)+v*(6*I-3*J+K))))))
                coeff.append(vals)
            words=ring_words(coeff);a,ad,add=tf[s][i];b,bd,bdd=tf[s][i+1];hf=float(h);v=float(u0)
            cp=np.stack([a,a+hf*ad/5,a+2*hf*ad/5+hf**2*add/20,
                         b-2*hf*bd/5+hf**2*bdd/20,b-hf*bd/5,b])
            def mix(cp):
                n=len(cp)-1
                return sum(math.comb(n,j)*v**j*(1-v)**(n-j)*c for j,c in enumerate(cp))
            B=mix(cp);D=mix(5*np.diff(cp,axis=0)/hf)
            arr=2*np.pi*np.arange(NQ)[:,None]*np.arange(26)[None,:]/NQ;m=np.arange(26)[None,:]
            angles=np.stack([np.cos(arr),np.sin(arr),np.cos(arr)],axis=-1)
            deriv=np.stack([-m*np.sin(arr),m*np.cos(arr),-m*np.sin(arr)],axis=-1)
            P=(angles*B).sum(axis=1);R=(angles*D).sum(axis=1);Q0=(deriv*B).sum(axis=1)
            if s and not r:n=np.broadcast_to(np.cross(R[0],R[32]),R.shape).copy()
            else:n=np.cross(R,Q0) if s else np.cross(Q0,R)
            n/=np.linalg.norm(n,axis=1)[:,None]
            return words,n,float(abs(P-words/SCALE).max())
        pol,pn,err=sample(1,Q(0));assert np.all(pol==pol[0])
        wet=[];normals=[]
        for s,r in half:
            w,n,de=sample(s,r);wet.append(w);normals.append(n);err=max(err,de)
        pp=np.concatenate([pol[:1],*wet,*[v*np.array([1,1,-1]) for v in reversed(wet[:-1])],pol[:1]*np.array([1,1,-1])])/SCALE
        nn=np.concatenate([pn[:1],*normals,*[v*np.array([1,1,-1]) for v in reversed(normals[:-1])],pn[:1]*np.array([1,1,-1])])
        assert err<8e-13 and np.all(wet[-1][:,2]==0)
        fn=out/('sphere-t-%02d-of-04.ply'%index);P,T=write_ply(fn,pp,faces);E=topology(P,T)
        row=dict(time=str(t),file=fn.name,bytes=fn.stat().st_size,sha256=digest(fn),edges=E,vertices=len(pp),faces=len(faces),
                 independent_position_max=err,**geometry(P,T,nn,waisti))
        assert row['bytes']<5000000
        if args.checker:
            cp=subprocess.check_output([str(args.checker.resolve()),str(fn)],text=True);row['cgal']=json.loads(cp)
        tables.append(row);files.append(fn);print('FRAME',json.dumps(row),flush=True);jet.cache_clear()
    info=dict(surface='R2118',state_sha256=STATE_SHA,faces_sha256=sha(faces.tobytes()),times=[str(z) for z in TIMES],
              angular_count=NQ,quantization='primary quadrant nearest 2^-44 with +2^-30 grid-unit tie bias, directed at 184 bits, followed by exact reflections',
              north_pole=0,south_pole=1+len(rings)*NQ,waist_q_zero=waisti,witness_shoulder_knot=witness,
              material_ring_table_sha256=digest(labels),frames=[{k:v for k,v in row.items() if k in ('time','file','bytes','sha256','vertices','edges','faces')} for row in tables])
    (out/'validation.json').write_text(json.dumps(tables,indent=2,sort_keys=True)+'\n')
    f=out/'manifest.json';f.write_text(json.dumps(info,indent=2,sort_keys=True)+'\n');files.append(f)
    f=out/'README.txt';f.write_text('Five frames of the same closed R2118 sphere. Open the binary PLY files in MeshLab, Blender or another PLY reader. All use the same zero-based vertex IDs and outward triangular faces. In material-rings.csv ring longitude j is q=2*pi*j/128. IDs 0 and the final vertex identify the single north and south poles. W is the shared waist and the chart seam occurs once on each hemisphere. The meshes sample the smooth finite sphere. Flat triangles do not inherit its smooth reach. See manifest.json for file hashes. The accompanying validation.json gives topology, independently evaluated surface positions, face orientation, and geometric checks.\n');files.append(f)
    z=out/'r2118-five-material-meshes.zip';deterministic_zip(z,files)
    print('BUNDLE',z.stat().st_size,digest(z),flush=True)
if __name__=='__main__':main()
