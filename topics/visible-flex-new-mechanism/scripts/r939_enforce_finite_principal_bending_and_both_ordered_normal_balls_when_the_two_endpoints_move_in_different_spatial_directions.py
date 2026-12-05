"""Exchange the finite Schur support cuts for separate true ambient displacements."""
import numpy as np
import r939_exchange_all_sampled_double_curvature_pencils_and_physical_ordered_ball_chords_in_a_finite_one_direction_spatial_step as old

solve=old.solve
cone=old.cone


class Pairs(old.Pairs):
    def site(self,i):
        n=len(self.ids)+len(self.hard[0]);p=i%n
        mirror=np.ones(3) if i<n else self.signs
        m=self.frame.b.size;f=np.zeros(m);dn=np.zeros((m,3));e=np.zeros(3)
        if p<len(self.ids):
            j=self.ids[p];k,axis,value,g,_=self.frame.b.site(j)
            if k>=0:
                e=axis*mirror;N=self.frame.F['N'][j];sl=slice(6*k,6*k+6)
                f[sl]=value;dn[sl]=((g@axis)[:,None]*N-(N@axis)*g)*mirror
        return e,f,dn

    def read(self,Y,number):
        old=self.par;Z=self.pack(Y);i=self.i;j=self.j
        d=Z['X'][j]-Z['X'][i];d0=old['X'][j]-old['X'][i]
        a0=old['area_factor'][i];c=a0[:,None]*d0
        ell=(Z['n'][i]*old['N'][i]).sum(axis=1)
        if np.min(ell)<=0:return -1e3,-1e3,[]
        if not hasattr(self,'tables'):
            unique=np.unique(np.r_[i,j]);self.tables={int(p):self.site(p) for p in unique}
        ei=np.array([self.tables[p][0] for p in i]);ej=np.array([self.tables[p][0] for p in j])
        # Unit axes are reflected on the lower half; inactive (hard) endpoints use zero axes.
        cross=np.any(ei!=0,axis=1)&np.any(ej!=0,axis=1)&~np.all(ei==ej,axis=1)&~np.all(ei==-ej,axis=1)
        dn=Z['n'][i]-old['n'][i]
        A=(dn*ej).sum(axis=1)
        square=(ej*ej).sum(axis=1)
        B=((Z['X'][j]-old['X'][j])*ej).sum(axis=1)/np.where(square>0,square,1.)
        lin=(old['n'][i]*d).sum(axis=1)+(dn*d0).sum(axis=1)
        base=2*(c*d).sum(axis=1)-(c*c).sum(axis=1)/ell
        normal=(Z['n'][i]*d).sum(axis=1)
        tau=self.frame.op['young_length'];tt=np.sqrt(tau)
        margins=[];real=[]
        for sg in (-1,1):
            m=base+sg*2*self.r*lin-self.r*.5*(tt*A-sg*B/tt)**2*cross
            margins.append(m/a0)
            real.append((d*d).sum(axis=1)+sg*2*self.r*normal/Z['area_factor'][i])
        M=np.stack(margins,axis=1);cuts=[]
        for flat in np.argsort(M,axis=None)[:number]:
            k,o=np.unravel_index(flat,M.shape);val=M[k,o]
            if val>=-2e-10:break
            ii=i[k];jj=j[k];sg=2*o-1
            ei0,fi,nd=self.tables[ii];ej0,fj,_=self.tables[jj]
            D=fj[:,None]*ej0-fi[:,None]*ei0
            g=2*(D@c[k])+((c[k]@c[k])/ell[k]**2)*(nd@old['N'][ii])
            g+=sg*2*self.r[k]*(D@old['n'][ii]+nd@d0[k])
            if cross[k]:g-=self.r[k]*(tt*A[k]-sg*B[k]/tt)*(tt*(nd@ej0)-sg*fj/tt)
            cuts.append((val,g/a0[k]))
        return float(np.min(M)),float(np.min(real)),cuts


def finite(st,P,Y,pairs,budget,count):
    ms,ell,vs=cone.bend_margins(P,Y,budget,True)
    if ell.min()<=0:return dict(bending=-1e3,chord=-1e3,orientation=float(ell.min())),[]
    worst=np.unravel_index(ms.argmin(),ms.shape);cuts=[];bins=set()
    for k in np.argsort(ms,axis=None):
        i,sg=np.unravel_index(k,ms.shape)
        if ms[i,sg]>=-1e-8 or len(cuts)>=count:break
        site=tuple(np.floor(12*P['X'][i]).astype(int))+(sg,)
        if site in bins:continue
        bins.add(site);p,e,_,fg,hh=st.b.site(i)
        if p<0:continue
        F=st.F;g=np.zeros(st.b.size)
        g[6*p:6*p+6]=cone.bend_cut(P,Y,i,1 if sg else -1,vs[i,sg],e,budget,fg,hh,F['T'][i],F['N'][i],F['II'][i])
        cuts.append((ms[i,sg],g))
    chord,actual,extra=pairs.read(Y,count)
    return dict(bending=float(ms[worst]),chord=chord,actual_calibrated_ball=actual,orientation=float(ell.min()),
        curvature_site=[int(worst[0]),int(worst[1])],pair_count=len(pairs.i)),cuts+extra
