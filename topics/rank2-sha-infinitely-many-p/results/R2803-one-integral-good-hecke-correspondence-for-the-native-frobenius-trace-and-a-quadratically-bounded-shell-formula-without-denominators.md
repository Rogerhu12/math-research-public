# R2803 — One integral good Hecke correspondence for the native Frobenius trace and a quadratically bounded shell formula without denominators

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-one-integral-good-hecke-correspondence-for-the-native-frobenius-trace-and-a-quadratically-bounded-shell-formula-without-denominators.md)。以下保留全部证明正文。

# One integral good Hecke correspondence for the native Frobenius trace and a quadratically bounded shell formula without denominators

Take the fixed old level $N$ and a sufficiently large fine row $q$ of [the original tame theta form](../notes/2026-12-12-the-original-tame-self-pairing-as-a-good-prime-hecke-coefficient-of-a-weight-two-form-at-every-depth.md). On the weight-two space at $\Gamma_1(N)\cap\Gamma_0(q)$ write $\mathbb T=\mathbf Z[T_s:s\text{ prime},\,s\nmid Nq]$. Use its action on characteristic-zero cusp forms. It is an order in a product of newform fields, acting by scalars on all old multiplicities. Define the rational tuple $\Theta_q$ by its value $a_q(f)$ on both degeneracies of every old packet and $(q+1)b_q(f)$ on every new packet, where $b_q(f)=a_q(f)=\pm1$ for the latter. Then
$$
                              \Theta_q\in\mathbb T.                         \tag{1}
$$
This includes integrality at the level prime $q$. It also gives a single global good Hecke numerator for the old $K$-CM spectral projector $e$:
$$
              CD_qe=P\big((q+1)^2-\Theta_q^2\big)\in\mathbb T,\qquad
                     D_q=(q+1)^2-a_q(E_{2025})^2 .                         \tag{2}
$$
Here $C$ is a fixed positive integer and $P$ is a fixed integral polynomial in old good operators, evaluated at level $q$ and then multiplied by the parenthesized operator. Thus the scalar denominator in (2) is $O_N(q^2)$. Its exact valuation at large divisors of $q-1$ was determined by [the integral denominator theorem](../notes/2026-12-12-the-exact-integral-hecke-denominator-of-the-original-cm-projector-at-every-large-divisor-of-the-tame-level-minus-one.md).

Put $L=\prod_{t>Y,\,t\mid q-1}t^{v_t(q-1)}$, with fixed $Y$ sufficiently large. There are integers $z_n$, depending only on the modular space, $q$ and $L$, supported at
$$
          n\le C_N q^2,\qquad (n,Nq)=1,\qquad |z_n|\le L/2 ,
$$
with at most $O_N(q\,\omega(L))$ nonzero entries, such that
$$
       \boxed{\qquad \prod_n P_{q,n}^{\,z_n}=Q_q
                    \quad\text{in }\mathbf F_q^\times/(\mathbf F_q^\times)^L .
                    \qquad}                                               \tag{3}
$$
Here $P_{q,n}$ is the genuine singly depleted shell with the original integer table $w$, as in [the two good angular shells](../notes/2026-12-12-two-genuine-angular-shells-away-from-the-level-recover-the-full-self-order-at-every-large-divisor-without-a-regularity-sieve.md). Formula (3) has exponent one on the right, uses only the original table on the left and has no exceptional-trace condition. Its integer array is chosen to represent the trace operator on the entire space modulo $L$ and is independent of the value being recovered. Compared with a Chebotarev choice of one good prime, it gives a deterministic bound on all the indices at the expense of allowing more shells.

## The integral order at the level prime

For $\ell\ne q$, choose a local arithmetic Frobenius lift at $q$ in the $\ell$-adic representations. Its trace on all packets is exactly the tuple $\Theta_q$, by unramified compatibility on the old part and the unramified twist of Steinberg on the new part. Simultaneous Chebotarev approximation on finitely many stable lattices puts this trace in the closed order $\mathbb T\otimes\mathbf Z_\ell$. This also applies at the small primes and the fixed old prime divisors: the place of the local compatibility calculation is $q\ne\ell$.

For $\ell=q$ write $\chi$ for the $q$-adic cyclotomic character. In a decomposition group choose a lift $\phi$ of arithmetic Frobenius with $\chi(\phi)=1$, and in its inertia choose $\tau$ with $\chi(\tau)=-1$. Such choices exist because the local cyclotomic extension is totally ramified with full unit image. Let $\mathcal T_q(g)$ denote the trace operator of an actual element $g$ on the $q$-adic representations. It belongs to $\mathbb T\otimes\mathbf Z_q$ by approximation at good primes away from $Nq$. Form the integral element
$$
          U=\tfrac{1+q}{2}\mathcal T_q(\phi)
                          +\tfrac{1-q}{2}\mathcal T_q(\phi\tau).
$$
For a $q$-ordinary packet the local semisimplification has an unramified character $\nu$ and the other character is $\chi\nu^{-1}$, since the old nebentype is one at $q$. If $\beta=\nu(\phi)$, the two traces in $U$ are $\beta+\beta^{-1}$ and $\beta-\beta^{-1}$. Thus $U$ acts by $\beta+q/\beta$. For an ordinary old packet $\beta$ is the unit root of $X^2-a_q(f)X+q$; for a $q$-new packet the unit eigenvalue of $U_q$ is $b_q(f)=\pm1$. This proves agreement with $\Theta_q$ on all these packets. We use the ordinary local representation theorem of [Wiles, *On ordinary $\lambda$-adic representations associated to modular forms*](https://eudml.org/doc/143636), including the ordinary $q$-stabilization of an old form. In weight two the new representation is also the ordinary semistable extension with unramified character the Steinberg sign.

It remains to correct $U$ on the nonordinary old packets at the chosen coefficient place. Their residual inertia has niveau-two characters of exponents $1,q$, distinct from the characters $1,\bar\chi$ of every ordinary packet. This is the small-weight theorem of Fontaine in [Edixhoven, Theorem 2.6](https://websites.math.leidenuniv.nl/edixhoven/public_html_rennes/publications/weight.html). Consequently no such old packet lies in the same residual good-Hecke ideal as an ordinary new or old packet. Indeed coincidence on the good-prime traces would give isomorphic global residual semisimplifications, hence the same inertia characters there. Each nonordinary old residual system is already absolutely irreducible by its local representation. The idempotent for the union of these residual ideals exists in the finite $\mathbf Z_q$-order and has only old constituents.

On the fixed old level the rational algebra generated by good Hecke operators is the product of the full primitive newform fields, with multiplicities omitted. A fixed finite set of prime operators generates this product rationally by strong multiplicity one and the definition of the eigenfields from good traces. Their integral order equals the product of the rings of integers locally outside a fixed finite set of primes. Take $q$ away from this set and from these fixed indices. The level-$q$ good operators restrict to this fixed order on the old space. They can therefore prescribe every integral tuple on the purely old local factor just isolated. In particular prescribe $a_q(f)$ there. Use this value on that idempotent and $U$ on its complement. This proves $\Theta_q\in\mathbb T\otimes\mathbf Z_q$. The tuple is rational over the product of coefficient fields, since its definition is Galois-equivariant. Intersection of the local lattices of the finite integral order proves (1). In (2), $P$ acts at the fixed old level as $C$ times the idempotent onto the old $K$-CM packets, by the fixed old separation in the integral denominator theorem. All have the same $a_q(E_{2025})$ on the fine ray. On the new space $\Theta_q^2=(q+1)^2$. This proves (2).

## A bounded integral span at every retained prime

Let $\mathbb D$ be the order obtained by adjoining the old diamond operators and all $T_n$ with $(n,Nq)=1$. It is the integral linear span of $\langle d\rangle T_n$ for such $n$ and $d\in(\mathbf Z/N)^\times$ by the Hecke product relations. Its rational rank is $r=O_N(q)$, bounded by the dimension of the weight-two space. For each $t\mid L$ the **pure** operators $T_n$ with $(n,Nq)=1$ and $n\le C_Nq^2$ span $\mathbb D\otimes\mathbf Z_t$ as a module.

Here are details accounting for the diamonds and the varying level. Let $\lambda$ be a $\mathbf Q_t$-linear functional on the rational algebra integral on those bounded pure operators. Over a finite splitting extension, $\lambda$ is a sum of evaluation functionals on the distinct embedded primitive systems, with scalar coefficients. Form the same linear combination $G$ of their normalized primitive cusp forms, each depleted at every prime dividing $Nq$. At every index prime to $Nq$ its coefficient is $\lambda(T_n)$; at every other index it is zero. Depletion at a prime $v$ outside the primitive level is $f-a_vV_v f+v\varepsilon(v)V_{v^2}f$; at a prime dividing the primitive level it is $f-a_vV_v f$. These formulas follow from the Euler factor and $V_v f(z)=f(vz)$. The common level divides $\Gamma_1(N')\cap\Gamma_0(q^2)$ in the sense that all the forms are modular on this subgroup, for a fixed old multiple $N'$ supported on $N$. Its index in $\mathrm{SL}_2(\mathbf Z)$ is $O_N(q^2)$.

The [Sturm bound](https://doi.org/10.1007/BFb0072985) shows that $G$ has integral coefficients everywhere: otherwise multiply by just enough uniformizer powers to make it integral and primitive, contradicting the vanishing of all coefficients of its reduction through the bound. This argument applies over local coefficient fields, equivalently by approximation in the finite-dimensional space. Since $t\nmid N'q$ and the old marking can be chosen fine, the good-reduction $q$-expansion principle makes $G$ integral on the modular curve. In more detail the smooth special fiber over the geometric coefficient field is connected, and a primitive integral differential cannot vanish in its entire formal expansion at the cusp. Thus its old diamond translates also have integral coefficients. Their coefficients at the good indices are $\lambda(\langle d\rangle T_n)$, using a lift of the old diamond to $N'$; each depleted form retains its old character. This proves integrality on $\mathbb D\otimes\mathbf Z_t$. The dual lattice criterion proves the claimed span, including its full rational rank (also immediate by applying characteristic-zero Sturm to the annihilator). The use of $t$ itself as a good modular index is allowed.

By Nakayama one can select at most $r$ bounded pure generators at each $t$. Express the element $\Theta_q$ of (1) in them modulo $t^{v_t(L)}\mathbb D\otimes\mathbf Z_t$. Combine by the Chinese remainder theorem, using zeros on indices absent at a given prime, and take centered representatives modulo $L$. This gives the asserted $z_n$ with $\Theta_q=\sum_n z_n T_n$ as operators modulo $L$ on the indicated integral lattices. Each operator in $\mathbb D$ preserves the good-level modular-form lattice at $t$.

## Evaluation and the size of the angular product

For $t^h\Vert L$, choose any index $\ell_q:\mathbf F_q^\times\to\mathbf Z/t^h$ of full order. The trace relation for $F_q$ gives
$$
              a_1(\Theta_qF_q)=a_q(F_q)-q a_1(W_qF_q)
                       =\ell_q(Q_q).
$$
Also $a_1(T_nF_q)=a_n(F_q)=\ell_q(P_{q,n})$ at the good indices above. These are the original coefficient identities, with no residual projection. Applying the bounded operator and returning to the cyclic multiplicative quotient proves (3).

The left side has an algebraic lift obtained by using the actual $b'$ in each singly depleted product before reduction modulo $\pi_q$. Its absolute logarithmic Weil height is $O_{N,\epsilon}(q^{4+\epsilon})$ for each $\epsilon>0$. Indeed the number of pairs in a shell of norm sum $n$ is $O_\epsilon(n^{1+\epsilon})$ by the divisor bound for each binary norm count. Each nonaxial $b'$ has height at most $\frac12\log(2n)$, with bounded integer table exponent. Use $n=O_N(q^2)$, $O_N(q\omega(L))$ terms and $|z_n|\le q$. A finer observation is that replacing these singly depleted products by the full $Q_n$ needs corrections supported on elements $c$ of norm $O_N(q)$. In the [complete-shell decomposition](../notes/2026-12-12-the-original-tame-self-pairing-as-a-good-prime-hecke-coefficient-of-a-weight-two-form-at-every-depth.md), the discrepancy comes only from $Na'+q^jNc=n$ with $j\ge1$, hence $Nc\le n/q$. The shellwise zero mass removes the powers of the prime generators before reduction. This bounds the arithmetic size of a full-order off-level test; it leaves open whether the reductions in (3) have unbounded prime support.
