"""Supplement full working energies with geometry at the independent peaks and their neighbors."""
import numpy as np
import r939_cover_the_actual_marked_stretch_peaks_by_time_local_spatial_shears_with_prescribed_first_and_second_forms as timed


class Probe:
    def __init__(self,F,m,j,definition,op):
        G0=F['reference_G'];W=np.linalg.inv(np.linalg.cholesky(G0))
        mu=np.linalg.eigvalsh(W@F['G']@W.transpose(0,2,1))
        peak=np.max(abs(F['K']),axis=1);err=np.max(abs(mu-1),axis=1)
        top=[np.argsort(-peak)[:280],np.argsort(-err)[:280],np.argsort(mu[:,0])[:190]]
        for p,r in zip(*definition[0][:2]):
            dist=np.linalg.norm(F['X']-p,axis=1);ix=np.flatnonzero(dist<r*1.12)
            if len(ix):top.extend((ix[np.argsort(-peak[ix])[:50]],ix[np.argsort(-err[ix])[:50]],ix[np.argsort(dist[ix])[:35]]))
        ids=np.unique(np.concatenate(top));self.ids=ids;self.j=j
        self.F={k:F[k][ids] for k in ('X','T','G','II','N','K')}
        self.b=timed.prior.patch.Patches(self.F,definition[0]);g=timed.gates(j/16,definition[1])
        self.b.data=[(ind,v*g[k],G*g[k],h*g[k]) for k,(ind,v,G,h) in enumerate(self.b.data)]
        self.W=W[ids];self.x=m.d['x'][ids];self.u=(m.d['u'][ids]-j*2*np.pi/64)%(2*np.pi);self.r=op['r']

    def read(self,q,full):
        Y=self.b.read(q);F=self.F
        mu,ev=np.linalg.eigh(self.W@Y['G']@self.W.transpose(0,2,1));V=self.W.transpose(0,2,1)@ev
        K=Y['K'];ka=np.max(abs(K),axis=1);ma=np.max(abs(np.log(mu)),axis=1)
        rec=dict(peak=float(np.max(ka)),gram=float(np.max(abs(mu-1))),loggram=float(np.max(ma)))
        rows=[]
        if full:
            for kind,val in ((1,ka),(2,ma)):
                pool=np.argsort(-val)[:30]
                for i in pool:
                    p,e,fb,fg,hh=self.b.site(i)
                    for k in (0,1):
                        row=np.zeros(self.b.size)
                        if kind==1:
                            v=Y['V'][i,:,k];kap=K[i,k];v0=v@F['T'][i];v1=v@Y['T'][i]
                            if p>=0:
                                n1=(fg@e)[:,None]*F['N'][i]-(e@F['N'][i])*fg
                                d1=(v@F['II'][i]@v)*(fg@e)-(F['N'][i]@e)*np.einsum('i,mij,j->m',v0,hh,v0)
                                row[6*p:6*p+6]=self.r*np.sign(kap)*((d1-kap*(n1@Y['N'][i]))/Y['area_factor'][i]-2*kap*(v1@e)*(fg@v0))
                            rows.append((kind,float(self.r*abs(kap)-1),row))
                        else:
                            v=V[i,:,k];w=mu[i,k]
                            if p>=0:
                                row[6*p:6*p+6]=2*np.sign(np.log(w))/w*(v@Y['T'][i]@e)*(fg@(v@F['T'][i]))
                            rows.append((kind,float(abs(np.log(w))),row))
        return rec,rows


class Frame(timed.Frame):
    def read(self,C,full=False,fixed=None,use_archive=False):
        rec,rows,Y,en,q=super().read(C,full,fixed,use_archive)
        if getattr(self,'probe',None) is not None:
            supplement,extra=self.probe.read(q,full);rec['fine_geometry_subset']=supplement
            for field in ('peak','gram','loggram'):rec[field]=max(rec[field],supplement[field])
            if full:
                ag=self.area_gradient(Y['N']);av=ag@self.cal
                rows.extend((k,v,r-(r@self.cal/av)*ag) for k,v,r in extra)
        return rec,rows,Y,en,q
