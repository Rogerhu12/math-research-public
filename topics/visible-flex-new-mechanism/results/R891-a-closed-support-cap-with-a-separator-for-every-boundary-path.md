# R891. A closed variable-support cap with a complete separating circle that removes the oblique short-path deficit

## 1. Two physical end boundaries and a new interior

Use the R888 angular constants a=.36, b=.34, d=.42, e=.006, normal n=(cosθ,sinθ), tangent v=(-sinθ,cosθ), offset r=.105, upper base span T=.44, onset ε=.0001 and terminal base width l=.001. All displayed decimals are real rationals. Keep the asymmetric cylinder section with base support
\[
 h_0=(a^2\cos^2\theta+b^2\sin^2\theta)^{1/2}+.42\cos\theta
                      +.006(\cos3\theta-\cos\theta).
\]
Change its half height to h=.62. The upper marked physical disk has radius .30 and level \(h+T+r=1.165\). Reflect below the cylinder and put the same four independently identified stationary markings on the two disks. The hard angular label on the cylinder is the exact unchanged R888 arclength mark. This is a different complete spatial starting input, and will have its own selected radial material.

Write f(t)=g(t)/g(T), with g(0)=g′(0)=0, g″=2S₅(t/ε) until ε and g″=2 afterwards, so \(g=t^2-\epsilon t+2\epsilon^2/7\) there. Put \(x=\max(0,(t-T+l)/l)\),
\[
 B=x^3[1-(1-x)^{1/3}]=\sum_{j\ge1}a_j x^{j+3},\qquad
 G={\sum_{j=1}^8a_j x^{j+3}\over A_8},\quad A_m=\sum_{j=1}^m a_j .
\]
Here \(a_1=1/3,\ a_{j+1}=a_j(j-1/3)/(j+1)>0,\ \sum a_j=1\). The first six sum to \(3943/6561>3/5\). Low powers dominate the omitted high powers on [0,1], giving \(B\le G\le B/A_8\). Positive power coefficients also give \(0\le G''\le B''/A_8\) in the same x. Define
\[
 b_m=.65+.21\cos\theta,\qquad
 H=(1-f)h_0+f b_m-.35B-.21G\cos\theta .                         \tag{1}
\]
The true body is the outward parallel at r of the compact solid with this sectional support and both flat fillings, with the small stationary graph markings restored. A scalar shrink of the whole support would give a different centre or a different endpoint radial jet. The distinct bounded polynomial G completes the lateral shift before differentiation at the flat end.

Let \(A=b_m-h_0\). One has \(0<A\le.50\): at the negative cosine \(c=-\cos\theta\ge0\),
\[
 A=.65-\sqrt{b^2+(a^2-b^2)c^2}+.21c-.024c(1-c^2).
\]
Its derivative exceeds \(.21-.024-(a^2-b^2)/b>0\). The right end c=1 gives .50. On the positive half the upper bound is .31 and \(A\ge .65-a-.21>0\). Consequently \(H_{tt}\le 2(.50)/g(T)<5.17\), because every trim has nonnegative second derivative in every direction. Its value is nonnegative as well: \(.35B-.21G\ge0\). The curvature radius of a section is
\[
 (1-f)(a^2b^2/h_e^3-8e\cos3\theta)+.65 f-.35B.
\]
Before the trim it exceeds .273; during it \(f>.995\) and the radius exceeds .296. Thus every section is strictly convex.

At the last rim put \(y=(1-x)^{1/3}\). Since \(G(1)=1\) and G has a finite polynomial derivative, the base support is \(.30+.35y+O(y^3)\), its nonconstant angular part and its angular derivatives are \(O(y^3)\), and \(t=T-l y^3\). The regular physical radius and height have expansions
\[
 R=.30+.35y+(3lr/.35)y^2+O(y^3),\qquad Z=h+T+r-l y^3+O(y^4).
\]
The horizontal polar inverse is regular. Both hard radial and angular second-order traces agree with the marked flat disk in those physical coordinates. At the starting circle \(f=O(t^5)\) gives the true cylinder two-jet. The cutoff at x=0 has four vanishing orders, enough for this regular C² physical join. Use the R890 true endpoint registration, now with .35 as the linear terminal support coefficient.

## 2. Every path has to cross the separator

Let \(t_b=T-l=.439\). The corresponding *physical* curve on the outward offset is a complete separating circle in the top annulus; it need not be a horizontal circle. Every continuous rectifiable path from any starting point on the entrance to the entire top disk rim meets it. This remains true if the path first visits the bottom half. Write \(c=(.21,0)\). At the intersection point a the exact support formula for the outward offset gives
\[
 |a_{xy}-c|\ge (a_{xy}-c)\cdot n_\theta
 =.65-(1-f(t_b))A+\frac{.105}{\sqrt{1+[f'(t_b) A]^2}}>.689 .
 \tag{2}
\]
Indeed \(f(t_b)>.9954,\ f'(t_b)<4.55,\ A\le.50\). Horizontal tangent components are orthogonal to \(n_\theta\). The real inequality compares physical support with a fixed point, not the support of a projected base label in a different phase.

Any starting point p on the actual oval obeys \(|p_{xy}-2c|\le.36+.012+.105=.477\) by its support in its own translated plane. A terminal circle point q has \(|q_{xy}|=.30\). The sum of horizontal variations of the two path pieces obeys
\[
 |p_{xy}-a_{xy}|+|a_{xy}-q_{xy}|
 \ge |a_{xy}-2c|+|a_{xy}|-.777
 \ge 2|a_{xy}-c|-.777>.601 .
\]
Their signed vertical displacements sum to T+r=.545. Apply the triangle inequality in the horizontal-length/vertical-coordinate plane to the two chord lower bounds. Every such path has length greater than \(\sqrt{.601^2+.545^2}>.811\). Meanwhile the largest entrance-to-*full-rim* Euclidean chord lower bound is \(\sqrt{.585^2+.545^2}<.800\), attained at the known .885 positive axial point. For all other entrance points, \(|p_{xy}|\le.885\) bounds the distance to the round rim by the same expression. In particular no hidden angular path, independent of its winding, can recreate the specific R888 obstruction in which one path is shorter than that far chord. The new scalar lower bound supplies a necessary bound on the length of a common radial material. Equality of the true intrinsic boundary distances is still a separate nonlinear requirement.

## 3. The complete moving shell

The global one-sided support argument of R888 applies to (1) with M=5.17 and flat end fillings: \(N_P\cdot(Q-P)\le M|Q-P|^2/2\) for all base points P and Q. At any angular trim orientation the bound follows from section support in the starting normal and the one-variable bound on H_tt. The offset has inner rolling radius .105 and outer radius at least \(1/5.17-.105>.088\). The same endpoint graph gives the correct regularity of the offset. To include all possible relative angles to the fixed graph marks use \(\tau=.084\). At \(Z<1.165-.0001-.168\) the vertical separation suffices. For any upper cap point in the remaining height band before the trim, \(H_t\ge0\), so \(Z\le h+t\) and \(t>.376\). At this radius \(f>.72\); by \(h_0\ge-.092,\ b_m\ge.44\), the outward supporting component exceeds \(.44-.532(.28)>.29\). In the trim, \(B\le G\le1\) implies \(.65-.35B-.21(1-G)\ge.30\), and the residual \((1-f)A<.0025\). Thus all such points project more than .29 from the marking axis. Marked points project within .020. All these mixed distances exceed .168 at every phase. Both orders on the marked and unmarked flat disk are covered by the same small Hessian graph; opposite ends are separated by height. The two-sided reach of the closed marked surface is at least .084.

For every base height its support relative to c is at most .65. Initially the difference is bounded by \(.36+.21+.012<.65\); during the loft it is bounded by convex interpolation and the nonnegative trim. Thus every physical point has horizontal distance at most .755 from c, and \(|Z|\le1.1651\) including the markings. The equivalent centre rotates with the unmarked shell, and both static disks have smaller radial bounds for every such centre. Hence for each phase the complete diameter is less than \(2\sqrt{.755^2+1.1651^2}<2.779\). Grip diameter .60 and reach .084 exceed .2 and .03 times this true upper bound.

For the endpoint displacement use \(p=(.885,0,0)\) again. The opposite phased cylinder is at horizontal distance at least .84. On the opposite caps their horizontal first coordinate is bounded by \(H(t,\pi)+r\le.045+.50 f(t)\), and their absolute height is at least h and at least h+t−r, since \(H_t\le Mt\) when positive. For t≤.25, \(f<.324\), so the horizontal gap exceeds .678 while \(|Z|\ge.62\). For .25≤t≤.35 the horizontal gap exceeds .522, and \(|Z|\ge.765\). For t≥.35 the vertical gap exceeds .865. Every one of these cases yields distance greater than .84 to p. The fixed disks and their markings are farther by height. Therefore \(\delta_{\rm hold}\ge.84>.30D\), with D measured on the complete reference phase. The four distinct stationary signatures force any congruence to fix the same noncoplanar centres. The unmarked parents rotate together, so the optimally registered motion also has the previous small upper bound .0002. None of these geometric estimates asserts isometry to a common material yet.

## 4. How much real shape change these conclusions allow

Apply the actual R890 supported angular and radial shape directions to (1). Let \(b_0,b_1,b_2,b_\rho\) bound \(|\delta H|,|\delta H_t|,|\delta H_{tt}|,|\delta H+\delta H_{\theta\theta}|\) on the entire real cap. The exact Bernstein formulas in R890 charge each nonzero direction and provide one such four-tuple. Sufficient strict margins are \(b_0<.003,\ b_1<.015,\ b_2<.10,\ b_\rho<.21\). The two hard boundary curves and their jets stay fixed. The separator in (2) loses at most \(.003+.105(.015)\) since \(p\mapsto(1+p^2)^{-1/2}\) is 1-Lipschitz. Thus every complete route still has horizontal variation exceeding \(2(.689-.003-.105(.015))-.777>.5918\); including .545 height, every length is greater than .804, above the far chord. The true complete diameter is at most \(2\sqrt{.758^2+1.1651^2}<2.782\). The base curvature bound becomes 5.27, giving an exterior rolling radius larger than .084. In the high band the earlier pretrim lower bound on t decreases by at most .105(.015), still giving \(f>.71\) and supporting component above .28 after the spatial error. In the trim it remains above .29. The witness horizontal gaps drop by at most .003; the three paired radial-height estimates still exceed .84. This gives an open set of true worlds satisfying the complete geometric budgets and the all-path comparison. Failure of a coefficient envelope need not imply failure of the physical shell.

The full support-development solver evaluates every signed curvature source and all endpoint functions, the actual degree-one material inverse, all three Gram rows and all directional columns on this different input. The original R888/R890 natural units remain assigned to their original inputs. The still unresolved question here is whether the spatial shape and one fixed radial D and common length can satisfy all those conditions at once. A candidate meeting the numerical gates must retain the same D, length, shape family and phase interval through the common refinements.
