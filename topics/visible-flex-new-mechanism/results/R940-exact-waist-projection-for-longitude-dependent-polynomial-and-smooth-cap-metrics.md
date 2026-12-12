# Prescribing the complete moving belt in a longitude-dependent polar metric

**Proved.** In the [mixed-entry formula](./R940-one-polynomial-moment-gives-a-closed-waist-and-an-automatic-polar-jet-without-a-fixed-cap.md) the entire prescribed waist can be kept with a **nonradial** coefficient $a$. More generally keep the complete [moving belt extending through a change of sign](./R940-the-entire-moving-hyperbolic-belt-enters-a-nonconstant-positive-curvature-region-and-can-turn-inwards.md), cutting at a regular circle $r=r_0$ in its last strip. One scalar angular function and one real number correct the entire end discrepancy for both constructions. For $a$ polynomial in $r$ a single, explicitly invertible angular Fourier multiplier does this for all $a$ of bounded radial degree. Even for smooth $a$ a uniformly contracting inverse suffices. No positive round region, rotational invariance of the joining strip or angular cut on the belt is needed.

## Data and projection

On $[r_0,H]$ use $s=C\phi$, $p=a_r$ and $D=\partial_s$ with inverse of mean zero on odd functions. Use the mirrored coordinates and the regular polar expansion of the preceding result. At the lower circle take the belt data $a,p,a_{rr},h_0,l_0,X_0=ak_0$ in this coordinate system and continue $a$ with these three traces. The initial circle can also be the waist itself. A positive polynomial extension in $r$ exists by Hermite interpolation and addition of a sufficiently large positive multiple of $(r-r_0)^3(H-r)^4$. All coefficients have the prescribed symmetries. For the belt case the already constructed inner patch is retained exactly.

Take trial polynomials or smooth functions $h,u$ as before but at the lower circle set
$$
 h=h_0,\qquad h_r=(D l_0-2p h_0)/a,\qquad u=\langle l_0\rangle .
$$
At the pole keep $h=b\sin2\phi,\ u=L$. The conventions are that $h$ is odd and the trace $u$ of the angular mean of $l$ is scalar in $s$. Thus $l=u+D^{-1}(a h_r+2p h)$ agrees with the given $l_0$. We must attain $X_0$ by integrating $(ak)_r=D h+p l$ backwards from zero at the pole. Call the desired change in the **forward integral** $F$, namely
$$
 F=-X_0-\int_{r_0}^H(Dh+p l)\,dr .
$$
Choose a radial function $\chi$ with $\chi=\chi'=0$ at $r_0$, $\chi(H)=0$ and $\int\chi\,dr=1$. Add $\chi v(s)$ to $h$ and $\chi c$ to $u$, where $v$ is odd and $c$ is a scalar. The increment of the forward integral is
$$
 {\cal L}(v,c)=Dv+\int_{r_0}^H\chi\{p D^{-1}(p v)-a_{rr} D^{-1}(a v)+p c\}\,dr.       \tag{1}
$$
Indeed the term with $\chi'$ integrates by parts, differentiating both the outer $p$ and the inner $a$. No differentiation in angle beyond the first $Dv$ remains.

## Polynomial case

For $a$ polynomial of radial degree at most $d\ge1$ choose $\chi$ to reproduce evaluation at $H$ on radial polynomials of degree at most $2d-2$. Explicitly put $w=(r-r_0)^2(H-r)$, and take any orthonormal basis $P_i$ through that degree for the weight $w$. Use
$$
             \chi=w\sum_i P_i(H)P_i(r).
$$
This has all the required endpoint properties. In (1) the expression in braces is of degree at most $2d-2$ for every fixed angle, even with arbitrary smooth angular coefficients. Thus by $a(H)=0,\ p(H)=-1/C$ the exact operator is
$$
         {\cal L}_*(v,c)=Dv+C^{-2}D^{-1}v-c/C .
$$
For $F=F_0+\sum_{j\ge1}F_j\cos(2j\phi)$ choose
$$
 c=-C F_0,\qquad v=\sum_{j\ge1}\frac{F_j}{\mu_j-C^{-2}/\mu_j}\sin(2j\phi),
            \qquad \mu_j=2j/C.                              \tag{2}
$$
The denominator is at least $3\mu_j/4$. The correction is finite for finite trigonometric data, including the eight-harmonic waist with zero curvature there. The fixed basis can be replaced by an orthonormal basis of the span of the actual radial coefficient products in braces and the constant function, still with weight $w$. Exactness only concerns this span.

Consequently the projected family is polynomial in space for polynomial input. For fixed $a$ and end data this is a projection onto every Codazzi match in the given parity and endpoint class, allowing the increased radial degree. A match gives $F=0$. The right inverse can also supply feasibility for minimizing a positive definite quadratic correction cost over a larger trial space, since its columns provide a feasible correction for every Fourier coefficient occurring in $F$.

## Smooth case

Here take a nonnegative smooth bump of mass one supported sufficiently close to the pole in the open interval. Work with normalized circular $L^2$ and prescribe the norm $\|Dv\|_2+|c|/C$ on the domain of odd $H^1$ functions and scalars. Formula (2) gives inverse norm at most $7/3$. Write $\epsilon=\sup|p+1/C|$ on the support, $A=\sup|a|$ and $B=\sup|a_{rr}|$. Since $D^{-1}$ on odd functions has norm at most $C/2$, the difference of (1) from its pole version has norm at most
$$
       (C/2)^2\{\epsilon(2/C+\epsilon)+AB\}+C\epsilon .
$$
For example split the difference of the first products by changing one $p$ at a time and use $\|v\|_2\le(C/2)\|Dv\|_2$. Take the support close enough that the displayed bound is less than $3/14$. Iterating
$$
 (v,c)\longmapsto{\cal L}_*^{-1}\{F-({\cal L}-{\cal L}_*)(v,c)\}
$$
then contracts by less than $1/2$. All operations preserve the indicated parity. From (1), if $v\in H^m$ and $F$ and the angular coefficients are smooth, then $Dv\in H^{m+1}$. Iteration gives smoothness. The same argument gives continuous dependence in each fixed smooth norm along the clock, beginning with the uniform contraction.

## Actual reconstructions

The correction leaves the given $h,l$ on the joining circle, and supplies exactly $ak=X_0$ there. The first metric jets also agree. Integrate the radial positions from the actual belt on one side and the given Cartesian pole jet on the other as in the [two-sided estimate](./R940-position-reconstruction-from-both-ends-with-integral-gauss-error-and-exact-patches.md). Use the first position alone on an open collar of $r_0$. The values and the full first and second derivatives match across that circle by the common trace and the radial equations. Explicitly $Z_r=Q$, $Z_{rr}=-l n$, and the tangential and mixed derivatives at the circle are obtained by differentiating the common position and $Q$ traces in $s$. Hence the reconstructed map is spatially $C^2$, continuously in time. At the pole the previous expansion still applies. In particular the exact belt and both of its material amplitude witnesses are available in the reconstruction, with the previous section condition required for the global unmarked witness.

The correction may be expensive in the scalar $P=Xl-a h^2+a_{rr}$ or in curvature. These estimates give feasibility of all the trace constraints only. A suitable fixed metric and fields with small Gauss error, convergence and the actual geometric inequalities remain to be found.
