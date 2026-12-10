"""Continue from the selected angular-time cap in its actual disk chart, keeping the earlier movie fixed."""
from pathlib import Path
import json
import sys
import numpy as np
from scipy import sparse
from r940_continue_the_repaired_cap_at_a_true_angular_material_time_with_a_full_vertical_response_and_fixed_initial_metric import Parent,Sites
from r940_evaluate_the_actual_six_registered_position_derivatives_after_connecting_both_macro_cap_world_segments import hessian,disk_jets,normalized
from r940_correct_the_actual_extended_cap_in_both_finite_tangent_gram_cones_with_local_focal_loads_and_its_whole_area_response import Table,spatial,inverse_frame,report,solve,price
from r940_cover_the_entire_registered_material_disk_with_two_independent_physical_spline_fields_against_both_finite_gram_pencils import cardinal
from r940_install_the_actual_initial_third_waist_jet_on_every_phase_of_the_same_frozen_metric_cap_movie import TAU

class Input:
    def __init__(self,root,aux):
        self.P=Parent(root,aux);self.S=self.P.S;self.Z=self.P.c.Z
        spec=report(aux,'actual-selected-angular-material-time-extension.json')
        if spec['selected'] is None:raise ValueError('missing attained angular-time world')
        self.step=spec['physical'];self.end=spec['attained']
        self.C=np.array(self.step['control'])
        self.cc=self.P.c.chart_fraction*self.Z.coeff(self.P.end)
    def patch(self,y,u):return Patch(self,y,u)

class Patch:
    def __init__(self,I,y,u):
        self.I=I;self.orig=I.S.patch(y,u)
        z,B,g=I.Z.ch.fields(y,u);v=B@I.cc
        Y=y-2*np.einsum('ni,ni->n',z,v)-np.einsum('ni,ni->n',v,v)
        U=u+np.arctan2(z[:,0]*v[:,1]-z[:,1]*v[:,0],np.einsum('ni,ni->n',z,z+v))
        self.source=Sites(I.P,np.maximum(0.,Y),U,I.step['outer'])
        self.J=np.eye(2)+g@I.cc;self.h=hessian(I.Z.ch,y,z)@I.cc
        _,p,q,xx,xy,yy=disk_jets(self.orig.sites,I.S.world.d,slice(None))
        self.g=np.stack((p,q),axis=1);self.gg=np.stack((xx,xy,yy),axis=1)
    def at(self,t):
        I=self.I
        x,_=self.source.value(t-I.P.end,I.C,I.step['carry'])
        X,T,H=self.source.patch.Q.disk(x)
        hh=np.einsum('nai,nijk,nbj->nabk',self.J,H,self.J,optimize=True)+np.einsum('nabj,njk->nabk',self.h,T)
        return normalized(X,self.J@T,hh,self.g,self.gg)
    def pole(self,t):
        I=self.I;Z=I.Z;e=I.P.end;gap=I.P.gap;ep=self.source.patch.ep
        pt=Z.frame(e,*I.P.c.params,ep);old=Z.frame(e-gap,*I.P.c.params,ep)
        return (np.eye(2)+Z.ch.d0@I.cc)@(pt+I.step['carry']*(t-e)/gap*(pt-old))

def centers(I):
    peaks=I.step['independent']['hot']+I.step['extrema']+I.P.data['extrema']
    result=[]
    # Fixed final material map. Recover its inverse on old physical hot spots.
    for score,t,y,u in sorted(peaks,reverse=True):
        z0=np.sqrt(1-y)*np.array([np.cos(u),np.sin(u)]);z=z0.copy()
        for _ in range(24):
            Y=np.array([1-z@z]);U=np.array([np.arctan2(z[1],z[0])%TAU])
            _,B,_=I.Z.ch.fields(Y,U);z=z0-(B@I.cc)[0]
        Y=1-z@z;U=np.arctan2(z[1],z[0])%TAU
        if all(abs(Y-a)>.012 or abs(np.angle(np.exp(1j*(U-b))))>.1 for a,b in result):result.append((Y,U))
        if len(result)==7:break
    return result

class Mesh(Table):
    def __init__(self,I,sites,nt,start,end,location,hot):
        self.S0=start;self.S1=end;self.r=I.S.world.D/10
        n,m,shift=sites
        coord=np.array(hot)
        ys=np.unique(np.clip(np.r_[0.,(np.arange(n)+shift)/n,np.arange(3,512,11)/512,coord[:,0],1-5e-7],0.,1-4e-7))
        us=np.unique(np.r_[TAU*(np.arange(m)+shift/2)/m,coord[:,1]])
        y,u=np.meshgrid(ys,us,indexing='ij');self.shape=y.shape;self.y=y.ravel();self.u=u.ravel()
        self.q=np.linspace(0,1,nt);self.times=start+(end-start)*self.q
        B=[[] for t in self.times];D=[[] for _ in range(6)];left=[];weights=[]
        dy=np.gradient(ys);du=.5*((np.roll(us,-1)-us)%TAU+(us-np.roll(us,1))%TAU)
        area_grid=(dy[:,None]*du[None,:]).ravel()
        for j in range(0,len(self.y),110):
            sl=slice(j,j+110);P=I.patch(self.y[sl],self.u[sl]);Q=P.orig
            left.extend(Q.left)
            phi,ep=spatial(Q.sites,I.S,5)
            # Add true Cartesian quadratic jets of compact physical bumps at the old focal feet.
            x,dx,dy2,dxx,dxy,dyy=disk_jets(Q.sites,I.S.world.d,slice(None))
            ds=np.stack((dx,dy2),axis=1);ds2=np.stack((dxx,dxy,dyy),axis=1)
            extra=[]
            for center_y,center_u in location:
                z0=np.sqrt(1-center_y)*np.array([np.cos(center_u),np.sin(center_u)])
                radius=min(.043,.44*(np.sqrt(1-I.S.window[0])-np.linalg.norm(z0)))
                if radius<2e-4:continue
                v=x-z0;A=1/radius**2;r2=np.einsum('ni,ni->n',v,v)
                cut=np.maximum(0.,1-A*r2);gc=-8*A*cut[:,None]**3*v
                hc=48*A*A*cut[:,None,None]**2*v[:,:,None]*v[:,None,:]-8*A*cut[:,None,None]**3*np.eye(2)
                for mat in (np.array([[1.,0.],[0.,0.]]),np.array([[0.,1.],[1.,0.]]),np.array([[0.,0.],[0.,1.]])):
                    grad=v@mat;base=np.sum(grad*v,axis=1)/2
                    dg=cut[:,None]**4*grad+base[:,None]*gc
                    hh=cut[:,None,None]**4*mat+base[:,None,None]*hc+grad[:,:,None]*gc[:,None,:]+gc[:,:,None]*grad[:,None,:]
                    tang=np.einsum('ni,nki->nk',dg,ds);h2=ds@hh@ds.swapaxes(1,2)
                    second=np.stack((h2[:,0,0],h2[:,0,1],h2[:,1,1]),axis=1)+np.einsum('ni,nki->nk',dg,ds2)
                    extra.append(180.*np.column_stack((base*cut**4,tang,second)))
            if extra:phi=np.concatenate((phi,np.stack(extra,axis=-1)),axis=2)
            self.ep=np.pad(ep,((0,0),(0,len(extra))))
            for k in range(6):D[k].append(sparse.csr_matrix(phi[:,k]))
            weights.extend(area_grid[sl]*Q.sites.w[0]*Q.sites.w[1])
            for k,t in enumerate(self.times):B[k].extend(P.at(t))
        self.left=np.asarray(left);self.L=inverse_frame(self.left[:,1:3]);self.base=np.asarray(B)
        self.D=[sparse.vstack(v,format='csr') for v in D];self.n=self.D[0].shape[1]
        self.P0=inverse_frame(I.Z.frame(0.,*I.P.c.params,P.source.patch.ep))
        self.poles=np.array([P.pole(t) for t in self.times])
        weights=np.array(weights)*np.linalg.norm(np.cross(self.left[:,1],self.left[:,2]),axis=1)
        self.area_weight=weights/weights.sum()

def strengths(rows):
    return max(x['peak'] for x in rows),max(max(x['focal']) for x in rows)
def merit(rows):
    g,k=strengths(rows)
    debt=np.asarray([max(max(x['focal'])-.993,0.) for x in rows])
    return g+1.65*max(0.,k-.996)+.22*np.mean(debt)

def main(root,aux,out):
    out.mkdir(exist_ok=True);I=Input(root,aux);loc=centers(I)
    start=I.end;end=start+.009
    work=Mesh(I,(24,34,.37),8,start,end,loc,loc)
    C=work.zero();series=[C.copy()];rows,E,F,_=work.states(C,False);history=[]
    print('ACTUAL ANGULAR EXTENSION INITIAL ENVELOPE',strengths(rows),flush=True)
    trust=.0021
    for j in range(16):
        direction,why=solve(work,C,rows,E,F,trust)
        if direction is None:
            trust*=.65;continue
        best=None
        for k in range(8):
            coef=C+2.**(-k)*direction
            rr,ee,ff,_=work.states(coef,False)
            score=merit(rr)
            if score>=merit(rows)-2e-8:continue
            if best is None or score<best[0]:best=(score,k,coef,rr,ee,ff)
        if best is None:
            trust*=.7;continue
        _,k,C,rows,E,F=best;series.append(C.copy());history.append((j,k,*strengths(rows)))
        np.savez_compressed(out/('actual-world-extension-step-%02d.npz'%len(history)),C=C,centers=loc,start=start,end=end)
        trust=min(.004,trust*1.12)
        print('TRUE CLAMPED FORWARD PHYSICAL FIELD',history[-1],flush=True)
    fine=Mesh(I,(53,73,.647),25,start,end,loc,loc)
    candidates=[];best=None
    for j,c in enumerate(series):
        rr,ee,ff,aa=fine.states(c,True);last=-1;hot=[]
        for i,row in enumerate(rr):
            k=int(ff[i].argmax());hot.append([float(ff[i,k]),float(row['s']),float(fine.y[k]),float(fine.u[k])])
            if max(row['focal'])>=1 or min(row['support'])<=0 or max(z[0] for z in row['held_ordinary_and_opposite'])>=1.000003 or min(z[1] for z in row['held_ordinary_and_opposite'])<.999997:break
            last=i
        peak=max((x['peak'] for x in rr[:last+1]),default=None)
        candidates.append(dict(selection=j,last=last,peak=peak,hot=hot,rows=rr))
        if last>0 and (best is None or (last,-peak)>(best[0],-best[1])):
            best=(last,peak,j)
            np.savez_compressed(out/'selected-spacetime-world-extension.npz',C=c,centers=loc,start=start,field_end=end,
                selected_end=fine.times[last])
        print('INDEPENDENT ACTUAL PREFIX',j,last,peak,strengths(rr),flush=True)
    res=dict(original=start,field_end=end,history=history,selected=best,ending=None if best is None else fine.times[best[0]],candidates=candidates)
    (out/'registered-physical-extension-and-its-new-time-contacts.json').write_text(json.dumps(res))
    print('EXTENSION RETURN',json.dumps({k:res[k] for k in ('original','ending','selected','history')}),flush=True)
if __name__=='__main__':main(Path(sys.argv[1]),Path(sys.argv[2]),Path(sys.argv[3]))
