# A quadratic lower bound up to logarithms on the split part of the odd cubic unit line

Let $c\in\mathbf Z$, and put
$$
      R(c)=\prod_{\substack{q\ne3\\3\nmid v_q(c^2+c+1)}}q .
$$
Then with an absolute effective constant
$$
                       \log(2+|c|)\ll R(c)\log^3(3R(c)).           \tag{1}
$$

For any non-CM curve with $J=6912c^3(1-c^3)$ and any actual nonsplit-normalizer prime $p>37$ of rotation field $\mathbf Q(\sqrt{-3})$, this gives
$$
                            R(c)\gg p^2/\log^3 p .                 \tag{2}
$$
Every prime counted in (2) is a genuine positive cubic contact $q\equiv1\bmod3$, $q\ne p$, and $c$ has exact order three modulo $q$. This lower bound permits arbitrary $v_3(p+1)$ and imposes no fundamental-unit assumption.

In particular in the actual odd pure cubic B2 setting of [the alternating matrix](R2119-an-alternating-opposite-matrix-and-a-stronger-lower-bound-at-the-isolated-nonreal-cubic-contact.md), suppose the direct support contains no split prime dividing $c^2+c+1$. Then for all sufficiently large $p$ there is at least one split opposite prime dividing this factor. If there is just one, that prime is $x^2+27p^2y^2$ with $y\ne0$. If any of these split opposite primes has $p$ locally noncubic, at least two do. The bound (2) only counts primes of $c^2+c+1$ even if a much larger product is already required on $c-1$.

## 1. An auxiliary real cyclic cubic field

Consider the polynomial
$$
                f(X)=X^3-3(c+1)X^2+3cX+1 .
$$
It is irreducible by the rational root test since $f(1)=-1$, $f(-1)=-3(2c+1)$. Its discriminant is $81(c^2+c+1)^2$. Thus a root $\epsilon$ is a unit in a totally real cyclic cubic field $F$. We have
$$
                     \sqrt{|\operatorname{disc} F|}\ll R(c).
                                                                    \tag{3}
$$
To verify the support exactly, let $\omega$ be a primitive cube root of unity and $M=\mathbf Q(\omega)$. Expansion using $f(\epsilon)=0$ gives
$$
                  \left(\frac{\omega^2+\epsilon}
                                  {1+\omega^2\epsilon}\right)^3
                            =\frac{c-\omega}{c-\omega^2}.
$$
The fractional linear substitution is invertible, so $FM/M$ is the corresponding Kummer extension. Away from three numerator and denominator are coprime and a prime dividing the norm $c^2+c+1$ must split, as $c$ has order three modulo it. At each such prime the two valuations of the radical are opposite, of magnitude $v_q(c^2+c+1)$. This gives precisely the ramified rational primes away from three in $F$, each tame and totally ramified, with discriminant exponent two. At three the polynomial discriminant suffices, since $v_3(c^2+c+1)$ is at most one. This proves (3).

Write $\mathcal R$ for the regulator of $F$. By the conductor-discriminant formula the two nontrivial characters of the cyclic field are conjugate Dirichlet characters of conductor $\sqrt{|\operatorname{disc}F|}$. Their values at one are bounded in absolute value by $O(\log(3R(c)))$ by summing the initial period in absolute value and estimating the tail by periodicity and partial summation. The class number formula, using class number at least one, gives
$$
                      \mathcal R\ll R(c)\log^2(3R(c)).             \tag{4}
$$

## 2. A real logarithm near zero

Take $|c|$ large and choose the root with $|\epsilon-1|\ll1/|c|$. Such a root follows directly by putting $X=1+z$:
$$
                 f(1+z)=-1-3(c+1)z-3cz^2+z^3 .
$$
The signs at $z=0$ and $z=-1/(c+1)$ differ. In particular $\epsilon$ is positive in this embedding and
$$
                    0<|\log\epsilon|\ll |c|^{-1}.
$$
All three logarithms of absolute values of conjugates of $\epsilon$ are $O(H)$ for $H=\log(2+|c|)$, by the coefficient bound on the roots and the unit norm.

For completeness the logarithmic unit lattice has a basis with both vector lengths $\lambda\asymp\sqrt{\mathcal R}$. Choose a shortest nonzero vector $v$ of length $\lambda$ in the sum-zero plane of $\mathbf R^3$. A generator of the cyclic group acts by a rotation of $120$ degrees, so $v$ and its rotate span a lattice of covolume $\sqrt3\lambda^2/2$. They form a basis: otherwise reducing a vector in another coset to coefficients of magnitude at most $1/2$ gives a nonzero vector of length at most $\sqrt3\lambda/2$. The full covolume is $\sqrt3\mathcal R$. Also $\lambda$ is bounded below absolutely and effectively, for a cubic unit with all logarithms of absolute values at most one has bounded integral polynomial coefficients and the zero vector accounts for the roots of unity.

Take units $u_1,u_2$ for this basis positive at the chosen embedding. Then $\epsilon=u_1^{n_1}u_2^{n_2}$ there, with $|n_i|\ll H$ by the basis angle and the lower bound on $\lambda$. The two absolute logarithmic heights are $O(\lambda)$. The [Baker–Wüstholz theorem](https://doi.org/10.1515/crll.1993.442.19), in the bounded-degree form recorded in [the cubic regulator theorem, §2](R2119-the-regulator-of-the-original-two-division-cubic-field-and-the-entire-exceptional-level.md), gives
$$
     -\log|n_1\log u_1+n_2\log u_2|
                                  \ll\lambda^2\log(2+H).
$$
The form is nonzero by $f(1)\ne0$. Combining with (4) gives $H\ll R(c)\log^2(3R(c))\log(2+H)$. First using $\log(2+H)\ll\sqrt H$ gives $\log(2+H)\ll\log(3R(c))$, and substitution proves (1).

Finally [R2061, Part A (2)](R2061-mixed-period-lower-bounds-and-exclusion-of-the-fixed-cubic-matching-field.md) gives $p^2\ll1+h(J)$ for this integral invariant and fixed class-number-one rotation field. Here $1+h(J)\ll\log(2+|c|)$. If $R(c)\ge p^2$ there is nothing further to show, and otherwise (1) gives (2) immediately. Since $(c^2+c+1,c(c-1))$ divides three, all the counted primes have $3\nmid v_qJ$. Applying (3) and (4) of the alternating matrix theorem gives the stated consequences for the opposite primes.
