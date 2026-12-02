"""True six-jet Gaussian compatibility contact rows for the self-averaged metric."""
import importlib
import numpy as np

C=importlib.import_module('2f975-structure-free-angular-curvature')
P,A=C.P,C.P.A


def radial_gauss(Y):
    _,V,U,S,M,L=np.moveaxis(Y,-2,0)
    E=P.midpoint_mean(A.dd(V,V))
    G=P.midpoint_mean(A.dd(U,U))
    Ep=2*P.midpoint_mean(A.dd(V,S))
    Gp=2*P.midpoint_mean(A.dd(U,M))
    Gpp=2*P.midpoint_mean(A.dd(M,M)-A.dd(S,L))
    kg=(-Gpp/2+Gp**2/(4*G)+Gp*Ep/(4*E))/(E*G)
    cross=np.cross(V,U);det=A.dd(cross,cross)
    n=cross/np.sqrt(det)[...,None]
    ell=A.dd(n,S);m=A.dd(n,M);N=A.dd(n,L)
    phys=(ell*N-m*m)/det
    return kg,phys,(E,G,Ep,Gp,Gpp,n,det,ell,m,N)


def scan(g,c,desired):
    ranked=[];center=[];sign=[None,None]
    for j,rec in enumerate(g.records):
        Y=C.jets(g,c,rec);kg,k,_=radial_gauss(Y)
        err=np.abs(k-kg)
        for i in range(len(err)):
            u=int(np.argmax(err[i]))
            location=(float(err[i,u]),j,i,u)
            ranked.append(location)
            if rec[0]==0 and rec[1][i]<1e-14:center.append(location)
        for a in range(2):
            w=(np.minimum(kg,-k) if a==0 else np.minimum(-kg,k))
            i,u=np.unravel_index(w.argmax(),w.shape)
            if sign[a] is None or w[i,u]>sign[a][0]:
                sign[a]=[float(w[i,u]),int(rec[0]),float(rec[1][i]),float(g.u[u]),float(kg[i,0]),float(k[i,u]),j,int(i),int(u)]
    if not center:raise ValueError('missing labelled material equator')
    return sorted(ranked,reverse=True)[:desired],max(center),sign


def covector(g,c,nm,loc,component=None):
    _,j,i,h=loc;rec=g.records[j]
    Ys=C.jets(g,c,rec)[i:i+1]
    kg,k,parts=radial_gauss(Ys)
    E,G,Ep,Gp,Gpp,n,det,ell,m,N=parts
    E,G,Ep,Gp,kg=[z.item() for z in (E,G,Ep,Gp,kg)]
    _,V,U,S,M,L=np.moveaxis(Ys[0],-2,0)
    # Coefficients of dE, dG, dE', dG' and dG''.
    a=-Gp*Ep/(4*E**3*G)-kg/E
    b=-Gp**2/(4*E*G**3)-kg/G
    d=Gp/(4*E**2*G)
    e=(Gp/(2*G)+Ep/(4*E))/(E*G)
    f=-1/(2*E*G)
    mean=[np.zeros_like(V),2*a*V+2*d*S,2*b*U+2*e*M,2*d*V-2*f*L,
          2*e*U+4*f*M,-2*f*S]
    r=rec[2];ans=np.zeros((len(c),nm))
    for w,(rb,hb) in zip(mean,A.W.JET):
        bar=np.einsum('ud,ukd->k',w[1:-1],g.harm[hb][1:-1,:nm])/(len(w)-2)
        ans-=r[rb][i,:,None]*bar
    if component=='mean':return -ans.ravel()
    if component=='physical':ans.fill(0.)
    n=n[0,h];det=float(det[0,h]);ell,m,N=[float(z[0,h]) for z in (ell,m,N)]
    true=float(k[0,h]);v,u=V[h],U[h];J=np.stack([v,u],axis=1);I=J.T@J
    alpha,beta=np.linalg.solve(I,J.T@(N*S[h]+ell*L[h]-2*m*M[h]))
    mix=I[0,1]
    local=[np.zeros(3),(-alpha*n-2*true*(I[1,1]*v-mix*u))/det,
           (-beta*n-2*true*(I[0,0]*u-mix*v))/det,N*n/det,-2*m*n/det,ell*n/det]
    for w,(rb,hb) in zip(local,A.W.JET):
        ans+=r[rb][i,:,None]*(g.harm[hb][h,:nm]@w)
    if component=='physical':return ans.ravel()
    return np.sign(true-kg)*ans.ravel()


def main():
    import argparse
    from pathlib import Path
    p=argparse.ArgumentParser()
    for j in ('parent','reference'):p.add_argument(j,type=Path)
    p.add_argument('fields',type=Path,nargs='+')
    o=p.parse_args();F=A.W.Waist(o.parent,o.reference)
    for field in o.fields:
        dat=np.load(field);s=A.N.Eq.space(A.N.A,F.m,int(dat['spans']),dat['ks'],3)
        phy=A.N.Physical(s);c=A.unpack(phy,A.N.Eq.load(field,s))
        g=A.Grid(F,s,phy,1041,147,.5)
        top,equ,sign=scan(g,c,10)
        rng=np.random.default_rng(502)
        direction=rng.normal(size=(len(c),36));direction/=np.linalg.norm(direction)
        errors=[]
        for site in (top[0],equ):
            lin=covector(g,c,36,site)@direction.ravel()
            vals=[]
            _,j,i,h=site
            for rate in (-1e-7,1e-7):
                u=c.copy();u[:,:36]+=rate*direction
                kg,k,_=radial_gauss(C.jets(g,u,g.records[j])[i:i+1])
                vals.append(abs(k[0,h]-kg.item()))
            obs=(vals[1]-vals[0])/(2e-7)
            if abs(lin-obs)>2e-5*max(1.,abs(obs)):raise ArithmeticError(('Gauss directional check',lin,obs))
            errors.append([lin,obs])
        P.emit(field=P.digest(phy.pack(c)),max_gauss=top[0][0],equator_max=equ[0],
               sign_conflicts=sign,jacobian_checks=errors)


if __name__=='__main__':main()
