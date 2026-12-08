# R1308. The algebraic Hecke boundary of the complete first-shell Heegner integral

Let $K=\mathbf Q(\sqrt{-3})$, $A=E_{-72}$, $B=E_{-8}$ and $E=E_{-648}$. Use the original two old characters, their physical CM endomorphism embedding on $A$, and the same integral coordinate $F$ of the odd-layer point lattices. Write $d=p+1$ for a sufficiently large inert prime. In the normalization of the complete first-shell integral put
$$
        C_p=-d\log_p(b)\,\alpha_{\rm old}\log_A(P_0)\,F'(0).
$$
Here $b$ represents the chosen generator on the projective horizontal line and $\alpha_{\rm old}P_0$ is the true old reference point. We give an algebraic formula for all logarithmic boundary terms, an overconvergent trace for the remaining term, and a nonzero residue at every second-shell point of the meromorphic continuation of the differentiated trace. $C_p$ remains a constant of integration.

## The original unaveraged map and its residues

Use the return marking and the fixed algebraic fine level in the whole-disk comparison. Let $t$ be the algebraic source parameter of linear coefficient one in its strict tame frame $u$. Denote by $\mathcal P_B$ the actual old projected map to $A$, subtract its value at the canonical target center $t=0$, and let $L(t)$ be the formal logarithm of the resulting group germ. After one fixed clearing the map is algebraic on a common modular curve: the old level changes and CM ideal isogenies are algebraic correspondences, the coefficients are CM endomorphisms, and finite addition and the final twist are algebraic maps. The clearing may be divided out for all sufficiently large $p$. This gives the same original $L$ used *before* the $d$-term tame trace. The map is nonconstant. Indeed its constancy would kill the centered group germ and all its tame traces. The old projected point on this side is zero. The nonzero integral ratio of the two genuine point systems would then annihilate the reference on every odd character level, contrary to the rank-one point lattice and the nonzero signed numerator in the odd-layer comparison.

Let $r\ge1$ be the first nonzero degree of this fixed centered group map in an integral parameter of $A$, normalized to agree to first order with the chosen invariant logarithm. Thus its first coefficient $c_r$ is a fixed nonzero algebraic number. Any finitely many return representatives can be treated separately. Exclude primes of bad integral models, nonunits of the clearance or $c_r$, and the finitely many primes $p\le r+2$. At a vertex $H$ of the first shell, $t_H=t(\zeta\beta)$ for a fixed representative $\beta$, $\zeta\in\mu_d$ and $v_p(\beta)=1/d$. The valuation is independent of the integral parameter of derivative one here, and $t(\zeta\beta)/(\zeta\beta)\equiv1$ modulo the maximal ideal. Put $L_H=L(t_H)$. Then
$$
 v_p(L_H)=r/d,\qquad
 L(t(\zeta\beta))/(c_r(\zeta\beta)^r)\equiv1\pmod{\mathfrak m}.
 \tag{1}
$$
To prove this, the centered group parameter of the image has valuation $r/d$ by its integral Taylor series. Set $q=p^2$. The reduction of $[p]$ on the supersingular target starts in degree $q$, and its linear coefficient in characteristic zero is $p$. If $v(z)>1/(q-1)$, the terms of degrees $2$ through $q-1$ have coefficients divisible by $p$ and every term of degree $\ge q$ has valuation strictly greater than $1+v(z)$. Hence $[p](z)/(pz)\equiv1\bmod\mathfrak m$ and $v([p](z))=1+v(z)$. Iterating until the logarithm is isometric in an arbitrarily small disk, and using $\log_A[p]^m=p^m\log_A$, gives $\log_A(z)/z\equiv1\bmod\mathfrak m$. This applies at $r/d>1/(q-1)$. In particular the full angular sum $\sum_{\zeta}\zeta^{-r}L(t(\zeta\beta))$ has valuation exactly $r/d$. The unweighted sum $\sum_H L_H=0$ holds in characteristic zero by the actual old-projected $T_p$ relation $a_p(B)=0$ and the zero old center. The global modular-map relation may include a cuspidal torsion point, which the logarithm kills. Formula (1) concerns the complete individual branches, whereas the original derivative uses the full unweighted trace with its kernel.

## A shared tangent and an algebraic polynomial germ

On the canonical predecessor choose an algebraic local parameter $s=0$ at its CM point, with derivative one in a specified fixed tangent. Transport all old labels through the actual quotient isogenies. In characteristic zero both maps of the cyclic $p$-isogeny correspondence are étale at these fine-level points. Write $t_H(s)$ for the resulting algebraic germs, with $t_H(0)=t_H$. Define the monic norm polynomial
$$
 Q(s,T)=\prod_H(T-t_H(s)).
 \tag{2}
$$
One can take $t$ algebraic on a further finite fine cover. Equivalently use algebraic local germs and their unique lifts at the indicated finite set of points. Only the stated branches of the actual correspondence enter (2). Divisors or poles from other sheets of an auxiliary parameter cover are not included. In the return disk the $t_H$ are distinct, since $t(u)$ is an invertible integral local coordinate. The quantities $\partial_s Q(0,t_H),t_H$ are nonzero algebraic numbers: differentiating the zero gives $\partial_sQ(0,t_H)=-Q_T(0,t_H)t_H'(0)$, with both factors nonzero.

Let $\tau$ be the target horizontal coordinate and set $w=1/\tau$ at its simple poles $t_H$. On the predecessor write $\tau_s$ for its canonical horizontal coordinate. The same nonzero scalar $\kappa$ satisfies
$$
                       w'(t_H)t_H'(0)=\kappa
                       \quad\hbox{for every }H.                    \tag{3}
$$
Here derivatives on the right-hand side of each branch use the single algebraic $s$ tangent. The whole-disk proof already gives $w(t_H(s))=c\tau_s(s)$: the infinite wild scalar fixes each line at the predecessor and acts by the same scalar on $\tau_s$ and $w$, forcing linearity. The tame torus permutes all $d$ lines with inverse orientations of the two original frames, forcing the same $c$. For completeness, the equality of the *projective* map on different branches also follows directly from Gross–Hopkins, Theorem 1 in [The rigid analytic period mapping, Lubin–Tate space, and stable homotopy theory](https://arxiv.org/abs/math/9401220). The common special-fiber isogeny is relative Frobenius. The finite subgroup of rank $p$ at a supersingular elliptic curve on this special fibre is unique, and the transported fine old level specifies the target identification. Thus this same isogeny carries the predecessor period line to the target period line at every characteristic-zero lift on the correspondence. The horizontal bases exist analytically on the entire open deformation disks by the horizontal trivialization in the proof of that theorem. The projective change between fixed bases is a single matrix, irrespective of the component used to evaluate an individual branch. Its derivative at the chosen projective origin is nonzero. This argument needs no single-valued primitive on an annulus and no integral horizontal basis. In particular $\kappa$ need not be algebraic. It will multiply $\sum_H L_H=0$.

## Complete boundary formula

On a slightly enlarged closed disk containing the first shell define
$$
  \omega_{\rm reg}=L(t)\,d\log\tau(t)
                 +\sum_H L_H d\log(1-t/t_H),\qquad
  dG=\omega_{\rm reg},\quad G(0)=0.
 \tag{4}
$$
The origin is regular because $L(0)=0$. Here $L$ is analytic on each fixed smaller disk in $|t|<1$ by the integral formal map and its elliptic logarithm. On the disk $|t|\le|\beta|$, the first-shell factorization gives precisely the simple poles $t_H$ of $\tau$, its only zero being the simple one at the origin. Both the analytic unit in that factorization and the inverse $u(t)$ extend to a slightly larger closed disk. At $t_H$ the first term of (4) has residue $-L_H$, so all principal parts cancel. After shrinking the enlarged radius if necessary, power-series integration defines $G$ there. Define a logarithmic primitive with branches of the ordinary $p$-adic logarithm on the constants by
$$
     \mathcal H(t)=G(t)-\sum_H L_H\log_p(1-t/t_H).
$$
Its derivative is $L\,d\log\tau$, and its germ vanishes at zero. This definition also specifies its local logarithmic expansions at every $t_H$.

The complete endpoint formula is
$$
 \boxed{\displaystyle
 C_p=\sum_H G(t_H)
       -\sum_H L_H\log_p\!\left(\frac{\partial_s Q(0,t_H)}{t_H^{\,d}}\right).}
 \tag{5}
$$
In particular every multiplicative argument displayed here is algebraic, while $L_H$ is the logarithm of the original point at the algebraic CM quotient, centered as above. The new expression retains the regular trace. To verify the normalization, pull the full integral back by $z=u^d/p$, $Z=\tau^d/p$. Then $J_B=(pd)^{-1}\sum_\zeta L(t(\zeta u))$ and $d\log Z=d\,d\log\tau$. By definition of $C_p$ the resulting integral, multiplied by $p$, is
$$
      C_p=\sum_H {\rm CT}_{w}\mathcal H(t_H).
 \tag{6}
$$
Indeed the changes $u\mapsto\zeta u$ preserve $d\log\tau$ and multiply $w$ by a root of unity with zero logarithm. At the origin every primitive has value zero. At the endpoint the log terms in the sum vanish because their residues sum to zero. More explicitly, inside $|u|<|\beta|$ each term is a convergent power-series primitive. The product $\prod_{\zeta}(1-t(\zeta u)/t_H)$ factors as $(1-u^d/\beta^d)$ times a nonvanishing overconvergent unit equal to one at zero. The common logarithm of $1-u^d/\beta^d$ therefore cancels after weighting by $L_H$. Each unit has constant nonzero reduction on the closed scaled disk (the scale reduction of $t(u)$ is linear), so its normalized logarithm is analytic there, after a slight shrink of the larger radius. This identifies the limit of the regularized sum with the ordinary integral of the regular total differential and excludes branch-dependent additive constants.

For a fixed $H$ the $w$-finite part of its own log at $t_H$ is
$\log_p(-1/(t_H w'(t_H)))$. At the other endpoints the same logarithmic function contributes $\log_p(1-t_{H'}/t_H)$. Multiplication of all these arguments gives $-Q_T(0,t_H)/(t_H^d w'(t_H))$, hence $\partial_sQ(0,t_H)/(t_H^d\kappa)$ by (3). The common $\log_p\kappa$ drops out. Fix the logarithm on a complete coefficient field containing these quantities. The valuations of the $d$ arguments $\partial_s Q(0,t_H)/t_H^d$ coincide. Indeed $v(t_H)=1/d$, all differences $t_H-t_{H'}$ for $H\ne H'$ have valuation $1/d$ by their distinct tame leading terms, and the shared tangent (3) gives equal valuations of $t_H'(0)$: the tame frame automorphisms taking the roots to one another have unit derivatives and the changes of algebraic parameter have unit derivatives there. Changing the log on a uniformizer therefore changes the displayed sum by a constant times $\sum_H L_H=0$. This proves (5).

## A nonzero meromorphic trace and its integration constant

For $s$ small enough for (4) to apply on all the target branches, differentiation of the sum $\sum_HG(t_H(s))$ has the explicit algebraic logarithmic expression
$$
        d\sum_HG(t_H(s))
          =\sum_H L_H\,d\log \!\left(\frac{Q(s,t_H)}{s\,t_H^d}\right).
 \tag{7}
$$
For the first term of (4), pullback of $d\log\tau$ is the same on every branch by (3) and the stronger projective equality preceding it. The sum of $L(t_H(s))$ vanishes identically by the full good Hecke relation and the zero old center, so that term has zero trace. The remaining terms are logarithmic derivatives of the product from (2). The factors of $s$ cause no change because $\sum_H L_H=0$. The normalized arguments on the right tend to $\partial_s Q(0,t_H)/t_H^d$. Consequently (5) is precisely the integration constant in
$$
        \sum_HG(t_H(s))=
          C_p+\sum_H L_H\log_p\!\left(\frac{Q(s,t_H)}{s\,t_H^d}\right).
 \tag{8}
$$
Changing branch of a log on this small disk only changes a constant, fixed here by the specified global log on algebraic constants and (5).

The right-hand side of (7) has meromorphic continuation on the predecessor residue disk. The full cyclic correspondence is finite over that disk and all its target sections stay in the target residue disk with the prescribed fine level. Thus $Q(s,T)$ is its finite norm, as an analytic polynomial on this disk, even where the individual branches cannot be labelled globally. It agrees with (2) near zero. Continue the right side using $Q(s,t_H)$ alone, since both the $s$ and the constant factors drop from the sum. Each retained first neighbor $H$ has $p$ nonbacktracking successors of exact conductor $p^2$, regarded as points of the predecessor-type disk with labels transported by the dual $p$-edge. At such a source the unique inward cyclic isogeny returns the designated marked $H$; the other $p$ neighbors have conductor $p^3$. If composing with the dual changes the prime-to-$p$ level by a diamond $[p]$, apply its inverse to the source labels so that the inward edge returns exactly $H$. On the reductions this gives the original predecessor marking since relative Verschiebung composed with Frobenius is $[p]$. The outward images have valuations $1/(dp^2)$ in the target coordinate, distinct from the first-shell valuation $1/d$. The inward target is a simple value of $t$ because both characteristic-zero degeneracy maps are étale and $t$ is a coordinate there. Consequently $d\log Q(s,t_H)$ has a simple pole of residue one at the chosen secondary source. Every other $d\log Q(s,t_{H'})$ is regular there. The existence of these disjoint poles shows linear independence of the $d$ indicated logarithmic differentials, and (1) gives the exact valuation of the residue of (7) at each secondary source. This is a statement about the continued right side of (7). It does not require the individual analytic function $G$ in (4) to extend to the third shell.

Finally the horizontal differential $d\log\tau$ in (4) is not the pullback of a meromorphic algebraic differential on a finite modular cover in characteristic zero in the fixed algebraic frame. On the complex upper half-plane the horizontal period is a fixed fractional-linear transformation of the period ratio, with its zero at the quadratic point $z_0$ and its pole at its complex conjugate. Thus $d\log\tau=dz/(z-z_0)-dz/(z-\bar z_0)$. No finite-index subgroup of the modular group preserves that ordered pair, as it contains a nonzero translation. An algebraic meromorphic differential on a fixed finite congruence cover would be invariant under its uniformizing group. The same conclusion for an algebraic function-field extension of finite degree follows by considering its finite monodromy orbit; iterated translation produces infinitely many distinct poles. This rules out replacing this particular horizontal differential itself by a fixed modular unit's logarithmic derivative. Equations (5)–(8) do yield genuine algebraic boundary arguments and a nonconstant trace function at every sufficiently large inert prime. Establishing that its specified integration constant $C_p$ is nonzero at infinitely many primes still requires a comparison for the regular trace in (5).
