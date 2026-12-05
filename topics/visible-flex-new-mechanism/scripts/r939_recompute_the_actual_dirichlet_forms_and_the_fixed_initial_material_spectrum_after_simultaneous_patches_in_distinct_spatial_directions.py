"""Differentiate independent spatial patches, including the exact scalar area root."""
import numpy as np
from scipy.linalg import eigh
import r939_build_simultaneously_disjoint_scalar_spatial_repair_patches_at_the_actual_curvature_and_boundary_energy_hot_zones as patch
import r939_calibrate_each_actual_scalar_spatial_field_against_the_complete_annular_area_and_both_true_boundary_energy_orders as previous


class Frame:
    def __init__(self,F,m,j,definition,op):
        self.F,self.m,self.j,self.op=F,m,j,op;self.s=j/16
        self.band=np.array((self.s,4*self.s*(1-self.s)));self.r=op['r']
        self.b=patch.Patches(F,definition);self.w=m.w*np.sqrt(np.linalg.det(F['G']))
        self.white=np.linalg.inv(np.linalg.cholesky(previous.horiz.fitting.shifted_reference(m,j)))
        self.gauges=np.asarray([patch.gauges(*f) for f in zip(*definition[2:])])
        self.cal=None

    def area_gradient(self,n):
        return self.b.area_gradient({'N':n},self.w)/self.m.area0

    def normal(self,c):
        q=np.asarray(c).reshape(-1,6);n=self.F['N'].copy()
        for k,(ids,_,gr,hh) in enumerate(self.b.data):
            e=self.b.axes[k];g=np.einsum('nmc,m->nc',gr,q[k]);N=self.F['N'][ids]
            n[ids]+=(g@e)[:,None]*N-(N@e)[:,None]*g
        return n

    def calibration(self,v):
        self.cal=v;self.dn=self.normal(v)-self.F['N']

    def read(self,C,full=False,fixed=None,use_archive=False):
        F,m=self.F,self.m;c=self.band@C
        n=self.normal(c)
        def area(d):
            nn=n+d*self.dn;length=np.linalg.norm(nn,axis=1)
            return self.w@length/m.area0-1,self.w@((nn*self.dn).sum(axis=1)/length)/m.area0
        d=0. if fixed is None else fixed
        if fixed is None:
            for _ in range(16):
                gap,der=area(d)
                if der<=1e-9:raise ArithmeticError('The area root lost its positive branch')
                if abs(gap)<1e-13:break
                d-=gap/der
            if abs(area(d)[0])>4e-12:raise ArithmeticError('The area root did not close')
        q=c+d*self.cal
        bound=np.max((self.gauges*abs(q.reshape(-1,6))).sum(axis=1))
        if bound>=.9:raise ArithmeticError('Longitudinal speed budget exhausted')
        Y=self.b.read(q);den=np.sqrt(np.linalg.det(Y['G']))
        if np.max(abs(den-Y['area_factor']*np.sqrt(np.linalg.det(F['G']))))>1e-7 or Y['rate'].min()<1-bound-2e-10:
            raise ArithmeticError('Ambient rate or area Jacobian mismatched')
        mus,U=np.linalg.eigh(self.white@Y['G']@self.white.transpose(0,2,1));V=self.white.transpose(0,2,1)@U
        if use_archive and np.max(abs(q))<1e-10:
            up,lo,pot,stream,flux=(F[key] for key in ('upper','lower','primal','stream','flux'))
        else:
            A=(den[:,None,None]*Y['inv']).reshape(-1,m.nq,2,2).mean(axis=1)
            up,lo,pot,stream,flux,_=m.solve(A,F['hard_trace'])
        eigs=(eigh(lo,m.U0),eigh(m.L0,up));K=Y['K'];ab=np.max(abs(K),axis=1);gn=np.max(abs(np.log(mus)),axis=1)
        ii,kk=np.unravel_index(abs(K).argmax(),K.shape);im,km=np.unravel_index(abs(mus-1).argmax(),mus.shape)
        def spot(i):
            p=int(self.b.index[i])
            return dict(x=float(m.d['x'][i]),u=float((m.d['u'][i]-self.j*2*np.pi/64)%(2*np.pi)),z=float(Y['X'][i,2]),
                        patch=p,normal=Y['N'][i].tolist())
        rec=dict(step=self.j,area=float(self.w@Y['area_factor']/m.area0),energy=[float(x[0][-1]) for x in eigs],
            peak=float(ab[ii]),gram=float(abs(mus-1).max()),loggram=float(gn.max()),area_root=float(d),
            min_global_line_derivative=float(1-bound),actual_peak={**spot(ii),'signed':float(K[ii,kk])},
            material_extreme={**spot(im),'values':mus[im].tolist(),'reference_ray':V[im,:,km].tolist()})
        rows=[]
        if full:
            ag=self.area_gradient(Y['N']);av=float(ag@self.cal)
            if av<=1e-9:raise ArithmeticError('The eliminated area derivative vanished')
            red=lambda a:a-(a@self.cal/av)*ag
            gp=m.gradient(pot);gd=m.gradient(stream);gd[:,1]+=flux
            for side,(rates,rays) in enumerate(eigs):
                for lam,v in zip(rates[-3:],rays[:,-3:].T):
                    g=np.repeat((gd if side==0 else gp)@v,m.nq,axis=0);p=np.einsum('nij,nj->ni',Y['inv'],g)
                    Q=(m.w*den)[:,None,None]*((p*g).sum(axis=1)[:,None,None]*Y['inv']-2*p[:,:,None]*p[:,None,:])
                    gr=self.b.stress(Y,Q@Y['T'])
                    rows.append((0,float(lam-1),red(gr)*(-1 if side==0 else -lam)))
            bins=np.c_[np.floor(Y['X'][:,2]*48),np.floor((np.arctan2(Y['X'][:,1],Y['X'][:,0])+np.pi)*19/np.pi)]
            for kind,values in ((1,ab),(2,gn)):
                order=np.argsort(-values);ind=np.unique(bins[order],axis=0,return_index=True)[1]
                # Keep one real hot representative of each compact region as well as the unrestricted peaks.
                hot=[u[np.argmax(values[u])] for u,*_ in self.b.data if len(u)]
                for i in np.unique(np.r_[order[np.sort(ind)[:self.op['sites']]],np.array(hot,dtype=int)]):
                    p,e,fb,fg,hh=self.b.site(i)
                    for k in (0,1):
                        a=np.zeros(self.b.size)
                        if kind==1:
                            v=Y['V'][i,:,k];kap=K[i,k];v0=v@F['T'][i];v1=v@Y['T'][i]
                            if p>=0:
                                dn=(fg@e)[:,None]*F['N'][i]-(e@F['N'][i])*fg
                                dv=(v@F['II'][i]@v)*(fg@e)-(F['N'][i]@e)*np.einsum('i,mij,j->m',v0,hh,v0)
                                a[6*p:6*p+6]=(dv-kap*(dn@Y['N'][i]))/Y['area_factor'][i]-2*kap*(v1@e)*(fg@v0)
                            rows.append((1,float(self.r*abs(kap)-1),self.r*np.sign(kap)*red(a)))
                        else:
                            mu=mus[i,k];v=V[i,:,k]
                            if p>=0:a[6*p:6*p+6]=2*(v@Y['T'][i]@e)*(fg@(v@F['T'][i]))/mu
                            rows.append((2,float(abs(np.log(mu))),np.sign(np.log(mu))*red(a)))
        return rec,rows,Y,(up,lo,pot,stream,flux),q
