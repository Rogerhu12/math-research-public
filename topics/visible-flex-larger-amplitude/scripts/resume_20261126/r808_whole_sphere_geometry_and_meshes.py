#!/usr/bin/env python3
"""Independent physical metrics, Cauchy limits, tangent-ball chord pairs and closed meshes."""
from hashlib import sha256
import json
from pathlib import Path
import numpy as np
from scipy.spatial import cKDTree
from r742_tilted_disk_two_jets import J,gather
from r808_balanced_two_caps_and_whole_graph import material,cast,ref
from r808_four_quarters_cauchy_full_metric import CHARTS,native,grids,reference_field,field

RADIUS=.1971

def serial(x):
    if isinstance(x,np.generic):return x.item()
    if isinstance(x,np.ndarray):return x.tolist()
    raise TypeError(type(x).__name__)

def write(path,obj):
    content=(json.dumps(obj,sort_keys=True,ensure_ascii=False,separators=(',',':'),default=serial,allow_nan=False)+'\n').encode()
    path.write_bytes(content);return {'bytes':len(content),'sha256':sha256(content).hexdigest()}

def metric_values(F,R):
    g0=R[:,1:3]@R[:,1:3].transpose(0,2,1); inv=np.linalg.inv(np.linalg.cholesky(g0)); X=F[:,1:3]; g=X@X.transpose(0,2,1)
    relative=inv@g@inv.transpose(0,2,1)-np.eye(2); gram=np.max(np.abs(np.linalg.eigvalsh(relative)),axis=1)
    N=np.cross(X[:,0],X[:,1]);area=np.linalg.norm(N,axis=1); N=N/np.maximum(area,1e-100)[:,None]; H=F[:,3:]@N[:,:,None]
    II=H[...,0][:,[0,1,1,2]].reshape(-1,2,2); lam,U=np.linalg.eigh(g); imin=np.min(lam,axis=1)
    # Degenerate or numerically unresolved jets remain explicit with their actual Gram and area.
    floor=1e-15*np.maximum(np.max(lam,axis=1),1.);ok=imin>floor; W=(U/np.sqrt(np.maximum(lam,floor[:,None]))[:,None,:])@U.transpose(0,2,1)
    curvature=np.max(abs(np.linalg.eigvalsh(W@II@W)),axis=1)
    return gram,curvature,area/np.sqrt(np.linalg.det(g0)),ok,relative

def cauchy(evalfield,guide,level,o):
    P=4*material.quarter(o);a=np.linspace(0.,P,(161,257,401)[level],endpoint=False);z=0*a;out=[]
    for sg in (1,-1):
        suff='+' if sg>0 else '-';roll='roll0'+suff
        at0=evalfield(roll,a,z);central=evalfield('center',a,z+sg*material.B)*np.array([1,1,sg,1,sg,1])[None,:,None]
        capu=z+material.L0;j=J(a,s=1.);u=J(capu,a=1.);X,y,Z=ref('round'+suff,j,u,o)
        signed=[cast(k,a.shape) for k in (X,sg*guide.Y0+0*j,Z)]
        # True cap trace in the unfolded normal-plane collar, including the spatial second form.
        atcap=gather(guide.physical(*signed),len(a));outer=evalfield(roll,a,capu)
        lip=evalfield(roll,a,z+material.T);normal=evalfield('normal'+suff,a,z)
        for edge,h,k in [('center',at0,central),('cap',outer,atcap),('lip',lip,normal)]:
            delta=np.linalg.norm(h-k,axis=2);ind=np.argmax(delta,axis=0)
            out.append([sg,edge,np.max(delta,axis=0),a[ind]])
    return out

def tangent_pairs(F,R,addresses):
    # Every distinct pair whose spatial distance is less than twice the tested radius is read,
    # in both orientations. Pairs outside this ball satisfy the radius test by Cauchy--Schwarz.
    p=F[:,0];r=R[:,0];normal=np.cross(F[:,1],F[:,2]);ln=np.linalg.norm(normal,axis=1)
    normal=normal/np.maximum(ln,1e-100)[:,None];tree=cKDTree(p);maximum=0.;worst=None
    pairs=viol=collision=near=0; min_d=None; close_examples=[]
    for start in range(0,len(p),64):
        for i,neighbours in enumerate(tree.query_ball_point(p[start:start+64],2*RADIUS),start):
            js=np.asarray(neighbours,dtype=int);js=js[js>i]
            if not len(js):continue
            chord=p[js]-p[i]; dd=np.einsum('ij,ij->i',chord,chord);dist=np.sqrt(dd)
            sep=np.linalg.norm(r[js]-r[i],axis=1); tiny=sep<5e-12
            # The independent quadrature is interior-offset. Unexpected near-duplicate labels are
            # reported separately rather than using tiny reference/physical gaps as collision proof.
            near+=int(np.sum(tiny));coll=~tiny&(dist<1e-11);collision+=int(np.sum(coll))
            if np.any(coll) and len(close_examples)<6:close_examples.append([addresses[i],addresses[js[np.flatnonzero(coll)[0]]]])
            distinct=~tiny;js=js[distinct];chord=chord[distinct];dd=dd[distinct];dist=dist[distinct];sep=sep[distinct]
            if not len(js):continue
            if np.any(sep>.43):
                z=float(np.min(dist[sep>.43]));min_d=z if min_d is None else min(z,min_d)
            a=2*abs(chord@normal[i])/np.maximum(dd,1e-100);b=2*abs(np.einsum('ij,ij->i',chord,normal[js]))/np.maximum(dd,1e-100)
            cost=np.maximum(a,b);j=int(np.argmax(cost));pairs+=len(cost);viol+=int(np.sum(cost>1/RADIUS))
            if cost[j]>maximum:maximum=float(cost[j]);worst=[addresses[i],addresses[js[j]],float(a[j]),float(b[j]),float(dist[j]),float(sep[j])]
    return {'points':len(p),'test_radius':RADIUS,'max_inverse_radius_tested':maximum,'candidate_pairs_both_normals':pairs,'violations':viol,
        'tiny_reference_separations_unresolved':near,'actual_sample_coincidences':collision,'coincidence_examples':close_examples,'worst':worst,
        'minimum_spatial_chord_with_reference_distance_above_043_inside_cutoff':min_d,'degenerate_sample_normals':int(np.sum(ln<1e-13))}

def audit(evalfield,guide,level,o,out,prefix):
    rows={};largest=curv=0.;minarea=np.inf;bad=0
    for ch,a,b in grids(level,o,True):
        vals=[]
        for start in range(0,len(a),512):
            sl=slice(start,start+512);F=evalfield(ch,a[sl],b[sl]);R=reference_field(ch,a[sl],b[sl],o)
            vals.append(metric_values(F,R))
        gr,k,area,ok,rel=[np.concatenate([v[i] for v in vals]) for i in range(5)];ig,ik,ia=np.argmax(gr),np.argmax(k),np.argmin(area)
        rows[ch]=[len(a),float(gr[ig]),[a[ig],b[ig]],float(k[ik]),[a[ik],b[ik]],float(area[ia]),[a[ia],b[ia]],int(np.sum(~ok)),np.max(abs(rel),axis=0)]
        largest=max(largest,float(gr[ig]));curv=max(curv,float(k[ik]));minarea=min(minarea,float(area[ia]));bad+=int(np.sum(~ok))
    fs=[];rs=[];addr=[]
    for ch,a,b in grids(level,o,True,True):
        for start in range(0,len(a),512):
            sl=slice(start,start+512);fs.append(evalfield(ch,a[sl],b[sl]));rs.append(reference_field(ch,a[sl],b[sl],o));addr.extend([[ch,float(x),float(y)] for x,y in zip(a[sl],b[sl])])
    pair=tangent_pairs(np.concatenate(fs),np.concatenate(rs),addr)
    rows['edge_trace_6jet_rows']=cauchy(evalfield,guide,level,o)
    ids=write(out/(prefix+'-full.json'),{'phase':guide.phase,'charts':rows,'pairs':pair})
    xtip=-3+material.end(o)[1];p=guide.physical(J(np.array([xtip])),J(np.array([guide.Y0])),J(np.array([0.])))
    metrics={'max_relative_gram':largest,'max_principal_abs':curv,'min_relative_area':minarea,'unresolved_metric_points':bad,
        'chart_max_gram':[rows[k][1] for k in CHARTS],'max_cauchy_jet_mismatch':max(float(np.max(r[2])) for r in rows['edge_trace_6jet_rows'])}
    return {'phase':guide.phase,'metrics':metrics,'pairs':pair,'held':{'fixed_cap_witness_minus_initial_Y':float(p[1].v[0]-guide.Y0)},'raw':ids}

def mesh(evalfield,phase,level,o,file):
    # x-monotonicity of both exact parallel branches enables a constrained strip grid over the
    # entire nonconvex Jordan cap. Each boundary vertex is shared with its true lip ring.
    n=(44,64,86)[level];nr=(12,18,24)[level];nz=(12,18,26)[level]
    P=4*material.quarter(o);s=np.arange(2*n)*P/(2*n);base0=0*s
    ringopts=[('roll0-',x) for x in np.linspace(material.T,0,nr+1)[:-1]]+[('center',x) for x in np.linspace(-material.B,material.B,nr+1)]+[('roll0+',x) for x in np.linspace(0,material.T,nr+1)[1:]]
    rings=[evalfield(ch,s,base0+u)[:,0] for ch,u in ringopts];F=list(np.vstack(rings));faces=[]
    for i in range(len(rings)-1):
        for j in range(2*n):
            a=i*2*n+j;b=i*2*n+(j+1)%(2*n);faces.extend([(a,b,b+2*n),(a,b+2*n,a+2*n)])
    qr=reference_field('roll0+',s,base0+material.T,o)[:,0];x,z=qr[:,0],qr[:,2]
    for sg,off in ((-1,0),(1,(len(rings)-1)*2*n)):
        ch='disk+' if sg>0 else 'disk-';columns=[[off]];cap=[]
        for j in range(1,n):
            upper=off+j;lower=off+2*n-j; xx=np.full(nz-1,x[j]);zz=np.linspace(z[2*n-j],z[j],nz+1)[1:-1]
            first=len(F);F.extend(evalfield(ch,xx,zz)[:,0]);columns.append([lower,*range(first,len(F)),upper])
        columns.append([off+n]);
        for a,b in zip(columns[:-1],columns[1:]):
            if len(a)==1:cap.extend((a[0],b[j],b[j+1]) for j in range(nz))
            elif len(b)==1:cap.extend((a[j],b[0],a[j+1]) for j in range(nz))
            else:
                for j in range(nz):cap.extend(((a[j],b[j],b[j+1]),(a[j],b[j+1],a[j+1])))
        faces.extend((a,c,b) if sg>0 else (a,b,c) for a,b,c in cap)
    F=np.array(F);tri=np.array(faces);h=F[tri];ar=np.linalg.norm(np.cross(h[:,1]-h[:,0],h[:,2]-h[:,0]),axis=1)/2
    edge=np.sort(np.vstack((tri[:,[0,1]],tri[:,[1,2]],tri[:,[2,0]])),axis=1);_,cnt=np.unique(edge,axis=0,return_counts=True)
    with file.open('w') as out:
        for a,b,c in F:out.write(f'v {a:.12g} {b:.12g} {c:.12g}\n')
        for a,b,c in tri+1:out.write(f'f {a} {b} {c}\n')
    body=file.read_bytes();return {'phase':phase,'bytes':len(body),'sha256':sha256(body).hexdigest(),'vertices':len(F),'faces':len(tri),
        'non_two_incidence_edges':int(np.sum(cnt!=2)),'minimum_face_area':float(np.min(ar)),
        'signed_volume':float(np.sum(np.einsum('ij,ij->i',h[:,0],np.cross(h[:,1],h[:,2])))/6)}
