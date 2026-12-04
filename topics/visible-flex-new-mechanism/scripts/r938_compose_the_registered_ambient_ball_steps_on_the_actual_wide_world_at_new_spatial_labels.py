"""Compose individually certified ball maps at their moving arguments and measure a newly resolved full world."""
import numpy as np
import r938_move_the_complete_wide_world_by_localized_automorphisms_of_its_preserved_ball as local


class BallStep:
    def __init__(self,controls,c,radius):
        self.radius=radius;self.cells=[]
        groups={}
        for (center,h,t,d,n),v in zip(controls,c,strict=True):
            if v:
                key=(tuple(center),h)
                groups.setdefault(key,[]).append((np.array(t),np.array(d)*v,n))
        for (ctr,h),rows in groups.items():
            for f in local.flips:
                self.cells.append((np.array(ctr)*f,h,[(t*f,d*f,n) for t,d,n in rows]))

    def __call__(self,W):
        shape=W.shape;X=W.reshape(6,-1,3)/self.radius;P=np.zeros_like(X)
        for center,h,rows in self.cells:
            v=X[0]-center;take=np.einsum('ij,ij->i',v,v)<h*h
            if not np.any(take):continue
            q=X[:,take,:].copy();q[0]=v[take];q/=h
            z=local.dot(q,q);w=local.constant(z)-z;gate=local.scalar_product(w,local.scalar_product(w,w))
            B=np.zeros_like(q)
            for t,d,order in rows:
                if order:
                    lin=(q@t)[...,None];k=lin if order==1 else local.scalar_product(lin,lin)
                    B+=k*d
                else:B[0]+=d
            P[:,take,:]+=h*local.scalar_product(gate,B)
        return (self.radius*local.maps(X,P)).reshape(shape)


def applied(ds,step):
    return [dict(x=v['x'],u=v['u'],material=step(v['material']),world=step(v['world'])) for v in ds]


def restore_world(cfg,former,read,profile):
    # Reuse the saved physical controls. The former two-curve radius is needed
    # for checking original axes and cut labels only, never for the new objective.
    import r938_reduce_the_two_moving_ball_penetrations_and_the_new_right_bending_peak_of_the_wide_world as orig
    edge=read('chart','definition');base=read('labels','fixed');raw=read('reference','field');hard=read('hard','field')
    world=read('world','selected');common=read('paths','combined');paid=read('selected','summary')
    old=read('bending','summary');large=read('large','summary')
    q=orig.previous.restore(edge,base,raw,np.stack((hard['hard_left'],hard['hard_right_rotated'])))
    q.ref=profile;q.dyadic_source_deviation=max(read('chart','summary')['source']['source_projection_gap'])
    anchor=orig.space.Surface(q,base['parent'],paid['selected_certificate'],former['fit'])
    physical=orig.local.Recentered(anchor,base['anchor'],old['selected_domain'],cfg['fit'])
    selected=next(v for v in large['trials'] if v['family']=='fixed_labels' and v['amplitude']==.7)
    reg=cfg['registration'];extra=cfg['reregister'];opt=dict(reg,**extra)
    for k in ['latitude_windows','azimuth_windows']:opt[k]=reg[k]+extra['additional_'+k]
    register=orig.label.Registration(physical,base['z'],selected['domain'],opt)
    rot=world['labels']
    if len(rot)!=register.n or not np.array_equal(world['parent_trust'],common['parent']):
        raise ValueError('The controls do not match the archived world')
    P=orig.pullback.Pullback(register,rot,[(cfg['image'],common['original_collars']),(cfg['trust'],world['parent_trust']),
                                          (cfg['corridor'],world['fixed_world'])])
    image=orig.physical_fit.Image(P,rot,cfg['shape_step'])
    if not image.certificate(world['c'])['passed']:raise ValueError('The original ball field lost its certificate')
    return image,world['c']
