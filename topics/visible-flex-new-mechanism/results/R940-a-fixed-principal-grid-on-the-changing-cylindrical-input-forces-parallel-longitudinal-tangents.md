# A fixed principal grid on a regular continuation of the changing cylinder forces parallel longitudinal tangents

**Proved for a common principal rectangle.** Consider a sufficiently smooth isometric family with the same orthogonal principal coordinates on a connected rectangle. On the open rectangle assume both principal curvatures are nonzero and the second form changes nontrivially. The incoming boundary can be parabolic. We use the regular real spectral normalization in the [conjugate-line result](R940-a-closed-regular-conjugate-material-line-in-a-Peterson-family-must-have-a-closed-intrinsic-planar-development.md), with nonzero $P+Q$ on the open rectangle. Smooth data on the open rectangle suffice; matching to the boundary below only needs the stated limits.

Write $Y_x=A e_1,Y_y=C e_2$ in the positively oriented unit frame $e_1,e_2,\nu$. At the reference put
$$
 \begin{array}{lll}
 e_{1x}=a e_2+L\nu,& e_{2x}=-a e_1,& \nu_x=-L e_1,\\
 e_{1y}=b e_2,& e_{2y}=-b e_1+N\nu,& \nu_y=-N e_2 .
 \end{array}
$$
Here $a=-A_y/C$, $b=C_x/A$, so both are phase independent. The frame compatibility equations are
$$
 L_y=-aN,\qquad N_x=bL,\qquad a_y-b_x=LN.
$$
For the coordinate second form the two diagonal entries are $AL,CN$; removing the fixed factors $A,C$ from the regular Peterson normalization gives
$$
 H=P(x)+Q(y)>0,\qquad L=\ell(x)/\sqrt H,\qquad N=n(y)/\sqrt H .
$$
A simultaneous change of spectral signs allows the indicated choice of sign. Consequently
$$
 a=\frac{\ell Q_y}{2nH},\qquad b=-\frac{nP_x}{2\ell H}.
$$
Using $X=\int\ell\,dx$, $Z=\int n\,dy$ as local variables, with primes denoting their respective ordinary derivatives, the last compatibility equation becomes
$$
 (P''+Q''-2)(P+Q)=P'^2+Q'^2 .
$$
If neither function is constant, there is a product of subintervals on which both derivatives are nonzero. Mixed differentiation gives $P'''/P'=-Q'''/Q'=d$ there. Thus
$$
 P''=dP+e,\quad Q''=-dQ+f,\qquad
 P'^2=dP^2+2eP+g,\quad Q'^2=-dQ^2+2fQ+j .
$$
Substitution and independence of $P,Q$ require $e+f-2=2e=2f$, impossible. Therefore one of $P,Q$ is constant on the rectangle. If $P$ is constant then $e_{1y}=0$ at every phase; if $Q$ is constant then $e_{2x}=0$.

## Choosing the forced direction on the actual input

Consider the orthogonal cut of the [translation disk](R940-a-finitely-bending-thick-translation-disk-has-a-complete-flat-outer-annulus-and-four-moving-planar-open-seats.md) on an open curved subarc. Here $x$ is longitudinal into the continuation and $y$ transverse. For the input arclength $w$ its transverse unit tangent is $m h(w)n_0+\sqrt{1-m^2h(w)^2}V_0$, where
$$
 m=\sqrt{\lambda^{-2}-P_*^2},\qquad
 P_*=\tanh(.99\cdot3.2),\qquad h=\frac{q}{\sqrt{1-P_*^2q^2}} .
$$
Take a subarc with $h'\ne0$ and varying $h^2$. The signed transverse curvature, up to a fixed orientation sign, is $m h'/\sqrt{1-m^2 h^2}$. Thus the ratio of the transverse curvature between two different phases is nonconstant on the input. Fixed coordinate-speed factors do not affect this ratio.

If $Q$ were constant, the ratio $N_c/N$ on every interior slice at fixed $x$ would be independent of $y$, by the factor $\sqrt{(c-P(x))/(c+Q)}$. Its continuous boundary value on the curved arc is then independent of $y$ as well, since the reference transverse curvature there is nonzero. This contradicts the input. Therefore $P$ is constant and the **longitudinal** unit tangent is independent of the transverse label. The [transverse Gram identity](R940-transverse-two-point-gram-transport-forces-the-whole-parallel-tangent-continuation-to-stay-planar.md) now applies on such a continuation with the changing input arc.

The assertion concerns a single regular principal coordinate rectangle. It does not rule out changing principal directions, a different conjugate net, or continuations traversing additional degenerate interfaces without that regular spectral normalization.
