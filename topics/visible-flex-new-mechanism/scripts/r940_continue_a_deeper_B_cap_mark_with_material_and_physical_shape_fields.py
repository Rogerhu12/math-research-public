"""Fresh physical steps for an interior B cap orbit at a fixed reference metric."""
import itertools
import json
import math
import sys

import numpy as np
from scipy.interpolate import BPoly
from scipy.linalg import cho_factor, cho_solve
import r940_continue_the_true_adjacent_B_endpoint_with_an_off_waist_material_label as original
from r940_continue_the_true_adjacent_B_endpoint_with_an_off_waist_material_label import coefficients, material_grid, jets, dot, invariants, report, apply
import coupled as src


def earlier_position(t,inputs):
    layers=src.raw_layers(t,False)
    s,u={.25:(1,0.),.5:(1,.5),.75:(2,0.)}[t]
    weights=src.wt[s]*np.array([math.comb(25,j)*u**j*(1-u)**(25-j) for j in range(26)])
    weights/=weights.sum()
    dU,dV=[np.tensordot(weights,body[s],1)-body[-1,-1] for body in (src.U0,src.V0)]
    a,b=src.seam
    dU[-1]=[dV[-1,0],a*dV[-1,1],a*a*dV[-1,2]+b*dV[-1,1]]
    views=[[],[]]
    for chart in (0,1):
        tables=[src.shape(chart,*layer) for layer in layers]
        modes=src.spectral_position(chart,t,inputs)
        change=BPoly.from_derivatives(src.yk if chart else src.xk,dV if chart else dU)
        for fine in (0,1):
            r,q=material_grid(chart,fine)
            F=coefficients(1.,chart,r,tables,modes)
            for k in range(3):F[k,:,:26,:]+=change(r,nu=k)
            views[fine].append(jets(F,q))
    return [np.concatenate(v,axis=1) for v in views]


def local_modes(ma,c):
    chart,r,q=ma.T
    cols=[]
    for side in (0,1):
        end=src.yk[-1] if side else src.xk[-1];u=r/end
        for center in np.linspace(.07,.93,7):
            v=(u-center)/.27;h=np.maximum(0.,1-v*v)
            M=h**4;D=-8*v*h**3/.27;DD=(48*v*v*h**2-8*h**3)/.27**2
            Z=(u*(1-u))**3
            Z1=3*(u*(1-u))**2*(1-2*u)
            Z2=6*(u*(1-u))*(1-2*u)**2-6*(u*(1-u))**2
            radial=[(chart==side)*w*64 for w in (M*Z,(D*Z+M*Z1)/end,(DD*Z+2*D*Z1+M*Z2)/end**2)]
            for m in range(int(c!=2),12,2):
                ang=np.sin(m*q) if c==1 else np.cos(m*q)
                da=m*np.cos(m*q) if c==1 else -m*np.sin(m*q)
                dda=-m*m*ang
                cols.append(np.stack((radial[0]*ang,radial[1]*ang,radial[0]*da,radial[2]*ang,radial[1]*da,radial[0]*dda)))
    return np.stack(cols,axis=-1)


def fields(H,Y,ma,snapshots):
    groups,_=original.prepare(H,Y,ma,9)
    for c in range(3):
        span=np.stack([P[:,:,c]-Y[:,:,c] for P in [H]+snapshots],axis=-1)
        groups[c]=np.concatenate((groups[c],local_modes(ma,c),span),axis=-1)
    return groups


def curvature_rows(Y,F,threshold):
    u,v=Y[1:3];e=dot(u,u);f=dot(u,v);g=dot(v,v);p=f/e;z=g-f*p
    N=np.cross(u,v);N=N/np.sqrt(dot(N,N))[:,None]
    a,b,c=[dot(N,V) for V in Y[3:]]
    h0=a/e;h1=(b-a*p)/np.sqrt(e*z);h2=(c-2*p*b+p*p*a)/z
    mu=.5*(h0+h2);omega=np.arctan2(2*h1,h0-h2)/2
    omega=np.where(mu<0.,omega+np.pi/2,omega)
    k=mu+np.sign(np.where(mu==0.,1.,mu))*np.hypot((h0-h2)/2,h1)
    idx=np.flatnonzero(np.abs(k)*.330694>threshold)
    ca=np.cos(omega);sa=np.sin(omega)
    aa=(ca/np.sqrt(e)-p*sa/np.sqrt(z))[idx];bb=(sa/np.sqrt(z))[idx]
    T=u[idx]*aa[:,None]+v[idx]*bb[:,None]
    Q=Y[3,idx]*aa[:,None]**2+2*Y[4,idx]*(aa*bb)[:,None]+Y[5,idx]*bb[:,None]**2
    t0,t1=dot(u[idx],Q),dot(v[idx],Q)
    gu=(g[idx]*t0-f[idx]*t1)/(e[idx]*z[idx]);gv=(t1-p[idx]*t0)/z[idx]
    rows=[]
    for j,K in enumerate(F):
        U,V=K[1,idx],K[2,idx]
        cov=K[3,idx]*aa[:,None]**2+2*K[4,idx]*(aa*bb)[:,None]+K[5,idx]*bb[:,None]**2-U*gu[:,None]-V*gv[:,None]
        grad=cov*N[idx,j,None]-2*(k[idx]*T[:,j])[:,None]*(aa[:,None]*U+bb[:,None]*V)
        rows.append(grad)
    return np.concatenate(rows,axis=1)*(.330694*np.sign(k[idx]))[:,None],.330694*np.abs(k[idx])


def solve(coarse,fine,G,Gf,height):
    H,Y,ma=coarse;Hf,Yf,mf=fine
    # Pick an actual point on the +x meridian beyond both lower height bounds.
    mask=(np.minimum(Y[0,:,2],H[0,:,2])>height)&(np.abs(ma[:,2])<1e-14)
    dist=np.linalg.norm(Y[0]-H[0],axis=1)
    i=int(np.argmax(np.where(mask,dist,-1.)))
    n=(Y[0,i]-H[0,i])/dist[i]
    load=np.concatenate([n[j]*g[0,i] for j,g in enumerate(G)])
    co=np.zeros(len(load))
    fi=np.argmin(np.sum((ma[i]-mf)**2,axis=1))
    print('NEW_CAP_LABEL',height,ma[i].tolist(),H[0,i].tolist(),Y[0,i].tolist(),flush=True)
    for goal in (.00006,.00025,.00075,.002,.005,.012,.03):
        for iteration in range(6):
            A=apply(Y,G,co);res,cost,k,frame=invariants(A,H)
            root,b,w,U,V=frame
            D=[[],[],[]]
            for j,F in enumerate(G):
                s=F[1]/root[:,None];t=(F[2]-F[1]*b[:,None])/w[:,None]
                for v,jac in zip(D,(2*U[:,j,None]*s,U[:,j,None]*t+V[:,j,None]*s,2*V[:,j,None]*t)):
                    v.append(jac)
            D=[np.concatenate(q,axis=1) for q in D]
            weights=.11+np.minimum(1.,cost/max(cost.max(),1.e-8))**3
            M=sum(d.T@(d*weights[:,None]) for d in (D[0],np.sqrt(2)*D[1],D[2]))
            rhs=-sum(d.T@(w*weights) for d,w in zip(D,(res[0],2*res[1],res[2])))
            C,focus=curvature_rows(A,G,.986)
            diag=1/np.maximum(np.sqrt(M.diagonal()),1.e-5)
            def proposal(M,rhs):
                factor=cho_factor(M*diag[:,None]*diag[None,:]+np.eye(len(co))*4e-12,check_finite=False)
                z=diag*cho_solve(factor,diag*rhs);v=diag*cho_solve(factor,diag*load)
                return z+v*((goal-load@(co+z))/(load@v))
            step=proposal(M,rhs)
            for penal in (2e-3,2e-2,.1):
                use=focus+C@step>.99994
                if np.any(use):
                    Q=C[use]
                    step=proposal(M+penal*(Q.T@Q),rhs+penal*(Q.T@(.99992-focus[use])))
            alphas=(1.,) if iteration==0 else (0.,.15,.4,.7,1.)
            scores=[]
            for s in alphas:
                W=apply(Y,G,co+s*step);_,pk,kk,_=invariants(W,H)
                scores.append(pk.max()+.03*np.sqrt(np.mean(pk**2))+max(0.,.330694*kk.max()-1.))
            co+=alphas[int(np.argmin(scores))]*step
        A=apply(Y,G,co)
        print('FIXED_AND_INDEPENDENT',height,goal,json.dumps(report(H,A,i,ma)),json.dumps(report(Hf,apply(Yf,Gf,co),fi,mf)),
              'fixed_axis_half_chord',A[0,i,0]-H[0,i,0],flush=True)
        print('POSITION_FIELD',height,goal,json.dumps(co.tolist()),flush=True)


if __name__=='__main__':
    coarse,fine=original.restore()
    data=src.load_inputs();snapshots=[[],[]]
    for t in (.25,.5,.75):
        for i,Q in enumerate(earlier_position(t,data)):
            H=(coarse,fine)[i][0]
            e=1.e6*invariants(Q,H)[1].max()
            print('EARLIER_POSE',t,i,e,flush=True)
            if not np.isfinite(e) or e>.15:raise ValueError('reference pose reconstruction failed')
            snapshots[i].append(Q)
    g=fields(*coarse,snapshots[0]);gf=fields(*fine,snapshots[1])
    solve(coarse,fine,g,gf,float(sys.argv[1]))
