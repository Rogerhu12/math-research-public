"""Charged physical rows for R772. The donor ray identity is independent of q and the angular grid."""
from fractions import Fraction
import numpy as np
from r758_material_jet_and_angles import J
from r738_negative_tail_and_macro_source import FIRST,RATIO
from r772_paid_true_ray import BASE_LENGTH,REFERENCE,RATIOS
from r772_joint_physical_rays import JointRay,prepare_donors
from r772_infinite_ray_bounds import finite_cell,whole_tail,NAMES
from r772_exact_cap_gauge import polar_mode_jet


RAY_DEGREES={(-1,2):77202,(-1,3):77203,(1,2):77212,(1,3):77213}


def augmented_labels(native):
    return list(native)+[(code,j,p) for (_,j),code in RAY_DEGREES.items() for p in ('cos','sin')]


class RayPool:
    def __init__(self,donor_directory,original_manifest,book):
        originals=prepare_donors(donor_directory,original_manifest)
        self.book=book
        self.rays={}
        self.bounds={}
        self.memo={}
        for side,mode in RAY_DEGREES:
            self.rays[side,mode]=JointRay(originals,self.once,side,mode)
    def once(self,key,fn):
        return self.book.direct_once('r772_'+key,fn)
    def hull(self,side,mode,first):
        key=(side,mode,first)
        if key in self.bounds:
            return self.bounds[key]
        ray=self.rays[side,mode]
        far=whole_tail(ray,max(0,first),self.once)
        others=[self.once(ray.key(n)+'_new_all_partial_field_upper_v2',
                          lambda n=n:finite_cell(ray,n)) for n in range(first,0)]
        all_bounds=[far,*others]
        bound={name:np.nextafter(max(float(z['field_hulls'][name]) for z in all_bounds),np.inf)
               for name in NAMES}
        if not np.isfinite(list(bound.values())).all():
            raise ArithmeticError('The original finite and infinite material field hull overflowed.')
        self.bounds[key]=bound
        return bound

    def field(self,grid,mat,depth):
        r=np.asarray(grid.r)
        w,wp=-np.asarray(mat['w']),-np.asarray(mat['wp'])
        rows,metadata={},{}
        for (side,mode),code in RAY_DEGREES.items():
            ray=self.rays[side,mode]
            bound=self.hull(side,mode,ray.first)
            outer=self.hull(side,mode,depth)
            scale=max(1.,bound['B'],bound['D'])
            if scale<=0 or not np.isfinite(scale):
                raise ArithmeticError('Invalid physical basis normalization.')
            vals=np.zeros((4,len(r)))
            bad=0
            # At t=.90 the cap-to-interior transition is already C2-flat.
            # The real Fourier row is needed precisely where chi>0.
            selected=[]
            for i,x in enumerate(r):
                z=Fraction(float(x))
                mother_x=side*(REFERENCE-z/RATIOS[side])
                if x not in (.075,.22) and 0<mother_x<Fraction(91,100)*BASE_LENGTH*2**(-ray.first):
                    selected.append((i,z))
            for i,z in selected:
                num,den=z.numerator,z.denominator
                token=(side,mode,num,den)
                if token not in self.memo:
                    key=ray.key(0)+f'_true_physical_point_v1_{num}_{den}'
                    self.memo[token]=self.once(key,lambda z=z:ray.observation(z))
                point=self.memo[token]
                bad+=point.get('native_midpoint_within_interval_after_binary_rounding',True) is False
                f,fp,_=point['observed_f_0_1_2']
                # Match the original native W,W' used by the actual frame exactly.
                # Keep the direct f'' of the donor as an independent archived observation.
                fpp=-(wp[i]/w[i])*(fp-mode**2*f/float(z))
                b,d=polar_mode_jet(float(z),w[i],wp[i],f/scale,fp/scale,fpp/scale,mode)
                vals[:,i]=[b.value,b.jet(1,0),d.value,d.jet(1,0)]
            rows[code]=(J(vals[0,:,None],vals[1,:,None]),J(vals[2,:,None],vals[3,:,None]))
            observed=np.nextafter(np.max(abs(vals),axis=1),np.inf)
            exact={k:float(np.nextafter(v/scale,np.inf)) for k,v in bound.items()}
            registered=dict(exact)
            for key,value in zip(('B','B_r','D','D_r'),observed):
                registered[key]=max(registered[key],float(value))
            metadata[str(code)]=dict(side=side,mode=mode,exact_f_normalization=scale,
                    full_material_hulls=registered,original_infinite_ray_hulls=exact,
                    deep_hulls={k:float(np.nextafter(v/scale,np.inf)) for k,v in outer.items()},native_disagreements=int(bad),
                    actual_material_samples=len(selected),observed_range=np.max(abs(vals),axis=1).tolist())
        return rows,metadata
