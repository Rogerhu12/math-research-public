"""Enclose physical displacements for the unregistered strong image and restore its actual ellipsoidal shape corrections."""
from fractions import Fraction as F
import numpy as np
from r938_ambient_level_set_normal_balls_and_true_spatial_differentials_across_chart_seams import material_point
from r938_complete_outward_spatial_two_jets_in_the_three_coherent_strip_coordinates import (
    variable,combination,tensor)
from r938_outward_binary_intervals_for_the_actual_registered_strip import Box
from r938_directed_material_strain_and_two_curvature_bounds_over_a_whole_space_time_neighborhood import interval
from r938_outward_four_time_material_tangents_of_the_actual_coherent_position import true_world,cubic_controls
from r938_source_level_cofactor_strain_and_all_principal_directions_on_the_coherent_material import hull,mv
from r938_free_normal_slabs_and_rational_vertices_from_physical_chord_boxes import longest_vertex


def stencil(one,two):
    axis,sign,x,y=one
    out=[tuple(two)]
    for h in (2.**-8,2.**-11,2.**-14,2.**-17):
        for a,b in ((1,0),(-1,0),(0,1),(0,-1)):
            u,v=x+h*a,y+h*b
            if -1<=u<=1 and -1<=v<=1:out.append((axis,sign,u,v))
    return list(dict.fromkeys(out))


class RawWorld:
    def __init__(self,args,inherited_design,gpatches,xyz,shrink):
        self.args=args
        self.inherited=inherited_design
        self.gpatches=gpatches
        self.xyz=np.asarray(xyz)
        self.shrink=F(shrink)
        if self.xyz.shape!=(4,10*len(gpatches),3):
            raise ValueError('wrong physical correction to the returned image')

    def jets(self,bounds,tlo,thi):
        y=true_world(bounds,tlo,thi,*self.args,**self.inherited)
        a,b=map(F.from_float,(float(tlo),float(thi)))
        scale=hull(1-self.shrink*b**3,1-self.shrink*a**3)
        y=[u*scale for u in y]
        if not np.any(self.xyz):return y
        p=[variable(Box(*v),i) for i,v in enumerate(bounds)]
        coeff=cubic_controls(self.xyz,tlo,thi)
        slots=[]
        for site in self.gpatches:
            d=[(u-float(x))/float(r) for u,x,r in zip(p,site['center'],site['radii'],strict=True)]
            w=(1.-sum(x.sq() for x in d)).quartic()
            slots.extend([w,*[w*x for x in d],*[w*d[i]*d[j] for i in range(3) for j in range(i,3)]])
        return [u+v for u,v in zip(y,combination(slots,coeff),strict=True)]

    def displacements(self,one,labels,t,halfwidth,panels):
        # Use the ambient position along a segment connecting the *exact* material
        # endpoints. The segment need not be on the shell.
        _,p,ep=material_point(tuple(one),256)
        tlo,thi=interval(hull(F(t)-F(halfwidth),F(t)+F(halfwidth)))
        def position(mid,err):
            bounds=[interval(hull(v-err,v+err)) for v in mid]
            return [j.a for j in self.jets(bounds,tlo,thi)]
        start=position(p,ep)
        result=[]
        for label in labels:
            _,q,eq=material_point(tuple(label),256)
            d=[hull(y-x-ep-eq,y-x+ep+eq) for x,y in zip(p,q,strict=True)]
            rows=[Box(0.) for _ in range(3)]
            for k in range(panels):
                a,b=F(k,panels),F(k+1,panels)
                bound=[]
                for x,y in zip(p,q,strict=True):
                    left=(1-a)*x+a*y;left_error=(1-a)*ep+a*eq
                    right=(1-b)*x+b*y;right_error=(1-b)*ep+b*eq
                    bound.append(interval(hull(min(left-left_error,right-right_error),max(left+left_error,right+right_error))))
                J,_=tensor(self.jets(bound,tlo,thi))
                rows=[v+w*hull(b-a,b-a) for v,w in zip(rows,mv(J,d),strict=True)]
            endpoint=position(q,eq)
            boxes=[]
            for a,b,c in zip(rows,endpoint,start,strict=True):
                measured=b-c
                l=max(float(a.lo),float(measured.lo));h=min(float(a.hi),float(measured.hi))
                if l>h:raise ArithmeticError('the two outward enclosures of the same selected chord are disjoint')
                boxes.append([l,h])
            result.append(boxes)
        return dict(source=list(one),partners=list(labels),geometric_time_interval=[tlo,thi],
                    chords=result,segment_panels=panels)


def certificate(world,pair,t,hw,panels,saved_epsilons):
    group=world.displacements(pair[0],stencil(*pair),t,hw,panels)
    tests=[]
    for e in sorted(set(map(F,saved_epsilons))):
        r=longest_vertex(group['chords'],F(3,50),e)
        tests.append(r)
        if not r['excludes_every_thick_shell']:
            break
    proved=max((F(r['old_to_new_distance']) for r in tests if r['excludes_every_thick_shell']),default=None)
    return dict(positions=group,normal_tests=tests,
                proved_directed_distance_lower=None if proved is None else str(proved),
                interval_certified=True,comparison_reach='3/50',
                measures='Directed distance from this physical image to any comparison shell with reach at least 3/50.')
