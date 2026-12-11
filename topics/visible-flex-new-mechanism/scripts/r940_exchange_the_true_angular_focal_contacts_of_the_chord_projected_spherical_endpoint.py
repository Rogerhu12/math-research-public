"""Find true angular contacts for all signed focal pencils before moving the projected shape."""
import numpy as np
from scipy.optimize import minimize
import r940_continue_the_true_shortest_path_shape_update_on_its_active_marked_chord_and_focal_constraints as continuation
first=continuation.first

class ContactExchange:
    def __init__(self,model,radius,grid):
        self.model=model;self.radius=radius;self.grid=grid;self.tab=model.tab(grid);self.bank=[]
    def separate(self,section):
        vals=first.actual.guards(section,self.tab,self.radius)
        best=[];points=[]
        for j in range(vals.shape[1]):
            candidates=[]
            for i in np.argsort(vals[:,j]):
                n=self.grid[i]
                if all(n@q<.994 for q in candidates):candidates.append(n)
                if len(candidates)==2:break
            opt=[]
            for n in candidates:
                frame=first.joint.local_frame(n[None])[0]
                def angle(z):
                    v=n+frame@z
                    return v/np.linalg.norm(v)
                def fun(z):return float(first.actual.guards(section,self.model.tab(angle(z)[None]),self.radius)[0,j])
                sol=minimize(fun,np.zeros(2),method='L-BFGS-B',bounds=[(-.095,.095)]*2,options=dict(ftol=1e-14,gtol=1e-8,maxiter=32))
                v=angle(sol.x);opt.append(fun(sol.x));points.append(v)
            best.append(min(opt))
        return np.array(best),np.array(points)
    def add(self,points):
        for p in points:
            if all(p@q<1-2e-12 for q in self.bank):self.bank.append(p.copy())
    def chart(self,work):
        return np.vstack([work,self.bank]) if self.bank else work
    def project(self,section,cc,marks,work,limit,margin):
        for i in range(6):
            tab=self.model.tab(self.chart(work))
            ss,k,err=continuation.correct(section,cc,marks,tab,self.radius,limit,margin)
            values,points=self.separate(ss);self.add(points)
            if values.min()>=margin-6e-9:return ss,k,err
            cc=ss.c.copy()
        raise ValueError('neighborhood extrema remain outside the signed pencils')

if __name__=='__main__':continuation.main(contact_type=ContactExchange)
