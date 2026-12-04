"""Measure the newly integrated entire annuli, their original material metric and their physical tubes."""
import hashlib,json,sys,time,traceback
from pathlib import Path
import numpy as np
from scipy.spatial import cKDTree
import r938_vary_the_complete_signed_polar_world_and_both_registered_material_coordinates_at_the_lower_bending_peak as joint
import r938_continue_the_full_negative_cauchy_collar_of_the_signed_polar_metric_and_attach_one_integrated_spatial_field_to_the_whole_annulus as develop


def balls(X,N,hard,r):
    X=np.vstack((X,hard[0]));N=np.vstack((N,hard[1]));mirror=np.array([1.,1.,-1.])
    X=np.vstack((X,X*mirror));N=np.vstack((N,N*mirror));tree=cKDTree(X);out=[]
    for sign in (-1,1):
        dist,idx=tree.query(X+sign*r*N,k=9)
        chord=np.linalg.norm(X[idx]-X[:,None],axis=2)
        gap=np.where(chord>2e-6,r-dist,-np.inf);i,j=np.unravel_index(gap.argmax(),gap.shape)
        out.append(dict(sign=sign,penetration=float(gap[i,j]),chord=float(chord[i,j]),pair=[int(i),int(idx[i,j])]))
    return out


def evaluate(body,model,spec,op,hard):
    nr,na,shift,zoom=spec
    x=np.unique(np.r_[np.linspace(0,1,nr),model.rk,body.collar.history,body.left,body.right,
        np.linspace(body.left,body.right,17),np.array(op['hot_radial'])*zoom])
    hot=np.array(op['hot_angle'])*zoom
    u=np.unique(np.r_[2*np.pi*(np.arange(na)+shift)/na,joint.orbit_angles(np.r_[hot,np.pi/2-hot,0.,np.pi/2])])
    rec=[];fields=[];norm=[];kblocks=[];gblocks=[]
    for a in range(0,len(x),3):
        r,t=np.meshgrid(x[a:a+3],u,indexing='ij');r,t=r.ravel(),t.ravel()
        W=body.evaluate(r,t);N,ar,k,_=joint.forms.eigensystem(W)
        P=model.p(r)[0];D=np.stack((W[1]/model.L,W[2]/P[:,None]),axis=1)
        G=np.linalg.eigvalsh(D@D.transpose(0,2,1));e=np.max(abs(G-1),axis=1);ki=abs(k).max(axis=1)
        h2=np.einsum('ij,ij->i',N[:,:2],N[:,:2]);support=np.einsum('ij,ij->i',W[0,:,:2],N[:,:2])-.344*h2
        j=ki.argmax();m=e.argmax();s=support.argmin()
        rec.append(dict(curvature=float(ki[j]),curvature_at=[r[j],t[j]],horizontal=float(support[s]),horizontal_at=[r[s],t[s]],
            gram=float(e[m]),gram_at=[r[m],t[m]],eig=[G.min(),G.max()],min_area=float(ar.min()),max_norm=float(np.linalg.norm(W[0],axis=1).max()),
            center_support=float(np.einsum('ij,ij->i',W[0],N).min())))
        fields.append(W);norm.append(N);kblocks.append(ki);gblocks.append(e)
    W=np.concatenate(fields,axis=1);N=np.vstack(norm);ks=np.concatenate(kblocks).reshape(len(x),len(u));gs=np.concatenate(gblocks).reshape(len(x),len(u))
    a=max(rec,key=lambda z:z['gram']);b=max(rec,key=lambda z:z['curvature']);c=min(rec,key=lambda z:z['horizontal'])
    regions={'developed':x<=body.left,'join':(x>body.left)&(x<body.right),'retained':x>=body.right}
    out=dict(gram=a['gram'],gram_at=a['gram_at'],curvature=b['curvature'],curvature_at=b['curvature_at'],horizontal=c['horizontal'],horizontal_at=c['horizontal_at'],
        eig=[min(z['eig'][0] for z in rec),max(z['eig'][1] for z in rec)],area=min(z['min_area'] for z in rec),max_norm=max(z['max_norm'] for z in rec),
        center_support=min(z['center_support'] for z in rec),ordered=balls(W[0],N,hard,.344),dimensions=[len(x),len(u)],regions={})
    for name,ids in regions.items():
        if np.any(ids):out['regions'][name]=dict(g=float(gs[ids].max()),k=float(ks[ids].max()))
    return out,(x,u,W,N)


def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());op=cfg['operator'];src=Path(sys.argv[2]);out=Path(sys.argv[3])
    start=time.perf_counter_ns();doc=dict(status='entered',levels=[],worlds=[],held=[])
    def dump(name,**a):
        path=out/name;np.savez_compressed(path,**a)
        return dict(name=name,bytes=path.stat().st_size,sha256=hashlib.sha256(path.read_bytes()).hexdigest())
    def save():
        doc['inner_ns']=time.perf_counter_ns()-start
        f=out/'pending.json';f.write_text(json.dumps(doc,allow_nan=False)+'\n');f.replace(out/'summary.json')
    def emit(key,x):print('SIGNED_NEGATIVE_NATIVE_ANNULUS',key,json.dumps(x,allow_nan=False),flush=True)
    try:
        save();o=op['parent_world'];f=src/o['name'];assert hashlib.sha256(f.read_bytes()).hexdigest()==o['sha256']
        with np.load(f) as z:
            d={k:z[k] for k in ['parameters','hard_left','hard_right','heading_knots','heading_controls','radius_knots','weights']}
            modes=z['modes'].tolist();coef=z['control'];widths=z['widths'];aw=float(z['axis_width']);scale=float(z['scale']);samples=int(z['axis_samples'])
            opts={k:z[k].tolist() for k in ['shape_knots','label_knots','angle_widths','modes']}
            srcids=np.unique(np.linspace(0,len(z['material_x'])-1,71,dtype=int));test_x=z['material_x'][srcids];test_u=z['material_u'][srcids];W0=z['material_six'][:,srcids,:]
        with np.load(src/op['restart']) as z:
            native=z['u'];rho=z['rho'];A=z['native_six_physical_jets'];ui=z['registered_u'];ai=z['registered_six_physical_jets']
        b,q,h,H,L=d['parameters'][:5];cu=np.arange(op['cap_angles'])*2*np.pi/op['cap_angles'];ca=joint.geom.cap_six(b/h,h,H,h*q,cu)
        model=joint.shell.Model(d);base=joint.FixedWorld(model,joint.geom.Edge(native,A),joint.geom.Edge(cu,ca),widths,aw,scale,samples)
        old=joint.JointWorld(base,model,opts);err=float(abs(old.material(test_x,test_u,coef)[0]-W0).max());assert err<2e-7,err
        hard=joint.assemble_cloud(src,op,d);doc['parent']=dict(definition=o,max_six_error=err,sites=len(test_x));save()
        allcollars=[]
        for count in op['resolutions']:
            stride=len(native)//count;assert stride*count==len(native)
            collar=develop.NativeCollar(model,native[::stride],rho[::stride],A[:,::stride],op['stations'],op)
            ck=dump(f'new-signed-negative-cauchy-acceleration-primitive-{count}.npz',x=collar.history,u=collar.u,rho=collar.rho,initial_six=collar.source,
                acceleration=collar.acc,terminal_14=collar.state,L=L,parent_sha256=o['sha256'])
            row=dict(count=count,steps=collar.steps,stop=collar.stopped,end=float(collar.history[-1]),readings=collar.readings,object=ck)
            G=collar.evaluate(np.full(count,collar.history[-1]),collar.u)
            row['acceleration_integral_X_error']=float(np.max(abs(G[0]-collar.state[:,2:5])))
            row['acceleration_integral_T_error']=float(np.max(abs(G[1]/L-collar.state[:,5:8])))
            allcollars.append(collar);doc['levels'].append(row);save();emit('collar',row)
        low,hi=allcollars
        tt=np.arange(467)*2*np.pi/467+.00073
        cx,cu2=np.meshgrid(np.linspace(0,min(low.history[-1],hi.history[-1]),17),tt,indexing='ij')
        doc['cross_level_six']=abs(low.evaluate(cx.ravel(),cu2.ravel())-hi.evaluate(cx.ravel(),cu2.ravel())).max(axis=(1,2)).tolist()
        variants=[]
        for i,j in enumerate(op['joins']):
            left=min(float(hi.history[-1])*.75,j[0]);right=max(j[1],left+.007)
            body=develop.Complete(old,coef,hi,(left,right))
            row,_=evaluate(body,model,op['work'],op,hard)
            row.update(index=i,join=[left,right]);doc['worlds'].append(row);save();emit('world',row)
            cost=row['gram']+.30*max(0,.344*row['curvature']-1)+8*max(0.,*(v['penetration'] for v in row['ordered']))
            variants.append((cost,i,body))
        _,index,body=min(variants,key=lambda item:item[0]);doc['selected']=index
        edges={}
        conv=np.array([1,L,1,L*L,L,1])[:,None,None]
        for name,v,ang,Z in [('left_defining',0.,hi.u,hi.source),('left_independent',0.,ui,ai),('right',1.,cu,ca)]:
            e=np.zeros(6)
            for k in range(0,len(ang),256):
                aa=ang[k:k+256];W=body.evaluate(np.zeros(len(aa))+v,aa)/conv;e=np.maximum(e,abs(W-Z[:,k:k+len(aa)]).max(axis=(1,2)))
            edges[name]=e.tolist()
        doc['seams']=edges;emit('edges',edges)
        for i,spec in enumerate(op['held']):
            row,(x,u,F,N)=evaluate(body,model,spec,op,hard)
            row['object']=dump(f'complete-integrated-signed-cauchy-polar-annulus-{i}.npz',**d,**opts,widths=widths,axis_width=aw,scale=scale,
                axis_samples=samples,parent_control=coef,join=[body.left,body.right],collar_file=doc['levels'][-1]['object']['name'],
                collar_sha256=doc['levels'][-1]['object']['sha256'],material_x=x,material_u=u,material_six=F,normals=N)
            doc['held'].append(row);save();emit('held',row)
        doc['status']='complete';save()
    except BaseException as exc:
        doc.update(status='partial',error=repr(exc),trace=traceback.format_exc());save();raise


if __name__=='__main__':main()
