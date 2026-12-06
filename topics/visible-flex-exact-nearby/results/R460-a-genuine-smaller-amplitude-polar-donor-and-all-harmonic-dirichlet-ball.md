# R460. A genuine smaller-amplitude polar donor and an all-harmonic Dirichlet ball

This supplies the new fixed metric used by the .86 bridge search. It does not close that bridge. There is a real analytic, strictly convex embedded disk with
$$
g=E(r)\,dr^2+r^2d\theta^2,\qquad 0\le r\le1,
$$
and exact height $z_0=h(r)+f(r)\cos4\theta$. At its outer circle the exact data are
$$
E=17/5,\qquad f=473/25000=.01892,\qquad f'=5203/50000=.10406.
$$
The radial derivative $a=h'(1)$ is the unique mean-one horizontal-period root in the interval of radius $10^{-47}$ centered at
$$
1.56691139066994837119375329595063815945235115812352605341661911660735239.
$$
On the entire donor disk,
$$
.4658<K<1.1,\qquad N_z>.40975,\qquad
\max|\kappa_i|<2.230,\qquad
\nabla_g^2z_0>.0856\,g,\qquad
\max|\kappa_i|/N_z<5.437.                                  \tag{1}
$$
With $h(0)=0$, the true mean height satisfies
$$
.59662<h(1)<.59914.                                         \tag{2}
$$

On this **same fixed metric**, every smooth even fourfold boundary perturbation
$$
b(\theta)=\sum_{j\in4\mathbb N}b_j\cos(j\theta),\qquad
\sum_j j^2|b_j|\le .0115                                   \tag{3}
$$
has a unique strictly convex spacelike Darboux filling with boundary height $z_0+b$. It is a genuine embedded disk, with a regular umbilic pole and the actual full spatial period. No finite Fourier projection is used in this existence statement. The bounds (1)--(2) concern $b=0$; they are not automatically bounds for every filling in (3).

After fixing a particular smooth $b$, the shrinking-hole construction of R435 gives an actual flat open polar grip, an unchanged outer rotational metric, and complete outer Cauchy data converging to those of this filling. For $b=0$ the graft can be chosen with absolute shape below $2.24$ and ordered surface-normal balls of radius $.18$ on the entire resulting disk. This remains an open-surface input.

## 1. Period and the complete radial computation

Use the full rational four-mode equations of [R433](R433-an-exact-macroscopic-fourfold-polar-disk-with-an-umbilic-pole.md), with the new data above. In its variables
$$
p=f/r^4,\quad v=rf'/f-4,\quad H=h'/r,\quad t=r^2,
$$
the initial values are $p=.01892$, $v=1.5$, $H=a$, $E=3.4$. The field and the interval Taylor/Picard procedure are unchanged; the solution and its numerical enclosures are new.

The two endpoint period residuals are enclosed in strictly negative and positive intervals around $\mp1.66432222345431\,10^{-47}$, respectively. The complete 4096-node integer calculation includes its analytic alias bound $10^{-63}$. The old strip majorants remain valid: in $|\operatorname{Im}(4\theta)|\le.04$, the new $f,b,a$ make $|a+b\cos4\theta|<1.697$, and the same radicand and numerator bounds apply. There is also uniqueness in the bracket. Writing $c=\cos4\theta$ and $B=1-16f^2(1-c^2)$ at $r=1$, its yaw rate has derivative
$$
\partial_aY=\frac{a+(b-16Ef)c}{(EB-(a+bc)^2)^{3/2}}>0.
$$
Here $a>|b-16Ef|$. The full horizontal development has zero curvature, identity period and the genuine reflection axes exactly as in R433.

The [new integer source](../notes/2026-12-06-e68bc6c3-scale86-polar-core.mjs) uses 1500 closed radial cells down to $.01$, degree-15 Taylor remainders with Picard boxes, and a closed 32-cell partition of the whole cosine interval in every radial box. All scientific comparisons use dyadic BigInt endpoints at scale $2^{224}$. Besides the earlier sectional bound it now encloses the actual absolute shape and the positive Hessian eigenvalue.

To specify that extra observer, write $L,M,C$ for the actual orthonormal second-form entries. The kernel's three numerators are $N_zL,N_zM,N_zC$. Let $R$ be the sum of the largest absolute diagonal numerator and the absolute mixed numerator on a box. Then
$$
\|\mathrm{II}\|\le R/N_z,\qquad
\|\mathrm{II}\|/N_z\le R/N_z^2,\qquad
\lambda_{\min}(\nabla_g^2z_0)\ge K N_z^2/R.                 \tag{4}
$$
The last inequality uses $\det_g\nabla_g^2z_0=KN_z^2$ and the positive tangential Hessian entry. Thus it applies to the genuine positive branch, not merely its trial matrix.

The complete new enclosure on $.01\le r\le1$ gives
$$
\begin{aligned}
\max|\kappa_i|/N_z&<5.436123,& N_z&>.40975900,\\
\text{yaw numerator}&>.49029043,& N_zC&>.18071236,\\
K&>.46580373,&\max|\kappa_i|&<2.22979729,\\
\lambda_{\min}(\nabla_g^2z_0)&>.08568676,&K&<.97177632.
\end{aligned}                                             \tag{5}
$$
The exact endpoints, not rounded displays, are preserved in the [receipt](../notes/2026-12-06-e68bc6c3-scale86-polar-receipt.json). At $r=.01$ they imply
$$
\begin{aligned}
.01189967727&<p<.01189967754,\\
.00006018233&<v<.00006022726,\\
.9858430317&<H<.9858430502,\\
1.00009718862&<E<1.00009718868 .
\end{aligned}                                             \tag{6}
$$

## 2. The actual pole, its analytic metric, and height

The R433 tail argument applies on the preliminary box
$$
.011<p<.0145,\quad .97<H<1.02,\quad |v|<.002,\quad
.999<E<1.003,\quad r\le.01 .
$$
Reducing its lower bound for $p$ does not worsen any of the displayed estimates: they use the upper bound for $|p|$, positivity of $p$, and the lower bound for $H$. In particular period one gives
$$
1<E<1+1.05t,\quad G>143.8,\quad .90<\Gamma<1.10,
$$
and the same rearranged differential inequalities give
$$
|v_x-\lambda(v)v|<11t,\quad
|(\log H)_x-\mu(v)v|<4t,\quad
1.9<\lambda(v)<2.1,\quad |\mu(v)|<1 .
$$
The bounds (6) fit the original $|v|\le.000063$ starting allowance. Backward variation of constants therefore gives $\sup|v|<.000613$, changes of $\log p,\log H$ below $.000323,.000523$, and prevents every first exit. The positive pole limits exist. The same tail shape estimates yield $N_z>.9999$, $N_zC>.969$ and $\max|\kappa_i|/N_z<1.04$. Also $.899<K<1.1$ there; (4) gives a Hessian lower bound far above $.0856$. This proves the full-disk bounds (1).

The resonant analytic-pole argument in [R444](R444-a-quantified-all-harmonic-dirichlet-neighborhood-on-the-original-positive-fourfold-disk.md) is an argument for these rational equations with arbitrary positive limiting $p_*,H_*$. Its hypotheses have just been verified for the new solution. In particular the order-$t$ forcing in $v_x-2v$ cancels. Substituting $v=tV$ and $E=1+tH^2+t^2J$ gives its analytic system
$$
X_t=F(t,X,J),\qquad
tJ_t=-2J+B(t,X)+tL(t,X,J),\qquad X=(p,H,V).
$$
The bounded solution is the unique small integral-equation solution and is analytic in $t$ at zero. Thus the Cartesian metric and $z_0$ are real analytic at the pole; its shape is umbilic.

The actual height integral on $.01\le r\le1$ is in
$$
[.59662491309034,\ .59907971703795].
$$
The remaining positive tail is less than $.000051$, since $h'=rH<1.02r$. This proves (2). Positive horizontal Jacobian, full period and positive turning give nested convex projected parallels, so the actual donor is an embedded convex graph.

## 3. A quantified complete Dirichlet ball on this metric

Write $s$ for intrinsic radial arclength, $u=r_s$, and $S=s(1)$. From positive $K$, $E(0)=1$ and $E(1)=3.4$,
$$
r\le s\le\sqrt{3.4}\,r,\qquad .542<su/r\le1,\qquad S<1.844.
$$
The donor obeys
$$
\nabla_g^2z_0\ge .085\,g,\quad |\nabla_gz_0|<.913,\quad
(z_0)_s\ge .085\,s,\quad K<1.1<3.                         \tag{7}
$$
Extend (3) by the complete Cartesian harmonic series
$\eta=\sum b_jr^j\cos j\theta$. Its exact Hessian formula is the one in R444. Since $j\ge4$, $u\le1$ and $Kr^2<3\le j-1$, each diagonal/mixed row is bounded by $2j^2r^{j-2}$. Hence
$$
|\nabla_g\eta|\le .002875r^3,\qquad
\|\nabla_g^2\eta\|\le .023r^2.                             \tag{8}
$$
Set $\psi=(s^2-S^2)/2$ and $c=.045$. The two barriers
$$
z_-=z_0+\eta+c\psi,\qquad z_+=z_0+\eta-c\psi
$$
have the same prescribed boundary height. Their Hessians are positive, with lower bound $.085-.045-.023=.017$, and their Hessian changes from $z_0$ have the required strict opposite signs, since
$$
c(.542)-.023=.00139>0.
$$
Their gradients stay below
$$
.913+.045(1.844)+.002875=.998855<.999 .
$$
The lower squared-gradient change is nonnegative because
$$
2(.045)(.085)-2(.913)(.002875)=.00240025>0.
$$
For the upper barrier the coefficient of $s^2$ is at most
$$
-2(.045)(.085)+2(.913)(.002875)+(.045+.002875)^2
=-.000108234375<0.
$$
Here $r^3\le s^2$ and $r^3\le s$ on the disk. Strict Hessian ordering and these gradient signs give the two Darboux inequalities.

Apply precisely the global subsolution/supersolution argument of R444, using Guan's Theorem 5.1 cited there, with $1-|p|^2$ smoothly extended to a positive function outside a neighborhood of $|p|\le.999$. Boundary gradient bounds follow from the barriers. The norm of the actual gradient cannot have a positive interior maximum: at such a point positive definite Hessian would force the gradient to vanish. Thus the genuine solution stays on the original spacelike equation. The usual elliptic comparison on this branch gives uniqueness and hence the even fourfold symmetry.

The horizontal metric $g-dz^2$ is positive and flat on the entire simply connected disk, including its pole. Its development has the actual period. Each projected parallel has positive turning, since its turning numerator is $uN_z+Q U_z>0$: radial convexity gives $U_z=z_s>0$, and the actual tangential second form gives $Q>0$. The positive horizontal Jacobian and degree-one outer curve prove embedding. Fourfold symmetry makes the critical pole umbilic. This proves the complete function-valued assertion (3).

A selected $b$ still needs its own strong rim enclosure and shape estimate before a quantitative outer continuation. In particular the donor bounds (1) are not assigned to all of (3).

## 4. The genuine grip and scope

For each fixed smooth filling, the coefficient convergence, positive limiting pole curvature and full exterior response required by [R435](R435-a-macroscopic-exact-polar-disk-with-a-genuine-fixed-open-grip.md) hold by the preceding pole argument. The exterior-hole and gentle-sleeve proofs there do not require the old numerical value of $H_*$. Choose their fixed sleeve constants for this positive $H_*$, remove its finitely many exceptional modes, and only then choose the hole sufficiently small. Their full nonlinear Cauchy solve and scalar flux condition yield the exact flat open polar patch. On each fixed outer compact annulus the entire spatial Cauchy data converge in every needed smooth norm to those of the selected filling.

For $b=0$, the donor ratio is below $5.437$. The new sleeve ratio has limiting upper bound $2H_*<2.04$, and the fixed shallow Hu piece has ratio below one. Taking the hole small keeps the whole ratio below $5.5$ and absolute shape below $2.24$. The degree argument preserves a graph over its convex outer projection. R426's vertical-section proof then gives ordered normal balls of radius $.18$, since $5.5(.18)<1$. No outer flat annulus through radius $1.55$ is claimed for this new input.

This provides a true donor, a complete Dirichlet ball and a genuine grip for the new branch. It provides neither a closed member nor the final global diameter, whole-image Hausdorff displacement, all-time reach and Euclidean noncongruence.

## Reproduction and failed first guard

The original R433 successful kernel was not rerun. The [first new-input attempt](../notes/2026-12-06-e68bc6c3-scale86-polar-attempt1.mjs), SHA256 e2cb146fa632fc21ab375d2f520fee503df668f2c4bc1cf2649fefee8bfa6dbb, completed its new radial propagation but failed provisionally requested $N_z>.42$ and $K>.53$ terminal guards. The valid conservative enclosures are wider. That attempt did not emit the complete endpoint receipt and was not declared a successful certificate.

The final source adds the full Hessian/shape observer and emits all exact endpoints before its checks. Its SHA256 is fbe93b362a47af9f9c08b4d8fd46fbe889cdc384ddca1b482b8cb551d8f372a9. The unchanged arithmetic source has SHA256 6f579cca5e2827d5b7331e1827ea3c7e62d120178d59ff07332cd498cfeeeaac and Git blob 632ac4030ed6600fdee62ded283645cfce44d82d. During execution-server outages, the exact function definitions and the full same loop were executed with the saved [resumable driver](../notes/2026-12-06-e68bc6c3-scale86-polar-driver.mjs) in the code-mode V8 runtime. All 1500 steps, both period signs and both final gates passed; its exact state is the receipt linked above. The driver checks source identities and can continue its own checkpoints. There is no need to rerun these successful cells.
