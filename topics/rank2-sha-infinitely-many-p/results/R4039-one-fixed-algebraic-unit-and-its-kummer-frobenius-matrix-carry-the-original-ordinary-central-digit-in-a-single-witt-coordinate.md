# R4039 — One fixed algebraic unit and its Kummer Frobenius matrix carry the original ordinary central digit in a single Witt coordinate

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-one-fixed-algebraic-unit-and-its-kummer-frobenius-matrix-carry-the-original-ordinary-central-digit-in-a-single-witt-coordinate.md)。以下保留全部证明正文。

# One fixed algebraic unit and its Kummer Frobenius matrix carry the original ordinary central digit in a single Witt coordinate

Use the original curve $E:y^2=x^3+225$, its invariant differential $\omega_E$, and the marked rational differential $\alpha=G\omega_E$. Let $\rho=(1+\sqrt{-3})/2$ be a primitive sixth root. There exist a fixed rational function $f$ on the old marked curve, normalized by $f(O)=1$, and a fixed $c\ne0$ such that the following holds at all sufficiently large ordinary primes. We use the [canonical divided Frobenius coordinate](../notes/2026-12-14-two-canonical-arithmetic-jets-of-the-fixed-elliptic-parameter-give-the-third-witt-digit-of-the-original-central-moment.md) $x=u_1$, its successor $u_2$, and $h=p/\pi$. Let
$$
                    f(P(x))=\prod_{n\ge1}(1-a_n x^n)
$$
be its big Witt product, with the displayed sign convention. Then $a_1=0$, $a_p\in p\mathcal O$, and
$$
       [w^{3(p-1)}]G(P(E_p(w)-1))
            \equiv -\frac{2(1-\rho^2)}{hc}\frac{a_p}{p}\pmod p .       \tag{1}
$$
The single $a_p$ is the second coordinate of the $p$-typical factor of the big Witt series. It also comes from the fixed rank-two logarithmic Kummer connection of $f$. If $\sigma$ is arithmetic Frobenius on the unramified old coefficients, put
$$
 Q=\frac1p\log\frac{\Phi^*(f^\sigma)}{f^p},
      \qquad J=\frac{\Phi^*(f^\sigma)/f^p-1}{p},\qquad \Phi=[\pi].
$$
The series $J,Q$ are integral near $O$, and
$$
         a_p\equiv [x^p]Q
             \equiv [x^p](J-\tfrac p2J^2)\pmod {p^2}.                  \tag{2}
$$
In particular this is a length-two calculation in the actual Frobenius comparison for a fixed algebraic unit. Its degree-$p$ marked jet is part of the calculation.

## Isolating one component of the fixed old integral

Use the old [pair of principal units and their norm law](../notes/2026-12-13-nonzero-continuous-logarithmic-moments-of-the-original-opposite-integral-at-the-torsion-center-and-bounded-valuation-on-moving-primitive-wild-layers.md). More explicitly, scale the residues of $\alpha$ by $c$ so they lie in $\mathbf Z[\rho]$, and multiply by the old torsion conductor so that the Abel sums of both integer components vanish. Their divisors have degree zero and are principal. Let $f_0,f_1$ be the functions of these two divisors, both normalized to one at $O$. Then
$$
                       c\alpha=d\log f_0+\rho\,d\log f_1.              \tag{3}
$$
Indeed the residues agree. Their difference is a constant times $\omega_E$. Both sides have trace eigenvalue one for multiplication by the integer $91\equiv1\bmod90$, by the old distribution of $G$ and the norm law for the principal units. The trace of $\omega_E$ for this multiplication is $91\omega_E$, so the holomorphic difference vanishes.

The old residue at $\rho U$ is $\rho$ times the one at $U$. Thus $[\rho]^*(\operatorname{div} f_0+\rho\,\operatorname{div} f_1)=\rho(\operatorname{div} f_0+\rho\,\operatorname{div} f_1)$. Using $\rho^2=\rho-1$ and the two normalizations gives $[\rho]^* f_0=f_1^{-1}$. Likewise $f_0(-P)=f_0(P)^{-1}$. We take $f=f_0$. Hence (3) becomes
$$
                       c\alpha=d\log f-\rho[\rho]^*d\log f .           \tag{4}
$$
At $O$, pullback by $[\rho]$ scales an invariant cotangent vector by $\rho$. Since $\alpha(O)=0$ and $1-\rho^2\ne0$, $d\log f(O)=0$. The coordinate $x$ is $\mu_6$-equivariant exactly, as $p\equiv1\bmod6$ and $\Phi$ commutes with the CM units. Consequently $v(x)=\log f(P(x))$ is odd and starts in degree at least three. For the coefficient of degree $p-1$ of a differential in $x$, $[\rho]^*$ multiplies it by $\rho^p=\rho$. Thus
$$
      cR_0=(1-\rho^2)\operatorname{Res}_O\frac{d\log f}{x^p}
          =-(1-\rho^2)(a_1^p+p a_p)=-(1-\rho^2)p a_p.                \tag{5}
$$
The product coefficients $a_n$ are integral by successively dividing by the already determined lower factors. The logarithmic derivative of the product gives (5) since only the indices $1,p$ divide $p$, and $a_1=0$. The first-jet theorem gives $R_0\in p^2\mathcal O$ and the genuine coefficient equals $2R_0/(hp^2)\bmod p$, proving (1).

## Frobenius on the Kummer logarithm

In the standard logarithm basis the comparison between $d\log f$ and its Frobenius pullback subtracts $p\,d\log f$. The difference is exactly $d(pQ)$, with $Q(O)=0$ fixing the constant. Equivalently the comparison sends the Frobenius pullback of the logarithm coordinate to $p\,v+pQ$. These equations specify the off-diagonal entry in the fixed Kummer extension; only its normalized function $Q$ is used below. Reduction of $\Phi$ to the $p$-power map and the coefficient Frobenius imply $\Phi^*(f^\sigma)/f^p\equiv1\bmod p$ on the marked integral disc. The logarithmic series gives the second equality in (2) for large $p$.

For the first equality, write $v^\sigma(X)=\sum d_n X^n$ in the target copy of the coordinate $x$; its parameters are fixed over $\mathbf Q_p$, so conjugating just the old coefficients is valid. Again $d_1=d_2=0$, and $v^\sigma{}'$ is integral, so $v_p(d_n)\ge-v_p(n)$. Since $\Phi^*x=x^p+\pi u_2$, with $u_2$ integral and of positive order, for $3\le n\le p$ the coefficient of degree $p$ in $(x^p+\pi u_2)^n$ equals the corresponding coefficient in $\pi^n u_2^n$. All cross terms have degree greater than $p$. Hence $[x^p]\,v^\sigma(\Phi(P(x)))\in p^3\mathcal O$. Also $[x^p]v=-(a_1^p+p a_p)/p=-a_p$. Substituting in $pQ=v^\sigma\circ\Phi-pv$ proves (2).

In the fixed fiber at $O$ the comparison term $Q(O)$ vanishes identically. The extra datum needed in (2) is its $p$th Taylor coefficient in the canonical arithmetic jet, followed by a division by $p$. Finiteness at infinitely many places would follow if this divided coefficient were nonzero modulo $p$ infinitely often. Ordinary Cartier on the fixed fiber does not give that assertion.
