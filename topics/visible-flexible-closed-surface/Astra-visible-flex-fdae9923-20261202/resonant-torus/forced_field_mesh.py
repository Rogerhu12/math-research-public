"""Three corresponding ASCII STL meshes of the fourth marked-window field."""
import argparse
from hashlib import sha256
import json
from pathlib import Path
import sys
import numpy as np
from scipy.interpolate import BSpline
from numpy.polynomial.legendre import leggauss

def generate(source,optimizer,archive,output,ny,nu):
    sys.path.insert(0,str(source));sys.path.insert(0,str(optimizer))
    from finite_twojet import splines, meridian
    from window_fixed_fit import WindowField
    import inner_window_curve as W
    if nu%3:raise ValueError('Choose angular count divisible by three for the material witness.')
    raw=np.load(archive);coeff=raw['coeff'];desc=raw['desc']
    coeff_sha=sha256(coeff.astype('<f8').tobytes()).hexdigest()
    assert coeff_sha=='253356d7346bfbe38f8d3fe4a37b6ac1c8b18e0603cb43f310f0e534aaaca630'
    correction=BSpline(raw['knots'],np.pad(coeff,((3,3),(0,0))),5)
    field=WindowField(source);sp=field.sp
    assert sha256(sp.c.astype('<f8').tobytes()).hexdigest()=='bf907effff343d74276e74c146cfea325de240a675f7303fdaa92d027fbe6411'
    angles=np.r_[2*np.pi*np.arange(nu)/nu,
                 [(W.start+j*W.L+du)%(2*np.pi) for j in (0,1) for du in (-.018,-.009,0.,.009,.018)]]
    # The decimal form merges only coincident material vertices. Reinsert
    # exact analytic marker angles and exact equilateral angles after merging.
    angles=np.array(sorted(set(np.round(angles,13))))
    landmark=[0,2*np.pi/3,4*np.pi/3,W.start%(2*np.pi),(W.start+W.L)%(2*np.pi)]
    ix=[np.argmin(abs(angles-a)) for a in landmark]
    for j,a in zip(ix,landmark):angles[j]=a
    n=len(angles);y=np.linspace(0,1,ny+1);r,z,_,_=meridian(y)
    cf=sp(y);change=correction(y)
    nodes=1536;grid=np.arange(nodes)*2*np.pi/nodes
    # Store the static, original R9009 angular arclength map at every
    # latitude. The fixed-target solution uses exactly this material chart.
    four=[]
    for batch in np.array_split(y,max(1,len(y)//5)):
        tangent=field.jets(batch,grid)[2]
        speed=np.linalg.norm(tangent,axis=-1)
        for row in speed:
            f=np.fft.rfft(row/row.mean()-1.)/nodes
            k=np.arange(1,len(f));f=f[1:];f[-1]=0.
            four.append((f,k))
    gn,gw=leggauss(64);center=W.center()
    def curve(u):
        k=np.floor(u/W.L);v=u-k*W.L
        width=np.clip(v-W.arc,0,W.L-2*W.arc)
        x=W.arc+(1+gn)*width[:,None]/2
        integrand=1j*W.p*np.exp(1j*x)*np.expm1(1j*W.b*W.angular_seed(x))
        extra=(integrand@gw)*width/2
        return W.p*np.exp(1j*u)+np.exp(1j*k*W.L)*(center+extra)
    def native(i,U):
        U=np.mod(U,2*np.pi)
        if i==0:return U.copy()
        f,k=four[i]; keep=abs(f)>2e-17;f=f[keep];k=k[keep]
        u=U.copy()
        for unused in range(5):
            ex=np.exp(1j*k[:,None]*u)
            diff=u+2*np.real((f/(1j*k))@(ex-1))-U
            u-=diff/(1+2*np.real(f@ex))
        assert abs(diff).max()<1e-12
        return u
    def xy_ring(i,u):
        f=cf[i];radial=np.full_like(u,r[i],dtype=complex);height=np.full_like(u,z[i])
        for j in (1,2):
            h=(9/20000)**j
            radial+=h*(f[3*j-3]*np.cos(3*j*u)+1j*f[3*j-2]*np.sin(3*j*u))
            height+=h*f[3*j-1]*np.cos(3*j*u)
        t=min(y[i]/.4,1.);chi=(1-t)**3*(1+3*t+6*t*t)
        if chi:
            old=np.full_like(u,W.p,dtype=complex)
            for j in (1,2):
                h=(9/20000)**j;f0=cf[0]
                old+=h*(f0[3*j-3]*np.cos(3*j*u)+1j*f0[3*j-2]*np.sin(3*j*u))
            radial+=chi*(curve(u)*np.exp(-1j*u)-old)
        for val,(m,c,p) in zip(change[i],desc):
            v=val*(np.sin(m*u) if p else np.cos(m*u))
            if c==0:radial+=v
            if c==1:radial+=1j*v
            if c==2:height+=v
        return radial*np.exp(1j*u),height
    def decorate(xy,z,h):
        xy=xy.copy()
        for j,beta in enumerate((1/3,2/3)):
            a=W.start+j*W.L+h
            P=np.exp(1j*j*W.L)*center+W.p*np.exp(1j*a)
            t=np.sqrt(abs(xy-P)**2+z*z)/W.width
            active=t<1
            xy[active]+=W.epsilon*t[active]**(2+beta)*(1-t[active]**2)**3*np.exp(1j*a)
        xy*=np.exp(-1j*h)
        return np.column_stack((xy.real,xy.imag,z))
    innerheights=np.array([-.03,-.010,-.0042,-.002,-.001,0.,.001,.002,.0042,.010,.03])
    manifest=dict(coefficient_sha=coeff_sha,proof='R9011',fixed_metric_sample_error=.0032466844,
                  mesh_sampling='same material arclength vertices in all phases; analytic surface evaluated in float64',
                  angular_vertices=n,upper_shell_intervals=ny,frames=[])
    marked_chords=[];triplets=[];output.mkdir(parents=True,exist_ok=True)
    for stage,h in enumerate([0,np.pi/6,np.pi/3]):
        upper=[xy_ring(i,native(i,angles+h)) for i in range(ny+1)]
        rings=[decorate(x,v,h) for x,v in upper]
        for zz in (z[-1]/2,0.,-z[-1]/2):rings.append(decorate(upper[-1][0],np.full(n,zz),h))
        rings.extend(decorate(x,-v,h) for x,v in upper[::-1])
        mid=len(rings)+np.where(innerheights==0.)[0][0]
        for zz in innerheights:rings.append(decorate(upper[0][0],np.full(n,zz),h))
        ring=np.array(rings);nring=len(ring);points=ring.reshape(-1,3)
        i=np.arange(nring)[:,None];j=np.arange(n)[None,:]
        a=(i*n+j).ravel();b0=(((i+1)%nring)*n+j).ravel()
        c=(((i+1)%nring)*n+(j+1)%n).ravel();d=(i*n+(j+1)%n).ravel()
        faces=np.vstack((np.column_stack((a,b0,c)),np.column_stack((a,c,d))))
        triangles=points[faces];cross=np.cross(triangles[:,1]-triangles[:,0],triangles[:,2]-triangles[:,0])
        area=np.linalg.norm(cross,axis=1);assert min(area)>0
        volume=np.einsum('ij,ij->',triangles[:,0],cross)/6;assert volume>0
        edges=np.vstack([faces[:,[j,(j+1)%3]] for j in range(3)])
        oriented=set(map(tuple,edges));assert len(oriented)==len(edges) and all((b,a) in oriented for a,b in oriented)
        assert len(points)-len(edges)//2+len(faces)==0
        # ASCII coordinates retain 1e-10-scale marker heights. Binary STL
        # would round them away on this body's ~1e-1 coordinate scale.
        normals=cross/area[:,None];name=f'r9011-fixed04-phase-{stage}'
        path=output/(name+'.stl')
        with path.open('w',encoding='ascii',newline='\n') as out:
            out.write('solid '+name+'\n')
            for tri,normal in zip(triangles,normals):
                out.write('facet normal '+' '.join(f'{x:.9g}' for x in normal)+'\nouter loop\n')
                for vertex in tri:out.write('vertex '+' '.join(f'{x:.13g}' for x in vertex)+'\n')
                out.write('endloop\nendfacet\n')
            out.write('endsolid '+name+'\n')
        assert path.stat().st_size<5000000
        # Read back every saved vertex and facet boundary; shared material
        # points retain the same textual coordinate on each incident triangle.
        with path.open() as src:
            saved=np.array([[float(z) for z in line.split()[1:]] for line in src if line.startswith('vertex ')])
        err=float(abs(saved.reshape(triangles.shape)-triangles).max());assert err<1e-12
        marked_chords.append(float(np.linalg.norm(ring[mid,ix[3]]-ring[mid,ix[4]])))
        pts=ring[ny,ix[:3]]
        triplets.append(float(np.sqrt(np.mean(np.sum((pts-pts.mean(0))**2,axis=1)))))
        manifest['frames'].append(dict(file=path.name,h_pi=stage/6,triangles=len(faces),unique_vertices=len(points),
            bytes=path.stat().st_size,sha256=sha256(path.read_bytes()).hexdigest(),volume=float(volume),
            readback_max_coordinate_difference=err,marker_chord=marked_chords[-1],outer_triplet_RMS_radius=triplets[-1]))
    assert marked_chords[-1]-marked_chords[0]>3e-9 and abs(triplets[-1]-triplets[0])>.06910
    manifest['endpoint_marker_chord_change']=marked_chords[-1]-marked_chords[0]
    manifest['endpoint_material_triplet_change']=abs(triplets[-1]-triplets[0])
    (output/'mesh-manifest.json').write_text(json.dumps(manifest,indent=2)+'\n')
    print(json.dumps(manifest),flush=True)
if __name__=='__main__':
    p=argparse.ArgumentParser()
    for k in ('source','optimizer','archive','output'):p.add_argument(k,type=Path)
    p.add_argument('--ny',type=int,default=28);p.add_argument('--nu',type=int,default=96)
    a=p.parse_args();generate(a.source.resolve(),a.optimizer.resolve(),a.archive,a.output,a.ny,a.nu)
