# Full curvature pencils and the physical derivative of the capsule-spine diameter constraints

Take the true six-jet $W=(X,a,b,H_{11},H_{12},H_{22})$ in a material tangent chart. Any fixed pointwise change of the two tangent directions must be applied consistently to the two second derivative indices. Tangential connection terms have zero normal component. A fixed reference normal determines an orientation sign $o=\operatorname{sign}((a_0\times b_0)\cdot N_0)$ at each station. Use that sign throughout a deformation. Let
$$
 D_a=|a\times b|,\quad N=o(a\times b)/D_a,\quad
 G_{ij}=a_i\cdot a_j,\quad II_{ij}=N\cdot H_{ij},\qquad r=.1d+.001 .
$$
Here $a_1=a,\ a_2=b$. The independent scalar $d$ is an upper bound sought for the initial diameter. The geometry layer returns the three complete matrices $G+rII,\ G-rII,\ G-\gamma I$ required to be positive semidefinite, followed by the three signed inequalities
$$
 2|X|-d,\qquad 2|C|+2r-d,\qquad h_{\min}-N\cdot V,\qquad
 C=X-rN,\quad V=C-\Pi_K C,\quad K=[-L,L]e_y .
$$
Each scalar must be at most zero. The full centrally symmetric body obeys the bare and inner-ball diameter bounds when the first two scalar inequalities hold on the entire surface. For general shapes in the same coordinate system they remain sufficient bounds about that origin. The third inequality, with $h_{\min}>0$, and the regularity and curvature pencils imply the radius-$r$ normal tube by the [convex-spine theorem](R940-positive-support-from-a-convex-spine-on-the-inward-parallel-controls-the-normal-tube-of-a-non-star-shaped-closed-surface.md). The $.001$ allowance is a construction budget for this optimization. A moving panel on a new carrier must separately satisfy its full-radius estimates.

## Forward derivative

With $P_N=I-NN^\top$, the physical directional formulas are
$$
 \dot N=\frac{o}{D_a}P_N(\dot a\times b+a\times\dot b),\quad
 \dot G_{ij}=\dot a_i\cdot a_j+a_i\cdot\dot a_j,\quad
 \dot {II}_{ij}=\dot N\cdot H_{ij}+N\cdot\dot H_{ij}.
$$
Thus $\dot r=.1\dot d$,
$\dot C=\dot X-\dot rN-r\dot N$, and $\dot P_\pm=\dot G\pm(\dot r II+r\dot {II})$ with $\dot P_0=\dot G$. Put $\alpha=1$ for $|C_y|<L$ and $\alpha=0$ for $|C_y|>L$, and let $Q=I-\alpha e_y e_y^\top$. The three scalar variations are
$$
 2\widehat X\cdot\dot X-\dot d,\qquad
 2\widehat C\cdot\dot C+2\dot r-\dot d,\qquad
 -V\cdot\dot N-(QN)\cdot\dot C .
$$
At $C_y=L$, the true directional derivative of the clipped coordinate is $\min(\dot C_y,0)$, and at $C_y=-L$ it is $\max(\dot C_y,0)$. A frozen linearization may instead select a single $\alpha\in[0,1]$ at this kink. The trial constraints must evaluate the actual projection. The elementwise gradients of a zero norm admit the analogous one-sided choice $\dot X/|\dot X|$ or $\dot C/|\dot C|$ when needed.

## Transpose

Let $M_+,M_-,M_0$ be the symmetric parts of arbitrary full matrix loads, and $p,q,s$ the loads of the three scalar inequalities. Use ordinary Euclidean pairing at each site and Frobenius pairing on both off-diagonal entries. Set $T=M_++M_-+M_0$, $J=M_+-M_-$, $B=rJ$, and
$$
 \bar C=2q\widehat C-sQN,\qquad
 \bar N=\sum_{ij} B_{ij}H_{ij}-sV-r\bar C,\qquad
 \bar r=J:II+2q-\bar C\cdot N,\qquad
 Z=\frac{o}{D_a}P_N\bar N .
$$
The output six-jet load is
$$
\begin{split}
 \bar X&=2p\widehat X+\bar C,\\
 \bar a&=2(T_{11}a+T_{12}b)+b\times Z,\\
 \bar b&=2(T_{21}a+T_{22}b)+Z\times a,\\
 (\bar H_{11},\bar H_{12},\bar H_{22})&=(B_{11}N,2B_{12}N,B_{22}N).
\end{split}
$$
The scalar diameter load is $\sum_{\text{sites}}(.1\bar r-p-q)$. These are derivatives of the matrices themselves, so repeated eigenvalues require no choice of eigenvector.

An independent scalar-arithmetic check on 122 regular sites included the true nonumbilic polar and cylindrical axial jets in both material orientation conventions. Central differences of all fifteen output entries with step $10^{-5}$ had maximum error $2.47\cdot10^{-9}$. The largest full transpose pairing discrepancy was $4.11\cdot10^{-15}$. At both clipping endpoints with $N=e_y$, four one-sided checks at step $2\cdot10^{-7}$ gave maximum error $1.23\cdot10^{-8}$ and transpose discrepancy $3.89\cdot10^{-16}$.

In the [NumPy kernel](../scripts/r940_full_capsule_geometry_pencils_and_true_diameter_support_jacobian.py), construct `CapsuleGeometry(W0,N0,rank_floor=...,support_floor=...)`. Its `linearize(W,d,stations=ids)` accepts exactly the rows of `W` selected by `ids`. Omit the indices for the full reference. The state stores `matrices[N,3,2,2]` and `scalars[N,3]`, with `jvp` and `vjp` acting on those exact array shapes. Use identical `directional_choices` for a directional derivative and its transpose at a kink.
