"""A lower bound on the greatest actual distance to the other rim for every possible material registration."""
import numpy as np
from fractions import Fraction
from flint import arb
import r938_enclose_the_area_and_radial_occupancy_of_a_complete_wide_world_before_any_material_relabeling as cap
import r938_enclose_the_complete_two_rim_green_position_and_its_two_angular_graph_determinants as spatial


def quadrant(box):
    lo,hi=box.copy()
    for j in (0,1):
        a,b=lo[...,j].copy(),hi[...,j].copy()
        lo[...,j]=np.maximum(0.,np.maximum(a,-b));hi[...,j]=np.maximum(abs(a),abs(b))
    return np.array([lo,hi])


def circles(Y,cut,n):
    data=Y.nodes[cut,0][None]
    # Every circle lies at an actual defining knot. Its complex Fourier
    # coefficients are the stored dyadic primary values, with zero control error.
    sym=np.zeros_like(data);k=np.arange(data.shape[2])
    sym[:,:,k%2==1,0]=data[:,:,k%2==1,0].real
    sym[:,:,k%2==1,1]=1j*data[:,:,k%2==1,1].imag
    sym[:,:,k%2==0,2]=data[:,:,k%2==0,2].real
    diff=data-sym
    tail=spatial.up(np.sum(abs(diff.real)+abs(diff.imag),axis=2)*(1+1e-12)+1e-260)
    data=sym
    table=spatial.TrigTable(8*n,data.shape[2]);ix=np.arange(1,2*n,2)
    mid=np.moveaxis(np.asarray(cap.point_values(data,0,0.,table,ix)),0,-1)
    d=np.moveaxis(np.asarray(cap.point_values(data,1,0.,table,ix)),0,-1)
    k=np.arange(data.shape[2]);der2=spatial.up(np.sum((abs(data.real)+abs(data.imag))*k[None,None,:,None]**2,axis=2)*(1+1e-12)+1e-260)
    dist=spatial.up(float((arb.pi()/(4*n)).upper()));der=np.maximum(abs(d[0]),abs(d[1]))
    err=spatial.up((dist*der+.5*dist**2*der2[:,:,None,:]+tail[:,:,None,:])*(1+2e-12)+1e-240)
    return quadrant(np.array([spatial.down(mid[0]-err),spatial.up(mid[1]+err)])[:,0])


def distance_step(prev,A,B):
    """Minimum cost from each box of A through B. prev is a lower cost from B."""
    out=np.empty(A.shape[1])
    for a in range(0,len(out),64):
        aa=A[:,a:a+64]
        dx=np.maximum(0.,np.maximum(spatial.down(aa[0,:,None,:]-B[1,None,:,:]),
                                     spatial.down(B[0,None,:,:]-aa[1,:,None,:])))
        # Costs stay positive, so one relative envelope safely pays the three
        # squares, their sum and the norm. The guard also covers subnormals.
        edge=np.maximum(0.,spatial.down(np.sqrt(np.sum(dx*dx,axis=2))*(1-1e-13)-1e-240))
        out[a:a+64]=np.maximum(0.,np.min(spatial.down(edge+prev[None,:]),axis=1))
    return out


def audit(Y,fractions,n,shortcut_upper=None):
    cut=np.unique([np.argmin(abs(Y.x-v)) for v in [0.,*fractions,1.]])
    box=circles(Y,cut,n);left=np.zeros(n);right=np.zeros(n)
    for j in range(len(cut)-1):
        left=distance_step(left,box[:,j+1],box[:,j])
        right=distance_step(right,box[:,-j-2],box[:,-j-1])
    H=max(float(left.max()),float(right.max()))
    report=dict(angle_cells_per_quarter=n,material_knots=Y.x[cut].tolist(),greatest_right_rim_lower=float(left.max()),
        greatest_left_rim_lower=float(right.max()),right_rim_cell=int(left.argmax()),left_rim_cell=int(right.argmax()),
        two_rim_distance_lower=H)
    if shortcut_upper is not None:
        # Any positive rotational reference, of any proper width L, has
        # d_g(x, opposite rim)=L identically on both boundary circles.
        l,u=Fraction(H),Fraction(float(shortcut_upper));a=max(Fraction(),(l*l-u*u)/(l*l+u*u))
        report.update(path_upper=float(shortcut_upper),relative_error_lower_rational=str(a),
            relative_error_lower=max(0.,float(spatial.down(float(a)))))
    return report
