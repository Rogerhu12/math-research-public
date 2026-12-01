"""Both ordered spheres and all tangent directions on selected complete rational-time edges."""
from fractions import Fraction as Q
import numpy as np
from r938_cubic_helical_time_arcs_and_their_normal_balls_and_curvatures_in_every_direction import (
    exact,mult,difference,dot,cross,classification,world)
from r938_piecewise_cartesian_positions_from_two_complete_helical_endpoint_fields import parameter,bracket
from r938_positive_rational_time_controls_and_fourteen_degree_relative_grams_of_the_full_helical_sphere import W,W4,LIFT


def homogeneous(cubic,extra):
    raw=np.tensordot(LIFT,exact(cubic),axes=(1,0))+extra
    return raw*W.reshape((8,)+(1,)*(raw.ndim-1))

def all_directions(P,radius,depth):
    a,b=P[:,1:2],P[:,2:3];n=cross(a,b);nn=dot(n,n);rows=[]
    den=np.asarray(W4,dtype=object)[:,None];tau2=radius**2*mult(den,den)
    for c,d,e,f,g in [(a,b,P[:,3:4],P[:,4:5],P[:,5:6]),(b,a,P[:,5:6],P[:,4:5],P[:,3:4])]:
        tangent=np.concatenate((c-d,c+d),axis=1)
        H=np.concatenate((e-2*f+g,e-g,e+2*f+g),axis=1)
        metric=dot(tangent,tangent);II=dot(n,H)
        test=difference(mult(nn,mult(metric,metric)),mult(tau2,mult(II,II)))
        rows.append(dict(degrees=[int(i-1) for i in test.shape],cells=classification(test,False,depth)))
    return dict(area=classification(nn,True,depth),all_directions=rows)

def ordered(P,U,F,radius,depth):
    n=cross(P[:,1:2],P[:,2:3]);area=dot(n,n)
    den=np.asarray(W4,dtype=object)[:,None]
    rr=dot(U[:,None],U[:,None]);h=dot(n,F[:,None])
    test=difference(mult(area,mult(rr,rr)),4*radius**2*mult(mult(den,den),mult(h,h)))
    return dict(degree=int(test.shape[0]-1),area=classification(area,True,depth),
                chord=classification(rr,True,depth),spheres=classification(test,False,depth))

def marks(shell,q,rows,radius,depth):
    mesh=shell.mesh;nodes=shell.nodes;ids={tuple(v):i for i,v in enumerate(mesh.labels)}
    choices=set()
    for key in (lambda r:r['curvature'][0],lambda r:r['balls'][0],lambda r:r['operator']):
        choices.add(bracket(nodes,max(rows,key=key)['geometric_time'])[0])
    report=[]
    for edge in sorted(choices):
        old=world(mesh,nodes,shell.original,edge)
        add=exact(q[7*edge:7*edge+8])
        def six(j):return homogeneous(old[:,j],exact(shell.B[j])[None]@add)
        inside=[r for r in rows if nodes[edge]<=r['geometric_time']<=nodes[edge+1]]
        cp=max(inside,key=lambda r:r['curvature'][0])['curvature'][1]
        bs=max(inside,key=lambda r:r['balls'][0])['balls'];i,j=ids[tuple(bs[1])],ids[tuple(bs[2])]
        rec=dict(edge=int(edge),source=cp,curvature=all_directions(six(ids[tuple(cp)]),radius,depth),
                 ordered=[],representation='positive rational degrees seven/four; exact arithmetic on frozen binary nodal six-jets')
        for p,k in ((i,j),(j,i)):
            if (p,k) in mesh.short.index:
                label,index=mesh.short.index[p,k];tab=mesh.short.tables[-1]
                start,end=[parameter(t) for t in nodes[edge:edge+2]]
                base=[]
                for m in range(4):
                    s=((3-m)*start+m*end)/3
                    base.append((1-s)*tab.start[label]+s*tab.end[label]+tab.B[label]@shell.original[3*edge+m,:-6])
                raw=exact(tab.B[label][:,shell.old_n:shell.old_n+shell.B.shape[2]])[None]@add
                M=homogeneous(np.asarray(base),raw);U=M[:,0];F=M[:,index]
                kind='ordered integrated velocity and end moment at eight spatial quadrature nodes per panel; spatial integral error is open'
            else:
                U=six(k)[:,0]-six(p)[:,0];F=U;kind='exact difference of the two homogeneous position polynomials'
            rec['ordered'].append(dict(source=mesh.label(p),partner=mesh.label(k),representation=kind,
                                       bounds=ordered(six(p),U,F,radius,depth)))
        report.append(rec)
    return report
