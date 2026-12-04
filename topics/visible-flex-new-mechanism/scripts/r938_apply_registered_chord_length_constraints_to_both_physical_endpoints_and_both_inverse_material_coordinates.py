"""Nonlocal actual-position and material variations for the two labelled ends of a chord."""
import numpy as np
import r938_vary_the_two_forward_material_labels_and_localized_cartesian_bends_of_the_full_half_shoulder_annulus_together as five
import r938_measure_nonlocal_material_stretch_by_separating_the_ends_of_true_spatial_chords_on_the_full_fixed_polar_annulus as distances


class Pairs:
    def __init__(self,grid,settings):
        self.grid=grid;self.tables=distances.Radial(grid.world.reference);self.settings=settings
        rad=np.unique(grid.s);ang=np.unique(grid.ph);nr,nu=len(rad),len(ang)
        i,j=np.meshgrid(np.arange(0,nr,settings['radial_stride']),np.arange(0,nu,settings['azimuth_stride']),indexing='ij')
        i,j=i.ravel(),j.ravel();begin=i*nu+j
        one=[];two=[]
        for delta in settings['radial_offsets']:
            k=np.minimum(nr-1,np.searchsorted(rad,np.minimum(1.,rad[i]+delta)))
            for shift in settings['angular_offsets']:
                angle=(ang[j]+shift)%(2*np.pi);v=np.searchsorted(ang,angle)%nu;u=(v-1)%nu
                left=abs((angle-ang[u]+np.pi)%(2*np.pi)-np.pi)<abs((angle-ang[v]+np.pi)%(2*np.pi)-np.pi)
                end=k*nu+np.where(left,u,v)
                accept=(rad[i]>.02)&(rad[k]<.996)&(begin!=end)
                one.append(begin[accept]);two.append(end[accept])
        self.i=np.concatenate(one);self.j=np.concatenate(two)

    def evaluate(self,y,cache):
        R=self.tables;w=self.grid.world
        q,a=w.labels(self.grid.s,self.grid.ph,y)
        Q,U=q[0],a[0];i,j=self.i,self.j
        lo=np.minimum(Q[i],Q[j]);hi=np.maximum(Q[i],Q[j]);dt=Q[j]-Q[i]
        du=(U[j]-U[i]+np.pi)%(2*np.pi)-np.pi
        length=R.length
        x=cache[0][0]
        chord=np.linalg.norm(x[j]-x[i],axis=1)
        d=abs(dt)*length
        k,u=R.cells(lo-.012,hi+.012);roof=R.roof[k,u]
        upper=np.hypot(length*dt,roof*du)
        grad_hi=np.stack((-length**2*dt, -roof**2*du,length**2*dt,roof**2*du),axis=1)/np.maximum(upper[:,None],1e-13)
        g=length*np.sign(dt);zeros=np.zeros(len(dt))
        grad_lo=np.stack((-g,zeros,g,zeros),axis=1)
        for width in self.settings['widths']:
            left=np.maximum(0.,lo-width);right=np.minimum(1.,hi+width)
            k,u=R.cells(left,right);floor=R.floor[k,u]
            inner=np.hypot(length*dt,floor*du)
            e0=length*(Q[i]+Q[j]-2*left)
            e1=length*(2*right-Q[i]-Q[j])
            cases=np.stack((inner,e0,e1),axis=1)
            pick=cases.argmin(axis=1);v=np.min(cases,axis=1)
            update=v>d
            samples=update&(pick==0)
            grad_lo[samples]=np.stack((-length**2*dt[samples],-floor[samples]**2*du[samples],
                       length**2*dt[samples],floor[samples]**2*du[samples]),axis=1)/inner[samples,None]
            for k,sg in ((1,1),(2,-1)):grad_lo[update&(pick==k)]=[sg*length,0.,sg*length,0.]
            d[update]=v[update]
        radius=self.settings['radius'];eps=self.settings['epsilon'];sl=np.sqrt(1-eps)
        t=np.minimum(np.pi/2,d*sl/(2*radius));required=2*radius*np.sin(t)
        grad_lo*=np.cos(t)[:,None]*sl
        grad_hi*=np.sqrt(1+eps);upper*=np.sqrt(1+eps)
        return [(required-chord,grad_lo,-1.),(chord-upper,-grad_hi,1.)]

    def chosen(self,vals):
        grid=self.grid;i=self.i
        x=grid.s[i];u=np.arccos(np.clip(abs(np.cos(grid.ph[i])),0.,1.))
        cells=(12*x).astype(int)*9+np.minimum(8,(9*u/(np.pi/2)).astype(int))
        order=np.argsort(-vals)
        return order[np.unique(cells[order],return_index=True)[1]]

    def rows(self,y,cache,blocks):
        grid=self.grid;w=grid.world
        result=[];x=cache[0][0]
        for value,der,sg in blocks:
            selected=self.chosen(value);i,j=self.i[selected],self.j[selected]
            ids=np.unique(np.r_[i,j])
            bx=w.fields(w.Bx,grid.s[ids],grid.ph[ids],all_six=False)[0]
            bu=w.fields(w.Bu,grid.s[ids],grid.ph[ids],all_six=False)[0]
            V=w.values(grid.s[ids],grid.ph[ids],columns=True,first_only=True)[0]
            ix=np.searchsorted(ids,i);jx=np.searchsorted(ids,j)
            dn=x[j]-x[i];direction=dn/np.maximum(np.linalg.norm(dn,axis=1)[:,None],1e-14)
            a,b,c,d=der[selected].T
            jac=np.concatenate((sg*np.einsum('ni,nik->nk',direction,V[jx]-V[ix]),
                a[:,None]*bx[ix]+c[:,None]*bx[jx],b[:,None]*bu[ix]+d[:,None]*bu[jx]),axis=1)
            unit=self.settings['unit']
            result.append((value[selected]/unit,jac/unit,0))
        return result


class Grid(five.Grid):
    def __init__(self,*args,comparison):
        super().__init__(*args)
        self.registered_pairs=Pairs(self,comparison)
    def read(self,y):
        report,cache=super().read(y)
        source=self.registered_pairs;blocks=source.evaluate(y,cache)
        report['chord_gaps']=[float(np.max(v[0])) for v in blocks]
        report['chord_labels']=[]
        q,a=self.world.labels(self.s,self.ph,y)
        for f,_,_ in blocks:
            k=np.argmax(f)
            report['chord_labels'].append([[float(q[0,j]),float(a[0,j])] for j in (source.i[k],source.j[k])])
        return report,cache
    def rows(self,y,cache):
        src=self.registered_pairs
        return super().rows(y,cache)+src.rows(y,cache,src.evaluate(y,cache))


def objective(report,weights,r,unit,scale):
    vals=[max(report['gram'],*(max(0,a/scale) for a in report['chord_gaps'])),max(0.,report['shape_excess']),
          max(0.,*(t[0]/unit for t in report['ordered_balls']),*(t[1] for t in report['ordered_balls'])),
          max(0.,-report['horizontal']/r,report['max_norm']/r-5)]
    return float(np.dot(weights,vals)+.08*report['gram_rms'])
