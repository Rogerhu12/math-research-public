"""Shape, area, and boundary responses for one constant-direction spatial change on all marked frames."""
import numpy as np
from scipy.linalg import eigh

import r939_evaluate_both_true_finite_principal_curvature_pencils_and_all_ordered_rolling_chords_of_one_spatial_scalar_field as cone
import r939_redistribute_each_vertical_line_of_the_whole_moving_surface_by_a_positive_speed_with_one_shared_upper_cap_translation as spatial
import r939_step_the_true_horizontal_sections_of_the_entire_spindle_motion_while_preserving_the_marked_caps_and_measuring_every_area_and_boundary_energy as horiz


class Frame:
    def __init__(self,F,m,j,e,op):
        self.F,self.m,self.j,self.e,self.op=F,m,j,e,op;self.s=j/16
        self.band=np.array((self.s,4*self.s*(1-self.s)))
        self.r=op['r']
        self.b=spatial.Basis(F['X'],op['z_grid'],op['x_centers'],op['y_centers'],op['wx'],op['wy'])
        self.w=m.w*np.sqrt(np.linalg.det(F['G']))
        self.old=cone.origin(F['X'],F['T'],F['N'],F['II'])
        self.white=np.linalg.inv(np.linalg.cholesky(horiz.fitting.shifted_reference(m,j)))
        self.cal=None

    def area_gradient(self,n):
        # n is the new unit normal, projected on the original affine unnormalized normal variations.
        F=self.F;e=self.e
        cov=self.w[:,None]*((n*F['N']).sum(axis=1)[:,None]*e-(F['N']@e)[:,None]*n)
        return self.b.pull_gradient(cov)[:-1]/self.m.area0

    def calibration(self,v):
        self.cal=v
        _,g,_=self.b.evaluate(v,0.)
        self.dn=(g@self.e)[:,None]*self.F['N']-(self.F['N']@self.e)[:,None]*g

    def read(self,C,full=False,fixed=None,use_archive=False):
        F,m,e=self.F,self.m,self.e
        c=self.band@C
        f,g,h=self.b.evaluate(c,0.)
        n=(1+g@e)[:,None]*F['N']-(F['N']@e)[:,None]*g
        def area(d):
            nn=n+d*self.dn;a=np.linalg.norm(nn,axis=1)
            return self.w@a/m.area0-1, self.w@np.einsum('ni,ni->n',nn/a[:,None],self.dn)/m.area0
        d=0. if fixed is None else fixed
        if fixed is None:
            for _ in range(18):
                gap,slope=area(d)
                if slope<1e-5:raise ArithmeticError('The area response left its positive branch')
                if abs(gap)<1e-13:break
                d-=gap/slope
            if abs(area(d)[0])>4e-12:raise ArithmeticError('Unclosed scalar area correction')
        q=c+d*self.cal
        ymax=np.max(abs(q))
        # Gruss' inequality applied first to the normalized radial primitive, then to each softmax partition.
        factor=self.b.m.sum()*(abs(e[0])*np.ptp(self.op['x_centers'])/(4*self.op['wx']**2)
                              +abs(e[1])*np.ptp(self.op['y_centers'])/(4*self.op['wy']**2))
        if factor*ymax>=.85:raise ArithmeticError('The whole-space positive line map lost its certified derivative budget')
        if d!=0.:f,g,h=self.b.evaluate(q,0.)
        Y=cone.field(F['X'],F['T'],F['N'],F['II'],e,f,g,h)
        Y['inv']=np.linalg.inv(Y['G'])
        den=np.sqrt(np.linalg.det(Y['G']))
        if (np.max(abs(den-Y['area_factor']*np.sqrt(np.linalg.det(F['G']))))>6e-8 or
                np.min(Y['rate'])<1-factor*ymax-2e-10):
            raise ArithmeticError('An exact one-direction area or ambient derivative identity failed')
        mus,U=np.linalg.eigh(self.white@Y['G']@self.white.transpose(0,2,1));V=self.white.transpose(0,2,1)@U
        if use_archive and np.max(abs(q))<1e-12:
            up,lo,pot,stream,flux=(F[k] for k in ('upper','lower','primal','stream','flux'))
        else:
            A=(den[:,None,None]*Y['inv']).reshape(-1,m.nq,2,2).mean(axis=1)
            up,lo,pot,stream,flux,_=m.solve(A,F['hard_trace'])
        eigs=[eigh(lo,m.U0),eigh(m.L0,up)]
        K=Y['K'];ab=np.max(abs(K),axis=1);gn=np.max(abs(np.log(mus)),axis=1)
        j0,k0=np.unravel_index(abs(K).argmax(),K.shape)
        rec=dict(step=self.j,area=float(self.w@Y['area_factor']/m.area0),energy=[float(x[0][-1]) for x in eigs],
                 peak=float(ab.max()),gram=float(abs(mus-1).max()),loggram=float(gn.max()),area_root=float(d),
                 min_global_line_derivative=float(1-factor*ymax),actual_peak=dict(x=float(m.d['x'][j0]),
                     u=float((m.d['u'][j0]-self.j*2*np.pi/64)%(2*np.pi)),z=float(Y['X'][j0,2]),
                     normal=Y['N'][j0].tolist(),signed=float(K[j0,k0]),sensitivity=float(e@Y['N'][j0])))
        rows=[]
        if full:
            ag=self.area_gradient(Y['N']);av=float(ag@self.cal)
            if av<1e-5:raise ArithmeticError('The eliminated area root has no positive derivative')
            red=lambda a:a-(a@self.cal/av)*ag
            gp=m.gradient(pot);gd=m.gradient(stream);gd[:,1]+=flux
            T=Y['T']
            for side,(rates,rays) in enumerate(eigs):
                for lam,v in zip(rates[-3:],rays[:,-3:].T):
                    gmat=np.repeat((gd if side==0 else gp)@v,m.nq,axis=0)
                    qmat=np.einsum('nij,nj->ni',Y['inv'],gmat)
                    a1=np.einsum('ni,ni->n',gmat,qmat)
                    dir0=T@e
                    coeff=(m.w*den)[:,None]*(a1[:,None]*np.einsum('nij,nj->ni',Y['inv'],dir0)
                                             -2*qmat*np.einsum('ni,ni->n',qmat,dir0)[:,None])
                    gr=self.b.pull_gradient(np.einsum('ni,nij->nj',coeff,F['T']))[:-1]
                    rows.append((0,float(lam-1),red(gr)*(-1 if side==0 else -lam)))
            zz=Y['X'][:,2];theta=np.arctan2(Y['X'][:,1],Y['X'][:,0])
            bins=np.c_[np.floor(zz*48),np.floor((theta+np.pi)*19/np.pi)]
            for kind,order in ((1,np.argsort(-ab)),(2,np.argsort(-gn))):
                ind=np.unique(bins[order],axis=0,return_index=True)[1]
                for ii in order[np.sort(ind)[:self.op['sites']]]:
                    _,fg,hh=self.b.site(ii);fg,hh=fg[:-1],hh[:-1]
                    for kk in range(2):
                        if kind==1:
                            kap=K[ii,kk];v=Y['V'][ii,:,kk];wv=v@F['T'][ii];wt=v@T[ii]
                            dn=(fg@e)[:,None]*F['N'][ii]-(e@F['N'][ii])*fg
                            dv=(v@F['II'][ii]@v)*(fg@e)-(F['N'][ii]@e)*np.einsum('i,mij,j->m',wv,hh,wv)
                            dh=(dv-kap*(dn@Y['N'][ii]))/Y['area_factor'][ii]-2*kap*(wt@e)*(fg@wv)
                            sg=1 if kap>=0 else -1
                            rows.append((1,float(self.r*abs(kap)-1),self.r*sg*red(dh)))
                        else:
                            mu=mus[ii,kk];v=V[ii,:,kk];sg=1 if mu>=1 else -1
                            dh=2*(v@T[ii]@e)*(fg@(v@F['T'][ii]))/mu
                            rows.append((2,float(abs(np.log(mu))),sg*red(dh)))
        return rec,rows,Y,(up,lo,pot,stream,flux),q
