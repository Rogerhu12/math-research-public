"""Measure the newly integrated entire annuli, their original material metric and their physical tubes."""
import hashlib,json,sys,time,traceback
from pathlib import Path
import numpy as np
from scipy.spatial import cKDTree
import r938_vary_the_complete_signed_polar_world_and_both_registered_material_coordinates_at_the_lower_bending_peak as joint
import r938_continue_the_full_negative_cauchy_collar_of_the_signed_polar_metric_and_attach_one_integrated_spatial_field_to_the_whole_annulus as develop


import r938_follow_the_flat_normal_rulings_from_the_saved_signed_cauchy_rim_and_restore_an_angularly_regular_full_polar_annulus as flat

import r938_continue_the_full_larger_negative_shoulder_to_half_arclength_and_replace_the_retired_flat_polar_reference as enlarged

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
        np.linspace(body.left,body.right,31),body.left+body.cwidth*np.array([.011,.113,.211,.377,.557,.789,.943,1.]),
        body.right-body.rwidth*np.array([.011,.113,.211,.377,.557,.789,.943,1.]),np.array(op['hot_radial'])*zoom])
    hot=np.array(op['hot_angle'])*zoom
    u=np.unique(np.r_[2*np.pi*(np.arange(na)+shift)/na,joint.orbit_angles(np.r_[hot,np.pi/2-hot,0.,np.pi/2])])
    rec=[];fields=[];norm=[];kblocks=[];gblocks=[]
    for a in range(0,len(x),3):
        r,t=np.meshgrid(x[a:a+3],u,indexing='ij');r,t=r.ravel(),t.ravel()
        W=body.evaluate(r,t);N,ar,k,_=joint.forms.eigensystem(W)
        P=model.p(r)[0];D=np.stack((W[1]/model.L,W[2]/P[:,None]),axis=1)
        G=np.linalg.eigvalsh(D@D.transpose(0,2,1));e=np.max(abs(G-1),axis=1);ki=abs(k).max(axis=1)
        h2=np.einsum('ij,ij->i',N[:,:2],N[:,:2]);support=np.einsum('ij,ij->i',W[0,:,:2],N[:,:2])-.36*h2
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
        center_support=min(z['center_support'] for z in rec),ordered=balls(W[0],N,hard,.36),dimensions=[len(x),len(u)],regions={})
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
    def emit(key,x):print('HALF_ARCLENGTH_POLAR_WORLD',key,json.dumps(x,allow_nan=False),flush=True)
    try:
        save();o=op['parent_world'];f=src/o['name'];assert hashlib.sha256(f.read_bytes()).hexdigest()==o['sha256']
        with np.load(f) as z:
            d={k:z[k] for k in ['parameters','hard_left','hard_right','heading_knots','heading_controls','radius_knots','weights']}
            coef=z['parent_control'];widths=z['widths'];aw=float(z['axis_width']);scale=float(z['scale']);samples=int(z['axis_samples'])
            opts={k:z[k].tolist() for k in ['shape_knots','label_knots','angle_widths','modes']}
            xx0,uu0=z['material_x'],z['material_u']
            idx=np.where(xx0>.145)[0][::max(1,len(xx0)//14)]
            iu=np.array([5,7,23,83]);ix,iz=np.meshgrid(idx,iu,indexing='ij')
            tx=xx0[ix.ravel()];tu=uu0[iz.ravel()];W0=z['material_six'][:,(ix*len(uu0)+iz).ravel(),:]
        with np.load(src/op['restart']) as z:
            native=z['u'];rho=z['rho'];A=z['native_six_physical_jets'];ui=z['registered_u'];ai=z['registered_six_physical_jets']
        b,q,h,H,L=d['parameters'][:5];cu=np.arange(op['cap_angles'])*2*np.pi/op['cap_angles'];ca=joint.geom.cap_six(b/h,h,H,h*q,cu)
        model=joint.shell.Model(d);base=joint.FixedWorld(model,joint.geom.Edge(native,A),joint.geom.Edge(cu,ca),widths,aw,scale,samples)
        old=joint.JointWorld(base,model,opts);err=float(abs(old.material(tx,tu,coef)[0]-W0).max());assert err<2e-7,err
        hard=joint.assemble_cloud(src,op,d);doc['parent']=dict(definition=o,max_six_error=err,stations=len(tx));save()
        # The old flat problem and its two spread allowances are independent of the new numerical field.
        cert=[]
        for source,pair in zip(op['native_collars'],op['reversal_indices']):
            fp=src/source['name'];assert hashlib.sha256(fp.read_bytes()).hexdigest()==source['sha256']
            cert.append(enlarged.certify_old_reversal(fp,pair))
        doc['old_reversal']=cert;save();emit('old_reversal',cert)
        oldmodel=model
        model=enlarged.Radius(oldmodel,op['extension'],op['hyperbolic_q'],op['return_at'])
        xcheck=np.unique(np.r_[model.rk,np.linspace(0,1,6145)])
        pcheck,vcheck,mcheck=model.p(xcheck)
        assert min(pcheck)>0
        doc['reference']=dict(extension=op['extension'],hyperbolic_q=op['hyperbolic_q'],return_at=op['return_at'],
            seam=model.xh,P=[float(min(pcheck)),float(max(pcheck))],K=[float(min(mcheck/pcheck)),float(max(mcheck/pcheck))],
            right=np.asarray(model.p(1.)).tolist(),left=np.asarray(model.p(0.)).tolist())
        save();emit('reference',doc['reference'])
        low=None;fine=None
        for size,stations in op['resolutions']:
            stride=len(native)//size;assert stride*size==len(native)
            times=np.linspace(0,model.xh,stations)
            ck=develop.NativeCollar(model.hyp,native[::stride],rho[::stride],A[:,::stride],times,op)
            Y=ck.evaluate(np.full(size,ck.history[-1]),ck.u)
            record=dict(size=size,steps=ck.steps,reason=ck.stopped,extent=float(ck.history[-1]),stations=ck.readings,
                integral_position=float(abs(Y[0]-ck.state[:,2:5]).max()),
                integral_velocity=float(abs(Y[1]/model.L-ck.state[:,5:8]).max()))
            record['object']=dump(f'complete-native-half-arclength-shoulder-{size}.npz',x=ck.history,u=ck.u,rho=ck.rho,
                initial_six=ck.source,acceleration=ck.acc,terminal_14=ck.state,L=model.L,p0=oldmodel.p0,v0=oldmodel.v0,
                q=op['hyperbolic_q'],source_sha256=op['restart_sha256'])
            doc['levels'].append(record);save()
            emit('native',dict(size=size,steps=ck.steps,x=ck.history[-1],object=record['object'],last=ck.readings[-1],positions=record['integral_position'],velocities=record['integral_velocity']))
            if low is None:low=ck
            else:fine=ck
        assert abs(fine.history[-1]-model.xh)<1e-12 and abs(low.history[-1]-model.xh)<1e-12
        testx,testu=np.meshgrid(np.linspace(0,model.xh,35),(np.arange(443)+.381)*2*np.pi/443,indexing='ij')
        delta=np.max(abs(low.evaluate(testx.ravel(),testu.ravel())-fine.evaluate(testx.ravel(),testu.ravel())),axis=(1,2))
        conv0=np.array([1,L,1,L*L,L,1])
        doc['cross_level_six']=(delta/conv0).tolist()
        del low
        # These checks involve the newly added physical collar and the selected cap in their actual common pose.
        us=np.unique(np.r_[fine.u,np.arange(4)*np.pi/2])
        endX=fine.evaluate(np.full(len(us),model.xh),us)[0];capX=joint.geom.cap_six(b/h,h,H,h*q,us)[0]
        chords=np.linalg.norm(capX-endX,axis=1);ix=int(chords.argmax())
        doc['endpoint_chord']=dict(u=float(us[ix]),chord=float(chords[ix]),available=L-op['extension'],excess=float(chords[ix]-(L-op['extension'])))
        cr,cu2=np.meshgrid(np.linspace(0,model.xh,23),(np.arange(317)+.147)*2*np.pi/317,indexing='ij')
        hard6=fine.evaluate(cr.ravel(),cu2.ravel());normal=np.cross(hard6[2],hard6[1]);normal/=np.linalg.norm(normal,axis=1)[:,None]
        hard=(np.vstack((hard[0],hard6[0])),np.vstack((hard[1],normal)))
        save();emit('registered',dict(cross=doc['cross_level_six'],chord=doc['endpoint_chord']))
        variants=[]
        for i,(right,gamma) in enumerate(op['closures']):
            body=enlarged.Whole(fine,model,old,coef,right,gamma,op['spectrum'])
            rep,_=evaluate(body,model,op['work'],op,hard);rep.update(index=i,join=[body.left,body.right],gamma=gamma)
            doc['worlds'].append(rep);save();emit('world',rep)
            cost=rep['gram']+.36*max(0.,.36*rep['curvature']-1)+8*max(0.,*(v['penetration'] for v in rep['ordered']))
            variants.append((cost,i,body))
        _,ind,body=min(variants,key=lambda z:z[0]);doc['selected']=ind
        edges={}
        conv=np.array([1,L,1,L*L,L,1])[:,None,None]
        for name,v,ang,Z in [('left_defining',0.,fine.u,fine.source),('left_independent',0.,ui,ai),('right',1.,cu,ca)]:
            e=np.zeros(6)
            for k in range(0,len(ang),256):
                aa=ang[k:k+256];W=body.evaluate(np.zeros(len(aa))+v,aa)/conv;e=np.maximum(e,abs(W-Z[:,k:k+len(aa)]).max(axis=(1,2)))
            edges[name]=e.tolist()
        doc['seams']=edges;emit('edges',edges)
        for i,spec in enumerate(op['held']):
            row,(x,u,F,N)=evaluate(body,model,spec,op,hard)
            row['object']=dump(f'complete-polar-annulus-with-half-arclength-native-shoulder-{i}.npz',**d,**opts,widths=widths,axis_width=aw,scale=scale,
                axis_samples=samples,parent_control=coef,join=[body.left,body.right],collar_file=doc['levels'][-1]['object']['name'],
                collar_sha256=doc['levels'][-1]['object']['sha256'],gamma=body.lo.rate[1]*model.p(body.left)[0]/model.L,spectrum=op['spectrum'],extension=op['extension'],hyperbolic_q=op['hyperbolic_q'],return_at=op['return_at'],p0=oldmodel.p0,v0=oldmodel.v0,previous_definition_sha256=o['sha256'],material_x=x,material_u=u,material_six=F,normals=N)
            doc['held'].append(row);save();emit('held',row)
        doc['status']='complete';save()
    except BaseException as exc:
        doc.update(status='partial',error=repr(exc),trace=traceback.format_exc());save();raise


if __name__=='__main__':main()
