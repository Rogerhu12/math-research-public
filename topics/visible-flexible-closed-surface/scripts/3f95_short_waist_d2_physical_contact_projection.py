"""Project a real Gauss-Newton position step onto selected measured curvature and diameter constraints."""
import numpy as np
from scipy.linalg import cho_solve
from scipy.optimize import minimize

class ContactRows:
    def __init__(self):
        self.parts=[]

    def add(self,indices,rows,limits,weight=1.):
        if len(rows):
            a=np.ascontiguousarray(rows);b=np.asarray(limits)
            if a.shape!=(len(b),len(indices)) or not np.isfinite(a).all() or not np.isfinite(b).all():
                raise ValueError('invalid tangent constraints')
            self.parts.append((indices,a,b,float(weight)))

    def extrema(self,z,used):
        result=[];maximum=0.
        for block,(indices,a,b,weight) in enumerate(self.parts):
            v=weight*(a@z[indices]-b)
            maximum=max(maximum,float(np.max(v)))
            order=np.argsort(v)[::-1]
            for i in order:
                if v[i]<=1e-9:break
                key=(block,int(i))
                if key not in used:
                    result.append((float(v[i]),key,indices,a[i],b[i]))
                    break
        result.sort(key=lambda q:-q[0])
        return maximum,result

    def project(self,factor,unconstrained,rounds=10,batch=8):
        shape=unconstrained.shape
        x=unconstrained.ravel().copy();z=x.copy();selected=set();C=[];U=[];b=[]
        initial,_=self.extrema(x,selected)
        solved=0
        for it in range(rounds):
            error,items=self.extrema(z,selected)
            if error<2e-8 or not items:break
            fresh=[]
            for _,key,index,row,threshold in items[:batch]:
                selected.add(key);a=np.zeros(len(x));a[index]=row
                fresh.append(a);b.append(float(threshold))
            inv=cho_solve(factor,np.stack(fresh).T,check_finite=False).T
            C.extend(fresh);U.extend(inv)
            cc=np.array(C);uu=np.array(U);bb=np.array(b);gram=cc@uu.T
            scales=np.sqrt(np.maximum(np.diag(gram),1e-24))
            K=(gram+gram.T)/(2*scales[:,None]*scales[None,:])
            g=(cc@x-bb)/scales
            opt=minimize(lambda y:(.5*y@K@y-g@y,K@y-g),np.zeros(len(g)),jac=True,
                         method='L-BFGS-B',bounds=[(0,None)]*len(g),
                         options={'ftol':1e-15,'gtol':1e-10,'maxiter':550,'maxcor':24})
            if not np.isfinite(opt.x).all():
                raise ArithmeticError('nonfinite contact multiplier')
            z=x-(opt.x/scales)@uu;solved+=1
        error,_=self.extrema(z,selected)
        return z.reshape(shape),dict(selected=len(selected),rounds=solved,original=initial,
                                     projected=error,measured_rows=sum(len(a) for _,a,_,_ in self.parts))

def fixture():
    from scipy.linalg import cho_factor
    H=np.array([[2.,1.],[1.,3.]])
    c=ContactRows();c.add(np.arange(2),np.array([[1.,0.],[0.,1.],[-1.,0.]]),[.2,.1,.3])
    z,record=c.project(cho_factor(H),np.array([1.,1.]))
    if np.max(abs(z-[.2,.1]))>5e-7:raise ValueError((z,record))
    print({'exact_2d_check':z.tolist(),**record})

if __name__=='__main__':fixture()
