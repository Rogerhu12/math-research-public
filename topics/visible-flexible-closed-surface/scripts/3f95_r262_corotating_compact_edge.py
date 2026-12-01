"""Store only actual border-to-interior rows and stream the exact Schur product."""
import gc
import time

import numpy as np
from scipy.linalg import cho_factor, cho_solve, cholesky_banded, cho_solve_banded
from scipy.linalg.blas import dsbmv


def base(original,emit):
    class CompactEdge(original):
        def prepare_cross(self,active):
            # The ordering and native supports have already been determined by the
            # actual grids. Every edge comes from a row containing both sides.
            touching=sorted({int(i) for chart in active for row in chart
                             if np.any(row<self.cut) for i in row if i>=self.cut})
            m=self.block_size
            self.edge_offset={i:j*m for j,i in enumerate(touching)}
            self.edge_rows=np.array([(i-self.cut)*m+k for i in touching for k in range(m)],
                                    dtype=np.intp)
            self.cross=np.zeros((len(self.edge_rows),self.nb),order='F')
            self.cross_rows=len(self.edge_rows)
            self.cross_dense_bytes=self.ni*self.nb*self.cross.itemsize

        def add_block(self,p,q,block):
            if p>=self.cut and q<self.cut:
                i=self.edge_offset[p]
                j=q*self.block_size
                m=self.block_size
                self.cross[i:i+m,j:j+m]+=block
            else:
                super().add_block(p,q,block)

        def matvec(self,x):
            ordered=np.asarray(x)[self.order]
            b,i=ordered[:self.nb],ordered[self.nb:]
            yb=self.border@b+self.cross.T@i[self.edge_rows]
            yi=dsbmv(self.bandwidth,1.,self.band,i,lower=1)
            yi[self.edge_rows]+=self.cross@b
            out=np.empty_like(ordered)
            out[self.order]=np.concatenate((yb,yi))
            return out

        def factor(self):
            start=time.monotonic()
            self.factor_i=cholesky_banded(self.band,lower=True,overwrite_ab=True,check_finite=True)
            del self.band
            # This bound applies to the temporary interior RHS. The product and
            # extracted edge rows have at most one border panel's width.
            panel=max(1,min(32,(32*1024**2)//(8*self.ni)))
            for j in range(0,self.nb,panel):
                end=min(self.nb,j+panel)
                rhs=np.zeros((self.ni,end-j),order='F')
                rhs[self.edge_rows]=self.cross[:,j:end]
                column=cho_solve_banded((self.factor_i,True),rhs,overwrite_b=True,check_finite=False)
                self.border[:,j:end]-=self.cross.T@column[self.edge_rows]
                del rhs,column
            symmetry=float(np.max(abs(self.border-self.border.T))/max(1.,np.max(abs(self.border))))
            if symmetry>3e-11:
                raise ArithmeticError(('streamed exact Schur asymmetry',symmetry))
            self.factor_b=cho_factor(np.asfortranarray((self.border+self.border.T)*.5),
                                     lower=True,overwrite_a=True,check_finite=True)
            del self.border
            gc.collect()
            emit('complete-compact-edge-Schur-factor',unknowns=len(self.order),
                 actual_cross_rows=self.cross_rows,interior_unknowns=self.ni,border_unknowns=self.nb,
                 stored_cross_bytes=self.cross.nbytes,uncompressed_cross_bytes=self.cross_dense_bytes,
                 full_green_stored=False,right_hand_sides_per_panel=panel,symmetry=symmetry,
                 elapsed=time.monotonic()-start)
            return self

        def __call__(self,rhs):
            rhs=np.asarray(rhs)
            if rhs.ndim not in (1,2) or rhs.shape[0]!=len(self.order):
                raise ValueError('foreign full physical right-hand side')
            ordered=rhs[self.order]
            b,i=ordered[:self.nb],ordered[self.nb:]
            z=cho_solve_banded((self.factor_i,True),i,check_finite=False)
            xb=cho_solve(self.factor_b,b-self.cross.T@z[self.edge_rows],check_finite=False)
            corrected=np.array(i,order='F',copy=True)
            corrected[self.edge_rows]-=self.cross@xb
            xi=cho_solve_banded((self.factor_i,True),corrected,overwrite_b=True,check_finite=False)
            out=np.empty_like(rhs)
            out[self.order]=np.concatenate((xb,xi),axis=0)
            return out

        def dense_cross_comparison(self,reference):
            absent=np.ones(self.ni,dtype=bool)
            absent[self.edge_rows]=False
            if np.any(reference[absent]!=0):
                raise ArithmeticError('an omitted full border-to-interior entry is nonzero')
            selected=reference[self.edge_rows]
            delta=float(np.max(abs(self.cross-selected),initial=0))
            return delta/max(1.,float(np.max(abs(reference),initial=0)))

    return CompactEdge
