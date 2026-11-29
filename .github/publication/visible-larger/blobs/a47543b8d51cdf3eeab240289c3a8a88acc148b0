"""Fixed-input material route comparison between every pair of sampled rigid rim labels."""
import numpy as np
from scipy.sparse import coo_matrix
from scipy.sparse.csgraph import dijkstra
from r1028_registered_two_height_annulus import A,B,TAU,rot_y
from r1028_two_frame_static_measurements import grid


def material_lengths(donor,nr,nq,order):
    mesh=grid(donor.d,nr,nq)
    r,q=mesh.r,mesh.q
    m,n=len(r),len(q)
    theta=TAU/n
    gnodes,weights=np.polynomial.legendre.leggauss(order)
    ids=np.arange(m*n).reshape(m,n)
    edges=[]
    def insert(a,b,c):
        edges.append((a.ravel(),b.ravel(),c.ravel()))
    # A full radial edge, both diagonals, and both orientations of every angular edge.
    for shift in (-1,0,1):
        length=np.zeros((m-1,n))
        dr=np.diff(r)
        for node,weight in zip((gnodes+1)/2,weights/2):
            panel=donor.d.tile(r[:-1]+node*dr,q+theta*node*shift)
            J=panel.base[:,:,1:3]+panel.linear(donor.z,(1,2))
            velocity=dr[:,None,None]*J[:,:,0]+theta*shift*J[:,:,1]
            length+=weight*np.linalg.norm(velocity,axis=-1)
        insert(ids[:-1],np.roll(ids[1:],-shift,axis=1),length)
    length=np.zeros((m,n))
    for node,weight in zip((gnodes+1)/2,weights/2):
        panel=donor.d.tile(r,q+theta*node)
        y=panel.base[:,:,2]+panel.linear(donor.z,(2,))[:,:,0]
        length+=theta*weight*np.linalg.norm(y,axis=-1)
    insert(ids,np.roll(ids,-1,axis=1),length)
    # The whole inner planar grip is a real disk, so its straight chords are available paths.
    i,k=np.triu_indices(n,1)
    # Avoid duplicate neighboring edges in scipy's additive COO constructor.
    gap=np.minimum(k-i,n-k+i)
    good=gap>1
    insert(i[good],k[good],2*A*np.sin((k[good]-i[good])*theta/2))
    # Shorten the two adjacent grip boundary paths to exact available planar chords as well.
    aa,bb,ll=edges[3]
    ll[:n]=2*A*np.sin(theta/2)
    starts,ends,lengths=(np.concatenate(cols) for cols in zip(*edges))
    graph=coo_matrix((np.r_[lengths,lengths],(np.r_[starts,ends],np.r_[ends,starts])),shape=(m*n,m*n)).tocsr()
    distance=dijkstra(graph,directed=False,indices=ids[0])[:,ids[-1]]
    return q,distance,dict(radial_nodes=m,angular_nodes=n,quadrature_order=order,edges=int(len(lengths)))


def compare(donor,nr,nq,phases):
    q,L,cfg=material_lengths(donor,nr,nq,9)
    _,check,coarse=material_lengths(donor,nr,nq,5)
    e=np.column_stack((np.cos(q),np.sin(q),0*q))
    inner=A*e@rot_y(donor.d.theta).T
    rows=[]
    for alpha in phases:
        align,_=donor.pose(float(alpha))
        outer=B*e@align.T
        chord=np.linalg.norm(outer[None,:,:]-inner[:,None,:],axis=-1)
        ratio=(chord/L)**2-1
        i,j=np.unravel_index(np.argmax(ratio),ratio.shape)
        rows.append(dict(phase=float(alpha),initial_inner_label=float(q[i]),initial_outer_label=float(q[j]),
                         observed_path_gram_lower=max(0.,float(ratio[i,j])),
                         signed_chord_minus_path=float(chord[i,j]-L[i,j]),required_chord=float(chord[i,j]),
                         path_length=float(L[i,j]),other_quadrature_same_labels=float(check[i,j])))
    return dict(grid=cfg,lower_order_grid=coarse,full_comparison_count=len(q)**2*len(rows),
                max_route_quadrature_difference=float(np.max(abs(L-check))),rows=rows,
                maximum_observed_necessary_gram=max(rows,key=lambda a:a["observed_path_gram_lower"]),
                scope="Finite positive Gauss quadrature along actual initial-metric material routes and exact planar grip chords. Without certified quadrature error a positive row is numerical evidence. These routes can miss shorter paths.")
