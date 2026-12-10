# The same curvature-corrected two-weight coefficient at ordinary and inert primes

Let $E_1:y^2=x^3+1$ with its Néron coordinate $z$ at the origin, $x=\wp(z)$, and $\sigma'(0)=1$. Use the original degree-$90$ unary section
$$
             U(z)=\sigma(z)^{90} P_{225}(x(z)^3)
                        =35z^6+O(z^{12})
$$
for the arithmetic curve $E_{225}:y^2=x^3+225$. For $j\ge0$ set $u_j=[z^j]U(z)$; these are ordinary Taylor coefficients without a factorial. For every $k\ge1$ define a single characteristic-zero rational number
$$
 \mathcal Z_k=u_{12k}
       -2\,\left(90[z^{6k}]\log\frac{\sigma(z)}{z}\right)u_{6k}.
                                                                    \tag{1}
$$
Both summands have the same scaling weight. For example with $G_{6k}$ the lattice Eisenstein sum in $\log(\sigma(z)/z)=-\sum_{j\ge1}G_{6j}z^{6j}/(6j)$, the correction in (1) is $+(30/k)G_{6k}u_{6k}$. Rationality follows from the fixed oscillator differential equations and the rational polynomial for the old section. The degree $90$ in (1) is the actual index of this theta line.

For all sufficiently large primes $p$, write $r=p-(\frac{-3}{p})$ and $k=r/6$. Then
$$
             v_p(\mathcal Z_k)<1
               \quad\Longrightarrow\quad
                   \#\Sha(E_{225}/\mathbf Q)[p^\infty]<\infty .      \tag{2}
$$
On the specified ordinary splitting ray, $\mathcal Z_k$ reduces to an explicit nonzero scalar times the original residue test. At inert primes the same rational number reads the signed first derivative with one more digit than the test $[z^{p+1}]U\bmod p$. The proof uses the two distinct local interpolation results in their own settings.

## The ordinary reduction

Here $p=6k+1$, $r=p-1$, $w=x^{-1/2}$, $t=w^6$, $D(t)=(1+t)^{-1/2}=\sum d_it^i$, $V=z/w$, $L=\sigma(z)/w$, and $H=d_k\bmod p\ne0$. From [the two-weight comparison](2026-12-10-two-ordinary-taylor-coefficients-of-the-native-unary-section-and-a-test-with-denominators-prime-to-the-study-prime.md),
$$
   u_r\in p\mathbf Z_{(p)},\qquad
   u_r/p\equiv x_p,\qquad u_{2r}\equiv y_p+Hx_p\pmod p.            \tag{3}
$$
An infinite usual primary group forces both $x_p$ and $y_p$ to vanish. These are the primitive ordinary comparisons for the original $U$ and its marked arithmetic curve. On the fixed completely split ray one additionally has $y_p=Hx_p$ by [the third positive weight](2026-12-10-the-third-ordinary-weight-and-the-exact-sign-of-the-original-residue-test.md).

In the same Néron frame the curvature coefficient satisfies
$$
       p[z^r]\log(\sigma(z)/z)\equiv-H\pmod p .                     \tag{4}
$$
Indeed $\sigma(z)/z=L(t)/V(t)$, and $\log L(t)$ is integral through degree $k$ by $6t(\log L)'=D(w\zeta)-1$ and the absence of denominators divisible by $p$ in $w\zeta=-\sum_i d_it^i/(6i-1)$ in this range. The only possible polar contribution in $\log V$ through degree $k$ is $d_k t^k/p$, since $V=\sum_i d_i t^i/(6i+1)$, $V(0)=1$ and $k<p$. For conversion to the additive coordinate, $w(z)$ is integral through degree $p-1$ by series inversion; every positive power $t^i=w^{6i}$ contributing to degree $r=p-1$ therefore uses only integral coefficients. Moreover $[z^r]t^k=1$. This proves (4) including its sign.

Equations (1), (3), and (4) give
$$
       \mathcal Z_k\in\mathbf Z_{(p)},\qquad
       \mathcal Z_k\equiv y_p+181H x_p\pmod p .                     \tag{5}
$$
In particular (2) follows for all sufficiently large ordinary primes. On the fixed splitting ray the right side is $182H x_p=182y_p$, so its nonvanishing is exactly the nonvanishing of that original residue for $p>13$.

## The supersingular reduction

For $p=6k-1$ put $r=p+1$ and retain the actual curvature and corrected coefficients of [the degree-fourteen section, (1), (5), (6)](2026-12-09-the-fixed-degree-fourteen-polynomial-of-the-coefficient-225-theta-section-and-its-full-inert-order.md):
$$
       b=90p[z^r]\log(\sigma(z)/z)\in\mathbf Z_p^\times,\qquad
       w_j=[z^j]\exp(-b z^r/p)U(z).
$$
That comparison proves $v_p(w_j)\ge-\lfloor j/(5(p-1))\rfloor$ and identifies finiteness of the entire usual primary group with the nonvanishing of $M_p'(0)$, where
$$
               M_p(X)=\sum_{l\ge0}(X)_l(p/b)^l w_{lr}.
$$
This uses the signed comparison at the supersingular prime in its Newton normalization, the actual primitive reference unit, and the signed Bockstein criterion as in that source. The notation $(X)_l$ is the falling factorial.

The vanishing constant of $U$ gives $w_r=u_r$ and $w_{2r}=u_{2r}-(b/p)u_r$ exactly. In particular $w_r,w_{2r}\in\mathbf Z_p$. The derivatives of $(X)_1$ and $(X)_2$ at zero are $1$ and $-1$. For $l\ge3$ the derivative is $(-1)^{l-1}(l-1)!$, and
$$
       l-\left\lfloor\frac{l(p+1)}{5(p-1)}\right\rfloor\ge3
$$
for all sufficiently large inert $p$; the bound tends to infinity with $l$. For $l=3$ the floor is zero, and for $l\ge4$ this follows already from $(p+1)/(5(p-1))\le1/4$ at $p\ge11$. The entire tail is therefore in $p^3\mathbf Z_p$ upon termwise differentiation at zero. Consequently
$$
 \begin{aligned}
 M_p'(0)&=(p/b)u_r-(p/b)^2w_{2r}+O(p^3),\\
 \mathcal Z_k&=w_{2r}-(b/p)u_r
              \equiv-(b/p)^2 M_p'(0)\pmod{p\mathbf Z_p}.            \tag{6}
 \end{aligned}
$$
The last congruence is valid in $p^{-1}\mathbf Z_p$; it does not assert that its two entries are always integral. Thus $v_p(\mathcal Z_k)=-1$ or $0$ proves that $M'_p(0)\ne0$. In the case $v_p(\mathcal Z_k)=-1$, reduction after multiplication by $p$ gives the original first-residue test $-b\,u_r\bmod p$. When $u_r\in p\mathbf Z_p$, (6) also retains the next digit. This proves (2) at the inert primes.

Formula (1) uses the same section and the same curvature coefficient in both reductions. It gives a necessary common divisibility for an infinite usual primary group and does not prove that this divisibility fails for infinitely many primes.
