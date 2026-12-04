"""Build complete spatial and material fields for the first new polar donor on a clock with registered sign intervals."""
import hashlib,json,sys,time,traceback
from pathlib import Path
import numpy as np
from scipy.spatial import cKDTree
import r938_require_the_complete_positive_gauss_intervals_to_share_their_physical_angular_branch_before_building_the_larger_polar_annulus as schedule
import r938_solve_the_two_polar_radius_moments_in_exact_arithmetic_and_bound_both_entire_meridian_second_forms as exact
import r938_build_the_full_positive_radius_world_at_both_new_meridians_using_transverse_curvature_at_constant_physical_height as shell
import r938_construct_one_complete_positive_radius_height_graph_between_the_true_nonround_polar_disk_and_larger_shoulder as g
import r938_change_the_whole_larger_waist_height_graph_and_its_two_material_coordinates_under_true_principal_curvature_and_normal_support as forms

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());src=Path(sys.argv[2]);out=Path(sys.argv[3]);o=cfg['operator']
    start=time.perf_counter_ns();doc=dict(status='entered',worlds=[])
    def save():
        doc['inner_ns']=time.perf_counter_ns()-start;f=out/'pending.json';f.write_text(json.dumps(doc,allow_nan=False)+'\n');f.replace(out/'summary.json')
    def emit(name,r):print('ACTUAL_NEW_POLAR_TRANSVERSE',name,json.dumps(r,allow_nan=False),flush=True)
    def get(rec):
        f=src/rec['name'];assert hashlib.sha256(f.read_bytes()).hexdigest()==rec['sha256']
        with np.load(f) as data:return {k:data[k] for k in data.files}
    def npz(name,**v):
        f=out/name;np.savez_compressed(f,**v);return dict(name=name,bytes=f.stat().st_size,sha256=hashlib.sha256(f.read_bytes()).hexdigest())
    try:
        save();inp=get(o['objects'][0]);prev=get(o['radius_object'])
        assert np.array_equal(inp['parameters'],prev['parameters']) and np.array_equal(inp['controls'],prev['heading_controls'])
        C,w,history,status=schedule.choose(inp,prev,o);doc['sign_classes']=history;doc['selection']=status
        p,v,K,ell=C.data(w);d=dict(parameters=inp['parameters'],hard_left=inp['hard_left'],hard_right=inp['hard_right'],
              heading_knots=inp['knots'],heading_controls=inp['controls'],radius_knots=C.knots,weights=w)
        doc['radius']=npz('complete-polar-donor-both-mirror-and-common-radius-definition.npz',**d,x=C.x,P=p,v=v,K=K,ell=ell,n=C.turn)
        doc['exact_moments']=exact.certify(inp,C,w,o);save();emit('metric',dict(selection=status,exact=doc['exact_moments'],radius=doc['radius']))
        M=shell.Model(d);b,q,h,H,L=d['parameters'];S=b/h;cut=h*q
        with np.load(src/o['restart']) as old:
            u0,A,ui,ai=old['u'],old['native_six_physical_jets'],old['registered_u'],old['registered_six_physical_jets']
        capu=np.arange(o['cap_angles'])*2*np.pi/o['cap_angles'];ca=g.cap_six(S,h,H,cut,capu)
        left=g.Edge(u0,A);right=g.Edge(capu,ca)
        pts=[];norm=[]
        for k in o['cloud_stations']:
            with np.load(src/f'larger-shoulder-16384-station-{k:03}.npz') as old:
                pts.append(old['frame'][0,::o['cloud_stride']]);norm.append(-old['frame'][3,::o['cloud_stride']])
        rad,u=np.meshgrid(cut*np.linspace(.028,1,15),2*np.pi*(np.arange(183)+.271)/183,indexing='ij')
        cap=g.cap_six(S,h,H,rad.ravel(),u.ravel());N=np.cross(cap[2],cap[1]);N/=np.linalg.norm(N,axis=1)[:,None]
        hard=(np.vstack([*pts,cap[0],[[0,0,H]]]),np.vstack([*norm,N,[[0,0,1.]]]))
        def balls(X,N):
            xx=np.vstack((X,hard[0]));nn=np.vstack((N,hard[1]));xy=np.array([1,1,-1]);xx=np.vstack((xx,xx*xy));nn=np.vstack((nn,nn*xy))
            R=np.linalg.norm(xx,axis=1).max();ans=[]
            for r in (.344,float(R/5)):
                tree=cKDTree(xx)
                for s in (-1,1):
                    e,ids=tree.query(xx+s*r*nn,k=9);ch=np.linalg.norm(xx[ids]-xx[:,None],axis=2)
                    e=np.where(ch>2e-6,r-e,-np.inf);i,j=np.unravel_index(e.argmax(),e.shape)
                    ans.append(dict(radius=r,sign=s,penetration=float(e[i,j]),chord=float(ch[i,j]),pair=[int(i),int(ids[i,j])]))
            return ans
        def read(body,spec,keep=False):
            nr,nu,off=spec;x=np.unique(np.r_[np.linspace(0,1,nr),M.rk]);u=np.unique(np.r_[np.arange(4)*np.pi/2,2*np.pi*(np.arange(nu)+off)/nu]);rec=[];allw=[];allz=[];XX=[];NN=[]
            for i in range(0,len(x),5):
                rr,tt=np.meshgrid(x[i:i+5],u,indexing='ij');rr,tt=rr.ravel(),tt.ravel();d1=g.Jet(rr,1.,0.);d2=g.Jet(tt,0.,1.)
                W=body.radial_graph(d1,d2);N,area,k,_=forms.eigensystem(W)
                if not np.isfinite(k).all():raise ArithmeticError('Nonfinite full physical graph')
                jj=np.unravel_index(abs(k).argmax(),k.shape);orm=np.linalg.norm(W[0],axis=1);f=dict(k=float(abs(k[jj])),site=[float(rr[jj[0]]),float(tt[jj[0]])],
                     radius=float(orm.max()),height_support=float(np.einsum('ni,ni->n',W[0],N).min()))
                y,phi=body.material_chart(d1,d2);det=y.a[1]*phi.a[2]-y.a[2]*phi.a[1]
                f.update(jacobian=float(det.min()),angular=float(phi.a[2].min()),material_range=[float(y.a[0].min()),float(y.a[0].max())])
                if y.a[0].min()>=-1e-9 and y.a[0].max()<=1+1e-9:
                    ty=np.clip(y.a[0],0.,1.);Q=body.radial_graph(g.Jet(ty,1.,0.),g.Jet(phi.a[0],0.,1.))
                    Z=forms.pull(Q,y.a,phi.a)
                    P=M.p(rr)[0];t=Z[1]/L;a=Z[2]/P[:,None]
                    gram=np.stack((np.stack(((t*t).sum(1),(t*a).sum(1)),axis=-1),np.stack(((t*a).sum(1),(a*a).sum(1)),axis=-1)),axis=1)
                    ev=np.linalg.eigvalsh(gram);ex=np.abs(ev-1);j0=np.unravel_index(ex.argmax(),ev.shape)
                    f.update(metric=float(ex[j0]),metric_site=[float(rr[j0[0]]),float(tt[j0[0]])],eigen=[float(ev.min()),float(ev.max())])
                    if keep:allz.append(Z)
                if keep:allw.append(W)
                XX.append(W[0]);NN.append(N);rec.append(f)
            ky=max(rec,key=lambda q:q['k']);success=all('metric' in f for f in rec)
            out0=dict(curvature=ky['k'],site=ky['site'],max_world_radius=max(q['radius'] for q in rec),minimum_support=min(q['height_support'] for q in rec),
                label_jacobian=min(q['jacobian'] for q in rec),azimuth_u=min(q['angular'] for q in rec),material_range=[min(q['material_range'][0] for q in rec),max(q['material_range'][1] for q in rec)],
                world_balls=balls(np.vstack(XX),np.vstack(NN)),radii=len(x),angles=len(u))
            if success:
                worst=max(rec,key=lambda v:v['metric']);out0.update(metric=worst['metric'],metric_site=worst['metric_site'],eigen=[min(q['eigen'][0] for q in rec),max(q['eigen'][1] for q in rec)])
            if keep:return out0,(x,u,np.concatenate(allw,axis=1),np.concatenate(allz,axis=1) if success else np.empty((0,)),np.vstack(NN))
            return out0,None
        def registered(body,x,u):
            y,f=body.material_chart(g.Jet(x,1.,0.),g.Jet(u,0.,1.))
            Z=body.radial_graph(g.Jet(np.clip(y.a[0],0.,1.),1.,0.),g.Jet(f.a[0],0.,1.))
            return forms.pull(Z,y.a,f.a)/np.array([1,L,1,L*L,L,1])[:,None,None]
        pool=[]
        for i,(width,aw,scale) in enumerate(o['worlds']):
            body=shell.World(M,left,right,width,aw,scale,o['axis_samples'])
            row=dict(index=i,parameters=[width,aw,scale],world_end_residual=[s.end for s in body.axes],material_end_residual=[s.end for s in body.labels]);doc['worlds'].append(row)
            rep,_=read(body,o['work_world']);row['work']=rep
            edge={}
            for name,x,u,F in [('left',0.,u0,A),('independent_left',0.,ui,ai),('right',1.,capu,ca)]:
                z=registered(body,np.full(len(u),x),u);edge[name]=np.max(abs(z-F),axis=(1,2)).tolist()
            row['six_edges']=edge;ax=[]
            for j in range(2):
                xx=np.unique(np.r_[np.linspace(0,1,201),M.rk]);u=np.zeros(len(xx))+j*np.pi/2
                z=registered(body,xx,u);X,T,N,k=M.arc(j,xx)
                ww=np.zeros((len(xx),3));ww[:,j]=N[:,0];ww[:,2]=N[:,1];P=M.p(xx)[0];ell=-np.einsum('ni,ni->n',z[5],ww)/P**2
                tangent=np.zeros_like(ww);tangent[:,j]=T[:,0];tangent[:,2]=T[:,1];v=M.p(xx)[1]
                target=-P[:,None]*v[:,None]*tangent-P[:,None]**2*M.ell(j,xx)[:,None]*ww
                expected=np.zeros_like(ww);expected[:,j]=X[:,0];expected[:,2]=X[:,1]
                ax.append(dict(X=float(np.max(abs(z[0]-expected))),material_speed=float(abs(np.linalg.norm(z[2],axis=1)/P-1).max()),
                     Xuu=float(abs(z[5]-target).max()),ell=float(abs(ell-M.ell(j,xx)).max())))
            row['axis_errors']=ax;save();emit('world',row)
            score=rep.get('metric',1e5)+.28*rep['curvature']+20*max(0,-rep['label_jacobian'])
            pool.append((score,i,body))
        _,i,body=min(pool,key=lambda v:v[0]);doc['selected']=dict(index=i,checks=[])
        for j,spec in enumerate(o['held_world']):
            row,data=read(body,spec,True);x,u,F,Y,N=data
            row['object']=npz(f'first-complete-transverse-polar-world-{j}.npz',**d,x=x,u=u,world_six=F,registered_six=Y,normals=N,widths=body.widths,
                axis_width=o['worlds'][i][1],scale=o['worlds'][i][2],axis_samples=o['axis_samples'],native_reconstruction=cfg['native_archive']['sha256'])
            doc['selected']['checks'].append(row);save();emit('held',row)
        doc['status']='complete';save()
    except BaseException as exc:doc.update(status='partial',error=repr(exc),trace=traceback.format_exc());save();raise
if __name__=='__main__':main()
