"""All-column pricing through the complete sparse contact Jacobian and inverse."""
import numpy as np


class ImplicitGreen:
    """W H^-1 W^T with the original per-column normalization."""
    def __init__(self, C, context, jac, field, scale, unit, metric_rows, batch=24, compact=None, saved_normalizer=None):
        diagonal=np.broadcast_to(scale[...,None],field.shape).ravel()
        if (context.shape!=field.shape or context.field!=C.B.sha(field) or
                not np.array_equal(context.scale,diagonal)):
            raise ValueError('implicit pricing and the complete inverse have different fields or scalings')
        self.white=jac.multiply(diagonal).tocsr() if compact is None else compact.whiten(jac,diagonal)
        self.inverse=context.inverse
        n=self.white.shape[0]
        self.shape=(n,n)
        self.batch=batch
        if saved_normalizer is None:
            norm_squared=np.empty(n)
            for a in range(0,n,batch):
                block=self.white[a:a+batch]
                solutions=self.inverse(block.T.toarray())
                norm_squared[a:a+block.shape[0]]=np.asarray(block.multiply(solutions.T).sum(axis=1)).ravel()
            lengths=np.sqrt(np.maximum(norm_squared,1e-22))
            self.normalizer=unit/np.median(lengths[:metric_rows])/lengths
        else:
            self.normalizer=np.asarray(saved_normalizer,dtype=float)
            if self.normalizer.shape!=(n,) or np.any(self.normalizer<=0) or not np.isfinite(self.normalizer).all():
                raise ValueError('invalid saved Green column scales')
        self.unit=unit
        self.cached={}

    def columns(self,indices):
        indices=np.asarray(indices,dtype=int)
        absent=[int(i) for i in indices if int(i) not in self.cached]
        for a in range(0,len(absent),self.batch):
            j=np.asarray(absent[a:a+self.batch])
            solved=self.inverse(self.white[j].T.toarray())
            cols=np.asfortranarray((self.white@solved)*self.normalizer[j][None,:]/self.unit)
            for i,row in enumerate(j):
                self.cached[int(row)]=cols[:,i]
        if not len(indices):
            return np.empty((self.shape[0],0))
        return np.column_stack([self.cached[int(i)] for i in indices])

    def multiply(self,z):
        use=np.flatnonzero(z)
        return self.columns(use)@z[use] if len(use) else np.zeros(self.shape[0])

    def transpose_multiply(self,lam):
        # One complete multiple-spatial-mode solve prices both signs of every
        # original column, including columns that have never been constructed.
        source=np.asarray(self.white.T@lam).ravel()
        return np.asarray(self.white@self.inverse(source)).ravel()*self.normalizer/self.unit


class DenseGreen:
    def __init__(self,green):
        self.data=np.asarray(green)
        self.shape=self.data.shape

    def columns(self,indices):
        return self.data[:,indices]

    def multiply(self,z):
        return self.data@z

    def transpose_multiply(self,lam):
        return self.data.T@lam
