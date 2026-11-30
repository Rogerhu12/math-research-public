# The divided negative Heegner graph measures the original central toric coefficient

**已证明。** 沿原研究射线，取 $Z_7$ 限制为未平均的 $(1-c)$ 种子，$Z_{959}$ 取正规化的 $\chi_{-7}$ 投影。若 $Z_{959}=t_pZ_7$，则原中央周期满足 $u_1^2=4t_p^2$。因此原 Bloch–Kato 格中的 $Z_{959}$ 恰可被 $p$ 整除一次，等价于原充分判据 $v_p(u_1)=1$。这里保留了两个实际 Heegner 域、全部四个水平根与同一个有理素数 $137$。证明没有假设负扭中心导数非零。任意无穷多个研究素数上的一次非整除仍需独立证明。

Use the [full physical negative Selmer lattice and divided cycle](R1082-full-negative-weight-four-selmer-lattice-and-the-divided-minus959-cycle.md). The scalar called $u_1$ is the original one of [the reciprocal marked half-integral maps](R1082-reciprocal-fixed-parameters-for-the-two-original-half-integral-maps.md) and [the decorated central windings](R1082-decorated-central-windings-and-two-original-square-roots.md), as specified in [the division packet comparison](R1082-the-original-division-packet-and-the-ramified-cm-second-error.md). In particular $h=h_1$ is the normalized, $a_1=1$, weight-four newform at $N=32p$ with $W_{32}=W_p=-1$, at the fixed $\mathbf Q_p$-place. The integral weight-zero normalization of its Brandt eigenvalue is $a_\ell(h)/\ell$ at a good prime; the unnormalized geometric graph correspondence in the present coefficient form reads $a_\ell(h)$. The already established denominator $L(h,2)$ is nonzero, and
$$
 u_1^2=137^{3/2}L(h\otimes\chi_{137},2)/L(h,2)
$$
uses its given algebraic interpretation. This ratio does not normalize a new Heegner height.

### The scalar specialization and its complete good eigencharacter

Take the vector $C_\mu$ of [the true negative-seven genus transfer](R1082-genus-weighted-abel-jacobi-coefficients-at-the-original-level.md). To take complex coefficients, choose an embedding of the coefficient field $\mathbf Q_p$ into $\mathbf C$ extending the specified identification on the algebraic Hecke field of $h$. On the direct-limit $\mathbf Q_p$-space of Abel–Jacobi classes choose a linear functional sending the nonzero $Z_7$ to $1$, extending it by linear algebra from its line. Compose with this embedding, writing $C_\mu$ also for the resulting complex coefficients. The rational Selmer identity gives exactly the image of $t_p$ on $Z_{959}$ by this procedure. It needs neither a comparison of a complex and a $p$-adic height nor a continuous map from $\mathbf Q_p$ to $\mathbf C$.

Put $\xi=\chi_{-4}\chi_{-p}$, as a quadratic character on $(\mathbf Z/2N)^\times$ extended by zero. Since $p\equiv3\bmod4$, each local sign character is odd, and their product is even. Consider
$$
 f(\tau)=\sum_{\mu\bmod2N}\xi(\mu)C_\mu(4N\tau)
          =\sum_{d\ge1}b(d)q^d .
$$
This is a scalar cusp form of weight $5/2$ and character $\xi$, on a level supported only on $2,p$; $(4N)^2$ suffices. Indeed the positive Weil representation of $\mu^2/(4N)$ is the same finite representation as that of the even unary vector $\sum_{t\equiv\mu}q^{t^2/(4N)}$. For a matrix in $\Gamma_0((4N)^2)$, conjugation by $\operatorname{diag}(4N,1)$ gives a matrix diagonal modulo $4N$. Its Weil action permutes $\mu$ by a diagonal unit, with the same metaplectic factor on every component. The scalar multiplier on the $\xi$-weighted sum is thereby the one on the classical unary series $\sum_t\xi(t)q^{t^2}$, which has character $\xi$ by the unary theta transformation law. The difference of weights is two and the fourth power of the classical theta multiplier is one. Rational dilation and passing to this congruence subgroup preserve cuspidality at all cusps. This argument uses the positive Weil type after the negative fundamental twist.

Write $b(d)=\sum_\mu\xi(\mu) C_\mu(d)$. In the full good Hecke relation the two rescalings of the root index multiply the weighted sum by $\xi(\ell)^{-1}$ and by $\xi(\ell)$, respectively. Hence for $\ell\nmid 14N$ we have
$$
 b(\ell^2 d)+\ell\,\xi(\ell)\left(\frac{d}{\ell}\right)b(d)
       +\ell^3\xi(\ell)^2 b(d/\ell^2)
   =\xi(\ell)a_\ell(h)b(d).
$$
The lower input is zero unless integral. This is exactly the classical weight-$5/2$ Hecke formula with character $\xi$. The associated weight-four good eigensystem is that of the newform $h\otimes\xi$, by strong multiplicity one. One may include $7^2$ in the scalar level and delete the coefficients with $7\mid d$ using the difference of the identity and the trivial twist's complementary sieve, equivalently by retaining only the unit residue classes modulo $7$. This is a finite sum of translates (or a composition of two Dirichlet twists by $\chi_{-7}$); both $1$ and $137$ are retained. This avoids requiring any newvector statement at $7$. The finite coefficient sieve introduces no other level prime.

### Four horizontal roots and the two physical graphs

For $d=1$ and $137$, the endomorphism discriminant is fundamental, $D=-7d$. Thus the matrix endomorphism on every fibre is the oriented $\sqrt D$, with precisely the complete proper class group of the maximal CM order. It has stabilizer of order two at both discriminants. For a chosen pair of horizontal level directions let $G_D$ be the $h$ projection of the unnormalized sum of the graphs for one complex CM orientation. Each ideal class is counted once. Its sign weight is the original $\chi_{-7}\circ\operatorname{Nm}$ on these ideals, up to the initial choice of representative of the genus test. For $d=1$ this is trivial. For $137$ it agrees with $\chi_{137}\circ\operatorname{Nm}$ by the unramified genus character of $D=(-7)137$. In particular both the $2$- and $p$-level ideals have genus value $+1$; here $137\equiv1\bmod8$ and $(137/p)=1$. No class number is divided out.

There are four unit roots $\mu\bmod2N$ of $\mu^2\equiv d\bmod4N$. At $2$ the roots modulo $128$ identify in pairs modulo $64$, leaving the two signs; at $p$ there are two. They change by independent local signs $\sigma_2,\sigma_p$, equal to $-1$ in just the indicated component of $(\mathbf Z/2N)^\times$. The Atkin–Lehner reversals $W_{32},W_p$ implement these two changes. The actual quotient isogeny carries the level-coprime subgroup isomorphically and reverses just the chosen prime-power segment. Its unnormalized pushforward on the mixed graph is its degree times the transported mixed graph, as is seen on the graph and each axis individually. The normalized reversal cancels this degree, including the degree $p$ on the specified integral graph. The permutation of ideal classes changes the genus weight by $+1$ in both cases. Consequently the two sign changes act as $-1,-1$ on the projected graphs. The character $\xi$ has precisely these values on $\sigma_2,\sigma_p$, so all four terms in the weighted sum add.

A fixed root already includes both orientations of the trace-zero vector. Passing from one orientation to the other negates its mixed graph and negates its $\Delta$-genus weight because $\Delta<0$. What remains is full level reversal, implemented by $W_N=W_{32}W_p$, with eigenvalue $+1$. Thus the vector coefficient for that root is $\pm(1+W_N)G_D=\pm2G_D$. This can also be seen by taking the other orientation at the opposite level root first, and then negating its vector. For the arithmetic sign projection, conjugation of one oriented orbit sends $\sqrt D$ to $-\sqrt D$ and reverses both horizontal primes. The genus value on the level ideal is again one. Thus $cG_D=-W_NG_D=-G_D$, with inverses in the ideal class group preserving the quadratic character. For $D=-959$, its restriction to the ideal-class Galois subgroup is already in the genus eigenspace. Since these involutions generate the biquadratic quotient, the normalized $\eta=\chi_{-7}$ projection of the original genus orbit is exactly $G_{-959}$. On the other hand the seed with restriction $(1-c)G_{-7}$ has restriction $2G_{-7}$. These identities are in the same direct-limit realization by restriction; the finite traces used for descent leave the indicated invariant classes unchanged. Writing the optional initial genus and root signs as $\epsilon_d=\pm1$ yields
$$
 b(1)=4\epsilon_1,\qquad b(137)=8\epsilon_{137}\,\iota(t_p).
$$
Using the averaged negative seed instead changes the corresponding scalar convention by its explicit factor of two.

### The local-square Waldspurger formula

We use Waldspurger, *Sur les coefficients de Fourier des formes modulaires de poids demi-entier*, Corollaire 2, pp. 483–484, in the formulation of [Ramsey, Theorem 6.4](https://arxiv.org/abs/1211.0561). It applies to a nonzero half-integral good eigenform without requiring a multiplicity-one assertion for its entire half-weight space. For the two positive squarefree indices $1,137$ their quotient is a square in each $\mathbf Q_v$ at the level primes: at $2$ by $137\equiv1\bmod8$, at $p$ by the original residue condition, and at the optionally added $7$ by $137\equiv4\bmod7$. The nonzero first coefficient above verifies that we have a nonzero complex eigenform. The twisting character $\chi_0$ in Waldspurger is $\xi$ because $(5-1)/2=2$ is even, so the primitive newform $(h\otimes\xi)\otimes\chi_0^{-1}$ is $h$. The remaining character factor is $\xi(137)=1$. Any common incomplete Euler factors from the imprimitive character convention agree in the two central values, since $\chi_{137}$ is trivial at these level primes. These factors are nonzero at the center by the local bounds for a weight-four cusp form. The formula gives
$$
 \frac{b(137)^2}{b(1)^2}
     =137^{3/2}\frac{L(h\otimes\chi_{137},2)}{L(h,2)} .
$$
The right side is the existing algebraic $u_1^2$ in the chosen embedding. Since that embedding is injective, the exact identity in the physical coefficient field, for the unaveraged seed and the normalized genus projection, is
$$
                         4t_p^2=u_1^2 .
$$

In particular $v_p(t_p)=v_p(u_1)$, allowing infinite valuation. Badness forces the actual $Z_{959}$ into $p^2H^1_f(\mathbf Q,T_h(-1)\eta)$. At the auxiliary primes on the already constructed trace-zero-modulo-$p^2$ ray, $Z_7(\mathrm{Fr}_{q}^2)$ is primitive and the physical Frobenius square is the identity at depth two. The condition $Z_{959}(\mathrm{Fr}_q^2)\ne0\bmod p^2$ there is therefore exactly the original sufficient criterion for the usual Tate–Shafarevich group, in the already established rank-two argument. Producing such a nonzero evaluation for infinitely many study primes is the remaining condition.