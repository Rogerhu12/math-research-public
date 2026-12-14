# The entire native Mellin series is one external valuation of a global torsion tensor whose marked logarithm has constant exact valuation

Let $E:y^2=x^3+225$, let $G$ be the original conductor-ninety rational function, and use a sufficiently large split ordinary marking $p=\pi\bar\pi$. Put $e=p-1$, fix a primitive $\zeta_p$, and set $\tau=\zeta_p-1$. Let $\iota:\widehat{\mathbf G}_m\to\widehat E$ be the original connected trivialization, $T=\iota(\tau)$, and $\nu$ the bounded integral measure with Amice transform $G(\iota(X))$. For $\gamma=1+p$ put $\ell(x)=\log_\gamma\langle x\rangle$ on $\mathbf Z_p^\times$. The genuine native trivial-tame series is
$$
                    M(X)=\int_{\mathbf Z_p^\times}(1+X)^{\ell(x)}d\nu(x).
$$

Use the [algebraic first-layer values](2026-12-14-the-first-depth-derivative-on-the-actual-connected-shell-has-an-independent-logarithm-of-three-with-the-original-critical-value-as-coefficient.md) $B(S)=\sigma_p(S)\sqrt{x(S)}$, with $\sigma_p$ the integral equianharmonic sigma and the signed square root defined by its formal parameter. Take a number field $L$ containing all the $B(aT)$, and let $V$ be the rational span of their multiplicative classes in $L^\times\otimes\mathbf Q$. With scalar extension for the coefficients of the measure, form the finite-dimensional vector-valued series
$$
 \mathcal V(X)=\sum_{a\in\mathbf F_p^\times}[B(a^{-1}T)]
       \int_{\mathbf Z_p^\times}\zeta_p^{ax}(1+X)^{\ell(x)}d\nu(x).    \tag{1}
$$
An ordinary multiplicative valuation of an element of $L$ acts on the first factor only. For *each* $v\mid3$, normalized by $v(3)=1$, there is the full bounded identity
$$
                              v(\mathcal V(X))=M(X)/4.                 \tag{2}
$$
Every finite valuation away from three vanishes on (1). Thus (2) includes every derivative at the original central weight, without continuing an algebraic-coefficient identity by a discontinuous projection on $p$-adic numbers.

At the study marking, the actual logarithm of (1) has quite different behavior. Write $r=(-x/y)(T)$ for the original formal parameter at $T$, of valuation $1/e$. Then
$$
 \frac{\log_p\mathcal V(X)}{r^6\tau^6}
   \ \equiv\ -\frac{15e}{6!}
          \int_{\mathbf Z_p^\times}\bar x^{\,6}
                  (1+X)^{\ell(x)}d\bar\nu(x)
                      \pmod{\mathfrak m_{\mathbf C_p}}.                \tag{3}
$$
Here the left side is coefficientwise integral and the right side is read after coefficientwise reduction. Its constant term is a unit. Consequently at **every** open-disk weight $X_0$ the logarithmic value in (1) has exact valuation $12/(p-1)$. In particular the genuinely central vector $\mathcal V(0)$ is a nonzero tensor of global units. The external valuation still has its original central vanishing and the usual-primary problem still requires an upper bound on that vanishing.

[Native connected measure and its complete additive labels](2026-12-13-every-additive-residue-of-the-native-amice-measure-is-an-opposite-point-value-and-one-integral-two-variable-family-contains-the-original-mellin-axis.md).

## Proof of the two projections

Every $B(aT)$ has normalized valuation $-1/4$ at every place over $3$, and zero everywhere else, by its division-polynomial formula in the first-layer calculation. For each unit $x$ the sum $\sum_{a\ne0}\zeta_p^{ax}$ equals $-1$ exactly. These two facts prove (2). Since $M(0)=0$ (equivalently $G(O)=0$ and the zero additive class has zero mass), the valuation exact sequence tensored with the coefficient field places $\mathcal V(0)$ in the unit subspace. Its marked logarithm will prove it is nonzero.

The exact pointwise finite Fourier statement underlying (3) is
$$
    \frac{\sum_{a\ne0}\zeta_p^{ax}\log_p B(a^{-1}T)}
                      {r^6\tau^6}\equiv-\frac{15e}{6!}\bar x^6
                         \pmod{\mathfrak m_{\mathbf C_p}}
                  \qquad (x\in\mathbf Z_p^\times).                    \tag{4}
$$
In flat coordinates the identity $\partial^2\log B=-450/x_E^2$ follows from $\partial^2\log\sigma_p=-x_E$, $\partial x_E=2y_E$ and the Weierstrass equation. Its initial term gives $\log B=-15z^6+O(z^{12})$. This also follows in the integral formal parameter $t=-x_E/y_E$, with $z=t+O(t^7)$. In that parameter the unit $B$ is invariant under the six units, and the group endomorphisms $[j]t$ commute with their scalar action. Thus $[j]t=jt+O(t^7)$ with integral coefficients for integer $j$. For a representative $j$ of $a^{-1}$ we obtain
$$
           \log_p B(a^{-1}T)=-15 j^6 r^6+O(r^{12}) .
$$
The error is uniform in the finite list of labels. To verify the estimate at the boundary of tame ramification, use $B-1\in t^6\mathbf Z_p[[t^6]]$ and expand the logarithm there. Its powers indexed by $n\ge2$ have valuation at least $6n/e-v_p(n)\ge12/e$ for sufficiently large $p$.

The exact constant-frequency sum of these logarithms is $-(e/4)\log_p3$, from the product on the whole first layer. Its valuation is at least one, strictly greater than $12/e$. Subtract this constant before expanding $\zeta_p^{ax}-1$. Choose the integer $0\le j_x<p$ for $ax\bmod p$, so the degree-$i$ coefficient in the $\tau$-expansion is $\binom{j_x}{i}$. For $1\le i<6$ its reduction is a polynomial in $a$ of degree below six. Its sum weighted by $a^{-6}$ vanishes in $\mathbf F_p^\times$. At $i=6$ only the leading monomial survives, giving $e\bar x^6/6!$. The log error $O(r^{12})$ now has an additional factor of $\tau$, and terms of degree $i\ge7$ already have valuation at least $13/e$. This proves (4). The finite set of residue labels gives a uniform strictly positive valuation for the error after dividing by $r^6\tau^6$. Boundedness of $\nu$ permits integration against every binomial coefficient in $\ell(x)$, proving (3).

Finally $\int_{\mathbf Z_p^\times}x^6 d\nu$ agrees modulo the maximal ideal with the full sixth moment, because $x^6$ vanishes on $p\mathbf Z_p$ after reduction. The full moment is $( (1+X)d/dX)^6G(\iota(X))$ at $X=0$, a sixth power of the unit differential scale times $\partial^6G(O)$. This last number is a fixed nonzero algebraic number by the [true sixth derivative of the original source](2026-12-13-the-sixth-derivative-of-the-original-conductor-ninety-function-on-untranslated-primitive-torsion-is-a-normal-basis-for-every-unit-invariant-angular-row.md), or directly by its absolutely convergent Hecke Euler product at weight six. Its marked value is a unit for every sufficiently large split $p$. The unit constant term in (3) proves the assertion on the whole open disk.
