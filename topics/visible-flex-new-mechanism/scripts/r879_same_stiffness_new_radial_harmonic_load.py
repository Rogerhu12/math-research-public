"""Use the old physical factor at identical quadrature labels and solve the new radial loading."""
import numpy as np
from scipy.linalg import cho_solve
from r851_native_paid_book import aid,plain
from r864_clamped_physical_harmonic_pair import quadrature
from r864_physical_elliptic_factor_and_shape_responses import (
    actual_metric, column_block, factor, grid_rows, variation)


def solve(book,world,space,q,breaks,level,parent):
    nodes=book.unit('R879_common_quadrature_with_new_radial_lift',
          [aid(space.knots),space.band,aid(breaks),level['radial_quadrature'],level['angular_quadrature'],space.B],
          lambda:grid_rows(space,breaks,level))
    r,s,w,P,L=nodes
    key=[aid(q),aid(r),aid(s),aid(w),aid(space.knots),space.band,space.B]
    oldkey=parent.factors.get(plain(key[:-1]))
    if oldkey is None:
        # Give the original factor exactly these already-paid quadrature rows.
        class SameNodes:
            def unit(self,kind,label,make):
                if kind=='R864_common_positive_quadrature_and_basis':
                    expected=[aid(space.knots),space.band,aid(breaks),level['radial_quadrature'],level['angular_quadrature'],space.B]
                    if label!=expected:raise ValueError('different new physical quadrature')
                    return nodes
                return book.unit(kind,label,make)
        return (*factor(SameNodes(),world,space,q,breaks,level),None)
    previous=parent.fetch('R864_one_complete_physical_stiffness_and_three_actual_solutions',oldkey)
    def transfer():
        old=previous
        A=old['A'];Y=old['Y'];K=old['K'];chol=old['chol'];c=old['c'].copy()
        if old['weights'].shape!=w.shape or not np.array_equal(old['weights'],w):
            raise ValueError('inconsistent original physical weights')
        # Verify the original angular data by forming their physical gradient at the
        # new lifted labels. The radial lift alone contains the new material clock.
        angular=L[:,:,1:]+np.einsum('nai,if->naf',P,c[:,1:],optimize=True)
        discrepancy=float(np.max(np.abs(angular-old['G'][:,:,1:])))
        rhs=old['rhs'].copy()
        rhs[:,0]=-np.einsum('nai,nab,nb,n->i',P,A,L[:,:,0],w,optimize=True)
        c[:,0]=cho_solve((chol,True),rhs[:,0])
        G=old['G'].copy();G[:,:,0]=L[:,:,0]+np.einsum('nai,i->na',P,c[:,0],optimize=True)
        star=np.stack([-np.einsum('nb,nb->n',A[:,1],G[:,:,0]),
                        np.einsum('nb,nb->n',A[:,0],G[:,:,0])],axis=1)
        difference=G[:,:,1]-star
        twist=G[:,:,2]
        aa=np.einsum('na,nab,nb,n->',twist,A,twist,w)
        bb=np.einsum('na,nab,nb,n->',twist,A,difference,w)
        if aa<=0:raise ValueError('no resolved relative angular lift')
        best=-bb/(2*np.pi*aa)
        energies=[]
        for j in sorted({int(np.floor(best)),int(np.ceil(best))}):
            d=difference+2*np.pi*j*twist
            energies.append([j,float(.5*np.einsum('na,nab,nb,n->',d,A,d,w))])
        return dict(c=c,G=G,rhs=rhs,radial_energy_over_2piB=float(np.einsum(
             'na,nab,nb,n->',G[:,:,0],A,G[:,:,0],w)/(2*np.pi*space.B)),
             original_equation_residual=float(np.max(np.abs(K@c-rhs))),
             unrestricted_real_winding=float(best),nearest_integer_energies=energies,
             degree_one_cut_energy=.5*np.einsum('na,nab,nb,n->',difference,A,difference,w),
             inherited_angular_gradient_roundoff=discrepancy)
    delta=book.unit('R879_only_new_radial_load_for_retained_physical_factor',[oldkey,key],transfer)
    return key,nodes,dict(previous,**delta),oldkey


def response(book,world,parent,q,cols,token,nodes,solution,oldkey):
    if not cols:return np.empty((len(solution['c']),3,0))
    if oldkey is None:return column_block(book,world,q,cols,token,nodes,solution)
    r,s,w,P,_=nodes
    def change():
        previous=parent.fetch('R864_all_actual_elliptic_shape_direction_solutions',oldkey+[list(cols)])
        if previous is None:
            return column_block(book,world,q,cols,token,nodes,solution)
        dY=actual_metric(book,world,q,r,s,cols)
        dA=variation(solution['Y'],dY,solution['A'],solution['inverse'],solution['area'])
        dAG=np.einsum('nabp,nb->nap',dA,solution['G'][:,:,0],optimize=True)
        rhs=-np.einsum('nai,nap,n->ip',P,dAG,w,optimize=True)
        dc=previous['dc'].copy();dc[:,0,:]=cho_solve((solution['chol'],True),rhs)
        return dc
    return book.unit('R879_new_radial_shape_and_two_exact_retained_angular_shapes',
                     [oldkey,token,list(cols)],change)
