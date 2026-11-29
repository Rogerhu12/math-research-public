"""R856 radial position/parameter variations over the same two actual R850 semicircles."""
import numpy as np

import r805_complete_angular_position as angular
import r827_source_bound_whole_ring_and_material_jets as parent
import r856_complete_true_angular_gradient_and_energy as energy
import r856_closed_rational_radial_primitive as radial


class Names(parent.Names):
    @staticmethod
    def named(kind):
        return 'r856_'+kind[5:] if kind.startswith('r821_') else kind


class Rings(parent.Rings):
    """Both finite parent representations receive exactly the same world-space translation."""
    def __init__(self, material):
        super().__init__(material)
        self.mat = material
        self.p = Names(material.p)
        self.six_cache = {}

    def split(self,degree,q):
        q = np.asarray(q,float)
        if q.ndim != 1 or len(q)<2 or not np.isfinite(q).all():
            raise ValueError('Missing genuine R850 controls and return amplitude')
        self.mat.rings.split(degree,q[:-1])
        return q[:-1],q[-1:]

    def paid_six(self,ph,d,ref,b,side):
        """Exact intersections of a qualification grid whose original native six-jet array exists."""
        key=(ph,d,ref,self.mat.array_id(b)['sha256'],side)
        if key in self.six_cache:
            return self.six_cache[key]
        m,q=self.mat,b
        result=None
        for nr in (850,849,846,842,841,835,832,829,827):
            tag=f'r{nr}_actual_complete_native_half_six_jets'
            k=[ph,d,m.level,m.array_id(q),ref,side]
            if m.p.filename(tag,k).is_file():
                src=m.raw.field(ph,d,'qualification',ref)[1]['source']
                jets=m.p.get(tag,k,None)
                if jets.shape!=(6,len(src['ell']),len(src['sigma']),3):
                    raise ValueError('Different retained complete material-grid topology')
                result=(src['ell'],src['sigma'],jets,tag)
                break
            prev,extra=m.rings.split(d,q)
            if np.any(extra):
                break
            m,q=m.original,prev
        if len(self.six_cache)>3:
            self.six_cache.clear()
        self.six_cache[key]=result
        return result

    def half_six(self,ph,d,ref,b,side,sm,spec,ex):
        g=sm['source'];ss=g['sigma'];e=g['ell'][0]
        known=self.paid_six(ph,d,ref,b,side)
        out=np.empty((6,1,len(ss),3))
        used=np.zeros(len(ss),bool)
        tag=None
        if known is not None:
            E,S,jets,tag=known
            a=np.searchsorted(E,e)
            ix=np.minimum(np.searchsorted(S,ss),len(S)-1)
            if a<len(E) and E[a]==e:
                used=S[ix]==ss
                out[:,0,used]=jets[:,a,ix[used]]
        missing=np.flatnonzero(~used)
        if len(missing):
            sub=angular.cut(sm,np.array([0]),missing)
            out[:,:,missing]=self.mat.rings.position(ph,d,ref,b,sub,spec,ex[:,:,missing],side,True)
        return dict(jets=out,reused=np.flatnonzero(used),new=missing,original_unit=tag)

    def station(self,ph,d,b,j,cols=None):
        ref = 2
        g = self.mat.rings.grid(ref)
        full = g['sigma']
        if full[0]!=0. or full[-1]!=2*self.parent.half or not np.any(full==self.parent.half):
            raise ValueError('Incomplete original angular integration circle')
        e = float(radial.KNOTS[j])
        key = self.key(ph,d,ref,b)+[int(radial.NUMERATORS[j]),radial.DENOMINATOR,
                                     self.parent.array_id(full)]
        name = 'r856_shared_material_station_true_R850_six_and_area_derivative'
        def gather(span):
            width = () if span is None else (span[1]-span[0],)
            ans = np.empty((6,1,len(full),3)+width)
            h = np.empty((1,len(full)))
            hu = np.empty_like(h)
            for side,mask,rev,sm,spec,ex in self.mat.rings.native_args(ph,d,ref,g,e):
                if not np.any(mask):
                    continue
                sk = key+[side,None if span is None else list(span)]
                def physical():
                    if span is None:
                        return self.half_six(ph,d,ref,b,side,sm,spec,ex)
                    raw=self.mat.rings.columns(ph,d,ref,b,sm,spec,ex,side,*span,True)
                    return dict(jets=raw)
                loc = self.p.get('r856_actual_station_native_half_six_or_control_interval',sk,physical)['jets']
                pos = loc[:,:,rev].copy()
                if side==-1:
                    ax = np.array([1.,-1.,-1.]).reshape((1,1,1,3)+(1,)*len(width))
                    pos *= ax
                    if span is None:
                        pos[0,:,:,1:] += 2*self.build.target(ph).origin
                ans[:,:,mask] = pos
                source = sm['source']
                sj = source['source']
                h[:,mask] = source['h'][:,rev]
                hu[:,mask] = (np.sum(sj[2]*sj[4],axis=-1)/source['h'])[:,rev]
            return dict(jets=ans,h=h,hu=hu)
        if self.p.filename(name,key).is_file():
            data=self.p.get(name,key,None)
        else:
            assembled=gather(None)
            data=self.p.get(name,key,lambda:assembled)
        tag='r856_true_full_material_D_and_Du_at_shared_rational_knot'
        ck=key+[None if cols is None else list(cols)]
        if self.p.filename(tag,ck).is_file():
            return self.p.get(tag,ck,None)
        direction=gather(cols)['jets'] if cols is not None else None
        def moment():
            if cols is None:
                z=energy.moments(full,data['jets'],data['h'],data['hu'])
                return dict(D=z['D'][0],Du=z['Du'][0])
            # Every column differentiates the same finite parent and same angular form.
            z=[energy.moments(full,data['jets'],data['h'],data['hu'],direction[...,i])
               for i in range(direction.shape[-1])]
            return dict(D=np.stack([v['D'][0] for v in z],axis=-1),
                        Du=np.stack([v['Du'][0] for v in z],axis=-1))
        return self.p.get(tag,ck,moment)

    def profile(self,ph,d,b,cols=None):
        key=self.key(ph,d,2,b)+[None if cols is None else list(cols)]
        kind='r856_one_shared_compact_primitive_and_all_q_responses'
        if self.p.filename(kind,key).is_file():
            return self.p.get(kind,key,None)
        station=[self.station(ph,d,b,j,cols) for j in range(len(radial.KNOTS))]
        return self.p.get(kind,key,lambda:radial.full_gradient_return(
            np.stack([z['D'] for z in station]),np.stack([z['Du'] for z in station])))

    def increment(self,ph,d,ref,q,e,s,cols=None,second=True):
        b,z=self.split(d,q)
        t=float(z[0])
        e,s=np.asarray(e),np.asarray(s)
        width=() if cols is None else (cols[1]-cols[0],)
        out=np.zeros((6 if second else 3,len(e),len(s),3)+width)
        if cols is not None and not 0<=cols[0]<cols[1]<=len(q):
            raise IndexError('Outside the actual parent and added return amplitude')
        if not np.any((e>radial.KNOTS[0])&(e<radial.KNOTS[-1])):
            return out
        if cols is None:
            if t==0.:
                return out
            field=t*radial.evaluate(self.profile(ph,d,b)['trace'],e)
        else:
            lo,hi=cols
            field=np.zeros((3,len(e),2,hi-lo))
            stop=min(hi,len(b))
            if lo<stop and t!=0.:
                field[...,:stop-lo]=t*radial.evaluate(self.profile(ph,d,b,(lo,stop))['trace'],e)
            if lo<=len(b)<hi:
                field[...,len(b)-lo]=radial.evaluate(self.profile(ph,d,b)['trace'],e)
        for k,i in ((0,0),(1,1),(3,2)):
            if k<len(out):
                out[k,:,:,1:]=field[i,:,None]
        return out
