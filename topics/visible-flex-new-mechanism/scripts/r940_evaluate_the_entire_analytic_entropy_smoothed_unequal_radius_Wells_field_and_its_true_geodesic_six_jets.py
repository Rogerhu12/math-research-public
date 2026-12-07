#!/usr/bin/env python3
"""Actual finite unequal-radius entropy field.

The analytic formulas are exact. Optional nearest-site truncation is a floating
implementation with a separately reported exponential omitted-mass bound.
No hard donor interpolation or whole-family feasibility is claimed here.
"""
from __future__ import annotations
import math
import numpy as np
from scipy.spatial import cKDTree


class EntropyWells:
    def __init__(self, centers, R, U, epsilon, *, tail_log_target=-48.,
                 mean_tolerance=3e-10, max_iterations=64):
        self.A=np.ascontiguousarray(centers,dtype=float)
        if self.A.ndim!=2 or self.A.shape[1]!=3 or not len(self.A):
            raise ValueError("Expected the complete actual center bank")
        self.R=float(R);self.U=float(U);self.epsilon=float(epsilon)
        if min(self.R,self.U,self.epsilon)<=0:raise ValueError("Positive radii and epsilon required")
        self.c=self.R/(self.R+self.U);self.b=1-self.c
        self.tree=cKDTree(self.A)
        self.tail_log_target=float(tail_log_target)
        self.mean_tolerance=float(mean_tolerance);self.max_iterations=int(max_iterations)
        self.delta=self.epsilon*math.log(len(self.A))/(2*self.R)
        self.gradient_uniform_budget=math.sqrt((1/self.R+1/self.U)*self.delta)

    def probability(self,x,v,*,full=False):
        x=np.asarray(x,dtype=float);v=np.asarray(v,dtype=float)
        y=(x-self.b*v)/self.c
        n=len(self.A)
        if full or n<=32:
            ids=np.arange(n);d2=np.sum((self.A-y)**2,axis=1)
            omitted_log=-math.inf
        else:
            k=min(24,n)
            while True:
                count=min(k+1,n)
                distance,idx=self.tree.query(y,k=count)
                distance=np.atleast_1d(distance);idx=np.atleast_1d(idx)
                if count==n:
                    ids=idx;d2=distance**2;omitted_log=-math.inf;break
                d0=float(distance[0]**2)
                gap=max(0.,float(distance[-1]**2)-d0)
                omitted_log=math.log(n-k)-self.c*gap/self.epsilon
                if omitted_log<=self.tail_log_target:
                    ids=idx[:k];d2=distance[:k]**2;break
                k=min(n,2*k)
        amin=float(np.min(d2))
        scores=-self.c*(d2-amin)/self.epsilon
        weights=np.exp(scores);z=float(weights.sum());weights/=z
        selected=self.A[ids];mean=weights@selected
        centered=selected-mean
        covariance=(centered*weights[:,None]).T@centered
        Q=self.b*float(v@v)+self.c*float(y@y)-self.c*amin+self.epsilon*math.log(z)
        return dict(Q=Q,mean=mean,covariance=covariance,selected=len(ids),
                    omitted_log=omitted_log,ids=ids,weights=weights)

    def evaluate_one(self,x,warm=None,*,full=False):
        x=np.asarray(x,dtype=float)
        v=np.asarray(warm,dtype=float).copy() if warm is not None else self.A[self.tree.query(x)[1]].copy()
        maximum_selected=0;maximum_omitted=-math.inf;line_evaluations=0
        status="iteration_limit"
        for iteration in range(self.max_iterations):
            p=self.probability(x,v,full=full)
            maximum_selected=max(maximum_selected,p["selected"])
            maximum_omitted=max(maximum_omitted,p["omitted_log"])
            residual=v-p["mean"];norm=float(np.linalg.norm(residual))
            if norm<=self.mean_tolerance:
                status="converged";break
            matrix=np.eye(3)+2*self.b*p["covariance"]/self.epsilon
            step=np.linalg.solve(matrix,residual)
            descent=2*self.b*float(residual@step)
            accepted=False
            for power in range(25):
                alpha=2.**(-power);trial=v-alpha*step
                nxt=self.probability(x,trial,full=full);line_evaluations+=1
                nextnorm=float(np.linalg.norm(trial-nxt["mean"]))
                allowance=3e-14*max(1.,abs(p["Q"]))
                armijo=nxt["Q"]<=p["Q"]-1e-4*alpha*descent
                rounded=(nxt["Q"]<=p["Q"]+allowance and nextnorm<.95*norm)
                if armijo or rounded:
                    v=trial;accepted=True;break
            if not accepted:
                status="line_search_stall";break
        p=self.probability(x,v,full=full)
        residual=float(np.linalg.norm(v-p["mean"]))
        if residual<=self.mean_tolerance:status="converged"
        C=p["covariance"]
        Dm=np.linalg.solve(np.eye(3)+2*self.b*C/self.epsilon,2*C/self.epsilon)
        Hess=(np.eye(3)-.5*(Dm+Dm.T))/self.R
        value=(float(x@x)-self.R*self.R-p["Q"])/(2*self.R)
        return dict(value=value,gradient=(x-v)/self.R,hessian=Hess,
                    mean=v,covariance=C,mean_residual=residual,
                    iterations=iteration+1,line_evaluations=line_evaluations,
                    largest_selected=max(maximum_selected,p["selected"]),
                    omitted_log_bound=max(maximum_omitted,p["omitted_log"]),status=status,
                    dual_gradient_error_bound=residual/self.R,
                    dual_value_error_bound=self.b*residual*residual/(2*self.R))

    def evaluate(self,points,warm=None,*,full=False):
        points=np.asarray(points,dtype=float)
        if points.ndim!=2 or points.shape[1]!=3:raise ValueError(points.shape)
        ans=[self.evaluate_one(x,None if warm is None else warm[j],full=full)
             for j,x in enumerate(points)]
        arrays={key:np.asarray([a[key] for a in ans]) for key in
             ("value","gradient","hessian","mean","covariance","mean_residual",
              "iterations","line_evaluations","largest_selected","omitted_log_bound",
              "dual_gradient_error_bound","dual_value_error_bound")}
        arrays["status"]=[a["status"] for a in ans]
        return arrays

    def project(self,points,normal_hint=None,*,warm_mean=None,steps=8,value_tolerance=2e-11):
        X=np.array(points,dtype=float,copy=True)
        warm=(np.asarray(warm_mean,dtype=float).copy() if warm_mean is not None else
              (None if normal_hint is None else X-self.R*np.asarray(normal_hint)))
        records=[]
        for step in range(int(steps)):
            a=self.evaluate(X,warm)
            value=a["value"];grad=a["gradient"]
            residual=float(np.max(abs(value)))
            records.append(dict(step=step,maximum_level=residual,
                maximum_mean_residual=float(np.max(a["mean_residual"])),
                unconverged=sum(x!="converged" for x in a["status"])))
            if residual<value_tolerance:break
            norm2=np.sum(grad*grad,axis=1)
            if np.any(norm2<.05):raise ArithmeticError("Projection encountered a small true field gradient")
            correction=value[:,None]*grad/norm2[:,None]
            length=np.linalg.norm(correction,axis=1)
            correction*=np.minimum(1.,.05/np.maximum(length,1e-300))[:,None]
            X-=correction;warm=a["mean"]
        a=self.evaluate(X,a["mean"])
        if np.max(abs(a["value"]))>1e-8:raise ArithmeticError("Actual entropy projection did not converge")
        return X,a,records


def reference_six(points,gradient,hessian):
    """True geodesic-coordinate six-jets, with positively oriented unit tangents."""
    X=np.asarray(points);G=np.asarray(gradient);H=np.asarray(hessian)
    magnitude=np.linalg.norm(G,axis=1);N=G/magnitude[:,None]
    axes=np.eye(3)[np.argmin(abs(N),axis=1)]
    T1=np.cross(axes,N);T1/=np.linalg.norm(T1,axis=1)[:,None]
    T2=np.cross(N,T1)
    second=[]
    for A,B in ((T1,T1),(T1,T2),(T2,T2)):
        k=np.einsum("ni,nij,nj->n",A,H,B)/magnitude
        second.append(-k[:,None]*N)
    W=np.stack([X,T1,T2,*second],axis=1)
    return W,N


def field_report(field,points,answer):
    eig=np.linalg.eigvalsh(answer["hessian"])
    return dict(actual_points=len(points),centers=len(field.A),R=field.R,U=field.U,
        epsilon=field.epsilon,uniform_value_budget=field.delta,
        uniform_gradient_budget=field.gradient_uniform_budget,
        minimum_gradient=float(np.min(np.linalg.norm(answer["gradient"],axis=1))),
        maximum_level=float(np.max(abs(answer["value"]))),
        minimum_hessian_eigenvalue=float(eig.min()),
        maximum_hessian_eigenvalue=float(eig.max()),
        maximum_mean_residual=float(answer["mean_residual"].max()),
        maximum_selected_centers=int(answer["largest_selected"].max()),
        maximum_omitted_log_bound=(float(answer["omitted_log_bound"].max())
             if np.isfinite(answer["omitted_log_bound"].max()) else None),
        unconverged=sum(x!="converged" for x in answer["status"]),
        whole_zero_strip_gradient_certified=False,
        original_hard_contact_preserved=False)
