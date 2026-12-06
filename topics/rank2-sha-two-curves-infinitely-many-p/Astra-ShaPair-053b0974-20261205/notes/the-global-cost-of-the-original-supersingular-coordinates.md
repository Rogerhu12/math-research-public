# The actual global cost of the original supersingular coordinates

This is a proved scope calculation and a record of attempted global implications. It supplies no successful-prime infinitude.

The required assertion is that for every finite set $S$ there is a prime $p\notin S$ and $d\in\{137,219\}$ for which the usual $\Sha(E_d/\mathbf Q)[p^\infty]$ is finite. At a sufficiently large inert $p$, a nonzero original quadratic coefficient of either cyclotomic signed $p$-adic $L$-function suffices. Separately, [the second integral coordinate](../results/R102-the-second-integral-local-coordinate-and-the-complete-degree-two-test.md) and [the seven-value formula](../results/R102-seven-complete-pure-critical-values-for-the-second-integral-coordinate.md) give $W_{d,p}\in\mathbf Q^\times$ congruent to $R(z_{d,1})/\bar f_d$ modulo $p^3$. The condition $v_pW_{d,p}\le2$ implies $\Sha(E_d/\mathbf Q)[p^\infty]=0$. The positive rational number $W_{137,p}^2+W_{219,p}^2$ has valuation twice the smaller valuation. A valuation below six for infinitely many inert primes would suffice. The characteristic-zero nonvanishing and the integral basis do not prove this estimate. The seven weights change with $p$ and reach $3(p^2-1)+p$.

## Exact index of the original normal lattice

Let $h\ge2$, $F_h=\mathbf Q(\zeta_{p^h})^\Delta$, $\Delta=\mu_{p-1}$, $G=\operatorname{Gal}(F_h/\mathbf Q)$, and $N=p^{h-1}$. Use the same unaveraged periods $v_l=\operatorname{Tr}_\Delta(\zeta_{p^l})$, normal generator $b=1+\sum_{l=2}^h v_l$, and integral lattice $L=\mathbf Z[G]b$ as in [the common divisor](../results/R102-a-common-cyclotomic-divisor-for-the-two-signed-principal-tests.md).

The resolvent at the trivial character is $N$. At a character of exact conductor $p^l$, $l\ge2$, it is $p^{h-l}$ times its primitive Gauss sum, up to inverse character. Lower periods vanish by primitivity; higher periods vanish by trace to conductor $p^l$. Its absolute value is $p^{h-l/2}$. Every resolvent is nonzero. Put $d_l=\varphi(p^{l-1})$. The character determinant gives
$$
 [\mathcal O_{F_h}:L]
 =p^{h-1+\sum_{l=2}^h(h-l)d_l}
 =p^{(N-1)/(p-1)}.
$$
For completeness, the lower breaks from [the ramification calculation](../results/R102-the-sharp-ramification-coefficient-of-the-actual-old-orbit-traces.md) are $b_j=(p^{j+1}-1)/(p-1)$. Summing $i_G(\sigma^k)=b_{v_p(k)}+1$ over $\sigma^k\ne1$ gives the different exponent $\sum_{l=2}^h l d_l$. Thus the square root of the field discriminant is $p^{\sum l d_l/2}$; dividing the product of the resolvents by it gives the first exponent. Summing the finite geometric series gives the second.

The trace ideal of $\mathcal O_{F_h}$ is $N\mathbf Z$. Locally at $p$, the quotient of the different exponent by $N$ has floor $h-1$. The trace-ideal formula follows directly from duality with the inverse different: $\operatorname{Tr}(\mathcal O_{F_h,p})\subset p^r\mathbf Z_p$ exactly when $p^{-r}\mathcal O_{F_h,p}$ lies in the inverse different. At other primes the extension is unramified. Also $\operatorname{Tr}(L)=N\mathbf Z$, and $IL$ is the trace-zero part of $L$. The exact trace sequences therefore give the same displayed index on the trace-zero parts. This index already belongs to the field and the chosen normal generator.

For $r\ge1$, multiplication by $\sigma-1$ on the rational augmentation representation has absolute determinant
$$
 \left|\prod_{\xi^N=1,\ \xi\ne1}(\xi-1)\right|=N.
$$
Consequently $[I^rL:I^{r+1}L]=N$. In particular $I^2\to I^3$ contributes only $\log N/(N-1)$ per augmentation dimension to a normalized determinant. It does not make every coordinate or every selected minor divisible by $N$.

The element $(\sigma^{p^{h-2}}-1)^3b\in I^3L$ has every full-conductor resolvent nonzero. Its operator kills all $v_l$ with $l<h$; its archimedean house is at most $8(p-1)$, independently of $h$. Thus complete primitive-character support and a bounded house can coexist with the extra augmentation constraint. This is a lattice example, not a replacement for an original modular-symbol row.

## Combining different study primes

For pairwise distinct $p_i$, let $G_i$ be cyclic of order $N_i=p_i^{h_i-1}$ and $G_*=\prod_iG_i$. For every $r\ge1$, coordinate projections induce an integral isomorphism
$$
 I_*^r/I_*^{r+1}\simeq
 \bigoplus_i I_i^r/I_i^{r+1}\simeq\bigoplus_i\mathbf Z/N_i.
$$
To check this, localize at $p_i$. The averaging idempotent of the other factors is integral. On its complementary summand the augmentation ideal is the whole ring; on its image the filtration is exactly that for $G_i$. Away from all $p_i$ the quotient is zero. Coordinate inclusions give simultaneous lifts; equivalently $G_*$ is cyclic and the assertion is the integer Chinese remainder isomorphism for $\mathbf Z/(\prod_iN_i)$.

Hence, when genuine Euler projections of an actual composite-conductor symbol impose $I_i^3$ on the original principal axes, the extra index over $I_*^2$ is only $\prod_iN_i$ per row. The conductor choices and Euler factors must still be checked for that symbol. Other characters of the auxiliary factors give no repeated copies of the original principal conditions. The full compositum has augmentation dimension $\prod_iN_i-1$. This calculation does not change the already registered R99 composite paired traces.

## Fixed torsion heights and division norms

Fix an integer $a>1$ congruent to one at the old levels. From the fixed original multiplicative Miller or Robert function $f$ form
$$
 \widetilde f(T)=\prod_{j=0}^3
       f([a^j]T)^{\binom3j(-a)^{3-j}}.
$$
At torsion points where these factors are defined and nonzero, $h(f(P))\le C_d$ gives $h(\widetilde f(P))\le(1+a)^3C_d$ by the height inequalities. Division-fibre norms away from $a$ commute with this construction, since $[a]$ permutes their kernels and preserves the old markings.

At an inert good $p\nmid a$, $[a]$ acts on the first division field through $\omega(a)\in\mathbf Z_p^\times$. The true field-logarithm projectors defining $F,R$ have characters $\omega^p,\omega$ before the prescribed conjugation. At a rational integer $a$ these agree, including conjugation. The three differences therefore multiply both actual coordinates by
$$
                          (\omega(a)-a)^3.
$$
Under an inverse Artin convention one uses the inverse pullback consistently. This factor is nonzero because $a>1$ is not a root of unity, and it is divisible by $p^3$ for every sufficiently large inert $p$.

The modified fixed vector preserves bounded torsion heights, commuting division norms, and nonzero coordinates, while making both valuations at least three. A low-valuation estimate for the actual original vector needs additional information about that vector; these three properties do not supply it.

## The direct fixed logarithmic connection

Take a nonconstant fixed rational Miller function $f$, put $b=Df/f$ for the Néron invariant derivation $D$, and let $N_0\ne0$ be a constant matrix with $N_0^2=0$. In good characteristic $p>2$, write $D^p=H D$, with $H$ the Hasse scalar. The connection $\nabla=d+N_0\,d\log f$ has
$$
 \Psi_p(D)=N_0(D^{p-1}b-Hb)=-b^pN_0.
$$
Indeed the gauge conjugate $f^{-1}Df=D+b$ has $p$th power $f^{-1}D^pf$. The characteristic-$p$ scalar operator identity $(D+b)^p=D^p+D^{p-1}b+b^p$ gives $D^{p-1}b=Hb-b^p$. In the matrix computation every term containing two copies of $N_0$ vanishes.

For every sufficiently large good $p$ this full $p$-curvature is nonzero: a nonzero fixed integral residue of $d\log f$ survives. At the marked origin the original central value can nevertheless give $b(O)=0$, so the $p$-curvature value there vanishes. The nonconstant coefficient $b^p$ is horizontal in characteristic $p$. Horizontality does not make it a constant rational function. Any extension retaining this subquotient retains its nonzero full $p$-curvature.

Cancelling all old residues in the fixed span of these logarithmic differentials cannot instead supply a nonzero residue-free proper class. Their residue map is the integer divisor matrix of the fixed rational functions. Its kernel after extending scalars from $\mathbf Q$ is generated by rational relations. Clearing denominators turns such a relation into a product with zero divisor, hence a constant, whose logarithmic differential is zero. Pushing all old torsion poles through their fixed multiplication isogeny and taking the trivial deck trace similarly gives $d\log$ of a norm supported only at $O$ with degree zero, hence zero. Nontrivial old-character summands retain their logarithmic residues after étale pullback.

These statements check this particular fixed-connection passage. They do not rule out every possible Frobenius or motivic construction.

## The natural Frobenius correction still retains the old poles

Set $q=p^2$. After an unramified old field extension use $\sigma_q$ on coefficients and old points; on the prime-to-$p$ torsion, $\sigma_q(Q)=[-p]Q$. The natural quotient
$$
 \mathcal H_p(P)=\frac{f^{\sigma_q}([-p]P)}{f(P)^q}
$$
reduces to one on the good open curve away from the old divisors. At an old zero or pole $Q$ of order $e\ne0$, use a translated Néron parameter $s$ and its compatible parameter at $\sigma_q(Q)$. Then
$$
 [-p](s)=s^q+p\,h(s),\qquad h(0)=0,\qquad h'(0)=-1.
$$
Writing $f=s^eu(s)$ with $u$ a regular unit shows that the reduction of $\log(\mathcal H_p)/p$ has a pole of exactly $q-1$ at $Q$, with leading coefficient $-e$. The singular part is $e h(s)/s^q$; the quotient of the two regular units, after subtracting one and dividing by $p$, is regular. The logarithm is taken in the $p$-adic completion of the open good model, and its reduction gives this meromorphic function. The fixed integer $e$ is a unit outside finitely many primes.

At a genuine first division point $P_p$ one instead has $[-p]P_p=O$, whence
$$
 e_{\omega^r}^{\rm field}\log\mathcal H_p(P_p)
    =-q\,e_{\omega^r}^{\rm field}\log f(P_p),\qquad r=1,p.
$$
The constant $\log f^{\sigma_q}(O)$ is killed by either nontrivial tame projector. Thus the original rows are evaluations of this correction, but their deep divisibility alone does not make its old polar part vanish.

Finally $\Phi^*d\log f-q\,d\log f=d\log\mathcal H_p$ is exact on this overconvergent open curve. Its absolute de Rham class is already zero before imposing the original readouts. Recovering the primitive at the moving division endpoints requires the relative construction and its actual tame projections, not just this zero absolute class.

