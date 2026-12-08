# R1376 — 原秩二曲线的精确权二十六值及通常 11、13 主部有限

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-08-an-exact-weight-twenty-six-central-value-and-the-usual-thirteen-primary-group.md)。以下保留全部证明正文。

# An exact weight-26 central value and the usual 11- and 13-primary groups of the rank-two curve

On $D:y^2=x^3-648$ one fixed algebraic central value gives
$$
  H_D(12)=348136901387680204800,\qquad
  v_{11}H_D(12)=v_{13}H_D(12)=2.                                  \tag{1}
$$
Both usual primary groups $\Sha(D/\mathbf Q)[11^\infty]$ and $\Sha(D/\mathbf Q)[13^\infty]$ are finite. The proof uses supersingular signed control at $11$ and ordinary Katz control at $13$. This evaluates one weight and makes no assertion about the frequency of such valuations.

## The algebraic number and an integral rounding lattice

Let $K=\mathbf Q(\sqrt{-3})$, $\mathcal O=\mathcal O_K$, $f=72$, and $\phi=\phi_D$ be the primitive CM character with $\phi((u))=\epsilon(u)u$, $\epsilon$ of conductor $(72)$ and taking values in $\mu_6$. These are the original marks of the [two-slot formula](../notes/2026-12-08-the-supersingular-two-slot-reduction-of-the-actual-high-central-hecke-values.md). Let $\Omega\mathcal O$ be the period lattice of $dx/(2y)$, with $\Omega$ the full positive real period. Put $n=12$, $m=25$ and $\mathcal A=\sqrt3\,\Omega^2/(2\pi)$. The primitive formula from the two-variable Kronecker theta expansion and summation over the six associates gives
$$
 H=6\cdot12!\cdot72\,\frac{(2\pi/\sqrt3)^{12}}{\Omega^{25}}\,
       L_K(\phi^{25},13)
  =\sum_{b\in(\mathcal O/72)^\times}
       \epsilon(b)^{-1}\partial^{12}P_{12}(T_b),\quad T_b=\Omega b/72.
                                                                        \tag{2}
$$
Here $\partial=d/dz$, $\partial x=2y,\partial y=3x^2,\partial a=-x$, and the additive coordinate is evaluated at $a_{T}=\zeta(T)-\bar T/\mathcal A$ on the same CM slice. If $B_j=(\partial+a)^j1$ and $b_s=s![z^s]z/\sigma(z)$, then
$$
           P_{12}=\frac1{13}\sum_{s=0}^{13}{13\choose s}b_s B_{13-s}.
$$
This is the coefficient with both tangent factorials included. The period in (2) is the real oval integral
$$
 \Omega=\int_{\sqrt[3]{648}}^\infty\frac{dx}{\sqrt{x^3-648}}
       =\frac{\mathrm B(1/6,1/2)}{3\,648^{1/6}}.
$$
To check the generator, a conjugation-stable rank-one Eisenstein lattice with real primitive period $\Omega$ is either $\Omega\mathcal O$ or $(\Omega/\sqrt{-3})\mathcal O$. In fact for a generator $\lambda$ its conjugate is a unit multiple of $\lambda$, and the parity of the exponent of this unit in $\mu_6$ gives these two possibilities. In the latter lattice the real point $\Omega/3$ is killed by $\sqrt{-3}$. On $D$ the nonzero points in this kernel have $x=0$ and $y^2=-648$, excluding the latter case.

We first prove $H\in\mathbf Q$. For an integer $c>1$ coprime to 6 with $c\equiv1\bmod72$, the rational multiplication function with divisor $c^2(O)-\sum_{Q\in D[c]}(Q)$ is, up to constant, $\sigma(z)^{c^2}/\sigma(cz)$. Its invariant logarithmic derivative at $T$ is $c(c-1)a_T$. The antiholomorphic corrections cancel and $cT=T$. The divisor and tangent-normalized function are defined over $\mathbf Q$. Thus $a_T\in K(T)$ is equivariant with the chosen embedding, as are $x_T,y_T$. Every good ideal prime to $72$ is principal. CM reciprocity on $D[72]$ gives multiplication by $v=\epsilon(u)u\bmod72$ at its arithmetic Artin element, up to taking the inverse for the other Artin convention. Since $\epsilon(\nu)=\nu^{-1}$ on $\mu_6$, we have $\epsilon(v)=1$. Such Artin elements generate the finite Galois action over $K$. Reindexing $b\mapsto vb$ now preserves the entire weighted sum, so $H\in K$. Equation (2) is real since $\Omega,f$ are real and conjugation on ideals gives real Dirichlet coefficients. Consequently $H\in\mathbf Q$.

For any finite valuation $v$, put $L=72^2$. Each nonzero point of order dividing $72$ satisfies $v(x_T)\ge-2v(72)$: the division polynomial $\psi_{72}/(2y)$ has integral coefficients and leading coefficient $36$, giving the stronger bound $-v(36)$ at its roots. For a two-torsion root use $x^3=648$. Hence $v(y_T)\ge-3v(72)$. Each primitive $T_b$ has exact integer order 72. For $1\le j\le70$ let $s_j$ be the slope from $jT$ to $T$, taking the tangent when $j=1$. Then $s_j^2=x((j+1)T)+x(jT)+x(T)$. The reduced-zeta addition formula is $a_{(j+1)T}=a_{jT}+a_T+s_j$. Summing and using $a_{71T}=-a_T$ gives $72 a_T=-\sum_{j=1}^{70}s_j$, hence $v(a_T)\ge-2v(72)$. Thus $La_T,L^2x_T,L^3y_T$ are all integral.

Only $b_0,b_6,b_{12}$ occur. With $x(z)=z^{-2}+u_1z^4+u_2z^{10}+\cdots$, the Weierstrass equation and $x''=6x^2$ give $u_1=648/7$ and $u_2=6u_1^2/(10\cdot9-12)$. Integrating $-(\log\sigma)''=x$ at tangent one gives
$$
 b_0=1,\quad b_6=6!u_1/30,\quad
 b_{12}=12!\big(u_2/132+(u_1/30)^2/2\big),\qquad
 13\,\mathrm{lcm}(\mathrm{den}(b_6),\mathrm{den}(b_{12}))=1183.
$$
The polynomial $\partial^{12}B_{13-s}$ has integral coefficients and weighted degree $25-s$ in $(a,x,y)$ of weights $(1,2,3)$. Here a constant term arising from $y^2=x^3-648$ can equally be left unreduced. Roots of unity are integral. We have proved before approximation that
$$
                       1183\,L^{25}H\in\mathbf Z.                    \tag{3}
$$

## The primitive complex calculation with rational error bounds

The normalized weight-26 newform $F=\theta(\phi^{25})$ has level $N=3\cdot72^2=15552$, trivial nebentypus and finite character unchanged because $25\equiv1\bmod6$. Both bad rational primes divide the full CM conductor and have coefficients zero. For each good prime $\ell$ let $s_0=2,s_1=\ell+1-\#D(\mathbf F_\ell)$ and $s_j=s_1s_{j-1}-\ell s_{j-2}$. Then $a_\ell(F)=s_{25}$ (also zero for inert $\ell$). At good prime powers use $a_{\ell^h}=a_\ell a_{\ell^{h-1}}-\ell^{25}a_{\ell^{h-2}}$ and at coprime indices multiply. In particular $|a_j|\le\tau(j)j^{25/2}\le2j^{13}$.

Set $\lambda=2\pi/\sqrt N$, $q=e^{-\lambda}$, $P(x)=\sum_{r=0}^{12}x^r/r!$. The interval for $\sum a_jq^j=F(i/\sqrt N)$ lies strictly above zero, between consecutive integers $11810904213721986989555833$ and $11810904213721986989555834$. At this fixed point of Fricke, the modular transformation of $F$ has scalar equal to its functional-equation sign. Thus the sign is $+1$. Splitting the completed Mellin integral at $1/\sqrt N$ and applying Fricke to the lower integral gives
$$
                  L_K(\phi^{25},13)=2\sum_{j\ge1}a_j q^j P(\lambda j)/j^{13}.
                                                                        \tag{4}
$$
The incomplete gamma polynomial contains precisely the terms through 12.

The [certificate](../scripts/check_eminus648_exact_central_value_p11.py) uses only integers, rational operations and outward endpoints in $10^{-220}\mathbf Z$. It bounds $\pi$ by the alternating Machin series with 180 and 60 terms for the arctangents of $1/5$ and $1/239$. For the beta integral split at $1/2$ and transform the second half with $t\mapsto1-t$. After removing $2^{-a}$ each half is $\sum_{j\ge0}(1-b)_j/(j!2^j(j+a))$ for $(a,b)=(1/6,1/2)$ or $(1/2,1/6)$. In either case the discarded tail after 770 terms is at most $2^{-769}$. Each radical is enclosed by integer powers. The alternating exponential partials through 121 and 122 enclose $q$ since $0<\lambda<1$.

For the Fricke test and for (4), sum through 10500 by Horner. At $J=10501$ the positive majorants for the next terms are $2J^{13}q^J$ and $2q^JP(\lambda J)$, respectively, before the outer factor 2 in (4). Their successive ratios from there on are bounded by $q/(1-13/J)<1$: every numerator polynomial has degree at most 13 and nonnegative coefficients, and $(1+1/J)^{13}\le(1-13/J)^{-1}$. The program encloses both resulting geometric tails. After multiplying (4) by the real factors in (2) and (3), the outward interval contains exactly one integer,
$$
302942095885856619333274265229356618583970112527956301946189131568028450658302115563450392576163929341905444903321600.
$$
Dividing by (3)'s factor gives (1). In particular the residues are $847=7\cdot11^2\bmod11^4$ and $16224=96\cdot13^2\bmod13^4$.

## The usual split Selmer conclusion at 13

The split-prime argument applies directly to the $D$ component at the specified prime. Here $13>3$ splits in $K$ and is prime to $6f$. The model is good ordinary, with $\#D(\mathbf F_{13})=19$ and $a_{13}=-5$. The class number of $K$ is one and the old ray degree $|(\mathcal O/72)^\times|/6=432$ is prime to 13. The ordinary formal period is a unit. At $n=12$ each of the two factors subtracted from one in the Katz Euler factors has valuation 12, so both factors are units. In the [split-prime comparison](../notes/2026-12-08-the-split-ordinary-selmer-bound-on-the-same-diagonal-central-values.md), equation (5) therefore equates the valuation $v_{13}H_D(12)$ to that of an integral Katz series at $u-1$ with $v_{13}(u-1)=1$. This uses no value of the rank-zero comparison curve. The interpolation is [Bannai–Kobayashi, Theorem 3.11](https://arxiv.org/pdf/math/0610163).

For the sign $+1$ curve $D$, [Agboola–Howard, Theorem 2.4.17(1)](https://web.math.ucsb.edu/~agboola/papers/bisi_aif_2006.pdf) identifies the characteristic ideal of the dual usual Selmer module over the anticyclotomic extension on the indicated ordinary branch. Restriction from the base is injective because its $13$-torsion has nontrivial tame inertia of order 12 at the connected prime, which survives every pro-13 extension. The augmentation order of the Katz series is consequently at least the corank of this base Selmer group. Restriction to $K$, followed by projection to one of the two conjugate CM idempotents, identifies this corank with the entire rational usual corank, since 2 is a 13-adic unit. The actual integral series has nonnegative coefficient valuations; a zero of order $h$ at the augmentation gives valuation at least $h$ at $u-1$. Therefore
$$
   2=\operatorname{rank}D(\mathbf Q)\le
   \operatorname{corank}_{\mathbf Z_{13}}\operatorname{Sel}_{13^\infty}(D/\mathbf Q)
   \le v_{13}H_D(12)=2.
$$
The exact Kummer sequence and cofinite generation prove finiteness of the entire usual $\Sha(D/\mathbf Q)[13^\infty]$. This calculation does not determine its order.

## The usual supersingular Selmer conclusion at 11

We check the finite exclusions in the [signed algebraic-weight comparison](../notes/2026-12-08-the-signed-quotient-at-every-algebraic-weight-on-the-fixed-rank-two-eisenstein-family.md) on the actual pair $D,R_0=E_{5625}$. The prime $11$ is good supersingular on both curves, $K$ has class number one, and the local CM Tate lattice is free of rank one over $\mathcal O_{K,11}$. The primitive auxiliary conductor is $(90)$ for $R_0$ and the common old modulus can be $360$. The groups $(\mathcal O/360)^\times$ and their ray quotients have order prime to 11: the prime-to-residue-characteristic parts at $2,3,5$ divide $3,2,24$, respectively. Smoothing with $c=361$ gives the constant $c(c-1)$, a unit at 11. The extra Euler factor for $D$ at $(5)$ is $6/5$, also a unit. The first Lubin–Tate trace uses $1+1/11$ on both curves and the specialized dual exponentials have the same $1/12!$. These factors cancel in the ratio. A sixth root of $-648/5625$ exists in $\mathcal O_{K,11}^\times$: first take the cube root in $\mathbf Z_{11}^\times$, and then a square root in the unramified quadratic extension by Hensel's lemma. This transports the same integral signed local generator and tensor frame up to units.

The primitive value $L(R_0,1)/\Omega^+_{R_0}=3$ was proved by the [rank-zero certificate](../notes/2026-12-08-one-generalized-weight-one-factor-in-the-usual-selmer-test-for-e-minus648.md). The ratio between the real oval period and the chosen Eisenstein period generator is a unit at 11: by the real-lattice calculation above it is a sixth root of unity times $1$ or $\sqrt{-3}$, with only powers of 2 or 3 in any change from the stated short model. Hence the rank-zero signed series $\mathscr L_{R_0}$ is a unit by the proof of [Burungale–Kobayashi–Ota, Corollary 4.11(i)](https://doi.org/10.1017/S147474802300021X), whose hypothesis is $p\ge5$ supersingular and the period-normalized value a unit. Its primitive zero-weight value $H_{R_0}(0)=6(90/\Omega_{R_0})L(R_0,1)$ is an 11-adic unit.

There is also a direct integer certificate for this specific real-period quotient. On $R_0$ the real primitive period is
$$
 \Omega^+={\mathrm B(1/3,1/2)+\mathrm B(1/3,1/6)\over3\,5625^{1/6}} .
$$
Indeed split $\int_{-\sqrt[3]{5625}}^\infty dx/\sqrt{x^3+5625}$ at zero and apply Euler's beta substitutions. Now $(0,\pm75)$ are real points of the $\delta=\sqrt{-3}$ kernel. The generator of the Eisenstein lattice can therefore be chosen $\Omega^+/\delta$. Apply the preceding addition argument with $f=90$ in place of 72: $90^2 a_T$ is integral at all finite places, and the CM Artin action fixes the complete algebraic old sum $H_{R_0}(0)\in K$. Since $H_{R_0}(0)=6\cdot90\,\delta\,L(R_0,1)/\Omega^+$, multiplying by $90^2\bar\delta$ shows
$$
                  18\cdot90^3\, L(R_0,1)/\Omega^+\in\mathbf Z .
$$
The primitive weight-two theta form has level $24300$. The [companion certificate](../scripts/check_eminus648_cubic_cm_contact.py) computes its actual good Euler coefficients from $y^2=x^3+5625$ and discards precisely $2,3,5$. It uses the same alternating, beta and interval operations as (4). Here $n=0$, the incomplete gamma polynomial is one and the tail bounds start at $J=3001$. Its Fricke fixed-point value is strictly between 8 and 9. The outward interval for $18\cdot90^3L(R_0,1)/\Omega^+$ contains the unique integer $39366000=3\cdot13122000$. This proves the exact quotient 3 independently of the modular-symbol data. [Actions run 48000136768, job 147252975392](https://github.com/Rogerhu12/math-research-public/actions/runs/48000136768/job/147252975392) succeeded, with source SHA-256 `fe2e64c3383982cc5b151c7975b132b7535c2992bbcbf035376c8dbd0309779d` and stdout SHA-256 `33d59624dc41b55b995766a85dd0819ab646b2e7af2794303961a7e87ea524eb`.

The [two-slot calculation](../notes/2026-12-08-the-supersingular-two-slot-reduction-of-the-actual-high-central-hecke-values.md) at $p=11$ gives $H_{R_0}(12)\equiv\kappa_{R_0}^2 H_{R_0}(0)\bmod11$. Here $\kappa_{R_0}={5\choose3}5625^2$ is a unit. All old arguments are nonzero torsion of order prime to 11; the same $c$ gives integral marked reduced zeta values. The tangent-parameter proof there uses integrality through $p+5$ for $p\ge11$, and the exceptional coefficient in degree $12$ is multiplied by $12!$. Thus the displayed comparison actually gives $v_{11}H_{R_0}(12)=0$.

For a generator $\gamma$ of the anticyclotomic group, $\nu_{12}=(\rho/\bar\rho)^{12}$ has $v_{11}(\nu_{12}(\gamma)-1)=1$ by the trace-zero logarithm on $1+11\mathcal O_{K,11}$. Specializing the two transported signed generators now gives the exact value
$$
 v_{11}\mathscr L_D(\nu_{12})
 =v_{11}(H_D(12)/H_{R_0}(12))=2 .
$$
In particular the augmentation order of the integral signed series is at most 2. For the sign $+1$ branch, the signed main conjecture and base control give the upper bound on the entire usual rational Selmer corank by this augmentation order; see the [usual Selmer control proof](../notes/2026-12-07-the-two-e24-signed-systems-over-one-fixed-pure-cubic-field.md), [Agboola–Howard II, Theorems 4.2–4.3](https://arxiv.org/abs/math/0401124) and the [local splitting theorem](https://annals.math.princeton.edu/2021/194-3/p08). The hypotheses here are good supersingular $p>3$ and $p\nmid h_K$. Equivalently the control injection into the invariant signed group has finite kernel, and the characteristic order dominates the corank of its base invariants. Rank two gives the reverse bound. Thus $\operatorname{corank}_{\mathbf Z_{11}}\operatorname{Sel}_{11^\infty}(D/\mathbf Q)=2$ and $\Sha(D/\mathbf Q)[11^\infty]$ is finite as well. No group order at either prime has been calculated.

## Reproduction

Run the linked Python script with Python 3.9 or later. GitHub Actions [run 47998369600, job 147247198522](https://github.com/Rogerhu12/math-research-public/actions/runs/47998369600/job/147247198522) succeeded on the committed certificate. The source SHA-256 is `c913db340daae037d0ff514253572d3c532e744d92ff4a7e3c45c7f1d41a850f`, the newline-terminated list of coefficients including the zero index has SHA-256 `8f8df47229950b99603efd250cb6a967c74e48d73c942f621a511520d8b88e0e` and stdout has SHA-256 `484ba4e8df80efe1eb821e0c006ed8a2f24b7aa067eea79399f6aa101941c284`.
