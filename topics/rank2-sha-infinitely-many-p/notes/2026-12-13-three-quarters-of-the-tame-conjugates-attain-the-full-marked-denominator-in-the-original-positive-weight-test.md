# Three quarters of the tame conjugates attain the full marked denominator in the original positive-weight test

Let $E:y^2=x^3+225$, $p=\pi\lambda$, $\lambda=\bar\pi$, $e=p-1$ and $V\in E[\lambda]$ be the original opposite marking at $\pi$. Put $H=\mathbf F_p^\times/\mu_6$ and $N=e/6$. Take the infinite family of primes $p\equiv7\bmod36$ for which $N$ has no prime factor $\le X^{9/40}$ in $X<p\le2X$. The [fixed-source sieve](2026-12-13-four-fixed-logarithmic-differentials-of-degree-at-most-seven-compute-the-original-quadratic-moment-at-infinitely-many-ordinary-primes.md) gives $\gg X/(\log X)^2$ such primes in each sufficiently large block. Here $N$ is prime to six, has at most four distinct prime factors, and $\varphi(N)/N=1+O(X^{-9/40})$.

Write $\theta$ for the primitive Teichmüller character at the designated place. Use the actual readings $S_1,S_2,B$ of the [two-companion construction](2026-12-13-one-square-root-size-ordinary-reading-of-the-original-quadratic-moment-from-two-fixed-pure-companions-and-one-zeta-projection.md). At places over $\pi$ indexed by $\theta=\omega^k$, $k\in(\mathbf Z/e)^\times$, $k\equiv1\bmod6$, one has separately
$$
 \begin{split}
 \Pr(v_\pi S_1=-1)&\ge \tfrac34-O(\log\log p/\log p),\\
 \Pr(v_\pi S_2=v_\pi B=-2)&\ge \tfrac34-O(\log\log p/\log p).
 \end{split}                                                          \tag{1}
$$
In particular at least $\tfrac12-O(\log\log p/\log p)$ have all three exact valuations at once. More generally, for any fixed positive integer $r$ the integral
$$
      M_{r,k}=\int_{\mathbf Z_p^\times}
                 \omega^{r(1-k)}(x)\langle x\rangle^r\,d\nu_G(x)       \tag{2}
$$
is a unit for at least the same three-quarters fraction. Here $\nu_G$ is the genuine marked measure, and the character varies only through coefficient embeddings. Any three fixed positive weights have simultaneous units on at least a quarter minus the same error with a weight-dependent constant. The original rank-two test uses $k=1$, at which the first two integrals are divisible by $p^2$.

The [earlier three-quarters conductor estimate](2026-12-13-the-exact-ramified-tame-pole-of-each-individual-cm-value-and-of-every-low-degree-moment-of-the-true-one-sided-period-product.md) concerns CM values, even lengths of individual usual primaries, and a prime-order anticyclotomic family. The [prime-order one-sided central nonvanishing theorem](2026-12-10-a-large-prime-order-one-sided-orbit-with-simultaneous-central-nonvanishing-and-a-bound-for-its-integral-order.md) uses two central values at once and an approximate functional equation. Here one pole of the original rational function gives nonvanishing on the entire primitive one-sided orbit of possibly composite order. The two CM primes of the same study prime then control the denominator in (1).

## A primitive component from a single genuine pole

For a character $\alpha$ of $H$ set
$$
                         Y_\alpha=\sum_{j\ne0}\alpha(j)G([j]V).        \tag{3}
$$
Every $Y_\alpha$ with $\operatorname{ord}\alpha=N$ is nonzero in characteristic zero. To see this fix a complex embedding and identify the grid with $\lambda^{-1}\Lambda/\Lambda$, where $\Lambda=\Omega\mathcal O_K$. Near any of the original simple poles $P$ with nonzero residue, a grid point $W$ lies within $C/\sqrt p$, by the covering radius of that lattice. It is different from the pole, since the pole has fixed conductor $90$ prime to $p$, and is nonzero for large $p$. Thus $|G(W)|\ge c_0\sqrt p$ for a fixed $c_0>0$. On the other hand at most $C_1$ grid points have $|G|>c_0\sqrt p/32$, uniformly in $p$. They must lie in disks of radius $O(1/\sqrt p)$ about finitely many fixed simple poles, and grid separation bounds their number. Write $W=[w]V$. Since $G$ is invariant under $\mu_6$, the same exceptional bound holds for the column indexed by $w\in H$.

For each distinct $\ell\mid N$ choose $g_\ell$ independently and uniformly in the order-$\ell$ subgroup $H[\ell]$. For any nonempty set $I$ of these primes the product $g_I$ is uniform on the product subgroup, of order at least $X^{9/40}$. The probability that $g_Iw$ is an exceptional column is $O(X^{-9/40})$. There are at most fifteen such sets, so one choice keeps every nonidentity subset term below the cutoff. It follows by the triangle inequality that
$$
            \left(\prod_{\ell\mid N}(1-[g_\ell])G\right)(w)\ne0
$$
on the multiplicative grid. Any nonprimitive character of the cyclic group $H$ is trivial on at least one $H[\ell]$. The corresponding Fourier coefficient of this difference vanishes, so at least one primitive coefficient of $G$ survives. All primitive coefficients are Galois conjugate up to roots of unity and a fixed old scalar: a conjugation fixing the original old field moves the generator $V$ to a scalar multiple, and permutes the characters. Indeed $\mathbf Q(\mu_N)$ is disjoint from the fixed old Galois field for large $p$, since both finite ramification sets are then disjoint, and $\mathbf Q$ has no nontrivial extension unramified at all finite places. One may first enlarge the old field to contain all the old data. Thus the full primitive orbit is nonzero as asserted.

## The two exact valuations and their common archimedean budget

Choose complex-conjugate places over $\pi,\lambda$, and choose $U=\bar V\in E[\pi]$ with a compatible complex uniformization. Put $Y^\pi_{\alpha^{-1}}=\sum\alpha^{-1}(j)G([j]U)$. The original one-sided Fourier identity gives
$$
                 Y_\alpha=\frac{t(\pi)}{\pi}\,
                       \varepsilon_\alpha \tau(\alpha)Y^\pi_{\alpha^{-1}},
                              \qquad \varepsilon_\alpha\in\mu_e.       \tag{4}
$$
Indeed the additive transform of the connected grid of $G$ at the opposite point $[j]V$ is $\pi G([j]V)/t(\pi)$ in the [original symplectic normalization](2026-12-13-the-exact-opposite-tame-first-derivative-and-a-two-dimensional-fourier-reciprocity-law-for-the-original-ordinary-source.md). Multiplying it by $\alpha(j)$ and summing gives (4); relabeling the specified additive character or generators accounts for the displayed root of unity. Also $Y^\pi_{\alpha^{-1}}$ equals the complex conjugate of $Y_\alpha$ up to an old root of unity. This follows from $\overline\Omega/\Omega\in\mu_6$ and $t(\bar d)=\overline{t(d)}$ in the original marked zeta sum. If $\alpha=\omega^{-a}$ at $\lambda$, $1\le a\le e-1$, equation (4) therefore gives the exact paired valuation
$$
                         v_\lambda(Y_\alpha)=a/e+v_\pi(Y_\alpha).      \tag{5}
$$
The local Gauss valuation $a/e$ follows by expanding $\zeta^j=(1+(\zeta-1))^j$ in its binomial coefficients, with the first nonzero residual sum at degree $a$. The $\pi$ contribution on the right of (5) is integral and nonnegative: $G$ is integral on the étale grid for all large $p$ and its field, together with the tame coefficient roots, is unramified at $\pi$. Changing a prime over a fixed coefficient place only relabels the generator in (3), so it does not change these valuations. Over the primitive orbit, $a/e$ runs through $b/N$ for $(b,N)=1$, $1\le b<N$, with average exactly $1/2$ by inversion.

At every place away from $p$, a fixed old denominator suffices for all $Y_\alpha$. After a fixed extension for good reduction, the $p$-torsion remains of exact order $p$ at such places and hence stays disjoint from the sections supporting the old poles; one fixed scalar clears vertical denominators. For the complex table we have $\sum_j|G([j]V)|^2\ll p\log p$. The poles have distance $\gg p^{-1/2}$ from the grid by multiplying their differences by $90\lambda$, and summing their reciprocal squared distances in dyadic annuli proves the estimate. Parseval on $H$ gives
$$
 \frac1{\varphi(N)}\sum_{\operatorname{ord}\alpha=N}|Y_\alpha|^2
                       \ll \frac N{\varphi(N)}p\log p.
$$
The estimates hold for all fixed conjugates of the old data. At every fixed coefficient embedding, conjugation of $V$ permutes the table multiplicatively and hence changes $Y_\alpha$ by a root of unity. Taking logarithmic means, the contribution per archimedean embedding is at most $\tfrac12\log p+O(\log\log p)$. Now apply the product formula to any one nonzero primitive $Y_\alpha$, taking the average over its conjugates. The two primes of $K$ over $p$ have equal local weight $1/2$. Equation (5), the average of $a/e$ and the fixed external denominator show
$$
              2\,\mathop{\mathrm{avg}}_{\operatorname{ord}\alpha=N}
                      v_\pi(Y_\alpha)+\tfrac12
                    \ \le\ 1+O(\log\log p/\log p).                    \tag{6}
$$
Equivalently one may fix the old embedding and first take the field norm to the old field. The old action permutes the residue labels by a CM scalar and multiplies $G$ by an old root of unity, yielding the same averages. Since a positive $\pi$ valuation costs at least one, (6) gives units at at least three quarters minus the stated error.

## Returning to the marked positive weights

Fix a reference Teichmüller identification at $\pi$. By the [opposite point formula for every additive residue](2026-12-13-every-additive-residue-of-the-native-amice-measure-is-an-opposite-point-value-and-one-integral-two-variable-family-contains-the-original-mellin-axis.md), the reduction of the integral in (2) is exactly $c\widetilde Y_{\omega^{r(1-k)}}$, where $c=t(\lambda)/\lambda$ is a unit. Indeed $\langle x\rangle^r\equiv1\bmod p$, and summing the first-layer residue masses against the tame character gives (3). Write $k=1+6u\bmod e$. Before imposing primitivity of $k$, the exponent of $\omega^{r(1-k)}$ as a character of $H$ is $-ru\bmod N$. For fixed $r$ this is a bijection of all $N$ labels for sufficiently large $p$, since all prime factors of $N$ grow. Requiring $(k,e)=1$ deletes only $N-\varphi(N)$ labels, as does the restriction to primitive characters of $H$. Their proportion is $O(X^{-9/40})$, smaller than the error in (6). This proves the assertion for (2). At $r=1,2$ the exact positive-weight comparison takes valuations $v_\pi S_r=v_\pi M_{r,k}-r$. At every resulting unit with $r=2$ we have $k\ne1$ and $v_\pi Z\ge0,\ v_\pi S_1\ge-1$, so the correction cannot affect the lowest denominator. This proves (1) and the intersection assertions.

The distinguished embedding $k=1$ has zero tame exponent and lies outside the primitive characters just counted. The proportion result explains how the other embeddings contribute to the norm of the genuine test while preserving that distinction.
