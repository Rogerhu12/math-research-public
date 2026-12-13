# R3040 — Every noncentral entry of the genuine one-sided Fourier table is a study-prime unit on the short-conductor family

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-every-noncentral-entry-of-the-genuine-one-sided-fourier-table-is-a-study-prime-unit-on-the-short-conductor-family.md)。以下保留全部证明正文。

# Every noncentral entry of the genuine one-sided Fourier table is a study-prime unit on the short-conductor family

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, $f=90$, and retain the original rational function $G$, old weights $t(d)$, lattice $\Lambda=\Omega\mathcal O_K$ and Weil pairing from [the complete symplectic Fourier formula](../notes/2026-12-13-the-exact-symplectic-fourier-self-duality-of-the-original-elliptic-function-and-its-unit-at-every-nonzero-additive-frequency.md). At a good split prime $q=\lambda\bar\lambda$ choose $\alpha=\bar\lambda$ of norm $q$ and put $A_q=E[\lambda]$. Its complementary order-$q$ subgroup is $E[\alpha]$. For $x,t\in A_q$ define the actual partial Fourier table
$$
       B_q(x,t)=\sum_{y\in E[\alpha]} e_q(y,[f]t)\,G(x+y).             \tag{1}
$$
Both choices of the split orientation are allowed.

**Theorem.** Fix $2/3<\beta<0.6759$ on [the short-conductor family](../notes/2026-12-13-opposite-conductor-poles-for-two-cm-curves-four-simultaneously-empty-character-components-and-the-exact-relative-index-of-two-heegner-point-lattices.md), so $q\asymp X$ and $p=P^+(q-1)>X^\beta$. After a further power-saving exceptional set in $X$, simultaneously for both orientations, both types of study prime and every place above $p$,
$$
     B_q(0,0)=0,\qquad
             B_q(x,t)\text{ is a }p\text{-adic unit for all }(x,t)\ne(0,0).
                                                                         \tag{2}
$$
Thus along every translate of a single split division line, each of the $q$ individual additive frequency sums is a unit, with the sole exception of the trivial frequency on the identity coset. A single fixed divisor on $E\times E$ controls the entire table. Its zeros contain no elliptic subgroup through the origin.

## A fixed section and its integral torsion readings

Write $A_\Lambda=\operatorname{area}(\mathbf C/\Lambda)/\pi$, and use the reduced Kronecker theta function $\Theta(Z,W)$ with residue one along each axis. For $T_d=d\Omega/f$ put
$$
 S(X,Y)=\frac1f\sum_{d\in(\mathcal O_K/f)^\times}
      t(d)\exp(-fY\overline{T_d}/A_\Lambda)\,\Theta(X+T_d,fY).         \tag{3}
$$
This is a meromorphic section of $(1,[f])^*\mathcal P$ on $E^2$, with $\mathcal P$ the rigidified Poincaré line bundle under the principal polarization. An invariant differential trivializes the fixed differential factor. For example, on translating $X$ by $\gamma\in\Lambda$ the multiplier is $\exp(\bar\gamma fY/A_\Lambda)$. On translating $Y$ by $\delta\in\Lambda$ the multiplier is $\exp(f\bar\delta X/A_\Lambda)$: the extra factor for $T_d$ is one since $fT_d\in\Lambda$. Changing the lift of $T_d$ leaves (3) invariant. These multipliers are the ones for the Kronecker section in the indicated pullback.

The section is algebraic over a fixed number field. One way to see the normalization is to use the algebraic Kronecker section and the rigidified translation by $T_d$ after pullback by $[f]$ on the dual factor, as in [Sprang, §§3.2–3.3](https://doi.org/10.1017/fms.2019.29). In analytic multipliers the compensating factor is exactly $\exp(-fY\overline{T_d}/A_\Lambda)$, normalized to one at $Y=0$. Indeed this factor gives the required multipliers and rigidification; two such bundle isomorphisms differ by a constant on the complete connected product. Thus (3) has a model away from fixed finitely many primes including all its scalar and differential denominators.

Write $X=\alpha x$, $Y=\alpha t$ using actual lifts. Partition the lattice sum defining $E_1^*(x+T_d+y)$ by its classes modulo $\alpha\Lambda$. Its Fourier term in (1) is
$$
                    \alpha K_1(X+\alpha T_d,fY,1).                     \tag{4}
$$
Indeed if $\gamma=\alpha y$ then $\chi_{ft}(qy)=\chi_{f\alpha t}(\gamma)$ in the notation of the complete Fourier formula. The scale factor at general $s$ before continuation is $|\alpha|^{2s}/\bar\alpha$, giving $\alpha$ at $s=1$. For $t\ne0$ use $K_1(Z,W,1)=\exp(-Z\bar W/A_\Lambda)\Theta(Z,W)$. At the chosen lifts $\chi_{fY}(\alpha T_d)=1$ because $q t$ and $fT_d$ lie in $\Lambda$. In particular the old exponential in (4) may be written $\exp(-fY\overline{\alpha T_d}/A_\Lambda)$. Reindex the old elements by $\alpha d$ to obtain the exact reading
$$
              B_q(x,t)=\alpha t(\alpha)^{-1}
                                 e^{-X\overline{fY}/A_\Lambda} S(X,Y). \tag{5}
$$
The weight $t(\alpha)$ denotes the old character at $\alpha$, distinct from the input point $t$. Formula (5) is valid off the old poles with $Y\ne0$. At $t=0$ the untwisted distribution directly gives $\alpha t(\alpha)^{-1}G(X)$, including the asserted zero at $(0,0)$.

For the reduction of (5), the analytic exponential renders a torsion trivialization and cannot be discarded on the basis of its complex absolute value. More precisely the biextension gives a canonical isomorphism from the $q$th tensor power of the line at $(X,Y)$ to the line at $(qX,Y)$, which here has its rigidification at $qX=0$. Its evaluation on $S(X,Y)^{\otimes q}$ in the analytic model is
$$
              e^{-\overline{qX} fY/A_\Lambda}S(X,Y)^q .
$$
Indeed the multiplier along the first lattice translation $qX$ is the inverse of the displayed exponential. The canonical multiplication isomorphism in this model is the identity on the two universal-cover frames, as verified by the multipliers and the rigidification along the axes. Relative to the $q$th power of the right side of (5) without $\alpha t(\alpha)^{-1}$, the two frames differ by the Weil pairing $e_q(X,fY)$ or its inverse. Here the pairing equals one since $X,Y$ belong to the same order-$q$ line. The integral Poincaré bundle, its multiplication isomorphism and its rigidification extend over every place of good reduction outside the fixed exclusions. The scalar $\alpha t(\alpha)^{-1}$ is a unit at $p\ne q$. Consequently (5) is a unit exactly when the reduced section is nonzero there, provided the poles are avoided. Nonzero $q$-torsion avoids all primitive old torsion poles in either variable; zero also avoids these old poles.

## No elliptic subgroup in the zero divisor

The vertical polar components of (3) are exactly $X=-T_d$ for $d$ a unit modulo $f$. The residue there is $t(d)e^{-fY\bar T_d/A_\Lambda}/f$ in the meromorphic frame, nowhere zero. Horizontally, set $Y=T_s$, $\gamma_s=fT_s$. The residue in $Y$ there is
$$
        f^{-2} e^{X\bar\gamma_s/A_\Lambda}
                    \sum_d t(d)e_f(T_d,T_s).
$$
The old Gauss sum without its weight factor was determined in the complete Fourier formula: comparison of the residues there and the positive sign give $\sum_d t(d)e_f(T_d,T_s)=f t(-s)$ for $s$ a unit, and zero otherwise. Here $e_f(T_d,T_s)=e_f(-T_s,T_d)$. This establishes the same precise set of horizontal poles and the nowhere vanishing of their residues. At an intersection there is no product polar term. This follows also from $\Theta(z,w)=1/z+1/w$ up to a function regular at $(0,0)$, with the usual translation multipliers at other lattice pairs. The residues used in pulling back to a transverse curve are thus the sum of the two indicated terms.

Each elliptic subgroup of $E^2$ in characteristic zero is parameterized by $(aV,bV)$ for relatively prime $a,b\in\mathcal O_K$, since this CM order is a principal ideal domain. Indeed any nonzero projection is an isogeny, its dual gives a parameter from $E$, and a common factor can be removed from its two endomorphisms without changing the image. Neither axis is in the zero divisor, as the other coordinate has genuine old poles there. Suppose both $a,b$ are nonzero. If the pullback vanishes identically, the supports of the vertical and horizontal pullback poles must coincide by their nonzero residues. For $V=\Omega/(fa)$ the first coordinate is $T_1$, a vertical pole. Its second coordinate must have order dividing $(f)$, forcing $a\mid b$. Interchanging $a,b$ gives $b\mid a$. Thus the only remaining possibilities are $Y=uX$ for $u\in\mu_6$.

Use actual lifts at $X=-T_1$, $Y=-uT_1$. The quotient of the horizontal contribution to the vertical contribution in the residue along $Y=uX$ is
$$
                 \exp((\bar u-u)f|T_1|^2/A_\Lambda).
$$
Indeed the horizontal derivative contributes $1/u$, and its old Gauss weight is $t(u)=u$, since $\epsilon(u)=u^{-1}$. The vertical weight is $t(1)=1$. The two exponential factors in the residues are respectively $\exp(f\bar u |T_1|^2/A_\Lambda)$ and $\exp(f u |T_1|^2/A_\Lambda)$. Since $A_\Lambda=|\Omega|^2\sqrt3/(2\pi)$, their quotient is $1$ or $\exp(\pm2\pi i/90)$. None is $-1$. Thus all six candidate diagonals have an actual pole. This excludes every elliptic subgroup from the zero divisor.

## Frobenius and repeated differences in a single line

Fix a number field over which the section and all geometric irreducible components of its zero divisor are defined. Discard a fixed finite set of primes so that these components have geometrically integral reductions, their smooth projective normalizations have good reduction and specialize birationally onto those reductions, and their degrees for a fixed product polarization remain bounded. These properties follow by spreading the finite normalization maps and their birational open sets and then removing the bad fibers. Components of geometric genus one are smooth elliptic translates in $E^2$: the normalization map from an elliptic curve to an abelian variety is a homomorphism after translation, with smooth elliptic image. None of these components contains the origin in characteristic zero by the previous argument. After a further finite exclusion this remains true in every special fiber.

Use [the moving Frobenius exclusions](../notes/2026-12-13-no-short-relation-among-the-two-moving-study-prime-frobenius-labels-and-fixed-split-labels-at-large-angular-conductors.md) with a fixed coefficient range. Over the residue field of $K$ the Frobenius multiplier on either line $A_q$ has order divisible by $p$: at ordinary $p$ both $\pi_p,\bar\pi_p$ have this property modulo $q$, and at inert $p$ the multiplier is $-p$. Passing to a residue field of the fixed field of definition keeps this property for all sufficiently large $p$. Suppose a nonzero $(X,Y)\in A_q^2$ is a zero after reduction. Its Frobenius orbit consists of at least $p$ distinct scalar multiples lying in the single cyclic additive subgroup $L=\langle (X,Y)\rangle$ of order $q$. Some fixed irreducible zero component $D$ contains a set $T$ of at least $p/C$ of these points for an absolute fixed $C$.

There is a nonzero $h\in L$ with at least $|T|(|T|-1)/(q-1)$ representations as an ordered difference of two members. Thus $D$ and $D+h$ have at least this many distinct intersection points. Distinct such irreducible curves have bounded intersection uniformly: translation preserves numerical equivalence on an abelian variety, and their intersection number is the fixed self-intersection of the component, bounded also by its fixed projective degree. Here $p^2/q\to\infty$. Consequently $D=D+h$ for all sufficiently large pairs. The translation by $h$ has order $q$ prime to the residue characteristic and acts freely also on the normalization. Indeed a fixed point there would map to a fixed point in the abelian surface. By the unramified Riemann–Hurwitz formula a bounded-genus smooth curve with this action must have genus one once $q$ is sufficiently large. Its image is an elliptic translate invariant by $h$ and hence by the full group $L$. Since the component already contains a point of $L$, it contains $O$. This contradicts the exclusion for every genus-one component.

This argument applies to every nonzero $(X,Y)$ where (5) is used. The axis $t=0$ follows as well from the complete Fourier unit result for $G(X)$ and the untwisted distribution. It proves (2). These are genuine units on every marked coset and frequency of the partial table. The original mixed multiplicative reading still sums entries across these cosets, and its nonvanishing for infinitely many study primes remains undetermined.
