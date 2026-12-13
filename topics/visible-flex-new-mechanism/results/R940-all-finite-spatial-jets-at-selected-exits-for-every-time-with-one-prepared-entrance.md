# All finite spatial jets at selected exits for every time with one prepared entrance

**Proved.** Use the [prepared incoming movie](./R940-resetting-the-asymptotic-directions-for-independent-fixed-entrance-control-through-the-entire-movie.md) at any finite list of angular stations. Fix $m\ge0$. In addition to all six position and frame functions of time at each exit one may prescribe independently
$$
        \partial_s^j a,\quad \partial_s^j b,\qquad 0\le j\le m
$$
there, **exactly on the whole time interval $[0,1]$**. Here $a,b$ are the angular and mixed normal differential entries in the original orthonormal frame convention. All functions are to be sufficiently close to the original data in a fixed finite norm given below. Use one interior log conformal change, independent of time. The full prepared entrance and both boundary metrics stay fixed. The same result applies without preparation whenever the two disjoint monotone slope conditions already hold.

In particular when presented with nearby isometric target patches in the unchanged exit metric, one can match all their spatial jets through order $m+2$ at the indicated stations for every time. One can then use their actual images on smaller open patches of radius $r$ paying only $O(r^{m+3})$ relative metric error in the transitions, with spatial $C^2$ change $O(r^{m+1})$ as well, uniformly in time. The latter construction preserves the same metric as comparison for all $r$. It controls the price of the patch transitions, not the exterior return. The realized open patches shrink with $r$, and there is no uniformity as $m$ or the number of stations increases.

## Output coordinates at one exit

Use the [nonlinear strip estimates](./R940-actual-nonlinear-control-of-continuous-pose-paths-on-the-moving-negative-belt.md) and the [two-family transport equations](./R940-a-bounded-linear-right-inverse-for-continuous-position-and-frame-traces-in-a-moving-negative-belt.md) with
$$
 J=m+3,\quad A=12+J,\quad D=18+J,\quad B=A+24D .
$$
Take plain $C^A,C^B$ time norms for the finite lists of physical outputs, smooth frame charts and small data in $C^B$. Denote the nonlinear output difference by $F(z)$ at log conformal control $z$. We use the bounds of that proof with low control size measured in $C^{A+D}$, and high norm $H=1+|z|_{B+D}$. A control has compact support in the transverse interior. All constants may depend on $J$.

At an actual background the linearized displacement is $U E+V W+C n$. A frame variation has entries $p_1=\delta E\cdot W$, $p_2=\delta E\cdot n$, $p_3=\delta W\cdot n$. The known kinematics give
$$
 C=-(U_s+f_v V)/(fa),\quad
 p_1=V_s/f-f_v U/f+bC,\quad
 p_2=C_s/f-aU-bV,\quad
 p_3=((p_1)_s+fb p_2)/(fa).
$$
Thus the two tangential jets of orders zero through two are equivalent to the position and frame variations. For higher orders differentiate
$$
        n_s=f(aE+bW),\qquad \delta n=-p_2 E-p_3 W .
$$
The top angular derivatives in the two varying shape entries are $-(p_2)_s/f,-(p_3)_s/f$. In terms of $U,V$ the order-three coefficient on $(U_{sss},V_{sss})$ is triangular with diagonal $1/(f^3a),-1/(f^3a)$. All other terms have order at most two. This follows by substituting $C$ in $p_1$ before differentiating. Taking successive derivatives gives an invertible triangular transformation through order $J$. Conversion between tangential components and projections on the two null directions is another invertible triangular map since the directions are independent.

These conversions and their inverses are evaluated at the exit where the control vanishes in a neighborhood. They use no time derivative of the requested lists. At levels $P=A,B$, use for the two groups of projected jets the norm $Y_P$ given by the maximum $C^{P-j}$ time norm at order $0\le j\le J$. The inverse from physical variations to these graded data has low bound $C|y|_A$ and high bound $C(|y|_B+H|y|_A)$ by the product estimates in the strip proof. In particular taking $J$ more angular derivatives of the coefficients is covered by the enlarged loss $D$.


## The extra angular orders in the inverse

We give details of the change in the graded estimates. Scale as in the transport proof by $x=(\epsilon-v)/\epsilon$, $y=(s-s_*)/\epsilon$. The tangent projections divided by $\epsilon$ solve its coupled equation with coupling prefactor $\epsilon$. Use the true rays of the actual background, with their intersection ordinate given by $Y_i(x,y,t)$ for exit coordinate $y$. At the entrance station let $\mu_i(t)$ be the signed slope, $L_i(t)$ the positive projection factor. They are fixed under the controls. In the middle third use the true coordinates $Y_i(x,0,\mu_i^{-1}(\zeta))$ to insert a function $P_i(x,\zeta)$ into the spatial control. The two slope intervals are disjoint and the neighborhoods of distinct stations do not interact for small enough $\epsilon$.

At the exit station the leading operator is now, for all $0\le j\le J$,
$$
                 L_i(t)(-1)^j\,\left.\partial_\zeta^j
                       \int x^{-j}P_i(x,\zeta)\,dx\right|_{\zeta=\mu_i(t)} .
$$
Use bumps dual under integration to $1,x^{-1},\ldots,x^{-J}$, obtained by inversion of their Gram matrix against an interior positive bump. It is positive definite by polynomial independence. For each output divide by $L_i$, change to $\zeta$, multiply by $(-1)^j$ and take $j$ primitives from the left endpoint. Multiply by the corresponding dual bump, using bounded extension with compact support in the enlarged interval, and sum as in the nonlinear strip proof. This right inverse of the leading operator takes $Y_P$ to $C^P$ in scaled coordinates for $P=A,B$. The same finite reflection extension through order $B$ works at both levels.

For the direct term the argument of $P_i$ on the actual ray at $y=0$ is exactly $\mu_i(t)$. Its first $y$ derivative is $-1/x+O(\epsilon)$, and every derivative of order two through $J$ is $O(\epsilon)$. The weight is $L_i+O(\epsilon)$ and its positive-order $y$ derivatives are $O(\epsilon)$. Indeed the scaled characteristic ODE has limit $Y_i=y-x\mu_i(t)$ and one uses the true inverse ordinate, with denominator bounded away from zero on the support. All these differences at order $j$ are $O(\epsilon)$ also in $C^{A-j}$ of time, using only the low norm of the background. The corresponding high coefficient norms through $B-j$ are bounded by $C_\epsilon H$. These estimates follow by differentiating the ray ODE and its inverse as in the strip proof, using at most $P$ joint derivatives, or $P+1$ for the first-order expansion of a low coefficient. The chain rule thus leaves the highest control derivative evaluated at the exact unshifted argument, including for $j=J$; there is no top-order composition difference.

In more detail, the coefficient of an order $i\le j$ control derivative in each direct error term is small in $C^{A-j}$ and has the stated high bound. Multiplying in $C^{B-j}$ costs its low norm times the high norm of that derivative and its high norm times the low one. The latter derivative needs at most $i+A-j\le A$ total orders for the low term and $i+B-j\le B$ for the high one. This yields the required small coefficient of the high data norm. Composition of the right inverse with the current ray coordinates has the same two bounds as before, with top coefficient bounded independently of the high derivatives of the background. For the coupling use the entire strip norm through joint order $P$ in $(y,t)$, uniformly in $x$, before restricting to any exit jet. Its explicit factor $\epsilon$ still allows absorption first at $A$, then at $B$. Restriction costs exactly the indicated $j$ derivatives.

Consequently, for the projected operator composed with the leading inverse minus identity, the bounds are $C_A\epsilon |u|_{Y_A}$ and $C_B\epsilon |u|_{Y_B}+C_\epsilon H|u|_{Y_A}$. Invert by the same geometric series after fixing sufficiently small positive $\epsilon$. Undoing the fixed scaling and applying the physical-to-projected conversion gives
$$
 DF(z) R_z y=y,\qquad
 |R_z y|_A\le C|y|_A,\quad |R_z y|_B\le C(|y|_B+H|y|_A).
$$
The forward estimates use at most the original loss 18 plus $J$ additional angular derivatives, hence
$$
 |F(z)|_B\le CH,\qquad |DF(z)h|_A\le C |h|_{A+D},\qquad
 |F(z+h)-F(z)-DF(z)h|_A\le C |h|_{A+D}^2 .
$$
Here the variation segment lies in the low ball. The estimates use physical time norms without grading on both sides of the output equation. Only the intermediate transport calculation needs the graded spaces.

Use the compactly supported smoothing $S_N$ from the same nonlinear proof with moments through order $B$. From zero control, take $h=R_z(y-F(z))$, replace $z$ by $z+S_N h$ and $N$ by $N^{3/2}$. Induct with residual at most $N^{-5D}$ in order $A$ and $H\le N^{14D}$. The low increment through $A+D$ costs $C N^{-4D}$, the high increment through $B+D$ costs at most $C N^{20D}$, and the new low residual at most
$$
             C(N^{A+D-B+14D}+N^{-8D})=C(N^{-9D}+N^{-8D}).
$$
These close against high exponent $21D$ and residual exponent $-7.5D$ at the next step. A sufficiently large starting scale and sufficiently small $C^B$ data give convergence in $C^{A+D}$, preserving the original entrance, with exactly the required outputs.


## Matching patches and the cost on their boundaries

Suppose that for each station a smooth moving patch $Y$ is given in the original exit metric, with the indicated lists close enough. Use its lists above. Continue the realized belt $X$ slightly beyond the exit. Now $X,Y$ use the same metric on a full neighborhood of the station and their positions, frames and indicated angular jets agree there at the station. Successive differentiation of $Z_v=A Z_s+B$ for the two shape entries, with the algebraic Gauss equation and the common metric, gives equality of the full shape jet through order $m$. The frame equations then give equality through order $m+1$ for the frames and $m+2$ for the maps.

Take local coordinates centered at the station and write $D=Y-X$. Uniformly on a disk of radius $2r$ we have $D=O(r^{m+3})$, $dD=O(r^{m+2})$, $d^2D=O(r^{m+1})$. Moreover
$$
                         (dX)^T D=O(r^{m+4}).
$$
In fact the first possibly nonzero homogeneous term in the difference is normal at the center. Differentiate $X_{ij}=\Gamma^k_{ij}X_k-H_{ij}n$ and the corresponding equation for $Y$ exactly $m+1$ times. Only the top shape derivatives can differ. Replacing $dX$ at the center by $dX$ on the disk costs one further factor of $r$.

Set $Z=X+\chi D$ with a smooth rescaled cutoff equal to one on the radius $r$ disk and zero from radius $2r$ on. The change in the metric is exactly
$$
 -\chi(1-\chi)(dD)^T dD
 +2\operatorname{sym}\big(((dX+\chi dD)^T D)\otimes d\chi\big)
 + |D|^2 d\chi\otimes d\chi .
$$
This uses both original metric equalities. The three terms are respectively $O(r^{2m+4})$, $O(r^{m+3})$ and $O(r^{2m+4})$. The fixed metric is uniformly positive definite, so this controls the relative spectral error as well. The spatial $C^2$ change is $O(r^{m+1})$. All constants can be taken uniform over the time interval and the finite list. Disks of sufficiently small radius are disjoint. Strict embedding, thickness and displacement margins on the carrier are retained by compactness. The single control and comparison metric on the belt are chosen before $r$ and do not change with it.
