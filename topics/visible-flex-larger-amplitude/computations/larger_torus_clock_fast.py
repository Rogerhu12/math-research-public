"""The same complete finite-clock problem with an exact inactive-row shortcut.

Only when every original C1 geometric derivative is exactly zero, avoid
forming its zero Jv and adjoint fields. Trial residuals still compute all
geometry and all exchanged normal chords. Any active inequality uses the
original full analytic operator. No physical condition or row is dropped.
"""
import numpy as np
from scipy.sparse.linalg import LinearOperator
import larger_torus_finite_clock as clock
from larger_torus_smooth_step import SmoothChord, EPS
from larger_torus_spectral_chord import dot, turn


class FastClock(clock.ClockChord):
    def first(self,x):
        a=self.unpack(x)
        result=[]
        for ds,dq in ((0,0),(1,0),(0,1)):
            z=np.zeros((3,*self.shape))
            for c,odd,js,ks,basis in self.groups:
                t=self.S[ds,odd]@a[c][:,js,ks]
                z[c]+=(t@basis[dq].T).reshape(self.shape)
            result.append(z)
        P,S,Q=result
        return P,S,Q+turn(P)

    def operator(self,x,anchor,lam):
        z=self.build(x)
        values=[*z['values'],z['marks'],z['pairvals']]
        inactive=all(not v.size or float(np.max(v))<=-EPS for v in values)
        self.fast_inactive_jacobian=inactive
        if not inactive:
            return super().operator(x,anchor,lam)
        S,Q=z['parts'][1:3]
        nrow=7*self.size+self.count+3+len(self.pairs)
        gauge=self.index[(0,0,0)]
        start=3*self.size
        def jvp(v):
            v=np.asarray(v).reshape(-1)
            _,dS,dQ=self.first(v)
            out=np.zeros(nrow)
            rows=(2*dot(S,dS),dot(dS,Q)+dot(S,dQ),2*dot(Q,dQ))
            for i,(row,w) in enumerate(zip(rows,self.weights)):
                out[i*self.size:(i+1)*self.size]=(self.minus_mean(row)/w).ravel()
            out[start]=20*v[gauge]
            out[start+1:start+1+self.count]=lam*self.reg*v
            return out
        def vjp(v):
            v=np.asarray(v).reshape(-1)
            adj=[self.minus_mean(v[i*self.size:(i+1)*self.size].reshape(self.shape)/w)
                 for i,w in enumerate(self.weights)]
            a,b,c=adj
            aS=2*a*S+b*Q
            aQ=b*S+2*c*Q
            out=self.raw_adjoint({(0,0):-turn(aQ),(1,0):aS,(0,1):aQ})
            out[gauge]+=20*v[start]
            out+=lam*self.reg*v[start+1:start+1+self.count]
            return out
        return LinearOperator((nrow,self.count),matvec=jvp,rmatvec=vjp,dtype=float)


if __name__=='__main__':
    clock.ClockChord=FastClock
    clock.main()
