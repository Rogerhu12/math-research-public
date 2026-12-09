# A directly computable all-angular reflection test on one closed meridian

Consider a rotational disk with physical downward height $d$ beyond its positive polar core. Its radius $f$ is positive. Set $q=f''/f$ and require $f'(D)=0$ at its final circle. On every even angular mode $n\ge2$ the regular homogeneous physical displacement satisfies
$$U_n''+(n^2-1)q(d)U_n=0.$$
The complete reflection condition is $U_n'(D)=0$. On the positive disk used in the companion fourth-order construction the regular $U_n,U_n'$ are positive at the rim after choosing its normalization. This follows from its hypergeometric expansion with positive coefficients; for $n=2$ the corresponding solution is proportional to $r^3$. On any further interval $q<0$ both remain positive by the differential equation. For a genuine positive control of a higher mode the nonvanishing normalized terminal derivative is sufficient for solving its one homogeneous boundary equation.

Prescribe $q$ continuous and affine on each of finitely many height intervals. On the first interval its initial value matches the true positive donor curvature, and $f,f'$ have the true donor rim values. This defines a single global $C^2$ meridian by $f''=qf$. Assume there is exactly one sign change, lying strictly inside an increasing affine segment, and that all remaining knots through the mirror have positive potential. Require the exact oscillatory action
$$S=\int_{\{q>0\}}\sqrt q\,dd=\pi p/b,$$
where $b$ is odd. For the numerical candidates $p/b=2/15$. The action is an elementary function of all the knots: for positive endpoint values $a,b'$ on an interval of width $h$ it is $2h(a+\sqrt{ab'}+b')/[3(\sqrt a+\sqrt{b'})]$. On the unique crossing interval it equals $2(b')^{3/2}/(3m)$, where $m>0$ is its slope and $b'>0$ its outgoing value.

Here is a finite cutoff that controls the infinite tail, including the phase convention. Put $\nu=\sqrt{n^2-1}$, let $q_-<0<q_+$ be the crossing segment's endpoint values and $S_+=2q_+^{3/2}/(3m)$. On this segment use the exact Airy argument $X=-(\nu/m)^{2/3}q$. The physical solution is $a_A\operatorname{Ai}(X)+b_A\operatorname{Bi}(X)$. At the negative-potential end $X_-=-(\nu/m)^{2/3}q_->0$. Positivity of $U,U'$ and the Airy Wronskian give $a_A>0$ and
$$|b_A/a_A|\le h_\nu=\max\{\operatorname{Ai}(X_-)/\operatorname{Bi}(X_-),-\operatorname{Ai}'(X_-)/\operatorname{Bi}'(X_-)\}.$$
Both ratios decrease with $X_->0$ by the Airy equation and its Wronskian.

In the region $q>0$ use $z=\int\sqrt q\,dd$, $w=q^{1/4}U$, and the angle of $(w,w_z/\nu)$ measured from the positive second axis. On the affine continuation of the crossing segment $w_{zz}+(\nu^2+5/(36z^2))w=0$. The exact Prüfer equation bounds its phase derivative correction by $5/(36\nu z^2)$ and the absolute logarithmic amplitude derivative by $5/(72\nu z^2)$. At $z=\infty$ the Airy asymptotics give the $\operatorname{Ai}$ phase $\nu z+\pi/4$ and equal limiting amplitudes for $\operatorname{Ai},\operatorname{Bi}$. Extending this one auxiliary affine segment to infinity just sets their normalization. At the outgoing actual knot the phase error for $\operatorname{Ai}$ is at most $5/(36\nu S_+)$; admixture of $\operatorname{Bi}$ changes it by at most
$$\arcsin\!\left(h_\nu\exp[5/(36\nu S_+)]\right)$$
when the argument is below one. The angle bound follows by enclosing the perturbed vector in a disk whose radius is the relative norm of the added vector.

On each remaining positive affine span $z$ is the same physical action coordinate, and $w_{zz}+[\nu^2+5(q')^2/(16q^3)]w=0$. Across a knot $w_z/\nu$ receives $(\Delta q')w/(4\nu q^{3/2})$, while $w$ is continuous. The angle change of this shear is bounded by the absolute shear coefficient, by differentiating its angle along a linear interpolation. The final physical Neumann condition is $w_z/\nu=(q'_D/(4\nu q_D^{3/2}))w$. Thus with the crossing segment indexed by $j_0$ and the outgoing positive spans indexed by $i>j_0$, set
$$
E=\frac5{36S_+}
+\sum_{i>j_0}\left[\frac5{24}|q'_i|\,|q_i^{-3/2}-q_{i+1}^{-3/2}|
 +\frac{|q'_i-q'_{i-1}|}{4q_i^{3/2}}\right]
 +\frac{|q'_D|}{4q_D^{3/2}}.
$$
For even $n$, the distance of $n\pi p/b+\pi/4$ to $\pi/2+\pi\mathbb Z$ is at least $\pi/(4b)$. Hence the single strict test at any even $N$,
$$
\frac{S}{N+\sqrt{N^2-1}}+
\frac{E}{\sqrt{N^2-1}}+
\arcsin\!\left(h_{\sqrt{N^2-1}}e^{5/(36\sqrt{N^2-1}S_+)}\right)
<\frac{\pi}{4b},
$$
excludes every even homogeneous resonance $n\ge N$. Each error bound decreases with $\nu$. The formula is for exact rational action, not for an unspecified interval around that action. An interval's positive width would eventually lose the modular separation.

For the remaining finitely many even modes an outward computation can start with any positive incoming logarithmic derivative. In the negative portion $r=U'/(\nu U)$ satisfies $r'=\nu(|q|-r^2)$. Lower and upper constant-potential subintervals give two scalar Möbius maps with hyperbolic tangent, monotone in both the initial value and potential. Across the one crossing and all positive affine pieces, multiply exact $2\times2$ Airy transfer matrices for the vector $(U,U'/\nu)$. If $x=-(\nu/|m_i|)^{2/3}q$, their common fundamental matrix has columns $(\mathrm{Ai}(x),x'\mathrm{Ai}'(x)/\nu)$ and $(\mathrm{Bi}(x),x'\mathrm{Bi}'(x)/\nu)$. Its determinant is $x'/(\pi\nu)$. Constant pieces may use the elementary rotation or hyperbolic transfer. Keeping the product matrix until the end preserves dependence on the one incoming ratio.

The proposed actual base has 24 affine spans and four independently adjustable nodal values. The four residuals are $f'(D),U_2'(D),I_3/100,S-2\pi/15$. The third expression is extended off the first-harmonic focus by the same smooth integral; only on the joint zero is its reflection meaning invoked. Preliminary physical values on the binary seed are $D_0\simeq6.54584$, scaled focal ratio $.80422$ and support about $1.719$. The certified-root computation uses the exact decimal knots, the exact donor value for its first $q$ node, and the four true nodal variables. For derivative matrix interval $J$ and a preconditioning matrix $C$, the condition $|CF(x_0)|+e\,\|I-CJ\|_{\infty}< e$ row by row gives a fixed point of $x-CF(x)$ on the four-dimensional box; the norm bound also ensures $C$ is nonsingular. The geometric and high-mode tests are for the resulting box and are independent of the provisional binary seed.

A complete all-mode homogeneous kernel, should it reduce to mode two, still leaves its nonlinear odd-order compatibility equations. It supplies neither a uniform tame inverse for nearby nonrotational surfaces nor a finite-amplitude closed isometric family.

The normalizations and oscillatory asymptotics of Airy's two real solutions are in the NIST Digital Library of Mathematical Functions, §§9.2 and 9.7, especially 9.7.9–12. https://dlmf.nist.gov/9.2 and https://dlmf.nist.gov/9.7

## The true four-parameter root, whole tube, and infinite angular tail

Run 48225376068, job 148035646162, used a 192-bit Taylor/Picard enclosure on the specified 24-span meridian. The centered four-dimensional box radius was $2\,10^{-6}$. The component radii of its fixed-point image were at most $4.328\,10^{-7},7.831\,10^{-7},2.316\,10^{-7},4.071\,10^{-7}$. Each is strictly inside the original box. This proves existence of the same fixed meridian with $f'(D)=U'_2(D)=I_3=0$ and $S=2\pi/15$ exactly. The uniform derivative bound $\|I-CF'\|_\infty<1$ also makes that fixed point unique there. For this whole parameter enclosure the radius from the center is below $3.273824$, the maximum absolute principal curvature is below $1.231158$ and $N\cdot F>1.714609$. The closed reflected sphere has $D_0<6.547648$ and reach at least $.67>D_0/10$.

At $N=334$ the entire angle-error bound was less than $.052066521$, leaving a positive gap above $.0002933569$ to $\pi/60$. Every even mode $n\ge334$ is therefore nonresonant on that same exact-action physical meridian. Among the even modes from four through 332, the first direct Airy interval pass returned a positive normalized derivative magnitude for 133 modes and left 32 mode addresses unresolved. The first successful group included modes four, six and eight. Thus the entire fourth-order physical motion already exists on this new sphere as well. The remaining addresses require sharper finite transfer; no finite list is used to infer the infinite tail. Source 7406a2985ec70f5b5b0e560f85ff8ee1deaf163f, trigger c3d66a1f3162b86e86387f0f05f351ef7b2a8b02, artifact 16248120325 (1305 bytes, SHA-256 5fc6a4ab951a56e4da1a611d1c5fe8282eca817adf2974ffedaefa7d2108a572).
