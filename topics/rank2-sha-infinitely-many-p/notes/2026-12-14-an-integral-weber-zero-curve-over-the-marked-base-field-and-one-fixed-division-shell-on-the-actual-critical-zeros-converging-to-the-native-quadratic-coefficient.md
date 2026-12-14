# An integral Weber zero curve over the marked base field and one fixed division shell on the actual critical zeros converging to the native quadratic coefficient

Use $u=x^{-3}$ on the original $E:y^2=x^3+225$ and set $g=[u]G$, a unit at all sufficiently large ordinary study primes. Write $p=\pi\bar\pi$ with $\pi$ connected, $t(\pi)$ for the old finite phase, $\gamma=1+p$, and $C_p(X)$ for the unit-restricted trivial-tame Mellin series in its chosen ordinary formal marking. Put
$$
                  a=g\bigl(1-\pi^6/(\bar\pi t(\pi))\bigr).
$$
There is a unique integral series $s_p(X)\in X^2\mathbf Z_p[[X]]$ with the following geometric interpolation property. For every positive multiple $n$ of $p-1$ its value at $X_n=\gamma^n-1$ is the unique coordinate in the open Weber disk at the origin of a zero of
$$
          \partial^nG(Z)-\frac{\pi^n}{\bar\pi t(\pi)}
                                      (\partial^nG)([\pi]Z).
 \tag{1}
$$
The curve is independent of the ordinary formal trivialization. In that trivialization,
$$
              \operatorname{ord}_{X=0}s_p(X)=\operatorname{ord}_{X=0}C_p(X),
              \qquad [X^2]s_p=-[X^2]C_p/a .
 \tag{2}
$$
For each of the same $n$, the unmodified $\partial^nG$ also has one Weber zero $\tilde s_n$ in the original residue disk, and
$$
                          v_\pi(\tilde s_n-s_p(X_n))\ge n .
 \tag{3}
$$
Use the genuine second connected shell $F_2(s)=\prod_{\operatorname{Ann}(T)=(\pi^2)}(1-sx(T)^3)$, $d_2=p(p-1)$ and $S_{1,2}=\sum_{\operatorname{Ann}(T)=(\pi^2)}x(T)^3$. For $n_j=(p-1)p^j$ the exact original coefficient is recovered up to an explicit unit by
$$
    \lim_{j\to\infty}
       \frac{\log F_2(\tilde s_{n_j})}{d_2(\gamma^{n_j}-1)^2}
                      =\frac{S_{1,2}}{d_2a}\,[X^2]C_p(X).
 \tag{4}
$$
One may replace the numerator logarithm by $F_2(\tilde s_{n_j})-1$. Thus the approximants can be formed from algebraic numbers using a fixed finite division shell and arithmetic operations. The precision in (3) comes from the original Euler factor and increases with the positive weight.

## The two-variable transform and its spatial derivative

Work initially over the completed maximal unramified integers. Let $\iota:\widehat{\mathbf G}_m\to\widehat E$ be the ordinary isomorphism with flat coordinate $z=\Omega_p\log(1+Y)$, and let $\mu$ be the integral measure of $G(\iota(Y))$. For $c\in\mathbf Z_p^\times$, put $l(c)=\log(\langle c\rangle)/\log\gamma$. Consider
$$
              \int_{\mathbf Z_p^\times}(1+X)^{l(c)}(1+Y)^c\,d\mu(c).
$$
Its two-variable coefficients are integral binomial moments. In the physical spatial variable $Z=\iota(Y)$ it is invariant under the six CM units. In fact the measure of $G$ is invariant under multiplication by these units and $l$ vanishes on them. In the parameter $t=-x/y$ this action is linear. The invariant series ring is the power series ring in $u$, since $u=t^6+O(t^{12})$. Denote the resulting series by $\mathcal A(X,u)$. One has $\mathcal A(X,0)=C_p(X)$.

At $X=0$ the omitted nonunits are the average of $G$ over translates by $E[\pi]$, by the additive Fourier indicator of $p\mathbf Z_p$. The original kernel distribution gives
$$
        \mathcal A(0,u(Z))=G(Z)-(\bar\pi t(\pi))^{-1}G([\pi]Z).
$$
It vanishes at $Z=O$. Its first coefficient in $u$ is $a$, a unit, since the linear term of $[\pi]$ on the formal group is $\pi$. The formal implicit function theorem gives one root $s_p\in X\mathcal O[[X]]$ and a factorization
$$
                  \mathcal A(X,u)=(u-s_p(X))U(X,u),
                  \qquad U(0,0)=a .
$$
Setting $u=0$ identifies (2), using the original rank-two central vanishing $C_p(X)\in X^2\mathcal O[[X]]$. Specialization at any open weight has a unique zero in the open spatial disk because the unit factor stays a unit.

## Algebraic interpolation and descent

At $X=X_n$ with $p-1\mid n$, the weight is exactly $c^n$ on $\mathbf Z_p^\times$. Acting by $((1+Y)d/dY)^n$ on the unit-restricted spatial function therefore gives $\mathcal A(X_n,u)$, which is $\Omega_p^n$ times (1). The scalar has no effect on the zero. Formula (1) is a rational function over $K$. Moreover the raw $\partial^nG$ is integral on this disk. Its reduction is a nonzero scalar times $\partial^{p-1}G$ by the ordinary restricted-power identity. Hence the coefficient of $u$ is a unit and its value at zero lies in the maximal ideal, by the [genuine critical Cartier reduction](2026-12-14-the-original-moving-critical-derivative-generates-every-connected-weber-ray-layer-integrally-and-its-ratio-with-the-original-source-generates-the-pure-wild-layer.md). This proves that both the raw and depleted zero coordinates are algebraic and in $K_\pi$. The omitted term in (1) has valuation at least $n$ throughout the disk. Factoring the raw series at its simple Weber zero therefore proves (3).

Each $X_{n_j}$ belongs to $\mathbf Q_p$ and these distinct arguments tend to zero. Their values $s_p(X_{n_j})$ are fixed by arithmetic Frobenius in the completed unramified integers. The analytic identity theorem applied to the resulting two series shows that Frobenius fixes all the coefficients of $s_p$. Hence they belong to $\mathbf Z_p$. The same interpolation values uniquely determine the germ for every choice of $\iota$.

## Passing to the second-shell algebraic readings

The polynomial $F_2$ and its normalized logarithm were computed in [the individual Weber zero and its division norm](2026-12-14-the-unique-weber-zero-of-the-genuine-critical-derivative-and-one-connected-norm-whose-first-unit-digit-recovers-the-original-central-test.md). Its linear coefficient after division by $d_2$ is $-S_{1,2}/d_2$, a marked unit. Both $(F_2(s)-1)/d_2$ and $\log F_2(s)/d_2$ have this linear term and are analytic near zero. Since $v_\pi(X_{n_j})=j+1$ while $n_j-2(j+1)$ tends to infinity, (2) and (3) give $\tilde s_{n_j}/X_{n_j}^2\to-[X^2]C_p/a$. Substitution proves (4). This identifies the genuine quadratic coefficient even when its value is zero. Nonvanishing of that limit for infinitely many different study primes is the remaining arithmetic issue.
