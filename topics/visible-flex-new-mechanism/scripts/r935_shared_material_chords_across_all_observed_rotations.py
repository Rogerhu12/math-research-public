"""Measure the shared material chord at both extremal times and its actual two endpoint derivatives."""
import numpy as np
from scipy.spatial.distance import pdist
from r935_displacement_for_two_cartesian_endpoint_arrays_and_the_davenport_pencils import farthest


def extremal(shell,q,phases,D,settings,der=False):
    n=len(shell.x)
    ids=np.unique(np.r_[np.linspace(0,n-1,min(n,settings['chord_nodes']),dtype=int),
              np.flatnonzero((shell.kind=='disk')&(shell.x==0)),np.flatnonzero((shell.kind=='bridge')&(shell.x==1))[::2]])
    i,j=np.triu_indices(len(ids),1);i=ids[i];j=ids[j]
    times=np.unique(np.r_[0.,phases,np.pi]);small=np.full(len(i),np.inf);large=np.zeros(len(i))
    ts=np.zeros(len(i),int);tl=ts.copy()
    for k,t in enumerate(times):
        xyz=shell.evaluate(q,t,ids=ids)[:,0]
        d=pdist(xyz);a=d<small;b=d>large
        small[a]=d[a];ts[a]=k;large[b]=d[b];tl[b]=k
    tau=.1*D;eta=settings['desired_eta'];gamma=np.sqrt((1+eta)/(1-eta))
    angle=np.minimum(large/(2*tau*gamma),np.pi/2);need=2*tau*np.sin(angle)
    deficit=(need-small)/tau
    chosen=np.argsort(deficit)[-settings['chord_rows']:][::-1]
    def label(k):
        return dict(i=int(i[k]),j=int(j[k]),locations=[shell.location(i[k]),shell.location(j[k])],
                    short_phase=float(times[ts[k]]),long_phase=float(times[tl[k]]),
                    short=float(small[k]),long=float(large[k]),diameter=float(D),required_short=float(need[k]),
                    normalized_deficit=float(deficit[k]))
    report=dict(peak=float(deficit[chosen[0]]),witnesses=[label(k) for k in chosen],
                labels=len(ids),pairs=len(i),phases=times.tolist(),gamma=float(gamma),radius_basis='initial sampled diameter')
    if not der:return report,[]
    Y=shell.evaluate(q)[:,0];s,ii,jj=farthest(Y);d0=Y[ii]-Y[jj]
    _,A=shell.evaluate(q,ids=[ii,jj],der=True);dD=d0@(A[0,0]-A[1,0])/np.sqrt(s)
    rows=[]
    def chord(k,t):
        X,A=shell.evaluate(q,t,ids=[i[k],j[k]],der=True)
        d=X[0,0]-X[1,0];l=np.linalg.norm(d)
        return (d/l)@(A[0,0]-A[1,0]) if l>1e-13 else np.zeros(len(q))
    for k in chosen:
        a=angle[k];co=np.cos(a) if a<np.pi/2 else 0.
        g=(co/gamma)*chord(k,times[tl[k]])-chord(k,times[ts[k]])
        g+=(2*(np.sin(a)-a*co)-deficit[k])*.1*dD
        rows.append(('chord',float(deficit[k]),g/tau))
    return report,rows
