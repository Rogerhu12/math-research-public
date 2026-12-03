# R368. The finite gripped belt reaches a true simple curvature-zero circle with the full difference winding

**Proved for one genuine finite object.** The actual $\kappa=.30$, $p=1.70$ gripped belt of [R362](R362-finite-exact-negative-belt-with-a-fixed-open-grip-and-large-normal-balls.md), after the stated arbitrarily small smooth monotone change of its waist, has a full nonzero cap-relative difference coefficient of winding $-2$ at a true finite cut. It extends smoothly and periodically through an actual thin negative shoulder to a complete **simple $K=0$ circle**, and the same difference winding holds there for its actual second form. The grip and whole-image witness remain finite. The new negative shoulder obeys a uniform finite curvature and horizontal-curvature budget as proved at the end.

The same object is used for the winding, the negative evolution, the material development and the geometry. No artificial positive-$K$ Gauss recombination is called a surface: those recombinations below establish a strict open sign gate, which is then consumed at $K=0$ by a separately constructed true solution. Nothing here extends arbitrary smooth Cauchy data into $K>0$. The remaining problem is the actual elliptic-side relation, including the whole phase function of a cap such as [R367](R367-finite-difference-spectrum-on-variable-curvature-caps-with-an-explicit-budget.md).

The exact sine–Gordon representation and its material-coordinate identities are [R363](R363-exact-finite-negative-sine-Gordon-and-both-material-seam-traces.md); the closed geometric criteria remain [R364](R364-finite-belt-improved-grip-and-held-with-a-complete-closed-tube-window.md).


Use the true sine–Gordon material representation of the finite negative belt with $\kappa=.30$, $a=(1+\kappa^2s^2)^{1/2}$, $\tau=\arctan(\kappa s)$. The waist curvature radius $\rho$ is the even $\pi$-periodic smooth monotone smearing in radius $.01$ of the two values $p_0=1.70$ on $|\phi-\pi/2|_{\bmod\pi}\le.70$ and $c=(\pi-1.4p_0)/(\pi-1.4)\in(.437,.438)$ elsewhere. For this note use any nonnegative even smooth mollifier, supported on that interval. The material angle satisfies $d\theta=\rho\,d\phi$, $\Phi'=1/\rho(\Phi)$ for its inverse $\phi=\Phi(\theta)$ normalized at zero. The same argument permits monotone perturbations stated below.

Take the *actual* cut $s_b=2.55$ with positive waist-to-pole meridional direction. Write $M,C$ for its orthonormal mixed and angular second form. For a real parameter $K_*\in[-.1,.2]$ define
$$
 z_0=\sqrt{1-a'^2},\quad C_0=-z_0/a,\quad
 L_{K_*}=\frac12\{(K_*+M^2)/C-C-(K_*/C_0-C_0)\}-iM.
$$
For every such $K_*$ the full rim function $L_{K_*}$ is nowhere zero with winding $-2$ as $\theta$ increases. At $K_*=K(s_b)=-\kappa^2/a^4$ this is the actual Hopf difference of two isometric immersions on the true negative belt, one the noncircular solution and the other the ordinary rotational solution with the same material radius $a$. For other $K_*$ this is an exact statement about the algebraic Gauss recombination of the true cut's $M,C$. In particular it establishes a uniform open winding gate that a small change of the transported $M,C,a,a'$ can preserve; it does not construct a positive-curvature shoulder.

## Separating the two incoming feet and their signed amplitudes

Let $Y=y(\theta,\tau)$ be the true sine–Gordon level. Set $P=\tau_Y+\tau_\theta$, $Q=\tau_Y-\tau_\theta$ there. The initial functions are $F_+=\Phi'(\theta+Y)$ and $F_-=\Phi'(\theta-Y)$. Direct integration on characteristics gives $|P-F_+|,|Q-F_-|\le .045Y$ and
$$
 \left|\tau-\frac{\Phi(\theta+Y)-\Phi(\theta-Y)}2\right|\le .0225Y^2 .
$$
For $0\le Y\le1.163$, $\tau_Y\ge1/1.70-.045Y>0$. The time value at $Y=1.163$ exceeds the required $\arctan(.765)$ because $Y/1.70-.0225Y^2>.6531$ there. The true level thus satisfies $0<Y<1.163$. The absolute comparison gives
$$
 1.245<\Phi(\theta+Y)-\Phi(\theta-Y)<1.368
$$
since $.6530<\tau<.6531$. In particular the two unwrapped normal-angle endpoints cannot *both* lie in waist transition zones. Their separations, if they did, would be within $.02$ of an integral multiple of $\pi$, or within $.02$ of $1.4$ or $\pi-1.4$ modulo $\pi$. The displayed interval misses all these closed sets.

The function $F=\Phi'$ is even and $\pi$-periodic and decreases weakly from $0$ to $\pi/2$. This follows from the reflection of the strictly positive even waist radius and its monotonicity in each quadrant. For $0\le\theta\le\pi/2$ and $0\le Y<1.163<\pi/2$, the folded argument of $\theta-Y$ is no greater than the folded argument of $\theta+Y$; equivalently compare $|\theta-Y|$ with $\min(\theta+Y,\pi-\theta-Y)$. Consequently $F_-\ge F_+$. The actual orthonormal data at the cut satisfy
$$
 x:=-a C=\frac{2PQ}{P+Q},\qquad
 M=\frac{\kappa}{a^2}\frac{Q-P}{Q+P}.
$$
Here $P,Q\in(.535,2.35)$, $1.585<a^2<1.586$, $.982<z_0<.984$. If $M\le.003$, then $|P-Q|<.106$. Indeed for $Q-P\le0$ use $F_-\ge F_+$ and $2(.045)Y<.105$; for $Q-P>0$ use the second data formula, $P+Q<4.70$. This also gives $|M|<.019$ on the stated set by using $P+Q>1.07$ in the negative case.

At any zero of $\Re L_{K_*}$ the identity is
$$
 (x-z_0)\left(1+\frac{a^2 K_*}{x z_0}\right)=\frac{a^2 M^2}{x}.
$$
The positive factor on the left is at least $1-.1586/(.535\cdot.982)>.69$. If $M\le.003$ simultaneously, one gets $0\le x-z_0<.0016$. Since $x$ is the harmonic mean of $P,Q$ and $|P-Q|<.106$, both $F_+$ and $F_-$ lie strictly between $.82$ and $1.15$, allowing the characteristic error $.045Y$. The original waist takes only $1/p_0<.589$ and $1/c>2.28$ as slopes outside its transition zones. Both feet would therefore be in transition zones, which their separation excludes. Thus on the entire closed first quadrant **every zero of $\Re L_{K_*}$ has $M>.003$**. This statement is uniform in $K_*$.

On the axis $\theta=0$, reflection gives $P=Q$, $M=0$. Its two feet have normal-angle separation less than $1.368$ and lie symmetrically about zero; both are on the $c$ plateau (halfwidth greater than $.860$). Hence $x>2.28-.053>z_0$ and $\Re L_{K_*}>0$. On $\theta=\pi/2$ both feet are symmetric about $\pi/2$, each within $.684$ of it, so on the $p_0$ plateau of halfwidth $.690$. There $x<.589+.053<z_0$ and $\Re L_{K_*}<0$. Every imaginary-axis crossing goes through the strictly lower half-axis because $\Im L_{K_*}=-M$. The whole quadrant path avoids the closed positive imaginary ray; it thus goes from the positive to the negative real axis with argument increment $-\pi$. Reflection at each endpoint conjugates the data and half-turn repeats them. The resulting full winding is $-2$. Uniform avoidance of zero and openness under uniform perturbations of the full data follow by compactness of the parameter interval and the circle.

## Narrow the exact stationary arc while retaining this winding

If desired perturb the waist in $C^0$ by $<10^{-5}$, preserving evenness, monotonicity in the first quadrant, period, and mean. The winding proof applies unchanged if its values outside the two original transition zones stay within $10^{-5}$ of their former values, including at the axes. One may arrange that the only constant interval, modulo symmetry, is the $p_0$-arc and its new normal-angle halfwidth is exactly $.653$. For instance mix the former radius with an arbitrarily small positive fraction of an even smooth monotone auxiliary radius that reaches its exact plateau $p_0$ first at $|\phi-\pi/2|=.653$, strictly increases on the rest of the open quadrant and has mean one. Such an auxiliary function is obtained by setting $p_0-b f(\phi)$ with $f$ even, positive outside the desired arc, strictly decreasing to zero and flat at its endpoint, and choosing $b$ by the mean. The shape of $f$ can be taken arbitrarily close in integral to the indicator of the complementary arc, so the auxiliary minimum can stay positive. The resulting mixed radius equals $p_0$ exactly on the narrowed arc and remains close to the original bounds. The support curve, the centers of the surviving circular patch and the normalized material phase depend continuously on the waist, in particular the previously strict width and witness margins persist where quantitatively retained.

For the local rotating sector its normal-angle loss to $s$ is $d(s)=\int_0^\tau(1-(.3p_0)^2\sin^2 t)^{-1/2}dt$. At $s=1.4$, Taylor's one-sided bound gives
$$
 d\le \tau+\frac{(.3p_0)^2}{2[1-(.3p_0)^2\sin^2\tau]^{3/2}}
       (\tau/2-\sin(2\tau)/4)<.4006.
$$
There remains a true common open angular interval over ambient phase $.50$, since $2(.653-.4006)-.50>.004$. The space diameter between two opposite-height stations still exceeds $2.74$ by the same rotational meridian formula. At $s_b=2.55$, $d\ge\tau+(.3p_0)^2(\tau/2-\sin(2\tau)/4)/2>.664$. The domain of dependence that forced the rotational sector from the circular waist no longer reaches that cut. This observation removes that particular compulsory sector; it asserts no unique continuation across a future mixed-type turn. The metric, phase, position, and global tube of a closed completion remain to be established.

## The same actual nonanalytic belt reaches the complete simple parabolic circle

At the genuine $s_b=2.55$ cut of the smooth catenoid belt take its actual orthonormal second-form data $M,C$, $C<0$, on the full material circle. Let $a_c(s)=\sqrt{1+.09s^2}$ and $K_c=-.09/a_c^4$. For every sufficiently small $\delta>0$, there is a smooth strictly negative curvature metric continuation of width $\delta$ whose outer rim has an actual simple zero of $K$ and a smooth full periodic immersion including that rim, with the same developing frame and position as the given belt. The full material $C,M$ on the parabolic rim converge in every fixed angular $C^j$ norm to their values on the original cut as $\delta\to0$. The cap-relative winding gate of the preceding finite-belt theorem persists **for the actual Gauss row at the parabolic rim**. No spatial analyticity or elliptic Cauchy theorem is used.

Extend the original metric by choosing a nonnegative smooth nonincreasing cutoff $\chi(t)$ on $[0,1]$, equal to one on a neighborhood of zero, positive for $t<1$, and proportional to $1-t$ near one with nonzero slope. Set $K(s)=K_c(s)\chi((s-s_b)/\delta)$ and solve $a''=-Ka$ with the original two data at $s_b$. These definitions agree on an open interior neighborhood. The metric stays positive with $a,a^{-1},b=a'/a$ uniformly bounded as $\delta\downarrow0$. Its curvature increases to zero with strictly positive one-sided derivative at the outer rim. It admits a smooth intrinsic extension with positive curvature immediately past the rim. Only the metric is extended to that positive side in this statement.

## An energy that is uniform at the coalescing characteristics

Write $A=(K+M^2)/C$. With the physical orthonormal frame the Codazzi equations are
$$
 C_s=M_\theta/a+b(A-C),\qquad M_s=A_\theta/a-2bM.
$$
Let $u=M/C,\ v=1/C$, $S=u^2+Kv^2$. In the original material coordinate $D_s=\partial_s-(u/a)\partial_\theta$ the two equations read
$$
 D_su=K(v/a)v_\theta-bu(1+S),\qquad
 D_sv=-(v/a)u_\theta+bv(1-S).
$$
Change temporarily to a material lift $\theta=\Theta(s,\xi)$ with $\Theta_s=-u/a$ and $\Theta(s_b,\xi)=\xi$. Define $m=v/(a\Theta_\xi)$. Its transported evolution is precisely $m_s=-bSm$. The full system at fixed $\xi$ now is
$$
 u_s=Km v_\xi-bu(1+S),\quad
 v_s=-m u_\xi+bv(1-S),\quad m_s=-bSm .
$$
In particular the evolving characteristic coefficient $m$ uses no angular derivative and its source depends only on $S$.

For $s<s_b+\delta$ put $n=\sqrt{-K}$, $T=nv$. Then $n$ is nonincreasing, $S=u^2-T^2$, and the equations become
$$
 u_s+nmT_\xi=-bu(1+S),\qquad
 T_s+nmu_\xi=(n'/n)T+bT(1-S),\qquad m_s=-bSm.
$$
The angular coefficient matrix is real symmetric. The only derivative of $n$ is the purely radial dissipative multiplier $n'/n\le0$ on $T$. At every angular derivative order its energy contribution is $2(n'/n)\|\partial_\xi^j T\|_2^2\le0$. Thus all upper uniform energy estimates are independent of the magnitude of $K'$ or $n'/n$.

For detail, use periodic Sobolev energy for $U=(u,T,m)$. At any fixed integer $l\ge3$, Leibniz, integration by parts in the symmetric principal term and the one-dimensional algebra estimates give
$$
 (\|U\|_{H^l}^2)'\le C_l(1+\|U\|_{W^{1,\infty}})^{k_l}
                      (1+\|U\|_{H^l}^2).
$$
Only upper bounds for $|b|$ and $n$ enter the constants, besides $l$. The principal commutator $[\partial_\xi^l,m]\partial_\xi(u,T)$ is bounded by the sum of $\|m_\xi\|_\infty\|(u,T)\|_{H^l}$ and $\|m\|_{H^l}\|(u,T)_\xi\|_\infty$, times a constant depending on $l$. The sources are fixed polynomials in the unknowns with bounded radial multiplier. At $l=3$ use the Sobolev embedding to bound $W^{1,\infty}$ by $H^3$: the initial data thus give a common positive lower time for the scalar comparison inequality independently of $\delta$. Choose $\delta$ below that time. At each higher $l$ the already bounded low norm and Gronwall give uniform bounds on the *same* interval. Classical symmetric hyperbolic continuation applies on every closed subinterval with $n>0$, where even the otherwise singular damping coefficient is smooth and bounded. Its continuation criterion and the estimates cover the whole half-open interval. Reflection and spatial periodicity are preserved by uniqueness where $n>0$.

The bounds on $T$ alone do not control $v=T/n$. Use instead its unweighted equation above, a pointwise linear ODE in $v$ with smooth bounded coefficient and source $-mu_\xi$. Since $u,T,m$ are uniformly bounded at every angular order, the ODE gives uniform bounds for $v$ and $v_s$ at every angular order, using just one more angular derivative of $u$. The unscaled $u,m$ equations then bound $u_s,m_s$ in the same spaces. All three physical variables have smooth angular limits and differ from their initial profiles by $O_j(\delta)$ in $C^j$. The implicit constants for each fixed $j$ are uniform as $\delta\downarrow0$. In detail one can choose the smallness of $\delta$ once from the low norm and the strict nonzero bounds of the initial $v,m$, obtaining their same signs throughout, and then collect all higher estimates on that same interval. On the closed interval the unscaled equations have smooth radial coefficients including $K$ and $a$; repeated differentiation gives all one-sided radial derivatives for each fixed $\delta$. High radial derivatives need not be uniformly bounded when comparing different widths.

Reconstruct $\Theta=\xi-\int u/a\,ds$. For small widths it is a circle diffeomorphism, $C^j$-close to the identity for each fixed $j$. The identity $a m\Theta_\xi=v$ is preserved: differentiating both sides uses $\Theta_{s\xi}=-u_\xi/a$, $m_s=-bSm$ and the unweighted $v_s$ equation, giving a homogeneous linear equation for their difference. Therefore returning to the true material angle yields the original Gauss–Codazzi system through the rim, with $C=1/v$, $M=u/v$. Its $C,M$ convergence and same sign of $C$ follow. Integrate Gauss–Weingarten in the $s$ direction at every material angle from the genuine initial periodic spatial frame and positions. Periodicity is preserved by the radial ODE; compatibility gives the full angular derivatives and the induced metric. Thus this is an actual periodic immersion attached to the pre-existing belt.

At the actual simple root the Gauss row is $A=M^2/C$. The radial reference is the genuine rotational metric immersion, up to and across that rim since $|a'|<1$. Its orthonormal entries are $C_0=-\sqrt{1-a'^2}/a$, $A_0=K/C_0$, hence $A_0=0$ at the rim. The difference $[(A-C)-(A_0-C_0)]/2-iM$ there is precisely the $K_*=0$ expression of the finite winding theorem, evaluated at $O(\delta)$-near true data. Its original whole-circle gap from zero is strict. Thus for all sufficiently small widths the difference is nonzero and its actual belt-oriented degree is $-2$, or degree zero in the regular cap frame. This supplies the whole shape and the required difference topology through the real degeneracy from the negative side. It does not give an elliptic-side tensor matching that entire root datum.

For each fixed small width the completed negative-plus-parabolic part is embedded. To see this, extend the *old* strictly embedded catenoid belt smoothly past the same small coordinate interval. The newly computed material data satisfy $C,M=C_b,M_b+O(\delta)$ (with the components understood separately), but $A$ can differ by a bounded finite amount as $K$ changes to zero. The common frame ODE with uniformly bounded coefficients gives frame and immersion $C^1$ distance $O(\delta)$ to that old extended belt on the new material collar, with equality on the old piece. Compose the two collars with a fixed-domain projection to the old extended surface in its tubular coordinate chart. Compactness, the positive old tubular radius and $C^1$ closeness yield embedding of the new double-sided collar by the usual openness of compact embeddings; the uniform argument can equivalently extend the small $C^1$ perturbation as a section of a fixed slightly longer smooth collar with a bounded extension norm, then apply openness there. This assertion concerns the finite open-ended surface. A global normal-pair certificate for a closed positive completion remains to be proved.


## The surviving grip and actual short-shoulder geometry

Choose the waist mixing small enough that its uniform change is at most $10^{-5}$. Its evenness, period $\pi$ and mean one imply that the center-normalized support change has norm at most $10^{-5}$ by the exact Fourier estimate in R364. On the new $p$ arc the change is the translation of its circle center. The axis reflection makes its horizontal component zero, and evaluating support at the top normal bounds the center displacement by $10^{-5}$. Thus the waist witness gap loses less than $2.50\cdot10^{-5}$. The original gap was greater than $.616$, and the earlier drift estimate at $|z|\le.58$ costs less than $.03019$. Consequently the same common fixed closed grip has diameter $>2.74$ and the complete original negative band still has held at least $.58$, despite its narrowed exactly circular sector. The small genuine new shoulders lie entirely above $z=.58$ or below $z=-.58$, since their cuts are at $s=\pm2.55$ and their true frames remain close. Adding them preserves the witness.

Here is a uniform actual curvature budget on each new thin shoulder. Freeze the cut values $C<0,M$ temporarily and let only $K$ increase from its original negative value to zero in the Gauss matrix
$$S(K)=\begin{pmatrix}(K+M^2)/C&M\\M&C\end{pmatrix}.$$
It decreases in Loewner order, since $\partial_K S=\operatorname{diag}(1/C,0)\le0$. Its largest eigenvalue is bounded by the original belt bound $<2.40$. At $K=0$ its smallest eigenvalue is $(1+u^2)/v$, with $u=M/C$ and $v=1/C<0$. R362 gives $|u|<.217$ and $|v|>.437$, so its magnitude is at most $(1+.217^2)/.437<2.40$. These are uniform bounds at all cut angles. The actual transported $C,M$ differ by $O(\delta)$, uniformly with their low angular derivatives, and $K$ remains between the original cut value and zero. Therefore, by choosing the genuine width sufficiently small, the full actual shoulder satisfies $\|S\|<2.5$.

The horizontal unit tangent at a point is proportional to $e_\theta+t e_s$. With the cut frame and $t$ fixed, its normal curvature is $(C+2Mt+At^2)/(1+t^2)$, and this expression decreases when $A=(K+M^2)/C$ decreases. At the original cut R362 gave $k_h<-.162$. The actual frame and $t$ change by $O(\delta)$, with the vertical meridian component bounded away from zero. Hence on the new shoulder $k_h<-.15$ for sufficiently small width. Since $|K|\le .09/(1.585)^2<.036$, one has
$$|K/k_h|<.24<.3.$$
The meridian height derivative remains $>.88$. These are the actual surface normal curvature of a horizontal tangent and the actual Gaussian curvature; no planar-curve curvature convention is substituted. All three quantities fit strictly inside the R364 closed-completion window.

The width in this argument is a common sufficiently small number from the genuine low-order hyperbolic estimates and the explicit strict margins. It is **not** an assertion that any independently proposed longer Hermite metric shoulder has already been developed, and it does not supply any positive-side tensor. A positive cap must still satisfy the entire stable boundary relation at this simple root; a finite set of axis values, degree, or matching intrinsic jets is insufficient.
