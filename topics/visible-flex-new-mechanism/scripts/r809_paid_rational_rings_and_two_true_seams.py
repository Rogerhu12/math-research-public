"""R809. Read native R799 rows at identical material angles and sew true six-jet traces.

The previous independent angular mesh has at least 8*d+1 points. The
rational numerators below come from actual R799 ordinary output. All Fourier
identities are for the finite mathematical representative. Float truncation,
the stored density and all recovered mesh samples are independently compared.
"""
import numpy as np
from r809_one_frame_world_surface import angular,smooth_r

POWERS=(0,1,1,3,3,3)
BANDS=(1,2,1,4,3,2)


def coefficients(value):
    return np.fft.fft(value,axis=0)/len(value)


def retained(v,degree):
    c=coefficients(v)
    f=np.fft.fftfreq(len(c),1/len(c))
    high=abs(f)>degree
    defect=float(np.sum(abs(c[high])))
    c[high]=0.
    return c,defect


def ev(c,f,x,k=0):
    return angular(c[None,:,:],f,np.asarray(x),k)[0]


class TrueRing:
    """One true positive ordinary cut or paid radius; no new geometry is inferred from a cap endpoint."""
    def __init__(self,r,material_phi,stored_j,unscaled,degree):
        p=np.asarray(material_phi,float);self.r=float(r)
        if self.r<=0. or p.ndim!=1 or len(p)%2==0 or len(p)<8*degree+1:
            raise ValueError('Original independent radius/8d angular lattice is missing.')
        if np.shape(unscaled)!=(6,len(p),3) or np.shape(stored_j)!=p.shape:
            raise ValueError('Incomplete native six jets or angular derivative.')
        self.f=np.fft.fftfreq(len(p),1/len(p))
        self.node=2*np.pi*np.arange(len(p))/len(p)
        self.h,lost=retained((p-self.node)[:,None],degree)
        self.j=1.+ev(self.h,self.f,self.node,1)[:,0]
        lb=self.j.min()-(np.pi/len(p))**2*np.sum(abs(self.f)**3*abs(self.h[:,0]))/2
        if not np.isfinite(lb) or lb<=0.:
            i=int(np.argmin(self.j));raise FloatingPointError(f'Positive ring inverse unclosed at r={r:.17g}, J_lower={lb:.17g}, native minimum J={self.j[i]:.17g}, psi={self.node[i]:.17g}.')
        self.j_lower=float(lb)
        self.num=[];loss=[];back=[]
        for y,e,b in zip(unscaled,POWERS,BANDS,strict=True):
            c,err=retained(np.asarray(y)*self.j[:,None]**e,b*degree)
            self.num.append(c);loss.append(err)
            back.append(float(np.max(np.linalg.norm(ev(c,self.f,self.node)/self.j[:,None]**e-y,axis=-1))))
        self.diagnostics=dict(material_angle_above_degree=lost,
            stored_density_difference=float(np.max(abs(self.j-np.asarray(stored_j)))),
            numerator_tail_l1=loss,original_label_six_roundtrip=back,
            estimated_all_angle_positive_margin=self.j_lower)

    def invert(self,phi):
        phi=np.asarray(phi,float)
        v0=float(np.sum(self.h[:,0]).real)
        target=v0+np.mod(phi-v0,2*np.pi)
        lo=np.zeros_like(phi);hi=lo+2*np.pi;x=np.clip(target-v0,0.,2*np.pi)
        for _ in range(64):
            d=x+ev(self.h,self.f,x)[:,0]-target
            if np.max(abs(d))<2.e-14:
                break
            lo=np.where(d<0,x,lo);hi=np.where(d>0,x,hi)
            trial=x-d/(1.+ev(self.h,self.f,x,1)[:,0])
            x=np.where(abs(d)<2.e-15,x,np.where((lo<trial)&(trial<hi),trial,(lo+hi)/2))
        err=np.max(abs(x+ev(self.h,self.f,x)[:,0]-target))
        if not np.isfinite(err) or err>1.e-11:
            raise ArithmeticError('Material angle inversion failed on a true recorded circle.')
        return x,float(err)

    def read(self,phi,indices=(0,1,2,3,4,5),angular_order=0):
        """Return d_phi^j of each declared unscaled material derivative, j=0..2."""
        if angular_order not in (0,1,2):
            raise ValueError('Unsupported native angle derivative.')
        x,err=self.invert(phi)
        j=1.+ev(self.h,self.f,x,1)
        jp=ev(self.h,self.f,x,2) if angular_order else None
        jpp=ev(self.h,self.f,x,3) if angular_order==2 else None
        values=[]
        for idx in indices:
            e=POWERS[idx];c=self.num[idx]
            v=ev(c,self.f,x);scale=j**(-e);y=v*scale;cols=[y]
            if angular_order:
                vp=ev(c,self.f,x,1);sr=-e*scale*jp/j
                yp=vp*scale+v*sr
                cols.append(yp/j)
            if angular_order==2:
                srr=scale*(e*(e+1)*(jp/j)**2-e*jpp/j)
                ypp=ev(c,self.f,x,2)*scale+2*vp*sr+v*srr
                cols.append(ypp/j**2-yp*jp/j**3)
            values.append(cols)
        return np.asarray(values),err


def paid_row(saved,row,r,degree):
    data=[np.asarray(q[row]) for q in saved['six']]
    raw=(data[0],data[1],r*data[2],data[3],r*data[4],r*r*data[5])
    return TrueRing(r,saved['material_labels'][row],saved['physical_J'][row],raw,degree)


def developed_row(surface,r):
    C=surface.coefficients([r])
    d=len(surface.frequency)//2;n=8*d+5
    psi=2*np.pi*np.arange(n)/n
    f=lambda row,k:angular(row,surface.frequency,psi,k)[0]
    y,yr,yrr,yp,yrp,ypp=f(C[0],0),f(C[1],0),f(C[2],0),f(C[0],1),f(C[1],1),f(C[0],2)
    j=1.+yp[:,:1];n0=-yr[:,:1]/j
    if np.min(j)<=0.:
        i=int(np.argmin(j[:,0]));raise FloatingPointError(f'Nonpositive actual cut at r={r:.17g}, J={j[i,0]:.17g}, psi={psi[i]:.17g}.')
    X,Xr,Xrr,Xp,Xrp,Xpp=[q[:,1:] for q in (y,yr,yrr,yp,yrp,ypp)]
    Fp=Xp/j
    jets=(X,Xr+n0*Xp,Fp,Xrr+2*n0*Xrp+n0*n0*Xpp-
          (yrr[:,:1]+2*n0*yrp[:,:1]+n0*n0*ypp[:,:1])*Fp,
          (Xrp+n0*Xpp-(yrp[:,:1]+n0*ypp[:,:1])*Fp)/j,
          (Xpp-ypp[:,:1]*Fp)/j**2)
    return TrueRing(r,psi+y[:,0],j[:,0],jets,d)


def jets_after_pose(ring,phi,pose):
    Q,c,spin=pose
    Q=np.asarray(Q,float);c=np.asarray(c,float)
    if Q.shape!=(3,3) or c.shape!=(3,) or not np.isfinite(Q).all() or np.linalg.norm(Q.T@Q-np.eye(3))>1.e-10 or np.linalg.det(Q)<=0.:
        raise ValueError('Expected an actual proper constant cap pose and translation.')
    z,err=ring.read(phi+float(spin),(0,1,3),2)
    z=z@Q.T
    z[0,0]+=c
    return z,err


class SewnSurface:
    """Correct the true material radial traces at two positive cuts in physical space.

    Geometry in between is free. In dilating a seam a new genuine comparison
    against the whole unaffected deep piece is needed for curvature and reach.
    """
    def __init__(self,ordinary,inner,outer,inner_width,outer_width,inner_pose,outer_pose):
        a,b=ordinary.a,ordinary.b
        if inner.r!=a or outer.r!=b or min(inner_width,outer_width)<=0. or inner_width+outer_width>b-a:
            raise ValueError('Mismatched true positive material cuts or widths.')
        self.base=ordinary
        self.cuts=((-1,inner,developed_row(ordinary,a),inner_width,inner_pose),
                   (1,outer,developed_row(ordinary,b),outer_width,outer_pose))

    def read(self,r,phi):
        r=np.atleast_1d(np.asarray(r,float));phi=np.asarray(phi,float)
        data=self.base.read(r,phi);raw=[q.copy() for q in data['unscaled']]
        diagnostics=[]
        for side,old,new,h,pose in self.cuts:
            pivot=old.r
            ids=np.flatnonzero((r<=pivot+h) if side==-1 else (r>=pivot-h))
            if not len(ids):
                continue
            target,eo=jets_after_pose(old,phi,pose)
            truth,en=new.read(phi,(0,1,3),2)
            correction=target-truth
            delta=(r[ids]-pivot)[:,None,None]
            start,stop=(pivot,pivot+h) if side==-1 else (pivot-h,pivot)
            m,d,e=smooth_r(r[ids],start,stop)
            w,wr,wrr=[v[:,None,None] for v in ((1-m,-d,-e) if side==-1 else (m,d,e))]
            for pos,(rd,ad) in enumerate(((0,0),(1,0),(0,1),(2,0),(1,1),(0,2))):
                a,b,c=correction[:,ad]
                value=a+delta*b+delta**2*c/2
                if rd==0:
                    out=w*value
                elif rd==1:
                    out=wr*value+w*(b+delta*c)
                else:
                    out=wrr*value+2*wr*(b+delta*c)+w*c
                raw[pos][ids]+=out
            diagnostics.append(dict(side=side,origin_inverse=eo,new_inverse=en,
                observed_trace_differences=np.max(np.linalg.norm(correction,axis=-1),axis=2)))
        rad=r[:,None,None]
        data.update(unscaled=tuple(raw),six=(raw[0],raw[1],raw[2]/rad,raw[3],raw[4]/rad,raw[5]/rad**2),
                    actual_positive_seam_comparisons=diagnostics)
        return data
