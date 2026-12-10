# Ordinary positive poles with precisely one global angular bending frequency

**Status: proved.** Two closed physical spheres have ordinary positive-curvature poles and exactly one nonrigid bending frequency among integers $j\geq2$. The frequency is 2. One reference has a uniformly transverse complement at every other integer. The other is analytic at each pole and has a uniformly transverse complement on the half-turn-symmetric modes. Both include a specified axial scale with whole reach greater than one tenth the initial diameter. These references remove the flat-pole obstruction in the preceding [complete-spectrum result](R1596-a-thick-closed-sphere-with-explicit-angular-pole-lines-and-a-complementary-inverse.md). The common nonlinear metric still has to be solved at finite displacement.

## The fixed physical sphere

Take $B=2/5$ or $B=1/6$, $A=B^2+B/2$, and
$$
 Q(x)=A\operatorname{sech}^2x-B^2,\qquad
 g''+Qg=0,\quad g(0)=1,\quad g'(0)=0,\qquad
 r=1/g,\quad z=L\int_0^xg^{-2}(v)\,dv.
$$
Rotate $(r,z)$ about its vertical axis, including the two endpoint poles. The finite ray estimates below ensure $g>0$. There is also a direct proof. Put $\nu=(\sqrt{1+4A}-1)/2$, so $\nu<B$. The positive $s=\operatorname{sech}^{\nu}x$ solves $s''+(A\operatorname{sech}^2x-\nu^2)s=0$. Before any first zero, $(sg'-s'g)'=(B^2-\nu^2)sg>0$. Hence $g/s$ is increasing and $g$ cannot vanish. The right asymptotic regular-singular solutions have leading powers $w$ and $w^{-1}$, where $w=e^{-Bx}$. If the growing coefficient vanished, $g/s\to0$, a contradiction. The leading coefficient of $g$ is therefore positive.

The equation in $w$ reads $((w\partial_w)^2-1)g=-(A/B^2)4w^{2/B}(1+w^{2/B})^{-2}g$. Its exponents differ by 2, while the analytic forcing starts at degree $2/B=5$ or $12$. The resonant recurrence at degree 2 has zero right side and a free homogeneous coefficient. Thus $g=w^{-1}G(w)$ with $G(0)>0$, an analytic function having only even powers below degree $2/B$. For $B=1/6$, $G$ is even everywhere near zero. Now $r=w/G(w)$ is invertible and $z_p-z=(L/B)\int_0^w v/G(v)^2\,dv$. In a horizontal polar chart this gives
$$
 z_p-z=\frac{L}{2B}r^2+O(r^4).
$$
The radial height is analytic for $B=1/6$ and at least $C^6$ for $B=2/5$, by the power series and parity just proved. Both poles have positive Gaussian curvature $(L/B)^2$. The height is monotone between poles and the closed image is embedded.

## Every regular angular line

Here $dz/(Lr^2)=dx$. With the displacement coefficients and normalization from the preceding result, the entire equation is $h_j''+j^2 Qh_j=0$. Its regular pole line is spanned by
$$
 P_{\nu_j}^{-\mu_j}(\tanh x),\qquad
 \nu_j=\sqrt{Aj^2+1/4}-1/2,\qquad \mu_j=Bj.
$$
The second line grows as $w^{-j}$ and gives unbounded horizontal displacement for $j\ge2$. The regular line has $h_j=O(w^j)$ with an analytic factor in $w^{2/B}$. The horizontal displacement has material harmonics $j-1,j+1$ times $r^{j+1}$ and the vertical displacement has harmonic $j$ times $r^j$, with bounded factors even through fourth order at the pole. These follow by substituting $r=w/G(w)$ in the two displacement formulas. The parity of the two leading powers gives actual spatial $C^2$ fields in horizontal Cartesian coordinates. In particular, at $j=2$, $h_2=\operatorname{sech}^{2B}x$ is a global even solution.

By the two zero-argument Ferrers formulas and reflection about $x=0$, the regular lines match exactly at a nonnegative integer $d_j=\nu_j-\mu_j$. Even $d_j$ gives an even mode and odd $d_j$ an odd mode. In the first case $B=2/5$,
$$
 d_j=j/5-1/2+\epsilon_j,\qquad
 \epsilon_j=\frac{1/4}{\sqrt{Aj^2+1/4}+\sqrt A j}.
$$
For all $j\ge3$, $0<\epsilon_j<.07$ and the rational base is at least $.1$ from every integer. Thus the only match is 2. The gap from every integer for $j\ge3$ is at least $.03$. For $B=1/6$ the base is $j/6-1/2$ and $0<\epsilon_j<1/8$ for $j\ge3$. Every even integer $j\ge4$ has gap at least $1/24$. At the odd residue $j=3\bmod 6$ the nonzero offset itself is the gap. The remaining odd residues also stay away from the integers. This proves the stated enumeration. The gamma-ratio estimate in the preceding result converts each asserted uniform gap into a positive angular separation of $(h(0),h'(0)/j)$ from both coordinate axes: its gamma factors grow as positive constant multiples of $j^{1/2}$ and the tangent of $\pi d_j/2$ stays bounded above and away from zero. See [the Ferrers values at zero](https://dlmf.nist.gov/14.5#i).

A scalar design control supported outside the waist actually moves the primary pole line. Set $Q_\alpha=Q+\alpha\chi$ with a nonnegative nonzero smooth function supported in $(3,4)$, extended evenly at the other pole. Normalize the regular solution by its original tail. At $\alpha=0$ its Wronskian with its derivative in $\alpha$ satisfies $W'=-4\chi h_2^2$ and $W(+\infty)=0$. Therefore
$$
 h_2(0)\,\partial_\alpha h_2'(0)=4\int_0^\infty \chi h_2^2\,dx>0 .
$$
This controls one actual first-line mismatch. It supplies no implicit inverse for the complete nonlinear problem.

## Whole-body reach on the same reference

Write $V=B^2-A\operatorname{sech}^2 x$. The meridian derivatives are $r_z=-g'/L$ and $r_{zz}=-Vg^3/L^2$. Set $X=g/\sqrt{1+(g'/L)^2}$. The two absolute curvatures are $X$ and $|V|X^3/L^2$. Whole reach is at least the reciprocal of their common upper bound by the parallel-meridian argument in the preceding result. The diameter is exactly $2\max\sqrt{r^2+z^2}$ by central symmetry.

The [first absolute enclosures](../scripts/r1596/ordinary_poles.py) and [intermediate analytic scales](../scripts/r1596/analytic_scales.py) integrate the physical ODE at 112 bits. The finite intervals have length $1/2048$, up to $T=14$ for $B=2/5$ and $T=24$ for $B=1/6$. On a single interval of length $h$, an absolute bound for $g$ is $(|g_0|+h|g'_0|)/(1-\|V\|h^2/2)$. The resulting range of $g''=Vg$ bounds the Taylor remainders for both state variables. Directed integral bounds for $g^{-2}$ enclose the height; every scalar endpoint used in the estimates is finite. At $T$, $g'/g>c=.97B$ and $V>c^2$ thereafter. The Riccati equation preserves $g'/g\ge c$. The comparison $g(T+y)\ge g(T)\cosh(cy)+g'(T)\sinh(cy)/c$ yields a remaining integral at most $1/[g(T)(cg(T)+g'(T))]$. The outer-ray curvature bounds follow from $X\le L/c$ and $|V|\le B^2$.

For $B=2/5$ and $L=.28,.32,.36,.40,.44,.48,.52$, the upper bounds for curvature times diameter are respectively $9.205,8.055,7.160,6.444,6.834,8.133,9.545$. For $B=1/6$ and $L=.226,.229,.232,.235$ the upper bounds are $9.988,9.857,9.730,9.834$. The specified physical reference $L=.230$ is an axial stretch by $k=230/229$ from the certified $.229$ reference. The transformed unit normal is $T^{-T}n/|T^{-T}n|$ for $T=\operatorname{diag}(1,1,k)$. Thus the second form is divided by $|T^{-T}n|$, a factor between $1/k$ and $1$. The first form increases, so the maximum absolute principal curvature increases by at most $k$, and the diameter also increases by at most $k$. Hence $CD_0<k^2\,9.857<9.944$ on this actual analytic input.

The first sweep also enclosed $B=2/5,L=.56,.60,.64$ and $B=1/6,L=.18,.20,.22,.24,.26,.28,.30,.32,.35,.38$. Their returned upper products exceed ten, as does the separate $.223$ upper bound. They give no tenth-reach decision on those scales. The full nonlinear physical budgets are in the [finite-movie note](../notes/2026-12-10-r1596-whole-sphere-static-and-finite-clock-budgets.md).
