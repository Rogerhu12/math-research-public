"""Original material labels, stable inverse offsets, literal position corrections and full first variations."""
import numpy as np

import r811_eight_marked_length_roots as marked_roots


def prefix(cells):
    # Kahan addition by physical cell order, for scalar or packed direction arrays.
    out=np.zeros((len(cells)+1,)+cells.shape[1:],dtype=cells.dtype)
    correction=np.zeros_like(out[0])
    for i,x in enumerate(cells):
        y=x-correction;total=out[i]+y
        correction=(total-out[i])-y
        out[i+1]=total
    return out


def locator(grid,speed,masses,j,lo,hi,goal):
    """Keep the shift from a true vertex even when vertex+shift rounds back to that vertex."""
    if goal==0.:return (j,j,0,0.)
    side=1 if goal>0. else -1;left=abs(goal);at=j
    while (at<hi if side>0 else at>lo):
        to=at+side;cell=min(at,to)
        if left<=masses[cell]:
            width=abs(grid[to]-grid[at])
            a,b=speed[at],speed[to]
            disc=a*a+2*(b-a)*left/width
            if disc<=0.:raise marked_roots.BranchUnavailable('Nonpositive material speed inside an inverse cell.')
            dist=2*left/(a+np.sqrt(disc))
            return j,at,side,float(min(width,dist))
        left-=masses[cell];at=to
    if left<=2.e-14*max(1.,grid[hi]-grid[lo]):
        # Exact endpoint of this finite positive rule up to accumulated roundoff.
        return j,at,0,0.
    raise marked_roots.BranchUnavailable('Material anchor moved outside its true marked angular interval.')


def partial(grid,value,integrals,loc):
    j,at,side,dist=loc
    if at==j:
        total=np.zeros_like(value[j])
    else:
        total=np.sum(integrals[min(j,at):max(j,at)],axis=0)*(1 if at>j else -1)
    if side:
        to=at+side;fraction=dist/abs(grid[to]-grid[at])
        total=total+(side*dist)*(value[at]+.5*fraction*(value[to]-value[at]))
    return total


def interpolated(grid,value,loc):
    _,at,side,dist=loc
    if not side:return value[at]
    to=at+side;z=dist/abs(grid[to]-grid[at])
    return value[at]+z*(value[to]-value[at])


def shape_at(grid,E,Ep,loc):
    """The C1 Hermite shape is used at the same recorded inverse label in value and variation."""
    _,at,side,dist=loc
    if not side:return E[:,at],Ep[:,at]
    to=at+side;ds=grid[to]-grid[at];z=dist/abs(ds)
    A=3*(E[:,to]-E[:,at])-ds*(2*Ep[:,at]+Ep[:,to])
    B=ds*(Ep[:,at]+Ep[:,to])-2*(E[:,to]-E[:,at])
    value=E[:,at]+z*(ds*Ep[:,at]+z*(A+z*B))
    derivative=Ep[:,at]+(z/ds)*(2*A+3*z*B)
    return value,derivative


def stable_gap_prefix(grid,gap,first,last):
    ans=np.zeros(len(grid))
    ans[first:last+1]=prefix(marked_roots.cells(grid[first:last+1],gap[first:last+1]))
    return ans


def physical(sigma,P,state,marked,forced):
    """This finite correction is defined by the declared linear velocity primitive.

    marked/sigma include both marked endpoints, the whole actual ring and its periodic seam.
    No equality of a sampled Gram is assumed. The caller interpolates this displacement
    as a literal C2 field and independently measures the original metric.
    """
    g=np.asarray(sigma);n=len(g);v=state['v'];V=state['raw'];a=state['coefficients']
    if len(P)!=n or len(forced)!=n or P.shape!=(n,3):
        raise ValueError('Incomplete original physical angular row.')
    if g[0]!=0. or np.any(np.diff(g)<=0.) or np.max(abs(P[-1]-P[0]))>2.e-9:
        raise ValueError('Malformed original material seam.')
    masses=marked_roots.cells(g,v);base_cells=marked_roots.cells(g,V)
    gap=state['source_minus_corrected_speed'];rawgap=marked_roots.cells(g,gap)
    L=marked_roots.sum1(masses);b_delta=marked_roots.sum1(rawgap)/L
    early=state['ell']<=marked_roots.FOOT
    if early or state['hard']: b_delta=0.
    b=1.+b_delta
    if b<=0.:raise marked_roots.BranchUnavailable('Nonpositive true material circumference scale.')
    Mp=prefix(masses);Gp=prefix(rawgap)
    seg=np.full(n,-1,int)
    for k,(l,h) in enumerate(marked['intervals']):
        seg[l:h+1]=k
        if early:
            Gp[l:h+1]=stable_gap_prefix(g,gap,l,h)[l:h+1]
    all_loc=[];result=np.zeros_like(P);inside=np.zeros_like(P);basis=[];rate=[]
    locked=np.asarray(forced,bool)&early
    if state['hard']:locked[:]=True
    locked[[0,-1]]=True
    for j in range(n):
        if locked[j]:
            loc=(j,j,0,0.)
        else:
            lo,hi=(0,n-1)
            if early:
                if seg[j]<0:raise ValueError('An unlocked point lies outside the eight true early intervals.')
                lo,hi=marked['intervals'][seg[j]]
            want=(Gp[j]-b_delta*Mp[j])/b
            loc=locator(g,v,masses,j,lo,hi,want)
        all_loc.append(loc)
        E,Es=shape_at(g,marked['E'],marked['Ep'],loc)
        basis.append(E);rate.append(Es)
        if locked[j]:continue
        shift=partial(g,V,base_cells,loc)+a@E
        inside[j]=P[j]-P[0]+shift
        result[j]=b_delta*(P[j]-P[0])+b*shift
    return dict(displacement=result,raw_position=P,locked=locked,early=early,hard=state['hard'],
                half_level=state['ell'],marked_piece=seg,locator=all_loc,
                shape=np.stack(basis),shape_derivative=np.stack(rate),inside=inside,
                scale_minus_one=b_delta,raw_total=L,
                original_corrected_mass_defect=marked_roots.sum1(rawgap),
                marked_mass_defects=[marked_roots.sum1(rawgap[l:r]) for l,r in marked['intervals']])


def variations(sigma,marked,state,measured,dP,dV):
    """Every true control column acts on its original material value and compensated locator."""
    g=np.asarray(sigma);nc=dV.shape[-1]
    if dV.shape!=dP.shape or dV.shape[:2]!=(len(g),3):
        raise ValueError('Different material direction and original position.')
    if measured['hard']:return np.zeros_like(dP)
    da,dv=marked_roots.directions(g,marked,state,dV)
    dm=marked_roots.cells(g,dv);dpref=prefix(dm)
    b=1.+measured['scale_minus_one']
    db=(-b*dpref[-1]/measured['raw_total'] if not measured['early'] else np.zeros(nc))
    dV_cells=marked_roots.cells(g,dV)
    vm=marked_roots.cells(g,state['v']);vp=prefix(vm)
    if measured['early']:
        for l,h in marked['intervals']:
            dpref[l:h+1]=prefix(dm[l:h])
    out=np.zeros_like(dP)
    for i,loc in enumerate(measured['locator']):
        if measured['locked'][i]:continue
        vz=interpolated(g,state['v'],loc)
        integral_v=vp[i]+partial(g,state['v'],vm,loc)
        integral_dv=dpref[i]+partial(g,dv,dm,loc)
        dz=(-db*integral_v/b-integral_dv)/vz
        E=measured['shape'][i];Es=measured['shape_derivative'][i]
        velocity=interpolated(g,state['raw'],loc)+state['coefficients']@Es
        shift=partial(g,dV,dV_cells,loc)+E.T@da+velocity[:,None]*dz[None,:]
        out[i]=measured['inside'][i,:,None]*db+measured['scale_minus_one']*(dP[i]-dP[0])+b*shift
    return out
