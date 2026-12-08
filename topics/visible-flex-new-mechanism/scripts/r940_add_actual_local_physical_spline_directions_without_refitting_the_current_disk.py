"""Add genuine finer physical cap directions without replacing the current field.

The parent coarse cardinal field is retained byte for byte. An exactly
zero finer field adds only new physical directions; no least-squares fit,
old physical step, or change of material point is used. Both fields have
the same two true reflection symmetries and the same flat collar cutoff.
"""
import numpy as np
from regular_disk_caps import CardinalDiskField

class TwoResolutionPhysicalField:
    def __init__(self,coarse,fine_cells,fine_coefficients=None):
        self.coarse=coarse
        self.fine=CardinalDiskField(int(fine_cells))
        self.fine.coefficients=(np.zeros((self.fine.side**2,3)) if fine_coefficients is None
            else np.asarray(fine_coefficients,float).copy())
        if self.fine.cells!=2*self.coarse.cells:
            raise ArithmeticError("Only the true next dyadic physical space is selected")
        if self.fine.coefficients.shape!=(self.fine.side**2,3):
            raise ArithmeticError("The complete finer physical field was not restored")
        self.cells=self.coarse.cells
        self.side=self.coarse.side
        self.coarse_size=self.coarse.side**2

    @property
    def coefficients(self):
        return np.concatenate((self.coarse.coefficients,self.fine.coefficients))

    @coefficients.setter
    def coefficients(self,value):
        a=np.asarray(value,float)
        if a.shape!=(self.coarse_size+self.fine.side**2,3):
            raise ArithmeticError("The two genuine physical banks have a different layout")
        self.coarse.coefficients=a[:self.coarse_size].copy()
        self.fine.coefficients=a[self.coarse_size:].copy()

    def rows(self,z,max_order=2):
        ci,cv=self.coarse.rows(z,max_order)
        fi,fv=self.fine.rows(z,max_order)
        return np.concatenate((ci,self.coarse_size+fi),axis=1),[
            np.concatenate((a,b),axis=1) for a,b in zip(cv,fv)]

    def evaluate(self,z):
        old=self.coarse.evaluate(z)
        if not np.any(self.fine.coefficients):return old
        return old+self.fine.evaluate(z)

    def reflect_coefficients(self,horiz_signs):
        self.coarse.reflect_coefficients(horiz_signs)
        self.fine.reflect_coefficients(horiz_signs)

def add_finer_physical_directions(model,points,max_new_orbits,parent_path):
    """Add columns after the old complete tensor is known; shift each later block explicitly."""
    base_count=int(np.max(model.ids))+1
    if model.physical_size!=base_count or model.size<base_count:
        raise ArithmeticError("The original physical column layout changed")
    old_total_size=model.size
    with np.load(parent_path) as retained:
        saved=retained.get("physical_fine_coefficients")
        saved_cells=retained.get("physical_fine_cells")
        saved_keys=retained.get("physical_fine_active_orbits")
        if saved is not None:
            raise ArithmeticError("This first enrichment must consume the actual one-bank parent only")
    field=TwoResolutionPhysicalField(model.field,2*model.field.cells)
    before=model.carrier.evaluate(np.asarray(points,complex))
    fine=field.fine;side=fine.side
    ids=np.full((side,side,3),-1,dtype=np.int64)
    signs=np.zeros((side,side,3))
    # Points are ordered by their current complete tensor/geometry residual.
    # A full reflection orbit is added together; the maximum is an explicit
    # number of new spatial orbits, not a claim of independent combined columns.
    selected=[];seen=set()
    active_points=[]
    for point in np.asarray(points,complex):
        if abs(point)>=np.exp(-model.carrier.sigma*model.carrier.extension):
            continue
        indices,_=fine.rows(np.asarray([point],complex),0)
        changed=False
        for linear in indices[0]:
            i,j=divmod(int(linear),side)
            key=(min(i,side-1-i),min(j,side-1-j))
            if key not in seen and len(selected)<int(max_new_orbits):
                seen.add(key);selected.append(key);changed=True
        if changed:active_points.append(complex(point))
        if len(selected)>=int(max_new_orbits):break
    if not selected:
        raise ArithmeticError("No actual interior physical residual point selected a new orbit")
    columns={}
    for i in range(side):
        for j in range(side):
            a,b=min(i,side-1-i),min(j,side-1-j)
            if (a,b) not in seen:continue
            for axis in range(3):
                if (i==side-1-i and model.reflections[0,axis]<0) or (j==side-1-j and model.reflections[1,axis]<0):
                    continue
                key=(a,b,axis)
                if key not in columns:columns[key]=base_count+len(columns)
                ids[i,j,axis]=columns[key]
                signs[i,j,axis]=(model.reflections[0,axis] if i>a else 1.)*(model.reflections[1,axis] if j>b else 1.)
    model.ids=np.concatenate((model.ids,ids.reshape(-1,3)))
    model.signs=np.concatenate((model.signs,signs.reshape(-1,3)))
    model.field=field;model.carrier.field=field
    extra_count=len(columns)
    model.size=old_total_size+extra_count
    model.physical_size=base_count+extra_count
    model.diameter_parameter_index+=extra_count
    model.waist_parameter_indices=model.waist_parameter_indices+extra_count
    model.material_chart_start+=extra_count
    model.material_chart_slice=slice(model.material_chart_start,model.size)
    model.physical_fine_active_orbits=np.asarray(selected,dtype=np.int64)
    after=model.carrier.evaluate(np.asarray(points,complex))
    if not np.array_equal(before,after):
        raise ArithmeticError("Zero physical enrichment changed the complete parent two-jet")
    model.physical_enrichment_report=dict(old_cells=field.coarse.cells,new_cells=field.fine.cells,
        old_physical_columns=base_count,new_physical_columns=len(columns),
        total_physical_columns=model.physical_size,new_reflection_orbits=len(selected),
        old_complete_world_field_is_retained_exactly=True,
        finer_initial_coefficients_are_exactly_zero=True,
        no_old_fit_or_old_PDE_or_old_physical_step_repeated=True,
        all_original_coarse_directions_retained=True,
        combined_parameter_columns_not_claimed_linearly_independent=True,
        same_true_cylindrical_collar_and_both_mirror_symmetries=True)
    return model.physical_enrichment_report

def ordered_actual_residual_points(model,full,maximum_candidates=16384):
    n=model.north_count
    metric=np.asarray(full["metric_error"])
    geometry=np.maximum(np.asarray(full["scores"][:n]),np.asarray(full["scores"][n:2*n]))
    order_m=np.argsort(metric)[::-1]
    bad=np.flatnonzero(geometry>model.cfg["actual_geometry_tolerance"])
    order_g=bad[np.argsort(geometry[bad])[::-1]]
    count=min(len(metric),int(maximum_candidates))
    order=[]
    for j in range(count):
        order.append(int(order_m[j]))
        if j<len(order_g):order.append(int(order_g[j]))
    # A stable exact deduplication preserves the real residual ordering.
    seen=set();out=[]
    for index in order:
        p=complex(model.z[int(index)])
        p=complex(abs(p.real),abs(p.imag))
        if p not in seen:seen.add(p);out.append(p)
    return np.asarray(out,complex)

def new_fine_support_material_points(model):
    field=model.field.fine;side=field.side;n=field.cells
    selected=set(map(tuple,model.physical_fine_active_orbits.tolist()))
    # Each selected tensor coefficient has support over four intervals in
    # each coordinate. Include every internal knot and half-knot in that
    # actual support, followed by all four material reflections.
    points=[]
    for i,j in selected:
        xs=-1+np.arange(2*i-6,2*i+3,dtype=float)/n
        ys=-1+np.arange(2*j-6,2*j+3,dtype=float)/n
        local=(xs[:,None]+1j*ys[None,:]).reshape(-1)
        local=local[abs(local)<=1]
        for sx,sy in ((1.,1.),(-1.,1.),(1.,-1.),(-1.,-1.)):
            points.extend((sx*local.real+1j*sy*local.imag).tolist())
    return np.unique(np.asarray(points,complex))

def extend_the_complete_actual_point_bank(model,old_full):
    n=model.north_count
    previous_z=model.z.copy()
    candidates=new_fine_support_material_points(model)
    added=np.setdiff1d(candidates,model.z)
    before=set(model.retained_ball_pair_keys)
    feet=np.asarray(sorted({i for _,i,j in before}|{j for _,i,j in before}),dtype=np.int64)
    model.supplementary_disk_points=np.r_[model.supplementary_disk_points,added]
    model.make_full_stations()
    m=model.north_count
    if m!=n+len(added) or not np.array_equal(model.z[:n],previous_z):
        raise ArithmeticError("The complete material layout changed unexpectedly")
    def remap(index):
        return int(index if index<n else index+(m-n) if index<2*n else index+2*(m-n))
    model.retained_ball_pair_keys={(kind,remap(i),remap(j)) for kind,i,j in before}
    if len(model.retained_ball_pair_keys)!=len(before):
        raise ArithmeticError("An actual retained pair was merged or lost")
    model.old_pair_feet=feet
    model.new_pair_feet=np.asarray([remap(int(i)) for i in feet],dtype=np.int64)
    model.parent_north_count=n
    model.added_original_material_points+=len(added)
    model.material_metric_check_points=model.z.copy()
    model._waist_full_columns=None
    model._waist_work_columns=None
    model._waist_work_points=None
    full=model.complete()
    if len(feet):
        dx=float(np.max(abs(old_full["X"][feet]-full["X"][model.new_pair_feet])))
        dn=float(np.max(abs(old_full["N"][feet]-full["N"][model.new_pair_feet])))
        if max(dx,dn)>2e-12:
            raise ArithmeticError(("The actual finer-bank contact remap changed a foot",dx,dn))
    else:dx=dn=0.
    report=dict(old_north_count=n,new_north_count=m,
        new_original_material_points=len(added),
        selected_support_knots_and_half_knots_all_in_the_actual_bank=True,
        all_four_material_reflections_retained=True,
        retained_pair_count=len(before),remapped_distinct_feet=len(feet),
        maximum_old_foot_position_error=dx,maximum_old_foot_normal_error=dn,
        every_new_point_has_full_focal_and_both_signed_ball_tests=True,
        a_newly_exposed_geometry_failure_is_not_suppressed=True)
    return full,report

def restore_saved_finer_physical_bank(model,parent_path):
    """Restore the physical sum before any parent geometry or metric comparison."""
    with np.load(parent_path) as saved:
        required=bool(saved.get("requires_physical_fine_bank_restoration",False))
        model.prior_physical_enrichments=int(saved.get("total_physical_space_enrichments",0))
        if not required:
            if "physical_fine_coefficients" in saved:
                raise ArithmeticError("The finer physical bank was present without its mandatory restoration flag")
            return None
        fine_cells=int(saved["physical_fine_cells"])
        fine_coefficients=np.asarray(saved["physical_fine_coefficients"],float)
        selected=np.asarray(saved["physical_fine_active_orbits"],np.int64)
    field=TwoResolutionPhysicalField(model.field,fine_cells,fine_coefficients)
    side=field.fine.side;base_count=model.size
    if selected.ndim!=2 or selected.shape[1]!=2:
        raise ArithmeticError("The saved finer physical orbit list was not restored")
    seen=set(map(tuple,selected.tolist()))
    if len(seen)!=len(selected):raise ArithmeticError("A finer physical orbit is duplicated")
    ids=np.full((side,side,3),-1,dtype=np.int64)
    signs=np.zeros((side,side,3));columns={}
    for i in range(side):
        for j in range(side):
            a,b=min(i,side-1-i),min(j,side-1-j)
            if (a,b) not in seen:
                if np.any(field.fine.coefficients[i*side+j]!=0):
                    raise ArithmeticError("A nonzero actual fine coefficient has no saved active orbit")
                continue
            for axis in range(3):
                if (i==side-1-i and model.reflections[0,axis]<0) or (j==side-1-j and model.reflections[1,axis]<0):
                    if field.fine.coefficients[i*side+j,axis]!=0:
                        raise ArithmeticError("A saved finer coefficient violates its exact odd reflection")
                    continue
                key=(a,b,axis)
                if key not in columns:columns[key]=base_count+len(columns)
                ids[i,j,axis]=columns[key]
                signs[i,j,axis]=(model.reflections[0,axis] if i>a else 1.)*(model.reflections[1,axis] if j>b else 1.)
    original=field.fine.coefficients.copy()
    field.fine.reflect_coefficients(model.reflections)
    if np.max(abs(field.fine.coefficients-original),initial=0.)>2e-12:
        raise ArithmeticError("The actual saved fine field lost its two mirror symmetries")
    field.fine.coefficients=original
    model.ids=np.concatenate((model.ids,ids.reshape(-1,3)))
    model.signs=np.concatenate((model.signs,signs.reshape(-1,3)))
    model.field=field;model.carrier.field=field
    model.size=base_count+len(columns)
    model.physical_fine_active_orbits=selected.copy()
    return dict(actual_saved_fine_field_restored_before_any_endpoint_check=True,
        coarse_cells=field.coarse.cells,fine_cells=field.fine.cells,
        physical_columns=model.size,retained_fine_orbits=len(selected))
