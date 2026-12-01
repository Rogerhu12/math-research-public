"""Finite actual moving-normal ball constraints on a complete closed family.

All queried points and both normals move with the same full coefficient
tensor. The inequalities are necessary for the explicitly chosen radius and
diameter cap. This numerical contact/observer is not a complete reach proof.
"""
import gc
import numpy as np

KINDS=('inside-diameter','outside-plus','outside-minus')


def normal(six):
    cross=np.cross(six[...,1,:],six[...,2,:])
    area=np.linalg.norm(cross,axis=-1)
    if np.any(area<=1e-12):
        raise ArithmeticError('singular actual surface tangent plane')
    return -cross/area[...,None],area


def margins(q,m,p,n,r,D):
    d=(q-p)/r
    a=d-m+n
    b=d+m+n
    c=d-m-n
    dot=lambda x: np.sum(x*x,axis=-1)
    return np.stack(((D/r-2)**2-dot(a),dot(b)-4,dot(c)-4),axis=-1)


def normal_pullback(six,position,conormal):
    n,area=normal(six)
    z=conormal-np.dot(conormal,n)*n
    return [(0,position),(1,np.cross(z,six[2])/area),
            (2,np.cross(six[1],z)/area)]


def covectors(qsix,psix,r,D,kind):
    q,m=qsix[0],normal(qsix)[0]
    p,n=psix[0],normal(psix)[0]
    d=(q-p)/r
    if kind==0:
        a=d-m+n
        qP,pP,qn,pn=-2*a/r,2*a/r,2*a,-2*a
    elif kind==1:
        a=d+m+n
        qP,pP,qn,pn=2*a/r,-2*a/r,2*a,2*a
    elif kind==2:
        a=d-m-n
        qP,pP,qn,pn=2*a/r,-2*a/r,-2*a,-2*a
    else:
        raise ValueError('unknown actual ball inequality')
    # Contacts.price uses a functional <= 0, so negate the positive margin.
    return (normal_pullback(qsix,-qP,-qn),normal_pullback(psix,-pP,-pn),
            -float(margins(q,m,p,n,r,D)[kind]))


def fixture(C,grid,c):
    rng=np.random.default_rng(1201260515)
    direction=rng.normal(size=c.shape)*.00013
    errors=[]
    radial=[]
    for j in range(6):
        candidates=[(abs(x-.371),i) for i,(chart,x) in enumerate(grid.labels) if chart==j]
        radial.append(min(candidates)[1])
    r,D=.1*grid.s.diameter_search,grid.s.diameter_search
    for j in range(6):
        at=(j%len(grid.h),radial[j],(7*j+3)%len(grid.u))
        anchor=(at[0],radial[(j+3)%6],(11*j+9)%len(grid.u))
        q,p=C.actual_six(grid,c,at),C.actual_six(grid,c,anchor)
        dq=C.actual_six(grid,c+direction,at)-q
        dp=C.actual_six(grid,c+direction,anchor)-p
        step=2e-6/max(1.,float(np.max(abs(dq))),float(np.max(abs(dp))))
        def value(q0,p0,k):
            return -float(margins(q0[0],normal(q0)[0],p0[0],normal(p0)[0],r,D)[k])
        for k in range(3):
            qc,pc,bias=covectors(q,p,r,D,k)
            row=C.coefficient_row(grid,at,qc)+C.coefficient_row(grid,anchor,pc)
            exact=float((row@direction.ravel())[0])
            finite=(value(q+step*dq,p+step*dp,k)-value(q-step*dq,p-step*dp,k))/(2*step)
            error=abs(exact-finite)/max(1.,abs(exact),abs(finite))
            errors.append(error)
            if abs(bias-value(q,p,k))>1e-11 or error>3e-6:
                raise ArithmeticError(('actual moving-normal pair derivative',j,k,exact,finite,error))
    return dict(actual_pairs=6,actual_functionals=len(errors),
                maximum_two_moving_point_differential_error=max(errors),
                radius=r,diameter_cap=D,whole_continuous_proof=False)


def install(C,base_grid,sliced):
    R=C.R
    previous_contacts=C.Contacts
    previous_geometry=R.geometry_ok

    class Grid(base_grid):
        def __init__(self,*args,**kwargs):
            super().__init__(*args,**kwargs)
            # The retained cut is only an anchor selection hint. The queries
            # use actual grid labels, never substitute the unqueried cut.
            cut=getattr(self.s.parent,'manifest',{}).get('original_cut',.5564285714285715)
            wanted=((0,1-cut),(5,cut),(2,.5),(3,.5))
            rows=[]
            for j,x in wanted:
                choices=[(abs(v-x),i) for i,(chart,v) in enumerate(self.labels) if chart==j]
                rows.append(min(choices)[1])
            angles=[]
            for u in (0.,np.pi/2,np.pi,3*np.pi/2):
                d=np.angle(np.exp(1j*(self.u-u)))
                angles.append(int(np.argmin(abs(d))))
            self.pose_anchors=sorted(set((i,k) for i in rows for k in angles))
            self.pose_radius=.1*self.s.diameter_search
            R.emit('actual-normal-pose-search-domain',grid=self.label,
                radius=self.pose_radius,diameter_cap=self.s.diameter_search,
                anchor_material_labels=[[int(self.labels[i][0]),self.labels[i][1],float(self.u[k])]
                                        for i,k in self.pose_anchors],
                all_six_charts_and_original_points_retained=True,whole_continuous_proof=False)

        def pose_scan(self,c,contacts=False):
            worst,location=0.,None
            active=[]
            labels=np.asarray([j for j,x in self.labels])
            r,D=self.pose_radius,self.s.diameter_search
            pairs=0
            for ih in range(len(self.h)):
                with self.slice(ih):
                    base=self.base[0]
                    positions=base[...,0,:]+self.apply(c,0)[0]
                    v=base[...,1,:]+self.apply(c,1)[0]
                    u=base[...,2,:]+self.apply(c,2)[0]
                    cross=np.cross(v,u)
                    area=np.linalg.norm(cross,axis=-1)
                    normals=-cross/area[...,None]
                    # One worst anchor/kind per material point is sufficient
                    # to select search rows, while every anchor is evaluated.
                    debt=np.full(positions.shape[:-1],-np.inf)
                    which=np.zeros(debt.shape+(2,),dtype=np.int32)
                    for ai,(ix,iu) in enumerate(self.pose_anchors):
                        values=margins(positions,normals,positions[ix,iu],normals[ix,iu],r,D)
                        kinds=np.argmin(values,axis=-1)
                        now=-np.min(values,axis=-1)
                        now=np.where(np.isfinite(now),now,np.inf)
                        use=now>debt
                        debt[use]=now[use]
                        which[...,0][use]=ai
                        which[...,1][use]=kinds[use]
                        pairs+=int(np.prod(now.shape))
                    ix,iu=np.unravel_index(int(np.argmax(debt)),debt.shape)
                    score=float(debt[ix,iu])
                    if score>worst:
                        worst=score
                        ai,k=map(int,which[ix,iu])
                        ax,au=self.pose_anchors[ai]
                        location=dict(point=[*self.labels[ix],float(self.u[iu]),float(self.h[0])],
                            anchor=[*self.labels[ax],float(self.u[au]),float(self.h[0])],
                            kind=KINDS[k],negative_margin=score)
                    if contacts:
                        for j in range(6):
                            rows=np.flatnonzero(labels==j)
                            part=debt[rows]
                            x,k=np.unravel_index(int(np.argmax(part)),part.shape)
                            ix,iu=int(rows[x]),int(k)
                            if debt[ix,iu]>1e-9:
                                ai,kind=map(int,which[ix,iu])
                                ax,au=self.pose_anchors[ai]
                                active.append(((ih,ix,iu),(ih,ax,au),kind))
                sliced.discard(self.base)
            report=dict(normal_pose_max_debt=max(0.,worst),
                normal_pose_worst=location,normal_pose_radius=r,
                normal_pose_diameter_cap=D,normal_pose_actual_pairs=pairs,
                whole_continuous_proof=False)
            return (report,active) if contacts else report

        def evaluate(self,c,details=False):
            result=super().evaluate(c,details)
            if details:
                result[0].update(self.pose_scan(c))
            else:
                result.update(self.pose_scan(c))
            return result

    class Contacts(previous_contacts):
        def __init__(self,*args,**kwargs):
            super().__init__(*args,**kwargs)
            self.pose_fixture_done=False

        def add(self,candidate):
            super().add(candidate)
            before=len(self.walls)
            summaries=[]
            for ig,grid in enumerate(self.gs):
                summary,selected=grid.pose_scan(candidate,True)
                summaries.append(summary)
                if not self.pose_fixture_done:
                    report=fixture(C,grid,self.c)
                    R.emit('actual-moving-normal-pose-differentials',**report)
                    self.pose_fixture_done=True
                for at,anchor,kind in selected:
                    q=C.actual_six(grid,self.c,at)
                    p=C.actual_six(grid,self.c,anchor)
                    qc,pc,bias=covectors(q,p,grid.pose_radius,grid.s.diameter_search,kind)
                    row=C.coefficient_row(grid,at,qc)+C.coefficient_row(grid,anchor,pc)
                    self.walls[('normal-pose',ig,*at,*anchor,kind)]=(row,bias)
                gc.collect()
            R.emit('actual-moving-normal-pose-contact-set',added_walls=len(self.walls)-before,
                observations=summaries,whole_continuous_proof=False)

    def geometry_ok(space,rows,material):
        return (previous_geometry(space,rows,material) and
                all(np.isfinite(row['normal_pose_max_debt']) and
                    row['normal_pose_max_debt']<=1e-8 for row in rows))

    C.Contacts=Contacts
    R.B.Grid=Grid
    R.geometry_ok=geometry_ok
    return Grid
