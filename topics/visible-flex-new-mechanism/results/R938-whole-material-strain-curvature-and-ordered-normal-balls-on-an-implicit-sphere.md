# Whole-material strain, curvature and ordered normal balls on an implicit sphere

Consider the rounded material sphere of the [strong turn](../scripts/r938_the_rounded_material_strip_and_its_whole_cartesian_reference.py). Its defining function, also used to construct the numerical cubed-sphere labels, has the form
$$
 F(u,y,h)=h^2+f(|u|-L/2)+f(|y|-W)-R^2.
$$
Here $f$ is the twice continuously differentiable, smoothed squared positive part; in the original source its smoothing width is $2^{-30}$. It is constant near the two appearances of the absolute-value cusp, and the level $F=0$ is regular. The body of the proof applies to every regular $C^2$ scalar level in an open subset of $\mathbb R^3$. It treats the marked surface and all its neighboring chart seams as one material. The maps $X$ and $X_0$ below are actual $C^2$ ambient extensions of the spatial field and of its fixed reference position. In the coherent strong construction these come from the same polynomial-integral positions and the same spatial shape functions used to compute the first and second derivatives.

## Four pointwise tests using one normal in the material

Write $\nu=\nabla F$, $J=DX$ in output-by-input convention, $J_0=DX_0$, $A=J^T J$, $A_0=J_0^T J_0$, and
$$
 c=(\operatorname{cof}J)\nu,\qquad
 H=\sum_{j=1}^3c_j D^2X_j-(\det J)D^2F .
$$
The cofactor matrix has the convention $J^T\operatorname{cof}J=(\det J)I$. A nonzero $c$ is exactly the condition that $J$ is injective on the material tangent plane. Indeed the cross product of the images of any two material tangent vectors is the cofactor applied to their cross product. In particular $n=c/|c|$ is an oriented unit normal of the spatial surface. These assertions allow $J$ to have rank two.

If a material curve has tangent $v$, acceleration $b$, and stays on $F=0$, then $\nu\cdot b=-D^2F[v,v]$. Thus
$$
 n\cdot (X\circ\gamma)''=\frac{H[v,v]}{|c|}.
$$
There is no need to solve for the acceleration. Replacing either ambient extension by another one with the same trace on the level leaves its surface metric and the geometric tests unchanged. The sign of $n$ interchanges the two normal inequalities together.

For any symmetric $3\times3$ matrix $B$ put
$$
 T(B)=|\nu|^2\,\mathrm {tr}(B)-\nu^T B\nu,\qquad
 P(B)=\nu^T(\operatorname{cof}B)\nu .
$$
Choose an orthonormal frame ending in $\nu/|\nu|$. Then $T(B)/|\nu|^2$ and $P(B)/|\nu|^2$ are the trace and determinant of the restriction of $B$ to the first two directions. Together $T(B)\ge0$ and $P(B)\ge0$ are equivalent to positive semidefiniteness on the tangent plane, including a zero eigenvalue. For $a,b>0$ and $\tau>0$, applying this test to four matrices gives
$$
 A-a A_0,\qquad b A_0-A,\qquad |c| A-\tau H,\qquad |c| A+\tau H .
$$
The first pair are exactly the relative squared-stretch bounds $a,b$ for the two first forms. The second pair are exactly the upper and lower normal-curvature bounds $\pm 1/\tau$ in every surface tangent direction. The numerical material chart and any extension in the ambient normal direction can be arbitrarily ill-conditioned while the tangent plane remains regular. The polynomial cofactor identities extend by continuity across $\det J=0$. One must still check $|c|>0$ and that the reference is an immersion.

## Distinct nearby points in different material charts

Take $p,q$ on the same regular level, $h_*=|q-p|>0$, $e=(q-p)/h_*$, and $m_s=p+s(q-p)$. Assume just that the straight segment lies in the common domain of the $C^2$ extensions. It can pass through the interior of the material body. Set
$$
 U=\int_0^1 J(m_s)e\,ds,\qquad
 I_p=\int_0^1(1-s)
 \left[\sum_j c_j(p) D^2 X_j(m_s)-(\det J(p))D^2F(m_s)\right][e,e]\,ds .
$$
Taylor's integral formula for $F$ and $F(p)=F(q)$ give $\nu(p)\cdot(q-p)=-h_*^2\int_0^1(1-s)D^2F(m_s)[e,e]ds$. Apply the same formula to $X$ and use $c(p)^T J(p)=(\det J(p))\nu(p)^T$. The resulting identities are
$$
 X(q)-X(p)=h_* U,\qquad c(p)\cdot(X(q)-X(p))=h_*^2 I_p .
$$
Consequently the two original signed radius-$\tau$ ball comparisons at $p$ are equivalent to
$$
 |c(p)|\,|U|^2\ \pm\ 2\tau I_p\ \ge 0. \tag{1}
$$
For the reverse tests use $q$ as source, interchange the material endpoints, and recompute $c(q)$, $\det J(q)$ and the weight $(1-s)$ in that order. Neither ordered comparison requires subtracting two nearly equal spatial positions to obtain a normal component of second order. The power $h_*^2$ was divided out only after proving both exact identities. Coincident material parameters require the pointwise tests. Distinct material points with equal spatial position still require the global immersion and image argument; a zero chord itself gives equality in the two signed inequalities.

If two stored Cartesian material coordinates are finite approximations to the level, the second identity instead has the additional term $(\det J(p))(F(q)-F(p))$ on its right. Dividing by $h_*^2$ can amplify this term. Exact material-ray solutions with enclosures, or the corrected formula with the residual kept, handle that case. For stored dyadic points the rounded-strip defining function itself is piecewise polynomial with dyadic coefficients and rational constants, so the level residual can also be computed as an exact rational number.

For an affine physical variation $X+zV$, differentiate at $z=0$. Write $B=DV$, $\dot c=D(\operatorname{cof})_J[B]\nu$ and $\dot d=(\operatorname{cof}J):B$ at $p$. The cofactor derivative can be taken by the product rule on the ordinary column cross products. It exists at singular $J$. Let
$$
 \dot U=\int_0^1 B(m_s)e\,ds,\quad
 \dot I_p=\int_0^1(1-s)
 \left[\sum_j \dot c_j D^2X_j(m_s)+\sum_j c_j D^2V_j(m_s)-\dot d D^2F(m_s)\right][e,e]ds .
$$
The exact directional derivative of the left side of (1) is
$$
 \frac{c\cdot\dot c}{|c|}|U|^2+2|c|U\cdot \dot U\ \pm\ 2\tau\dot I_p.
$$
Thus one can drive a spatial step with the actual two derivatives along the segment, even when the source and target occur in different cubed-sphere charts. Time may be held fixed here or included in an additional interval, provided all bounds use that same time.

## Whole-box bounds and geometric meaning

For a cell pair containing both endpoints, interval enclosures of the actual derivatives along all corresponding straight segments enclose $U,I_p$. Subdivision can use the material defining-equation breakpoints. In the rounded strip, the changes of formula for $u$ occur at $\pm L/2$ and $\pm(L/2+2^{-30})$, with the analogous four $y$ values. This exposes even the very narrow changes in the second derivative of the defining function. A quadrature of the expressions without an enclosure of the remainder gives a finite measurement.

For an a priori short-range test suppose $|\nu(p)|\ge f_0>0$, $\|D^2 F\|\le C_F$ throughout the segment, the least tangential singular value of $J(p)$ is at least $m$, $\|J(p)\|\le L_J$, and $\|D^2X\|\le C_X$ throughout. Put $z=C_F h_*/(2 f_0)$. When $z<1$ the defining-equation identity gives $|e\cdot\widehat\nu(p)|\le z$. Therefore
$$
 |U|\ge m\sqrt{1-z^2}-L_J z-C_X h_*/2.
$$
If its right side is positive and the source-weighted Hessian in $I_p$ has absolute directional value at most $B_*$ along the segment, then $|I_p|\le B_*/2$. Hence $|c(p)|(m\sqrt{1-z^2}-L_Jz-C_Xh_*/2)^2\ge\tau B_*$ suffices for both source signs. A separate evaluation is needed at $q$. This bound remains useful when the ambient normal singular value vanishes because it uses the lower singular value only in the material tangent plane.

A strict negative upper bound for a prescribed pair proves failure at that pair only when the actual two source parameters are present. A strict positive lower bound proves the corresponding comparisons for the part of the level covered by the boxes. Entire shape or reach conclusions require the matching full-material and ordered-pair coverage. The new computations on a coherent return can use the signed rows to change its actual Cartesian position; previous finite-rule slot measurements do not prove these whole-box statements for a new expression.
