# R1985 A simultaneous boundary flux bound using the positions and normals at all phases

Let one material face with common metric have realizations $F_i$ at any finite number of times. Write $N_i$ for outer normals, $A$ for its area, $H_i$ for the integrals of the curvature sum on it and r for a common lower bound on reach. Form the column $X$ by stacking $F_i,rN_i$ and use only the oriented material boundary to compute
$$
 B=\oint X\,dX^\top .
$$
The matrix is skew. Choose arbitrary two-column matrices $U_i$ with rows $(a_{ij},b_{ij})$, put $U=\operatorname{diag}(U_i\otimes I_3)$ and normalize $\sum_{ij}(a_{ij}^2+b_{ij}^2)=1$. Then
$$
 A\ge\tfrac12\|UBU^\top\|_*
       -r\sum_{i,j}a_{ij}b_{ij}H_i,                                      \tag{1}
$$
where the norm sums all singular values. The position-only case needs no reach assumption or integrated curvature input.

Indeed use $Y=UX$ and an oriented orthonormal frame of the same material metric for every realization. With $J$ the standard skew matrix having $J_{12}=1$, Stokes gives $UBU^\top=\int DY\,J\,DY^\top$. The sum of singular values of the integrand is twice the parallelogram area of the two columns of $DY$, bounded by their sum of squares. In a block with coefficients a,b half this sum is
$$
 a^2+abr(\kappa_1+\kappa_2)+\tfrac12b^2r^2(\kappa_1^2+\kappa_2^2)
 \le a^2+b^2+abr(\kappa_1+\kappa_2).
$$
This proves (1). In particular the off-diagonal entries use common **labels** on the edge curves. The free faces need no preassigned interior positions.

For one phase a separate test uses $Y=F+tN$, $|t|\le r$. Integrate the actual Jacobian to obtain
$$
 A\ge\tfrac12\left\|\oint Y\,dY^\top\right\|_*
            -tH-t^2\int K_G .
$$
On the eight openings of R1925 the belt is flat and Gauss-Bonnet gives the average curvature integral $\pi/2$ by summing over the whole sphere. No symmetry of the filled sectors is needed. Their oriented boundary data are related by fixed rigid motions with a possible common sign on the contour. Thus both tests work with averaged A and averaged H. To convert to whole-sphere quantities use
$$
 \mathcal A=8A+8dw,\qquad H_i=(\mathcal H_i-16wS_i/c_i)/8 ,
$$
by the four unit cylinders of the ideal belt, $S_i=\arccos(-k_i^2)/2$ and $c_i=(1+k_i^2)^{-1/2}$.

## Ideal boundary measurements

Run 48791115528, job 150004123163, used the whole outer belt arc $X=0$ to d at $Y_{\rm belt}=w$ and the two length-6.14 arm arcs between its ends and the pole. The data are the ideal R1925 profiles. At zero we also tried the rounded R1961 centre parameter as an input. Set $r=.996$ and provisionally $\mathcal H_i=114.20490$. The resulting whole-area lower tests are numerical measurements.

| Central flat | Phases | Positions | Positions and normals | Best individual offset |
| ---: | ---: | ---: | ---: | ---: |
| .42 | 3 | 192.2554 | 193.5026 | 198.1680 |
| .3011946267 | 3 | 191.8396 | 193.1421 | 196.6967 |
| .3011946267 | 11 | 194.5038 | 195.2288 | 202.2999 |
| .3011946267 | 41 | 194.5576 | 195.2349 | 202.2999 |

The three phases are $0,\pm .67$. The eleven add both signs of $.31,.47,.61,.645$. For 41 use both signs of $.03,.06,.09,.12,.16,.21,.26,.31,.36,.41,.46,.51,.56,.61,.626,.635,.645,.655,.665,.67$ and zero. Each quadrature splits at the union of true turn endpoints. Orders 10 and 18 differed by less than $4\cdot10^{-14}$ entrywise in B. The two searches in (1) used one position coefficient per time or a full two-by-two matrix, with up to 300 L-BFGS iterations. They took 4, 4, 24, 98 steps and 23, 20, 113, 300 steps respectively. The last reached its cap. The individual offset uses 81 equally spaced t values. The best for the larger grids occurred at $|k|=.31,t=-.996$. These are tested bounds, with no claim of optimality or verified rounding. All stay below $204.93092$, allowing further changes to the end interiors under this test.

Artifact 16526105511 contains `flux.json` with SHA256 `db52e14cc4a08fa47c9f41847d66e8f4ace5dbca62eddaf7de6392e4b51f63cc` and all four numerical B matrices. The [manifest](../notes/r1985-133.json) restores the sources with the R1839 loader.
