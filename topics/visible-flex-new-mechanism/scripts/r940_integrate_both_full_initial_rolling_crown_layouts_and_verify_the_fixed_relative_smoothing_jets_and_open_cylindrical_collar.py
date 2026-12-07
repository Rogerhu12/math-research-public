"""Export two complete upper-hemisphere rules and independently test seam and collar two-jets."""
import hashlib,json,sys,time
from pathlib import Path
import numpy as np
import r940_evaluate_the_relative_signed_distance_smoothing_of_the_complete_initial_rolling_sphere_in_orthonormal_physical_tangent_charts as geom
def write(out,name,**arr):
    p=out/name;np.savez_compressed(p,**arr);return dict(name=name,bytes=p.stat().st_size,sha256=hashlib.sha256(p.read_bytes()).hexdigest())
def true_area(M):
    s,w=geom.pieces.gauss_edges(geom.pieces.breaks(M.body,140),8)
    C,T,U,k,Q,b,m,W,a,mp,P,t,v,phi=M.frame(s)
    kn0=-k/(a*W**2)
    knv=(k*geom.dot(v,U)+mp/a*v[:,1])/(W*W)
    wall=w@b;canal=w@(geom.r*a*W*(phi-geom.r*(kn0*np.sin(phi)+knv*(1-np.cos(phi)))))
    roof=w@(a*T[:,2]*geom.S*(1+geom.r/geom.S)**2*np.arcsin(Q[:,0]/np.sqrt(geom.S**2-(Q[:,2]-geom.C0[2])**2)))
    return np.array([wall,canal,roof])
def main(out):
    t=time.perf_counter();records=[];files=[];audit=[]
    for j,(n,degree,order,pr) in enumerate([(12,2,2,128),(19,3,3,192)]):
        M=geom.Initial(pr);ar=true_area(M)
        print('CROWN_PROFILE',j,M.profile_check.tolist(),ar.tolist(),flush=True)
        l,first,last=M.marks()
        if j==0:
            files.append(write(out,'four-hard-material-coordinates-and-both-physical-marked-frames.npz',l=l,y=l*0,initial=first,terminal=last))
            h=np.linspace(0,M.cycle,224,endpoint=False)
            W=M.hard(h,h*0+.30)
            files.append(write(out,'literal-y030-full-hard-rim-and-open-collar.npz',l=h,y=h*0+.30,W=W,upper_open_width=np.array(.08)))
        parts=[]
        for k,(patch,(q,v,w)) in enumerate(M.layout(n,degree)):
            z=M.chart(patch,q,v,order=order,pull_area=w)
            if not all(np.isfinite(a).all() for a in z.values()):raise ArithmeticError(('nonfinite',patch))
            T=z['physical_W'][1:3];D=z['W'][1:3]
            e=float(np.max(abs(np.einsum('ina,jna->nij',T,T)-np.eye(2))))
            scale=np.linalg.norm(z['W'][3:],axis=2).max(axis=0)
            err=np.abs(np.einsum('ina,na->in',z['W'][3:],z['N'])+np.column_stack((z['II'][:,0,0],z['II'][:,0,1],z['II'][:,1,1])).T)
            projection=float(np.max(err/(1+scale[None,:])))
            assert e<3.e-14 and projection<2.e-10 and np.min(z['weight'])>0
            area=float(z['weight'].sum());area0=float(ar[k]);parts.append(area)
            member=write(out,f'complete-initial-crown-layout-{j}-{patch}.npz',q=q,v=v,parameter_weight=w,**z)
            files.append(member)
            print('CROWN_PATCH',j,patch,len(q),area,area0,projection,flush=True)
            audit.append(dict(layout=j,patch=patch,points=len(q),area=area,raw_area_independent=area0,
                min_support=float(z['support'].min()),physical_frame_error=e,radial_projection_error=projection,
                eigen_range=[float(np.linalg.eigvalsh(z['physical_II']).min()),float(np.linalg.eigvalsh(z['physical_II']).max())]))
        records.append(dict(rule=[n,degree,order,pr],areas=parts,total=sum(parts),analytic_raw_integrals=ar.tolist(),profile_errors=M.profile_check.tolist(),position_velocity_acceleration_errors=M.profile_derivative_check.tolist(),speed_error=M.speed_error))
    # Test the two exact transitions from both analytic source charts, at identical material feet.
    h=np.array([.471,2.033,8.171,14.771,21.345,29.321])
    F=M.frame(h);Q=F[4];b=F[5];ls=[];comparisons=[]
    for edge,A,B in [('wall-canal',('wall',h,b),('canal',h,np.zeros(len(h)))),
                     ('canal-roof',('canal',h,np.ones(len(h))),('roof',Q[:,0],Q[:,2]))]:
        for ord in [2,4,6]:
            a=M.chart(*A,order=ord);c=M.chart(*B,order=ord)
            err={key:float(np.max(abs(a[key]-c[key]))) for key in ['N','W','physical_II','physical_W']}
            comparisons.append(dict(edge=edge,order=ord,errors=err));ls.append(a['physical_II'])
            files.append(write(out,f'fixed-epsilon-{edge}-order-{ord}.npz',l=h,first_W=a['physical_W'],second_W=c['physical_W'],N=a['N'],second_N=c['N']))
            print('CROWN_SEAM',edge,ord,err,flush=True)
    rec=dict(layouts=records,fields=audit,interfaces=comparisons,files=files,four_mark_l=l.tolist(),native_initial=first.tolist(),terminal=last.tolist(),
             model_epsilon=geom.eps,seconds=time.perf_counter()-t,
             scope='Finite rules for the same fixed relative smoothing, both complete upper domains. The independent raw area pieces use separate Green and normal-angle integrals. No common metric fit.')
    (out/'summary.json').write_text(json.dumps(rec,indent=2)+'\n')
    print('CROWN_REFERENCE_RETURN',json.dumps(rec),flush=True)
if __name__=='__main__':main(Path(sys.argv[3]))
