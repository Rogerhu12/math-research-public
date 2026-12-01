"""Whole Laurent unit-tangent section, exact closure and anchored half-period moments.

Control and field evaluation are ordinary differentiable torch operations.
Fourier products use a balanced tree of finite polynomial multiplications.
The final explicit correction records a genuine periodic position even off the
six-moment root. All three Gram entries use that corrected position.
"""
import math
import numpy as np
import torch

DT = torch.float64
TAU = 2*np.pi
ROOT_STEPS = 6


def mul(p,q):
    a,x = p[...,:1],p[...,1:]
    b,y = q[...,:1],q[...,1:]
    return torch.cat((a*b-(x*y).sum(dim=-1,keepdim=True),
                      a*y+b*x+torch.linalg.cross(x.expand_as(a*y+b*x),y.expand_as(a*y+b*x))),dim=-1)


def cayley(w):
    a = torch.rsqrt(1+(w*w).sum(dim=-1,keepdim=True))
    return torch.cat((a,a*w),dim=-1)


def rotate(g,v):
    h,y = g[...,:1],g[...,1:]
    yy,vv = torch.broadcast_tensors(y,v)
    return vv+2*torch.linalg.cross(yy,h*vv+torch.linalg.cross(yy,vv))


def product(pol):
    # Batch, bank, factor, increasing power, quaternion component.
    n = pol.shape[2]
    p = 1 << max(0,(n-1).bit_length())
    if p != n:
        base = torch.ones_like(pol[:,:,:1,:1,:1])
        zero = torch.zeros_like(base)
        one = torch.cat((base,zero,zero,zero),dim=-1)
        pad = torch.cat((one,torch.zeros_like(one)),dim=-2)
        pol = torch.cat((pol,pad.expand(-1,-1,p-n,-1,-1)),dim=2)
    while pol.shape[2] > 1:
        d = 2*pol.shape[-2]-1
        nfft = 1 << (d-1).bit_length()
        a = torch.fft.fft(pol[:,:,::2],n=nfft,dim=-2)
        b = torch.fft.fft(pol[:,:,1::2],n=nfft,dim=-2)
        pol = torch.fft.ifft(mul(a,b),dim=-2)[...,:d,:]
    return pol[:,:,0,:n+1,:]


class Angular:
    def __init__(self, limit, v):
        self.m = max(1,math.ceil((limit-6)/8))
        # The small control rotations use four pairs conjugated at harmonics
        # 1,1,1,2; a conjugated vector rotation contributes at most 2j.
        self.deg = 8*self.m+21
        self.count = 2*self.deg+1
        ang = TAU*np.arange(self.count)/self.count
        self.phase = torch.as_tensor(ang,dtype=DT)
        self.U0 = torch.as_tensor(np.stack((-np.sin(ang),np.cos(ang),np.zeros_like(ang)),axis=-1),dtype=DT)
        self.axes = torch.tensor([[1.,0.,0.],[1.,0.,0.],[0.,0.,1.],[0.,0.,1.]],dtype=DT)
        self.sig = torch.tensor([1.,-1.,1.,-1.],dtype=DT)
        self.A = self.axes*self.sig[:,None]
        vz = torch.ones((4,1),dtype=torch.complex128)
        self.plus = torch.cat((vz,1j*self.A),dim=-1)/2
        self.minus = self.plus.conj()
        v = np.asarray(v,dtype=float)
        self.r0 = torch.as_tensor(np.stack((np.cos(v),np.sin(v),0*v),axis=-1),dtype=DT)
        self.rv0 = torch.as_tensor(np.stack((-np.sin(v),np.cos(v),0*v),axis=-1),dtype=DT)
        self.rv_grid = torch.sin(self.phase)[None,:,None]
        k = np.arange(1,self.deg+1,dtype=float)
        # Matrices implement positive-frequency expansion, zero-mean primitive
        # and the half-arc midpoint translation, directly on the requested v.
        self.v = v
        self.k = torch.as_tensor(k,dtype=DT)
        self.uniform = (len(v)>2*self.deg and np.max(np.abs(v-v[0]-TAU*np.arange(len(v))/len(v)))<1e-12)
        self.E = None if self.uniform else torch.as_tensor(np.exp(1j*v[:,None]*k))
        self.shift = torch.exp(1j*self.k*float(v[0]))
        self.half_weight = torch.as_tensor(np.where((k.astype(int)%2)==1,-4/(np.pi*k),0.),dtype=DT)
        map_axes = []
        # Each pair contributes d(v) at the origin. sin pairs use u×w=d.
        for a,d,j,sine in [([1.,0,0],[0,0,1.],1,False),
                             ([1.,0,0],[0,0,1.],1,True),
                             ([0,0,1.],[1.,0,0],1,False),
                             ([1.,0,0],[0,0,1.],2,True)]:
            a,d = np.array(a),np.array(d)
            w = np.cross(d,a) if sine else d
            for sig in (1,-1):
                angle = sig*j*ang
                direction = np.cos(angle)[:,None]*w+np.sin(angle)[:,None]*np.cross(a,w)
                if sine and sig < 0:
                    direction = -direction
                map_axes.append(torch.as_tensor(direction,dtype=DT))
        for d in ([0.,0,1.],[0.,1.,0]):
            map_axes.append(torch.as_tensor(np.tile(d,(self.count,1)),dtype=DT))
        self.ctl = map_axes

    def raw(self, word):
        B = word.shape[0]
        tail = word[:,6:]
        tail = torch.nn.functional.pad(tail,(0,8*self.m-tail.shape[1]))
        c = tail.reshape(B,self.m,4,2).transpose(1,2)
        a,b = c[...,0],c[...,1]
        no = torch.zeros_like(a)
        v1 = torch.stack((no,a,b),dim=-1)
        v2 = torch.stack((a,b,no),dim=-1)
        qs = cayley(torch.cat((v1[:,:2],v2[:,2:]),dim=1)).to(torch.complex128)
        p0 = mul(self.plus[None,:,None],qs)
        p1 = mul(self.minus[None,:,None],qs)
        pol = product(torch.stack((p0,p1),dim=-2))
        # Undo the half-frequency factor and multiply by r_e(-sigma*m*v).
        bank = torch.fft.ifft(pol,n=self.count,dim=2,norm="forward")
        v = self.m*self.phase/2
        bank = (bank*torch.exp(-1j*v)[None,None,:,None]).real
        cs = torch.cos(v)[None,:,None].expand(4,-1,-1)
        vv = -self.A[:,None,:]*torch.sin(v)[None,:,None]
        bank = mul(bank,torch.cat((cs,vv),dim=-1)[None])
        g = mul(mul(bank[:,0],bank[:,1]),mul(bank[:,2],bank[:,3]))
        g = mul(g,cayley(word[:,3:6])[:,None,:])
        return rotate(g,self.U0[None])

    def moments(self, ff):
        # External dimensions B, nodes, xyz, and optional Jacobian column.
        cc = torch.fft.rfft(ff,dim=1,norm="forward")
        half = torch.einsum("k,bk...->b...",self.half_weight,cc[:,1:].imag)
        return cc[:,0].real,half

    def adjusted(self, raw, controls, columns=0):
        d = raw
        derivatives = None
        if columns:
            derivatives = torch.zeros_like(raw[:,:,None,:]).expand(-1,-1,columns,-1)
        for j,direction in enumerate(self.ctl):
            idx = j//2 if j<8 else j-4
            scale = .25 if j<8 else .5
            w = controls[:,idx,None,None]*scale*direction[None]
            g = cayley(w)
            d = rotate(g,d)
            if columns:
                derivatives = rotate(g[:,:,None,:],derivatives)
                if idx < columns:
                    generator = 2*scale/(1+(controls[:,idx]*scale)**2)
                    diff = torch.linalg.cross(direction[None].expand_as(d),d)*generator[:,None,None]
                    eye = torch.eye(columns,dtype=DT)[idx]
                    derivatives = derivatives+diff[:,:,None,:]*eye[None,None,:,None]
        if columns:
            return d,derivatives.transpose(-1,-2)
        return d

    def root(self, raw, fixed=None):
        width = 6 if fixed is None else 3
        x = raw.new_zeros((len(raw),width))
        eye = torch.eye(width,dtype=DT)
        for _ in range(ROOT_STEPS):
            ctl = x if fixed is None else torch.cat((x,fixed),dim=-1)
            uu,j = self.adjusted(raw,ctl,width)
            g,h = self.moments(uu-self.U0[None]); dg,dh = self.moments(j)
            e = torch.cat((g,h),dim=1) if width==6 else g
            deriv = torch.cat((dg,dh),dim=1) if width==6 else dg
            jt = deriv.transpose(1,2)
            lam = 1e-12+.01*(e*e).sum(dim=1)
            step = torch.linalg.solve(jt@deriv+lam[:,None,None]*eye, jt@e[:,:,None])[:,:,0]
            x = x-step/torch.sqrt(1+(step*step).sum(dim=1,keepdim=True))
        return x

    def anchor(self, words):
        r = self.raw(words)
        x = self.root(r)
        # The subsequently evaluated fibres perform the same three-variable root
        # for their actual fixed b, including at the two anchor stations.
        a = self.root(r,x[:,3:])
        d = self.adjusted(r,torch.cat((a,x[:,3:]),dim=-1))-self.U0[None]
        _,halfminusmean = self.moments(d)
        return x[:,3:],halfminusmean

    def coefficients(self, word, card, anchor):
        r = self.raw(word)
        bb,eh = anchor
        b = card@bb
        x = self.root(r,b)
        u = self.adjusted(r,torch.cat((x,b),dim=-1))-self.U0[None]
        cc = torch.fft.rfft(u,dim=1,norm="forward")[:,1:]
        # Subtract (pi/2)*sin(v) times the half-mean discrepancy at the two
        # anchors. Its positive Fourier coefficient is -i*pi/4. Omitting the
        # zero mode is the exact full closure correction for the finite word.
        e1 = cc[:,:1]+(1j*np.pi/4)*(card@eh)[:,None,:]
        cc = torch.cat((e1,cc[:,1:]),dim=1)
        return cc

    def evaluate_modes(self, cc, order):
        k = self.k
        if order == 0:
            # Primitive from 0 less one half of the integral from 0 to pi.
            cc = cc/(1j*k)[None,:,None]
            add = -(cc.real*(1+(-1.)**k)[None,:,None]).sum(dim=1)
        elif order == 1:
            add = cc.new_zeros(cc.shape[0],3).real
        else:
            add = cc.new_zeros(cc.shape[0],3).real
            cc = cc*(1j*k)[None,:,None]
        if self.uniform:
            spec = torch.cat((torch.zeros_like(cc[:,:1]),cc*self.shift[None,:,None]),dim=1)
            value = torch.fft.irfft(spec,n=len(self.v),dim=1,norm="forward")
        else:
            value = 2*torch.einsum("vk,bkj->bvj",self.E,cc).real
        return value+add[:,None,:]
