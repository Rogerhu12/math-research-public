"""Improve finite weighted Procrustes witnesses on one fixed labelled point cloud. Each returned measure is a valid lower bound."""
import numpy as np
from scipy.optimize import minimize_scalar


def value(rows,sign,rotation=False):
    mx,my=rows[:3],rows[3:6]
    C=rows[8:].reshape(3,3)-np.outer(mx,my)
    u,s,v=np.linalg.svd(C);parity=sign*np.linalg.det(u@v)
    R=(u*np.array([1.,1.,parity]))@v
    f=rows[6]+rows[7]-mx@mx-my@my-2*(s[0]+s[1]+parity*s[2])
    if rotation:return max(0.,f),R,my-mx@R
    return max(0.,f)


def improve(X,Y,seeds,cap,iterations=280):
    data=np.column_stack([X,Y,(X*X).sum(1),(Y*Y).sum(1),(X[:,:,None]*Y[:,None,:]).reshape(-1,9)])
    selected=[];numbers=[]
    for prior in seeds:
        sign=prior['sign'];w=np.zeros(len(X))
        w[np.asarray(prior['labels'])]=np.array(prior['weights'])/sum(prior['weights'])
        mean=w@data;original=value(mean,sign)
        for i in range(iterations):
            f,R,put=value(mean,sign,True);cost=((Y-X@R-put)**2).sum(1)
            a=np.argmax(cost);active=np.flatnonzero(w>2e-13);b=active[np.argmin(cost[active])]
            if cost[a]-cost[b]<1e-10*cap**2:break
            direction=data[a]-data[b];maximum=w[b]
            optimum=minimize_scalar(lambda x:-value(mean+x*direction,sign),
                                    bounds=(0.,maximum),method='bounded',options=dict(xatol=1e-13))
            options=[(f,0.),(-optimum.fun,optimum.x),(value(mean+maximum*direction,sign),maximum)]
            new,step=max(options)
            if new<=f+5e-16*max(1.,cap**2):
                # When the selected away chord is tangent, permit a full convex move toward the active worst site.
                direction=data[a]-mean
                line=minimize_scalar(lambda x:-value(mean+x*direction,sign),bounds=(0.,1.),method='bounded')
                if -line.fun<=f+4e-15*max(1.,cap**2):break
                w*=1-line.x;w[a]+=line.x
            else:
                w[b]-=step;w[a]+=step
            if i%12==0 or new<=f+5e-16*max(1.,cap**2):mean=w@data
            else:mean+=step*direction
        ix=np.flatnonzero(w>2e-13);weights=w[ix]/w[ix].sum()
        f,R,put=value(weights@data[ix],sign,True);delta=Y[ix]-X[ix]@R-put
        direct=weights@(delta*delta).sum(1)
        if abs(f-direct)>2e-12*(1+direct):raise ArithmeticError('weighted Kabsch and explicit world residual disagree')
        if direct<original-2e-12*cap**2:raise ArithmeticError('geometric witness fell below its seed')
        selected.append(dict(sign=sign,labels=ix,weights=weights))
        numbers.append([np.sqrt(original)/cap,np.sqrt(direct)/cap,int(len(ix)),int(i+1)])
    return selected,numbers
