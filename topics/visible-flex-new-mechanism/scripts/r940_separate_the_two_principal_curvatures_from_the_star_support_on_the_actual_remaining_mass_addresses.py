"""Separate geometric obstructions on saved boxes and recover a directed lower radius for each side."""
import json,sys
from pathlib import Path
import numpy as np
from flint import ctx
from numba import njit
from numpy.polynomial.chebyshev import chebval2d
import r940_use_the_chebyshev_interpolation_norm_and_sparse_focal_addresses_on_the_genuine_spherical_mass_level as base
import r940_validate_both_steiner_moments_over_the_continuous_positive_mass_root_of_the_192_step_sphere as moments
stage,sample,mass=base.stage,base.sample,base.mass

@njit
def inspect(xx,tt,vv,ids,bounds,ac,dt,bc,db,h):
    maxima=np.zeros(3);actual=np.zeros(3);arg=np.zeros(3,dtype=np.int64)
    for i in range(len(ids)):
        x=np.empty((6,2));center=np.empty((6,2))
        for k in range(6):
            lo=1e9;hi=-1e9
            for iv in ids[i]:
                a=xx[iv,k];b=tt[iv,k];c=vv[iv,k]
                z=a+ac*b+bc*c;w=dt*abs(b)+db*abs(c)
                lo=min(lo,z-w);hi=max(hi,z+w)
            er=9*h*h*bounds[k]+2.1e-9
            x[k,0]=lo-er;x[k,1]=hi+er
            iv=ids[i,0];center[k,:]=xx[iv,k]+ac*tt[iv,k]+bc*vv[iv,k]
        result=stage.signed_curv(x)
        point=stage.signed_curv(center)
        for k in range(3):
            maxima[k]=max(maxima[k],result[k])
            if point[k]>actual[k]:
                actual[k]=point[k];arg[k]=i
    return maxima,actual,arg

def parents(rows,n):
    N=int(rows[0,2]);q=N//n;assert q*n==N
    # Turn every horizontal run into one or more coarse horizontal runs, including any wrapped line.
    spans=[]
    for _,ii,nn,begin,count in rows:
        assert nn==N
        end=begin+count
        while begin<end:
            line=begin//(2*N);stop=min(end,(line+1)*(2*N))
            first=(line//q)*(2*n)+(begin%(2*N))//q
            last=(line//q)*(2*n)+((stop-1)%(2*N))//q
            spans.append(np.arange(first,last+1));begin=stop
    return np.unique(np.concatenate(spans))

def main():
    cfg=json.loads(Path(sys.argv[1]).read_text());root=Path(sys.argv[2]);out=Path(sys.argv[3]);out.mkdir(exist_ok=True,parents=True);ctx.prec=160
    get=lambda s:np.load(next(root.rglob(s)))
    job=get('lebesgue-controlled-continuous-normal-interval-on-the-genuine-mass-root.npz')
    rows=job['open_angular_runs'];pars=job['parameters'];R=float(job['radius'])
    src=get('complete-three-integral-contact-corrected-spherical-motion.npz')
    inp=mass.build_samples(get('analytic-reciprocal-sphere-6-0.npz')['axes'],np.vstack((src['coeff'],src['donor'])))
    model=get('area-and-total-mean-polynomials-on-the-whole-positive-mass-corridor.npz')
    old=get('global-two-moment-inverse-and-regular-parallel-boxes.npz');delta=float(old['delta'])
    ref=base.init_ref(model);stations=get('recentered-stokes-mass-levels-and-independent-orientation-crosschecks.npz')['stations']
    refnum=np.array([float(x.mid()) for x in ref]);tiny=mass.WorldGrid.axes(None,192,False,False)
    V=inp[:,:,-1];mv=mass.bounds(mass.grid(V,tiny),96)
    summary=[];checks=[];geometry=[];independent=[];last=[]
    for j in np.unique(rows[:,0]):
        j=int(j);sub=rows[rows[:,0]==j];ii=np.unique(sub[:,1]);X=inp[:,:,j];T=inp[:,:,j+1]-X
        mx,mt=[mass.bounds(mass.grid(v,tiny),96) for v in (X,T)]
        ps,em=base.recalibrate(model,j);c0,B=model['scalar_axis'+str(j)];P=[stage.LocalMoments(a,em) for a in ps]
        st=stations[stations[:,0]==j];ss=st[len(st)//2]
        nz=cfg['quadrature'];fields=[moments.fields(v,nz) for v in (X,T,V)]
        ar=moments.integrate(*fields,np.array([ss[1]]),np.array([ss[2]]),moments.fejer(nz))[0,0]
        pol=np.array([chebval2d(2*ss[1]-1,(ss[2]-c0)/B,x) for x in ps])
        print('INDEPENDENT SPHERICAL AREA AND MEAN / POLYNOMIAL',j,ar,pol,em,'REF',refnum,flush=True)
        independent.append([j,*ar,*pol,em])
        best=np.full((len(pars),3),R);s0=np.full((len(pars),3),R);nleft=ii
        for n in cfg['levels']:
            if len(nleft)==0:break
            I=mass.WorldGrid.axes(None,2*n,False,False)
            ls=[parents(sub[sub[:,1]==i],n) for i in nleft];allc=np.unique(np.concatenate(ls))
            a=allc//(2*n);b=allc%(2*n)
            cc=np.stack([(a+k)*2*n+(b+l)%(2*n) for k in (0,1) for l in (0,1)],axis=1)
            verts,iv=np.unique(cc.ravel(),return_inverse=True);iv=iv.reshape(-1,4)
            xx,tt,vv=[sample.sparse_grid(I,verts,v,n) for v in (X,T,V)]
            nexts=[];store=[]
            for i,codes in zip(nleft,ls):
                _,_,ac,dt,bc,db,L,H,E=pars[i]
                assert abs((bc-c0)/B)+db/B<1.0000001
                smax=float((ref[1]/mass.dy(E)).sqrt().upper())+2e-8
                idx=iv[np.searchsorted(allc,codes)]
                ub,pt,arg=inspect(xx,tt,vv,idx,mx+(abs(ac)+dt)*mt+(abs(bc)+db)*mv,ac,dt,bc,db,np.pi/n)
                signed=np.array([L,-H,L])+1/np.maximum(ub,1e-12)-2e-8
                rads=R+smax*np.minimum(0,signed)-2e-9
                if n==cfg['levels'][0]:best[i]=rads
                else:best[i]=np.maximum(best[i],rads)
                A,M=[chebval2d(2*ac-1,(bc-c0)/B,x) for x in ps]
                S=np.sqrt(refnum[1]/(M*M-4*np.pi*A));D=delta+(refnum[0]-S*M)/(4*np.pi)
                rb=S/np.maximum(pt,1e-12)+np.array([D,-D,D])
                s0[i]=rb;geom=[j,i,n,ac,dt,bc,db,L,H,(D-R)/S,(D+R)/S,S,D,*ub,*pt,*best[i],*rb,*codes[arg]]
                geometry.append(geom);store.append(geom)
                if np.min(signed)<0:nexts.append(i)
                if n==cfg['levels'][-1] or np.min(signed)>=0:last.append([j,i,n,*best[i],*rb])
            vals=np.array(store);ix=np.argmin(vals[:,19:22],axis=0)
            for k,v in enumerate(ix):
                print('SEPARATED RADIUS WORST',j,n,k,vals[v].tolist(),flush=True)
            print('SIGNED BOX COUNT',j,n,np.sum(vals[:,19:22]<R-1e-7,axis=0),len(nexts),flush=True)
            summary.append([j,n,len(nleft),len(nexts),*np.min(vals[:,19:22],axis=0)])
            nleft=np.array(nexts,dtype=int)
            np.savez_compressed(out/'separate-star-and-focal-bounds-over-the-remaining-mass-root-addresses.npz',records=geometry,summary=summary,independent_integrals=independent,completed=last,radius=R)
    print('COMPLETE REFINED LOWER ON BOTH SIDES AND THE STAR',np.min(np.array(last)[:,3:6],axis=0),'at sampled centers',np.min(np.array(last)[:,6:9],axis=0),len(last),flush=True)
if __name__=='__main__':main()
