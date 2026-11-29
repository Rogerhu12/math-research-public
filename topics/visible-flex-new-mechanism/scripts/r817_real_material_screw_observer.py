"""Native R817 material adapter for both the R805 position and a literal R811 position."""
import numpy as np
import r775_same_position_primitive as gram
import r802_two_half_gram_operator as paired
import r805_complete_angular_position as angular
import r811_three_gram_rows_and_nested_full_operator as marked
import r811_finite_amplitudes_on_the_three_original_material_grids as warm
import r817_world_screw_and_all_position_jets as move
import r817_complete_screw_gram_quartics as polynomial


AXES=np.array([1.,-1.,-1.])


class Material:
    """host provides the previously frozen R811 read-through view and its original donor records."""
    def __init__(self,host):
        self.host=host;self.raw=host.raw;self.p=host.p;self.level=host.level;self.build=host.build
        self.array_id=host.array_id;self.half=host.half

    def parts(self,d,q):
        q=np.asarray(q,float);n=angular.count(d,self.half)
        if len(q) not in (n+6,n+7):raise ValueError('Unrecognized actual R817 chart dimension.')
        return q[:-6],q[-6:],len(q)==n+7

    def canonical(self,d,p):
        return p[:-1] if len(p)==angular.count(d,self.half)+1 and p[-1]==0. else p

    def origin(self,ph):
        return np.r_[0.,self.build.target(ph).origin]

    def native_base(self,ph,d,purpose,ref,p):
        if len(p)==angular.count(d,self.half):
            return self.raw.reading(ph,d,purpose,ref,p)
        return marked.reading(self.host,ph,d,purpose,ref,p)

    def base_jets(self,ph,d,ref,p,sample,spec,extra,side,second):
        marked_chart=len(p)==angular.count(d,self.half)+1
        core=p[:-1] if marked_chart else p
        out=angular.evaluate(sample,spec,d,core,extra,side,second)
        if marked_chart and p[-1]!=0.:
            g=sample['source']
            out+=p[-1]*self.host.rings.displacement(ph,d,ref,core,g['ell'],g['sigma'],side,second)
        return out

    def base_columns(self,ph,d,ref,p,sample,spec,extra,side,i,j,second):
        if len(p)==angular.count(d,self.half):
            return angular.column_array(sample,spec,d,extra,side,i,j)[:6 if second else 3]
        return self.host.rings.jet_columns(ph,d,ref,p,sample,spec,extra,side,i,j,second)

    def source(self,ph,d,purpose,ref,p,i,j,second):
        p=self.canonical(d,p)
        spec,sm,ex=self.raw.field(ph,d,purpose,ref);grid=sm['source']
        ii,jj=np.asarray(i,int),np.asarray(j,int)
        sub=angular.cut(sm,ii,jj);extra=ex[:,ii[:,None],jj[None,:]]
        key=[ph,d,self.level,purpose,ref,self.array_id(p),self.array_id(grid['ell'][ii]),
             self.array_id(grid['sigma'][jj]),second]
        def true_jets():
            return np.stack([self.base_jets(ph,d,ref,p,sub,spec,extra,side,second) for side in (1,-1)])
        # Reuse an original six-jet qualification if it exactly matches these material labels.
        n=angular.count(d,self.half);marked_chart=len(p)==n+1
        was_marked=marked_chart and p[-1]!=0.
        basekey=[ph,d,self.level,self.array_id(p if was_marked else p[:n]),ref]
        if purpose=='qualification':
            oldname=('r811_actual_both_halves_all_native_five_derivatives' if was_marked
                     else 'r802_both_actual_halves_and_six_physical_boundary_jets')
            if self.p.filename(oldname,basekey).is_file():
                saved=self.p.get(oldname,basekey,None)
                if 'plus' in saved and 'minus' in saved:
                    return np.stack([saved[k][:6 if second else 3,ii[:,None],jj[None,:]] for k in ('plus','minus')])
        return self.p.get('r817_base_world_material_operands_in_native_half_frames',key,true_jets)

    def matrices(self,e,x,cols=()):
        k=[self.array_id(e),self.array_id(x),list(cols)]
        return self.p.get('r817_same_exp_and_all_requested_Frechet_derivatives',k,
                          lambda:move.matrices(e,x,cols))

    def on_true_point_set(self,ph,d,ref,q,sample,spec,extra,side,second=True):
        p,x,_=self.parts(d,q);src=self.base_jets(ph,d,ref,p,sample,spec,extra,side,second)
        if not np.any(x):return src
        origin=self.origin(ph);ell=sample['source']['ell']
        y=move.world(src,origin[1:],side)
        out=move.world(move.real_position(y,origin,self.matrices(ell,x)),origin[1:],side)
        unchanged=(ell<=move.LEFT)|(ell>=move.RIGHT)
        out[:,unchanged]=src[:,unchanged]
        return out

    def direction_set(self,ph,d,ref,q,sample,spec,extra,side,lo,hi,second=True):
        p,x,_=self.parts(d,q);k=len(p);g=sample['source'];o=self.origin(ph)
        if not 0<=lo<hi<=k+6:raise ValueError('Invalid complete R817 control interval.')
        cols=tuple(range(max(0,lo-k),max(0,hi-k)))
        mats=self.matrices(g['ell'],x,cols);pieces=[]
        if lo<min(hi,k):
            base=self.base_columns(ph,d,ref,p,sample,spec,extra,side,lo,min(hi,k),second)
            if not np.any(x):pieces.append(base)
            else:
                # Direction vectors have zero homogeneous coordinate in either half.
                if side==-1:base=base*AXES[None,None,None,:,None]
                out=move.old_directions(base,mats)
                if side==-1:out*=AXES[None,None,None,:,None]
                pieces.append(out)
        if cols:
            src=self.base_jets(ph,d,ref,p,sample,spec,extra,side,second)
            src=move.world(src,o[1:],side);out=move.new_directions(src,o,mats)
            if side==-1:out*=AXES[None,None,None,:,None]
            pieces.append(out)
        return np.concatenate(pieces,axis=-1) if len(pieces)>1 else pieces[0]

    def grid_model(self,ph,d,purpose,ref,p):
        p=self.canonical(d,p)
        key=[ph,d,self.level,purpose,ref,self.array_id(p)]
        kind='r817_all_28_physical_monomials_on_one_original_grid'
        if self.p.filename(kind,key).is_file():return self.p.get(kind,key,None)
        base=self.native_base(ph,d,purpose,ref,p);spec,sm,ex=self.raw.field(ph,d,purpose,ref)
        g=sm['source'];e,s=g['ell'],g['sigma'];j=np.arange(len(s));o=self.origin(ph)
        active=np.flatnonzero((e>move.LEFT)&(e<move.RIGHT));L=base['one_length'];zs=[]
        for start in range(0,len(active),8):
            i=active[start:start+8];k=key+[self.array_id(e[i])]
            def part():
                src=self.source(ph,d,purpose,ref,p,i,j,False)
                ret=[]
                for h,side in enumerate((1,-1)):
                    st=base['halves'][h];S=side==1
                    if np.any(st['fixed'][i]):raise ValueError('Free R817 window meets a forced material point.')
                    P=move.world(src[h],o[1:],side)[0]
                    W=st['W'][i] if S else st['W'][i]*AXES
                    T=st['T'][i] if S else st['T'][i]*AXES
                    old=base['raw'][h*L:h*L+3*len(e)*len(s)].reshape(len(e),len(s),3)[i]
                    ret.append(polynomial.gram_piece(P,W,T,old[...,0],old[...,1],
                               move.window(e[i])[1][:,None]/g['b'][i],o))
                return ret
            zs.extend(self.p.get('r817_native_coefficient_and_all_mixed_products',k,part))
        return self.p.get(kind,key,lambda:polynomial.assemble(base['raw'],zs))

    def reading(self,ph,d,purpose,ref,q):
        p,x,_=self.parts(d,q);base=self.native_base(ph,d,purpose,ref,p)
        if not np.any(x):return base
        canonical=self.canonical(d,p);k=[ph,d,self.level,purpose,ref,self.array_id(np.r_[canonical,x])]
        name='r817_actual_positions_four_grid_Gram_and_forced_rows'
        if self.p.filename(name,k).is_file():return self.p.get(name,k,None)
        spec,sm,ex=self.raw.field(ph,d,purpose,ref);g=sm['source'];e,s=g['ell'],g['sigma']
        ids=np.flatnonzero((e>move.LEFT)&(e<move.RIGHT));js=np.arange(len(s));o=self.origin(ph)
        L=base['one_length'];n=3*len(e)*len(s);changed=[]
        for start in range(0,len(ids),8):
            i=ids[start:start+8];src=self.source(ph,d,purpose,ref,p,i,js,False);mat=self.matrices(e[i],x)
            sub=angular.cut(sm,i,js)
            def actual():
                r=[]
                for h,side in enumerate((1,-1)):
                    y=move.world(src[h],o[1:],side)
                    z=move.world(move.real_position(y,o,mat),o[1:],side)
                    raw,t=gram.gram(sub,z)
                    if np.any(t['fixed']):raise ValueError('Unexpected constrained point in moving window.')
                    r.append(dict(G=raw.reshape(len(i),len(s),3),T=t['T'],W=t['W']))
                return r
            changed.append((i,self.p.get('r817_actual_moved_position_residual_tile',k+[self.array_id(e[i])],actual)))
        def total():
            halves=[]
            for h in range(2):
                raw=base['raw'][h*L:(h+1)*L].copy();refold=base['halves'][h]
                G=raw[:n].reshape(len(e),len(s),3);T=refold['T'].copy();W=refold['W'].copy()
                for i,z in changed:
                    G[i]=z[h]['G'];T[i]=z[h]['T'];W[i]=z[h]['W']
                peak=np.max(abs((G[...,0]+G[...,2])*.5)+np.hypot((G[...,0]-G[...,2])*.5,G[...,1]))
                st=dict(T=T,W=W,fixed=refold['fixed'],full_Gram_max=float(peak),
                        Gram_component_maxima=np.max(abs(G),axis=(0,1)),position_max=refold['position_max'],
                        rms=float(np.sqrt((raw@raw)/L)))
                halves.append(dict(raw=raw,stats=st))
            return paired.measure(sm,spec,d,q,ex,tuple(halves))
        return self.p.get(name,k,total)

    def finite_trials(self,ph,d,p,limit):
        canonical=self.canonical(d,p);key=[ph,d,self.level,self.array_id(canonical),limit]
        S=np.stack([self.grid_model(ph,d,purpose,ref,p)['matrix'] for purpose,ref in warm.GRIDS])
        opt=self.p.get('r817_complete_four_grid_finite_six_coordinate_screw_trials',key,
                       lambda:polynomial.candidates(S,limit))
        measured=[]
        for x in opt['actual_candidates']:
            q=np.r_[p,x];read=[self.reading(ph,d,k,r,q) for k,r in warm.GRIDS]
            actual=np.array([z['rms']**2 for z in read]);pred=polynomial.eval_all(S,x)[0]
            err=float(np.max(abs(actual-pred)))
            if err>3.e-10*max(1.,float(np.max(abs(pred))),float(np.max(abs(actual)))):
                raise ArithmeticError('Full screw polynomial and observed actual physical positions differ.')
            measured.append(dict(q=q,readings=self.raw.short(read),rms_squared=actual,
                                 predicted=pred,comparison_error=err,maximum=max(z['maximum'] for z in read)))
        return self.p.get('r817_all_four_grid_comparisons_of_the_real_screw_positions',key+[len(p)],lambda:measured)
