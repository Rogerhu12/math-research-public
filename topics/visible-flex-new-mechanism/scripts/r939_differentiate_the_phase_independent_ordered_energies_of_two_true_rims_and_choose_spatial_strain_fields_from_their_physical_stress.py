"""Differentiate the ordered-spectrum flat-strip comparison with respect to the actual physical surface."""
from pathlib import Path
import numpy as np
from r939_compare_every_continuous_pair_of_rim_phases_by_weighted_ordered_fourier_eigenvalues_and_explicit_polygon_collar_errors import basis,coefficients,smooth_error
from r939_deform_the_free_upper_spindle_at_the_actual_disk_height_under_four_boundary_energy_tests_and_two_complete_material_atlases import Boundary
import r939_move_true_intermediate_spindle_frames_with_cap_fixed_tangential_stretch_fields_and_focal_corrections_that_vanish_at_both_endpoint_times as strain


class Ordered(Boundary):
    def __init__(self,folder,level,op):
        super().__init__(folder,level)
        self.F={k:v for k,v in np.load(Path(folder)/f'eight-atlas-terminal-energy-{level}.npz').items()}
        with np.load(Path(folder)/f'virtual-strip-eight-atlas-{level}-0.002.npz') as z:self.L0=z['lower0'].copy()
        na=self.m.na;P=np.r_[self.F['primal'][:na],self.F['primal'][-na:]]
        self.T,N,err=coefficients(P)
        if err>1.e-10:raise ArithmeticError(('Boundary coefficient reconstruction',err,N))
        w=.002;step=2*np.pi/na;n,wt=np.polynomial.legendre.leggauss(8);f=(1+n)/2
        a=step*(np.arange(na)[:,None]+f);weight=np.tile(step*wt/2,2*na);ci=P@self.T
        ci+=basis(na).mean(axis=0)-ci.mean(axis=0)
        cn=np.r_[np.roll(ci[:na],-1,axis=0),np.roll(ci[na:],-1,axis=0)]
        y=(ci[:,None,:]*(1-f[None,:,None])+cn[:,None,:]*f[None,:,None]).reshape(-1,9)
        yp=np.repeat((cn-ci)/step,len(n),axis=0)
        f0=np.stack([np.cos(a),np.sin(a),np.cos(2*a),np.sin(2*a)],axis=-1)
        f1=np.stack([-np.sin(a),np.cos(a),-2*np.sin(2*a),2*np.cos(2*a)],axis=-1)
        def boundary(v,const):
            z=np.zeros_like(v);c=np.full(v.shape[:2]+(1,),const)
            return np.r_[np.concatenate((c,v,z),axis=2),np.concatenate((-c,z,v),axis=2)].reshape(-1,9)
        p,pd=boundary(f0,1.),boundary(f1,0.)
        dot=lambda a,b:a.T@(weight[:,None]*b)
        self.B=dot(y,y)/w+w/3*dot(yp,yp);self.C=-dot(p,y)/w+w/6*dot(pd,yp)
        self.test_values=(p,pd,y,yp,weight,w)
        self.tests=op['phase_weights'][level]

    def forms(self,U):
        p,pd,y,yp,weight,w=self.test_values
        H=np.linalg.solve(self.T.T@U@self.T+self.B,-self.C.T)
        B=self.T@H;d=p-y@H;d1=yp@H
        dot=lambda a,b:a.T@(weight[:,None]*b)
        V=B.T@U@B+dot(d,d)/w+w/3*(dot(d1,d1)+dot(pd,pd)+(dot(d1,pd)+dot(pd,d1))/2)
        return (V+V.T)/2,B

    def ordered(self,U):
        V,C=self.forms(U);out=[]
        for weights in self.tests:
            d=np.asarray(weights);ss=d[[0,1,1,2,2,3,3,4,4]];ids=np.flatnonzero(ss);D=ss[ids]
            M=lambda A:D[:,None]*A[np.ix_(ids,ids)]*D[None,:]
            vl=np.linalg.eigvalsh(M(self.L0));vu,W=np.linalg.eigh(M(V))
            if min(vu)<=0:raise ArithmeticError('Positive strip energy lost')
            eta=smooth_error(.002,np.sqrt((1+1e-6)/(1-1e-6)),d)
            rates=np.maximum(0,np.sqrt(np.maximum(vl,0))-eta)**2/vu
            j=int(np.argmax(rates));vec=C[:,ids]@(D*W[:,j])
            sep=min([abs(vu[j]-a) for k,a in enumerate(vu) if k!=j],default=vu[j])
            out.append((j,float(rates[j]),float(vu[j]),vec,float(sep)))
        return out

    def measure(self,F,prior=None):
        report,fields,branches=super().measure(F,prior);ordered=self.ordered(fields['upper'])
        report['all_phase']=[r[1] for r in ordered];report['denominator_eigen_gaps']=[r[-1] for r in ordered]
        return report,fields,(branches,ordered)

    def load(self,F,R,row):
        j,ratio,den,vec,sep=row;inv=np.linalg.inv(F['G'])
        grad=np.einsum('nk,nki->ni',(R['primal']@vec)[self.m.tri],self.m.grad)
        grad=np.repeat(grad,self.nq,axis=0);u=(inv@grad[:,:,None])[:,:,0]
        w=self.raw['weights']*np.sqrt(np.linalg.det(F['G']));k=np.sum(grad*u,axis=1)
        Q=(-ratio/den*w)[:,None,None]*(k[:,None,None]*inv-2*u[:,:,None]*u[:,None,:])
        return Q@F['T'],(u[:,None,:]@F['T'])[:,0,:],w*k*ratio/den

    def rows(self,F,R,eigs,systems):
        ordinary,area=super().rows(F,R,eigs[0],systems)
        rows=[(k,j if j!=-1 else -4,val,dir) for k,j,val,dir in ordinary]
        for i,row in enumerate(eigs[1]):
            S,_,_=self.load(F,R,row)
            rows.append((4+i,-1,row[1],np.concatenate([f.stress(F,S) for f in systems])))
        return rows,area

    def fields(self,F,result,cap,op):
        ranked=[]
        for k,row in enumerate(result[2][1]):
            _,v,w=self.load(F,result[1],row);mag=np.linalg.norm(v,axis=1)
            for i in np.argsort(-w)[:op['strain_candidates']]:
                if mag[i]>1e-10 and F['X'][i,2]>.085:ranked.append((w[i],k,i,v[i]/mag[i]))
        inc=[]
        for w,k,i,e in sorted(ranked,key=lambda a:-a[0]):
            C=F['X'][i];rad=min(op['strain_radius'],.88*(C[2]-.063))
            if any(np.linalg.norm(C-z.center)<op['strain_distance'] and abs(e@z.e)>.64 for z in inc):continue
            field=strain.Strain(C,e,rad,cap,op);_,g,_=field.traces(C[None,:],1)
            if abs(g[0]@e)>.09:inc.append(field)
            if len(inc)>=op['strain_count']:break
        return inc
