"""Use the already paid whole-prefix comparisons to bound the native/true spatial slots of the transferred state."""
from fractions import Fraction as Q
from math import factorial
import numpy as np
from r938_bernstein_primitives_and_actual_spatial_jets_of_the_coherent_strong_shell import dyad
from r938_whole_position_boxes_for_the_registered_47_change_strong_sphere import data,mild,long
from r938_axial_compression_and_transverse_area_recovery_on_the_original_strong_turn import INNER,OUTER
from r938_outward_binary_intervals_for_the_actual_registered_strip import Box

def turn(kind,paid):
    model=long if kind=='long' else mild
    M=dyad(long.ANGLE) if kind=='long' else dyad(np.pi)
    omega=M if kind=='long' else dyad(mild.START)*M
    r=dyad(model.TURN);a=dyad(model.RAMP);d=paid[kind]['phase_edge_gap']
    delta0=4*d/(r*M);delta1=15*d/(4*r*M*a);delta2=30*d/(r*M*a*a)
    k=1/(r*M);kp=Q(15,4)/(r*M*a);cs=data(kind)[2]
    def lip(i):
        return sum(Q(factorial(j),factorial(j-i))*(abs(dyad(z.real))+abs(dyad(z.imag)))*
                   (1+delta0)**(j-i) for j,z in enumerate(cs) if j>=i)
    c0=2*paid[kind]['polynomial_integral']
    c1=lip(1)*delta0;c2=lip(2)*k*delta0+lip(1)*delta1
    if kind=='axial':
        c2+=Q(15,8)*c1/(dyad(OUTER)-dyad(INNER))
        return c0,c1,c2
    n0=omega*delta0;n1=omega*delta1+omega*k*n0
    n2=omega*delta2+2*omega**2*k*delta1+(omega*kp+omega**2*k*k)*n0
    R=dyad(mild.R)
    # Sum the upper bounds on the u and h derivatives, or on uu,uh,hu,hh.
    return c0+R*n0,c1+R*n1+n0,c2+R*n2+2*n1

def matrix_upper(m):
    a=[[abs(dyad(v)) for v in row] for row in m]
    return max(max(sum(row) for row in a),max(map(sum,zip(*a))))

def transferred_world(compact_model,paid):
    """Bound in ambient strip coordinates, for the actual inherited nonzero coefficients at both endpoints."""
    M=turn('mild',paid);L=turn('long',paid);A=turn('axial',paid)
    coef=compact_model.coeff;J=coef[-3:]
    # Avoid subtracting two stored coefficients first in binary when forming I-J.
    I=[[Q(int(i==j))-dyad(J[i,j]) for j in range(3)] for i in range(3)]
    I_norm=max(max(sum(map(abs,row)) for row in I),max(sum(map(abs,c)) for c in zip(*I)))
    jnorm=matrix_upper(J);contraction=dyad(compact_model.contraction)
    errors=[I_norm*(m+contraction*a)+jnorm*l for m,a,l in zip(M,A,L,strict=True)]
    offset=len(coef)-3-2*len(compact_model.reg)-16
    width_u=dyad(.14);width_y=dyad(.036)
    dw=Q(15,8)*(1/width_u+1/width_y)
    ddw=15/width_u**2+2*(Q(15,8)**2)/(width_u*width_y)+15/width_y**2
    anchors=[]
    for pair,x in compact_model.anchors.items():
        w=matrix_upper(coef[offset+1:offset+4])/dyad(mild.R);offset+=4
        u=np.array([pair[0]*mild.L/2,pair[1]*mild.W,0.]);bb=np.stack((u,u),axis=-1)[None]
        true=compact_model.evaluate(bb,True)[0]
        err=sum(dyad(v) for v in (true-Box(x)).abs().hi)
        anchors.append(dict(which=list(pair),canonical_to_stored_anchor_error=str(err),coefficient_factor=str(w)))
        errors[0]+=w*(M[0]+err)
        errors[1]+=w*(M[1]+dw*(M[0]+err))
        errors[2]+=w*(M[2]+2*dw*M[1]+ddw*(M[0]+err))
    return dict(reference_ambient_value_D1_D2=list(map(str,M)),compact_ambient_value_D1_D2=list(map(str,errors)),
        smooth_long_ambient_value_D1_D2=list(map(str,L)),axial_value_D1_D2=list(map(str,A)),anchors=anchors,
        norm='Euclidean position and operator norms on derivatives in the common ambient strip coordinates',
        range='Actual transferred coefficients before the nine new physical quadratic columns change. '
              'Native finite-rule position and reported derivative slots compared separately to one true integral. '
              'Chart error follows by the first and second chain rules. Floating evaluation errors of observations are separate.')
