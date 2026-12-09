"""Evaluate the exact parent Fourier position and exchange real cap curvature extrema between grids."""
import numpy as np
from scipy.interpolate import BPoly
import r940_continue_the_actual_eleven_step_cap_with_local_curvature_jets_and_the_two_complete_symmetric_meridian_lengths as local

cap = local.cap
ORDER = ((0, 0), (1, 0), (0, 1), (2, 0), (1, 1), (0, 2))


def packets(s, u, feature):
    center, angle, rad, ang, mode, coord = feature
    y = (s - center) / rad
    out = np.zeros((6, len(s)))
    for t, parity in ((angle, 1), (-angle, 1 - 2*(coord == 2)),
                      (np.pi-angle, 1 - 2*(coord == 0)), (np.pi+angle, 1 - 2*(coord != 1))):
        x = u-t
        v = 2*(1-np.cos(x))/ang**2
        w = np.maximum(0, 1-y*y-v)
        g, gs, gss, gu, guu = (1.,0.,0.,0.,0.)
        a, b, cu = 2*y/rad, 2*np.sin(x)/ang**2, 2*np.cos(x)/ang**2
        if mode == 1:
            g, gs = y, 1/rad
        elif mode == 2:
            g, gs, gss = y*y, 2*y/rad, 2/rad**2
        elif mode == 3:
            g, gu, guu = v, b, cu
        f, f1, f2 = w**4, -4*w**3, 12*w*w
        terms = (f*g, f1*a*g+f*gs, f1*b*g+f*gu,
                 (f2*a*a+f1*2/rad**2)*g+2*f1*a*gs+f*gss,
                 f2*a*b*g+f1*(a*gu+b*gs), (f2*b*b+f1*cu)*g+2*f1*b*gu+f*guu)
        for j, term in enumerate(terms):
            out[j] += parity*term
    return out


class Points:
    def __init__(self, model):
        self.d = model
        n = model.world.c.shape[2]
        f = np.fft.rfft(model.world.c, axis=2)/n
        f[:,:,1:-1] *= 2
        self.base = BPoly(f, model.world.x, extrapolate=False)
        self.freq = np.arange(f.shape[2])
        self.groups = [np.flatnonzero(model.coord == c) for c in range(3)]

    def fields(self, s, u):
        d = self.d
        freq = d.modes
        jets = np.empty((len(s),6,3))
        B = np.zeros((6,len(s),d.nw))
        D = np.zeros((len(s),2,d.nh))
        rr = [np.nan_to_num(d.bs(s,nu=k),nan=0) for k in range(3)]
        H = d.metric(np.minimum(s,d.mnodes[-1]))
        H[s >= d.mnodes[-1]] = np.log(d.flat)
        lift = cap.roof.smooth(s/(.7*d.stop))
        phi = u[:,None]*freq[None,:] - np.pi/2*d.sin
        for j,(dr,du) in enumerate(ORDER):
            B[j,:,:d.was-1] = rr[dr][:,d.ridx]*np.cos(phi+du*np.pi/2)*freq**du
            if not du:
                B[j,:,-1] = lift[dr]/(.7*d.stop)**dr
        for i,feat in enumerate(d.feature):
            B[:,:,d.was-1+i] = packets(s,u,feat)
        D[:,0,:d.nr] = rr[0]
        D[:,1,d.nr:2*d.nr] = rr[0]
        D[:,:,-1] = lift[0][:,None]
        for j0 in range(0,len(s),48):
            sl = slice(j0,j0+48)
            phase = np.exp(1j*u[sl,None]*self.freq)
            for dr in range(3):
                f = self.base(s[sl],nu=dr)
                for j,(k,du) in enumerate(ORDER):
                    if k == dr:
                        jets[sl,j] = np.einsum("nf,nfc->nc",phase*(1j*self.freq)**du,f).real
        if hasattr(d,"fixed_displacement"):
            jets += d.fixed_displacement(s,u,jets,B)
        return jets,H,B,D

    def value(self, fields, x):
        w,h,B,D = fields
        W = w.copy()
        for j,A in enumerate(B):
            for c,g in enumerate(self.groups):
                W[:,j,c] += A[:,g]@x[g]
        return W,h+D@x[self.d.nw:]

    def costs(self,s,u,x):
        f = self.fields(s,u)
        w,h = self.value(f,x)
        sh = cap.shell(w[:,None],h,s,self.d.S)
        return np.c_[1.01*abs(sh["k"]), -sh["log"][:,0], sh["log"][:,1]]

    def refine(self,s,u,kind,x,ds,du,iterations=7):
        s,u = s.copy(),u.copy()
        n = len(s)
        for _ in range(iterations):
            st = np.clip(np.stack([s+a*ds for a in (-1,0,1) for b in (-1,0,1)]),0.,self.d.stop)
            ut = np.clip(np.stack([u+b*du for a in (-1,0,1) for b in (-1,0,1)]),0.,np.pi/2)
            v = self.costs(st.ravel(),ut.ravel(),x).reshape(9,n,4)
            select = np.argmax(v[:,np.arange(n),kind],axis=0)
            s,u = st[select,np.arange(n)],ut[select,np.arange(n)]
            ds,du = ds*.5,du*.5
        return s,u


class Dense:
    def __init__(self,p,radial,nu):
        self.d = p.d
        self.s = np.unique(radial)
        self.u = 2*np.pi*np.arange(nu//4+1)/nu
        self.sflat = np.repeat(self.s,len(self.u))
        self.uflat = np.tile(self.u,len(self.s))
        self.ids = np.arange(len(self.u))*(2048//nu)
        n = len(self.sflat)
        # Store coefficients grouped by world coordinate to make each dense line trial a GEMV.
        self.idx = [np.flatnonzero(self.d.coord==c) for c in range(3)]
        self.bas = [np.empty((6,n,len(g))) for g in self.idx]
        self.W0 = np.empty((n,6,3))
        self.H0 = np.empty((len(self.s),2))
        self.D = np.empty((len(self.s),2,self.d.nh))
        for i in range(0,len(self.s),8):
            si = slice(i,i+8)
            nr = len(self.s[si])
            sl = slice(i*len(self.u),(i+nr)*len(self.u))
            w,h = self.d.original(self.s[si],self.ids)
            B,D = self.d.basis(self.s[si],self.u)
            self.W0[sl] = w.reshape(-1,6,3)
            self.H0[si],self.D[si] = h,D
            for j,A in enumerate(B):
                for c,g in enumerate(self.idx):
                    self.bas[c][j,sl] = A[:,g]

    def value(self,x):
        W = self.W0.copy()
        for c,g in enumerate(self.idx):
            for j,A in enumerate(self.bas[c]):
                W[:,j,c] += A@x[g]
        return W,self.H0+self.D@x[self.d.nw:]

    def shell(self,v):
        W,h = v
        return cap.shell(W.reshape(len(self.s),len(self.u),6,3),h,self.s,self.d.S)

    def centers(self,sh):
        prices = np.c_[1.01*abs(sh["k"]),-sh["log"][:,0],sh["log"][:,1]]
        sites = []
        for side in range(4):
            best = []
            for i in np.argsort(-prices[:,side]):
                a,b = self.sflat[i],self.uflat[i]
                if a >= self.d.stop:continue
                if all(((a-s)/.19)**2+((b-u)/.13)**2>1 for s,u in best):
                    best.append((a,b))
                    if len(best)==9:break
            sites.extend((s,u,side) for s,u in best)
        return np.array(sites)


def maxima(sh,s,u):
    p = np.c_[1.01*abs(sh["k"]),-sh["log"][:,0],sh["log"][:,1]]
    return [[float(p[j,k]),float(s[j]),float(u[j])] for k,j in enumerate(np.argmax(p,axis=0))]


def to_rows(points,s,u,x):
    fields = points.fields(s,u)
    w,h = points.value(fields,x)
    sh = cap.shell(w[:,None],h,s,points.d.S)
    B,D = fields[2:]
    rows=[]
    for j in range(len(s)):
        for k in (0,1):
            g = cap.focal_row(points.d,sh,B,j,k)
            rows.append((g,1,float(1.01*abs(sh["k"][j,k]))))
            sign = 2*k-1
            m = cap.metric_row(points.d,sh,B,D,j,k,1)
            rows.append((sign*m,0,float(sign*sh["log"][j,k])))
    return fields,rows,maxima(sh,s,u)
