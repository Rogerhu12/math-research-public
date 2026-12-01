# A regular secondary meridian inverse for the fifth work and the physical endpoint fields

The returned octic calculation found a coupled $k=13$ mode with signed eigenvalue approximately $-.655$. Its singular work estimate was $-.000112$ and the independently evaluated fifth work was approximately $-4.10$. The cancellation sought here depends on the ratio between the signed singular term and the regular remainder. [Original octic construction](R935-a-secondary-meridian-mode-and-three-oblique-endpoint-fields-on-a-new-static-profile.md).

## The radial moment at a nonzero eigenvalue

Fix a profile $\rho$, a reflection axis and an active harmonic $k>1$. Set $h=\rho''/\rho$ and $\mathcal H_k=-\partial_z^2-(k^2-1)h$. Suppose that a real regular meridian eigenfunction $u$ satisfies $\mathcal H_k u=\lambda u$ with $\lambda\ne0$. Use whole-meridian $L^2$ normalization. Write $E,D,G$ for the three signed right-hand sides of the third-order strain equation in this quadrature and $A=G/(2\rho)$. At this $u$, define
$$
K=\int_{-1}^1\left[-\frac{k^2uE}{2\rho}
 +k\left(\frac{u'}\rho-\frac{u\rho'}{\rho^2}\right)D-\frac{k^2uhG}{2\rho}\right]dz,\qquad J=-K.
$$
Let $f$ be the radial component of the third-order spatial displacement and $w=f+A/(k-1)$. The scalar strain equation from the secondary resonance calculation gives
$$
-\mathcal H_k w=\frac{k}{k-1}A''+khA-(kD'+k^2E/2)/\rho.
$$
Pair with $u$, integrate by parts and substitute $u''=-(k^2-1)hu-\lambda u$. The two center contributions cancel. At the poles use the regular endpoint powers, or first subtract compatible local cap fields. This gives
$$
-\lambda\langle u,w\rangle=K-\lambda\,\frac{k}{k-1}\langle u,A\rangle .
$$
The radial displacement therefore satisfies the finite-eigenvalue identity
$$
\boxed{\;\langle u,f\rangle=J/\lambda+\langle u,A\rangle.\;}
$$
The identity holds in each angular quadrature. On the selected reflection axis the spatial solver uses the cosine radial component and measures the complementary sine forcing independently. Reversing the sign of $u$ changes the sign of both sides.

For the fitted form $f=s^{k+1}a(z)+s^{k-1}b(z)$, $s=\sqrt{1-z^2}$, the identity gives one linear constraint on the actual spatial coefficients. Let $m$ be the row of the two radial moments in the polynomial basis and $g_*$ the required scalar. With $x_0=m^Tg_*/(mm^T)$ minimize the three strain residuals over $x_0+\ker m$. The full forced response along the secondary mode is retained separately from the complementary fit. The numeric $u,\lambda$, integrals and strain equations use the displayed finite basis. A higher-degree reconstruction measures their residual at every finalist.

## A search on one regular side

The static profile has $U=b+(1-b)v+a v(1-v)+d v(1-v)(2v-1)$, $v=z^2$, and $\rho=s\sqrt U$. Each search holds $a$ fixed and recalibrates the primary threefold ground at new $d$. For a fixed horizontal mean $\sigma$, choose one signed real root $q$ of the cubic equation with $\sigma>|q|$. Compute all cubic coefficients with the same linear inverse before evaluating the unsquared fifth work. Different profiles and ellipses are candidate initial metrics. The physical calculation freezes one metric before continuing the two legs.

Put $R=(27/8)(1-k^{-2})\sum_\nu J_\nu^2$. Near a simple coupled secondary pole the earlier resonance result gives $W_5=R/\lambda+O(1)$ under its bounded-complement hypotheses. Away from the pole $B=W_5-R/\lambda$ defines a measured remainder. The estimate $\lambda=-R/B$ proposes a new profile. Fifth sign refinements keep the same harmonic and eigenvalue index, the same sign of $\lambda$, the same signed elliptic axis and the same $\sigma$. The calculation records each new spectrum, both couplings, $R/\lambda$, $B$, both total fifth components, the strain residuals and the actual sizes of the fields. Opposite exact fifth signs on a certified regular interval would give a root by continuity. Finite signs and sampled positive distances from zero identify trial profiles and leave the continuum question open.

The original spectrum and ellipse tables come from the finished octic archive. The search uses previously recorded sign-changing spectral cells and a measured nonzero coupling for that harmonic and eigenvalue index. Only new profile parameters incur a new calibration. Two spatial families on the selected new metric include the three complete archived oblique endpoint displacements and are tested for all three metric components, curvature, ordered normal balls, both material registration parities and the whole initial diameter.

## Whole-sphere size of the actual finite fields

Write $X=L(\sqrt U\,n_x,\sqrt U\,n_y,z)$ for the stored positive diagonal $L$. Before $L$ acts, the squared speeds in the round orthonormal meridian and angular directions are
$$
s^2+(zU-s^2U'/2)^2/U,\qquad U.
$$
Bernstein bounds for $U$ and $zU-s^2U'/2$ on a closed $z$ interval give a lower bound for each. Multiplication by $\sigma_{\min}(L)^2$ gives a lower bound $\mu$ for the least eigenvalue of the fixed metric relative to the round metric. Use division only where $U$ and $\mu$ have positive lower bounds.

Each Cartesian harmonic is a polynomial $p(z)$ times $\zeta^j,\bar\zeta^j$ or their real part, where $\zeta=n_x+i n_y$ and $j\ge0$. For the horizontal complex pair its Euclidean norm is the complex modulus. Differentiating $s^jp(z)e^{\pm ij\phi}$ in colatitude and unit azimuth gives the following upper bound on the sum of the two derivative norms.
$$
|p'|s^{j+1}+j(1+|z|)|p|s^{j-1}.
$$
Omit the second term for $j=0$. The bounds extend to the poles by continuity. Sum them over the finite terms, multiply by $\|L^{-T}\|/\sqrt{\mu}$ and maximize the slab bounds. This bounds the whole-sphere operator norms of $dW_2,dW_3$ for the frozen metric. The code uses the rational expansions of the binary Jacobi coefficients, dyadic Bernstein subdivision and upward rational square roots. The estimates concern these actual finite fields. Bounding their difference from continuum solutions requires additional inverse and residual estimates.

## Keeping a secondary eigenvalue on one side throughout a parameter interval

For two even regular factors $R,R_0$, write $A=R'/R$, $B=R''/R$ and use a subscript $0$ for the reference. On $(-1,1)$ put $S=1-z^2$ and $\gamma=k^2-1$. The shape potential and its upper bound satisfy
$$
h=-S^{-2}-2zA/S+B,\qquad h_0\le H=\|A_0\|_\infty^2+\sup B_0 .
$$
The upper bound follows by completing a square in $1/S$. Every function in the common even form domain has zero pole trace. The one-sided Hardy inequality on each half gives $\|u/(1-|z|)\|_2\le2\|u'\|_2$, by integration by parts followed by Cauchy–Schwarz and density. As $S\ge1-|z|$, one obtains $\int u^2/S\le2\|u\|_2\|u'\|_2$. Let $\Delta A=\|A-A_0\|_\infty$, $\Delta B=\|B-B_0\|_\infty$. For the quadratic form $Q=\|u'\|^2-\gamma\int h u^2$ this gives
$$
|Q-Q_0|\le \gamma\Delta B\|u\|^2+4\gamma\Delta A\|u\|\|u'\|.
$$
For $0<\epsilon<1$, use $\|u'\|^2\le Q_0+\gamma H\|u\|^2$ and Young's inequality to bound $Q$ from above and below by $(1\pm\epsilon)Q_0$ plus the corresponding signed scalar multiples of $\|u\|^2$. Applying the min–max principle on the common even form domain gives, for each index,
$$
|\lambda_j-\lambda_{0j}|\le \gamma\Delta B+
  \epsilon(\lambda_{0j}+\gamma H)+4\gamma^2\Delta A^2/\epsilon .
$$
Thus if $2\gamma\Delta A\le\sqrt{\lambda_{0j}+\gamma H}$ the final two terms can be replaced by $4\gamma\Delta A\sqrt{\lambda_{0j}+\gamma H}$, using a limit at equality. The radicand is positive for a nonzero Dirichlet-pole eigenfunction. For the octic family $A=U'/(2U)$ and $B=U''/(2U)-A^2$. All suprema in this estimate can be bounded with rational arithmetic on a positive parameter rectangle. A strictly signed reference interval farther from zero than this variation bound traps the true eigenvalue on its original side.

The public calculation also tests the selected octic directly using the $L^2$ spectral parameter. This differs from the earlier signed *energy* parameter in the quartic gap calculation. Set $P=SU$. The even center solution obeys the polynomial equation
$$
4P^2u''+\big[\gamma(2PP''-P'^2)+4\lambda P^2\big]u=0,\qquad u(0)=1,\quad u'(0)=0 .
$$
The two standard ordinary Taylor solutions give the fundamental matrix for $(u,u'/k)$. Carry its oriented projective ratio by enclosing the two endpoints through each step separately. A nonvanishing denominator on a step's input ratio interval makes the exact fractional-linear map monotone there. A certified upper bound $C$ on $\gamma h+\lambda$ ensures at most one zero between known signs a distance $\Delta z$ apart when $C\Delta z^2<9<\pi^2$, by the Dirichlet interval inequality. If $uu'>0$ and the polynomial in square brackets has a strictly negative Bernstein upper bound throughout the remaining interval to the pole, no further zeros occur and the solution cannot be pole regular. The Sturm oscillation count gives the number of even eigenvalues below this $\lambda$. Counts at $l,r$ with $N(l)\le j<N(r)$ therefore enclose the $j$th eigenvalue in $(l,r)$. Interval coefficients make the same conclusion uniform for every $(b,d)$ in the specified rectangle when both shots close.

The first rectangle is the selected binary profile itself. A second rectangle, when available, covers the recorded same-side fifth bracket and an explicitly printed interval of $b$. The Sturm conclusion applies to every profile in that rectangle. Inclusion of a continuum primary-ground branch in the rectangle still requires its own proof. These counts follow the physical continuation and preserve its complete saved states even if the quantitative enclosure remains open.


## An octic parameter rectangle for a simultaneous primary root and fifth-work zero

Write $x=z^2$, $S=1-z^2$ and
$$
 U=b+(1-b)x+a x(1-x)+d x(1-x)(2x-1),\qquad P=SU,\quad\rho=\sqrt P .
$$
The shape variable here is the octic coefficient $d$. The constant $a$ may be fixed throughout the rectangle. Assume $0<b<1$, $U>0$ and, uniformly there,
$$
 1-b>3|a|+7|d|,\qquad 1-2b+a-d>0,\qquad |a|+|d|<1 .
$$
For example $U\geq\min(b,1)-(|a|+|d|)/4$ is sufficient for positivity. These are sufficient conditions on this new profile domain. They can be replaced by direct polynomial sign estimates on a particular smaller box.

Put $R=2PP''-P'^2$ with derivatives in $z$. Expansion gives
$$
 P=b+(1-2b+a-d)x+[-(1-b)-2a+4d]x^2+(a-5d)x^3+2dx^4,
$$
$$
 R'=2PP''',\qquad P'''=24z[-(1-b)+a(-2+5x)+d(4-25x+28x^2)].
$$
On $[0,1]$ the absolute values of the two polynomials multiplying $a,d$ are bounded by $3,7$, respectively. Thus $R$ is strictly decreasing on $0<z<1$. It starts at $4b(1-2b+a-d)>0$ and ends at $-4$ because $U(1)=1$. Since $\rho''=R/(4P^{3/2})$, its sign changes once from positive to negative on the half interval.

Let $\lambda_3$ be the even ground eigenvalue for $-\partial_z^2-8\rho''/\rho$ on the regular pole domain. Consider any parameter point where $\lambda_3=0$, with the real normalized positive even ground $u$. Then $v=u/\rho$ satisfies
$$
 (\rho^2 v')'=-9\rho\rho''v,\qquad
 (\rho^2v')(0)=0,\qquad \lim_{z\to1}\rho^2v'=0.
$$
The pole equality follows from the regular power $u=O(S^2)$ and its differentiated regular expansion. The right side changes sign once from negative to positive. Therefore $v'<0$ on $0<z<1$. The logarithmic profile variation $w_b=\partial_b\log\rho=S/(2U)$ satisfies
$$
 w_b'=-\frac{z}{U^2}\left[1+(1-x)^2\{a+d(4x-1)\}\right]<0.
$$
Indeed $|(1-x)^2(4x-1)|\leq1$. The simple-ground Hellmann–Feynman identity and $\partial_b(\rho''/\rho)=(\rho^2w_b')'/\rho^2$ give on the full interval
$$
 \partial_b\lambda_3=16\int_{-1}^1u\rho (u/\rho)' w_b'\,dz>0 .
$$
All boundary terms vanish by the same pole expansions. On a compact parameter box the pole's leading inverse-square potential is fixed; variation of its lower-order terms is form bounded on the common regular energy domain. The normalized simple ground and eigenvalue thus vary continuously, and differentiably locally in these smooth profile parameters. This derivative sign is established at every zero. It gives a transverse crossing from negative to positive there. A fixed-$d$ interval can consequently contain at most one zero. Opposite strict signs on its two $b$-faces supply exactly one; the implicit function theorem then gives a continuous primary branch $b(d)$ throughout the parameter interval, with the corresponding smooth local continuations. These arguments require no off-zero monotonicity statement.

There is also a route that uses only opposite signs on full faces. Fix one reflection-invariant first mode and the same spatial normalizations throughout the box. Extend the cubic and fifth scalar works continuously to its interior, using the normalized primary ground and the same chosen complement for all parameters. For example, one may follow a separated simple primary eigenline, impose its orthogonality gauge, and solve on its complement with a uniformly bounded inverse. Every other required signed inverse, including the selected secondary channel, needs its own gap on the whole box. The extended works must agree with the actual normalized compatibility conditions wherever the preceding equations vanish. The elliptic shape parameters must remain positive definite. If the cubic has a continuously chosen simple root $q(b,d)$ throughout and $\lambda_3$ has opposite signs on the two $b$-faces while the **unsquared** fifth work has opposite signs on the two $d$-faces, the Poincaré–Miranda theorem provides a common zero of these last two functions. Without prior selection of a cubic root, the same theorem can be applied to $(\lambda_3,C_3,C_5)$ on a three-dimensional $(b,q,d)$ box with the corresponding signs on its three pairs of opposite faces. Opposite signs are to hold over each entire face, with consistent orientation for each component. This reasoning does not identify zeros by allowing a secondary eigenvalue to cross a pole.

Such a common zero concerns the specified normalized first mode and fixed material chosen at that parameter. An actual open-path solution, its metric tolerance, global thickness and the two amplitude requirements need their own verification. The face hypotheses above remain to be demonstrated for any proposed numerical rectangle.
