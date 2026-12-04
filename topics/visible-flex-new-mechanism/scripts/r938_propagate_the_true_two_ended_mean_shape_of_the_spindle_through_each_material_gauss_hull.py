"""Enclose the complete radial range of the mean shape before changing a fixed-metric physical spindle."""
from fractions import Fraction as F
from flint import arb
import r938_select_a_new_meridian_speed_while_preserving_the_exact_analytic_spindle_and_shoulder_metric_jets as sel
from r938_bound_the_gaussian_curvature_and_tilted_geodesic_gates_of_a_new_exact_spindle_clock import pw
ar=sel.ar


def material_cells(M,knobs,cells):
    end=M.edges[-1];d=end*F(M.operator['endpoint_fraction'])
    edges=[end*F(k) for k in M.operator['clock_knots']]
    controls=[F(0),F(0),*map(lambda x:F(str(x)),knobs),F(0),F(0)]
    breaks=sorted(set(M.edges+edges+[d,end-d]));out=[]
    j=k=0
    for l,r in zip(breaks[:-1],breaks[1:],strict=True):
        while j+1<len(M.edges)-1 and l>=M.edges[j+1]:j+=1
        while k+1<len(edges)-1 and l>=edges[k+1]:k+=1
        H=M.edges[j+1]-M.edges[j];dh=edges[k+1]-edges[k]
        C=M.coeff[j];C1=[i*a for i,a in enumerate(C)][1:];C2=[i*a for i,a in enumerate(C1)][1:]
        h=(r-l)/cells
        for i in range(cells):
            a=l+i*h;b=a+h
            t=ar(a).union(ar(b));x=(t-ar(M.edges[j]))/ar(H)
            P=pw(C,x);v=pw(C1,x)/ar(H);acc=pw(C2,x)/ar(H)**2
            for e,(edge,side) in enumerate(((F(0),1),(end,-1))):
                if (a if side==1 else end-b)>=d:continue
                dt=t-ar(edge);xmin=min((a-edge)*side/d,(b-edge)*side/d);xmax=max((a-edge)*side/d,(b-edge)*side/d)
                if xmin<0 or xmax>1:raise ValueError('Unsplit exact collar')
                I=ar(xmin).union(ar(xmax));u=1-ar(sel.smooth(xmin)[0]).union(ar(sel.smooth(xmax)[0]))
                _,s1,s2=sel.smooth(I);u1=-s1*side/ar(d);u2=-s2/ar(d)**2
                w,z,zz=M.delta[e];D=w+z*dt+zz*dt**2/2;D1=z+zz*dt
                P+=u*D;v+=u*D1+u1*D;acc+=u*zz+2*u1*D1+u2*D
            z0,z1=(a-edges[k])/dh,(b-edges[k])/dh
            U=ar(sel.smooth(z0)[0]).union(ar(sel.smooth(z1)[0]));I=ar(z0).union(ar(z1))
            delta=ar(controls[k+1]-controls[k])
            lam=1+ar(controls[k])+delta*U;prime=delta*sel.smooth(I)[1]/ar(dh)
            if not (lam>0 and P>0):raise ValueError('The new true clock or radius lost positivity')
            K=(v*prime-acc*lam)/(lam**3*P)
            out.append((a,b,P,v,K))
    return out


class EmptyWindow(Exception):
    def __init__(self,tag,gap):
        self.tag=tag;self.gap=gap


def intersect(x,y,tag):
    a=max(x.lower(),y.lower());b=min(x.upper(),y.upper())
    if a>b:raise EmptyWindow(tag,a-b)
    return a.union(b)


def ordered(a,b,tag):
    lo=a.lower();hi=b.upper()
    if lo>hi:raise EmptyWindow(tag,lo-hi)
    return lo.union(hi)


def transport(z,cell,B,backward):
    a,b,P,pt,K=cell;dt=ar(b-a)
    if K>B**2:raise EmptyWindow('positive intrinsic curvature',K-B**2)
    if -K>B**2:raise EmptyWindow('negative intrinsic curvature',-K-B**2)
    vel=B*dt*abs(pt).upper()
    reach=z+(-vel).union(vel)
    ell=intersect(reach/P,(-B.upper()).union(B.upper()),'whole-cell circumferential bound')
    if K>0:
        ell=intersect(ell,(-B.upper()).union((-K/B).upper()),'positive-cell circumferential bound')
        n=ordered(-(B+K/B)-ell,K/ell,'positive Gauss-hull radial diagonal')
        n=intersect(n,(-B.upper()).union((-K/B).upper()),'positive-cell radial bound')
    elif K<0:
        # |n+ell|<=B+K/B and |n-ell|<=B-K/B for the entire nonpositive hull.
        q=B+K/B;w=B-K/B
        n=intersect((-q.upper()).union(q.upper())-ell,
                    ell+(-w.upper()).union(w.upper()),'negative Gauss-hull radial diagonal')
        n=intersect(n,(-B.upper()).union(B.upper()),'negative-cell radial bound')
    else:n=(-B.upper()).union(B.upper())
    change=dt*pt*n
    return z-change if backward else z+change


def screen(M,knobs,H,parts,iterations):
    # Z=mean(P ell) is signed with N=X_u cross X_t. The waist has mean -1.
    # The true shoulder grows monotonically up to PL; Codazzi costs B(PL-R).
    cells=material_cells(M,knobs,parts);B=ar(5)/ar(H)
    R=ar(F('2.56'))/arb.pi();PL=ar(M.coeff[0][0])+M.delta[0][0];cost=B*(PL-R)
    left=ar(-1)+(-cost.upper()).union(cost.upper())
    # The dN operator of the true positive spindle disk is diagonal in its
    # principal directions. The angular and mixed entries of its shape in the
    # taper change by <.00005,.00002, respectively, relative to the small rim.
    # Along each full flat ruling N is constant. The material circle is a
    # degree-one reparametrization of its generator labels. Hence
    # |Z_R|=|mean e dot dN/dalpha|<=P0 max hypot(ell0,m0) at the SMALL rim.
    S=ar(F('.35'));h=ar(F('.94'));t=ar(F('.6'))
    delta=ar(F(1,2**38));p0=S*t
    b=(1-h**2*t**2).sqrt();d=(1-t**2).sqrt()
    hardmax=max((b/(S*h*d)).upper(),(h/S).upper())
    drift=(ar(F('.00005'))**2+ar(F('.00002'))**2).sqrt()
    upper=(p0+delta)*(hardmax+drift)
    lower=t*h*d/b
    right=ordered(-upper,-lower,'true ruled end')
    initial=[(-B*c[2]).lower().union((B*c[2]).upper()) for c in cells]
    # A node may be reached from the right or the left cell. P is continuous
    # and is enclosed on both; either bounding cell is valid.
    bounds=initial+[initial[-1]]
    record=dict(radial_cells=len(cells),shoulder_window=str(left),ruled_end_window=str(right),
        maximum_intrinsic_abs_curvature=str(max(abs(c[4]).upper() for c in cells)),
        positive_cells=sum(x[4]>0 for x in cells),negative_cells=sum(x[4]<0 for x in cells),
        uncertain_sign_cells=sum(not (x[4]>0 or x[4]<0) for x in cells),passes=[])
    try:
        bounds[0]=intersect(bounds[0],left,'waist to hard shoulder')
        bounds[-1]=intersect(bounds[-1],right,'ruled receiver')
        # A common negative sign on every positive component is already
        # certified by the two true hard ends and TV(P) in run 47285630303.
        for sweep in range(iterations):
            for back in (False,True):
                order=reversed(range(len(cells))) if back else range(len(cells))
                for j in order:
                    start,dest=(j+1,j) if back else (j,j+1)
                    value=transport(bounds[start],cells[j],B,back)
                    bounds[dest]=intersect(bounds[dest],value,'integrated endpoint window')
            record['passes'].append(dict(iteration=sweep,left=str(bounds[0]),right=str(bounds[-1]),
                maximum_width=max(float((b.upper()-b.lower()).upper()) for b in bounds)))
    except EmptyWindow as err:
        record.update(excluded=True,test=err.tag,strict_gap=str(err.gap.lower()))
        if 'j' in locals():
            record.update(cell=[str(cells[j][0]),str(cells[j][1])],P=str(cells[j][2]),P_t=str(cells[j][3]),
                          K=str(cells[j][4]),before=str(bounds[start]),backward=back)
        return record
    record.update(excluded=False,scope='The outer radial windows did not exclude these ends; they do not prove even a weak tensor exists.',
                  axial_stations=[dict(t=str(cells[j][0]),Z=str(bounds[j])) for j in range(0,len(cells),max(1,len(cells)//48))])
    return record
