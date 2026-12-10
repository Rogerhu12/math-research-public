"""Directed real material differences on exterior elliptic cells."""
import numpy as np
D=np.longdouble
Q=D('1.000006')
T=D('1e-80')
def up(value):
    return D(value)*Q+T

def repriced(row,i,nodes):
    if i not in (0,141,4118):
        raise ValueError('unregistered original exterior element')
    platform=(nodes[i]<nodes[0]+2**-16 or nodes[i+1]>nodes[-1]-2**-16)
    return reprice_elliptic_cell(row,platform)

def reprice_elliptic_cell(row,platform):
    G=dict(row['G']); B=row['B']
    if G['shell'] or G['active'] or G['chi']:
        raise ValueError('exterior comparison requested in active interior')
    s=up(G['ds']);du=up(G['du']);iw=up(max(B['iw'],G['iw']))
    v,p,a,ss,st,tt=np.array(row['jets'],dtype=D)*Q+T
    X,C,M,K=[up(B[k]) for k in ('X','C','M','K')]
    W=max(D('.612'),D(G['W'])/Q)
    J=up(G['J'])
    dw=D('2.001e-6');dc=D('1.001e-5');dm=D('1.801e-5')
    limit=up(row['F'][1])
    if not platform:
        if row['split'][3]!=0:raise ValueError('unregistered polar tail')
        dw=min(dw,up(2*v+s*(D('1.54')**2+D('.72')**2)+(1+s)*((D('3.08')+p)*p+(D('1.44')+a)*a)))
        dc=min(dc,up(s*(C+1)+(1+s)*(tt+du*iw*(D('1.54')+p))))
        dm=min(dm,up(s*M+(1+s)*(st+du*iw*(D('.72')+a))))
        dx=min(D('.010301'),up(s*(X+1)+(1+s)*(ss+du*iw*(D('1.54')+p))))
        limit=min(limit,up((C+dc)*dx+X*dc+(2*M+dm)*dm+K*dw+up(s*K)*D('7.278')+D('1.886e-9')))
    else:
        # Use the complete physical coefficients at the polar platforms.
        # The determinant comparison includes the full nonfinite correction.
        dx=min(D('.010301'),up((limit+D('1.886e-9')+(2*M+dm)*dm+K*dw+up(s*K)*D('7.278')+X*dc)/D('.242')))
    dj=up(D('1.501')*dw/W**D('2.5'))
    for key,rate in zip(('dA','dE','dD'),(J*dc+C*dj,J*dm+M*dj,J*dx+X*dj)):
        G[key]=min(D(G[key]),up(rate))
    return dict(row,G=G,F=[row['F'][0],min(D(row['F'][1]),limit),row['F'][2]])

def point_weights(h,c,a0,full,raw):
    from r633_const_dirichlet import WEAK,N
    from r633_original_material_moment_data import LD,UP,SM,REAL_JET
    sq=np.sqrt(c);step=h/512
    ngrid=3*np.arange(355,dtype=LD)
    mass=np.where(ngrid==0,LD(1),LD(2))
    ex=np.exp(-sq*np.arange(256,dtype=LD)[:,None]*step*ngrid[None,:])
    hp=np.array([REAL_JET[0]*h*h/8,
        step*np.sum(np.sqrt(np.sum(mass[1:]*ex[:,1:]**2,axis=1)))/sq,
        step*np.sum(np.sqrt(np.sum(mass*(ex*ngrid)**2,axis=1)))/sq])*UP+SM
    dp=2*step*np.array([np.sum(np.sqrt(np.sum(mass*(ex*ngrid**j)**2,axis=1))) for j in (0,1)])*UP+SM
    zp=np.zeros(3,dtype=LD);zd=np.zeros(2,dtype=LD)
    if full:
        n=ngrid[1:];f0=LD('.25')*h*(1+h*h)
        qa=np.sqrt(np.minimum(h/4,1/(2*sq*n))*np.maximum(1,(1+n*n)/(c*n*n)))/a0
        zp=np.array([WEAK*np.sqrt((f0/a0**2 if j==0 else 0)+2*np.sum((qa*n**j)**2)) for j in range(3)])*UP+SM
        eps=h*LD(2)**(-np.arange(32,dtype=LD))
        prim=np.min(WEAK*(1/np.sqrt(h)+1/np.sqrt(eps)+np.sqrt((1+N*N)*h))+raw*eps)
        kk=(2*sq*ngrid*ex+1/h)*UP+SM
        zd=prim/a0*(REAL_JET[:2]+2*step*np.array([np.sum(np.sqrt(np.sum(mass*(kk*ngrid**j)**2,axis=1))) for j in (0,1)]))*UP+SM
    return hp,dp,zp,zd

if __name__=='__main__':
    import argparse
    from pathlib import Path
    from r633_extreme_plateau_jet_recovery import run
    p=argparse.ArgumentParser()
    p.add_argument('root',type=Path);p.add_argument('out',type=Path)
    args=p.parse_args();run(args.root,args.out,selection=(0,141,4118),material=repriced)
