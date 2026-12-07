# R1 — Exact joint class/Kummer order law and simultaneous optimal Robert chains at inert study primes

**Status: proved intermediate result.** This extends the simultaneous split-prime statement of [70f58785](https://github.com/Rogerhu12/math-research-public/commit/70f5878561ebc94f4eda9d7071357d1f6afc2730) to inert study primes; it also describes the possible class/Kummer dependence, rather than claiming four-field independence at inert primes. The original usual primary finiteness problem is unchanged.

## 1. Actual objects and result

Retain R159's original single-smoothed Robert system and its canonical Kolyvagin derivatives, not a new Kummer source. References: [R159](../../Astra-ShaPair-053b0974-20261205/results/R159-the-exact-tame-unit-index-and-the-fourth-local-digit.md), [two-auxiliary-prime supplement](../../Astra-ShaPair-053b0974-20261205/results/R159-supplement-the-two-auxiliary-prime-test-for-the-usual-primary-group.md) and [previous full invariant-factor proof](../../GPT62-ShaPair-c68df43e-20261207/results/R1-full-invariant-factor-profile-and-simultaneous-original-robert-chains.md).

Let $p>3$ be a sufficiently large good inert study prime for the two original curves; put $K=\mathbf Q(i)$, $R=W(\mathbf F_{p^2})$ and $P=p^2$. For $d=137,219$, put $F_d=K(E_d[p])$, $\Delta_d=\mathrm{Gal}(F_d/K)$, and let $e_d$ project to the faithful rational irreducible $p$-adic CM character block. Let $A_d=e_d\mathrm{Cl}(F_d)(p)$ and $\ell_d=\mathrm{length}_R A_d$. Take $M=p^N$ with $N>\max_d\ell_d$ and $p^{N-\ell_d}$ annihilating each full $p$-class group. All auxiliary prime ideals split completely in $B=F_{137}F_{219}(\mu_M)$ and omit the finite exclusions in the two Robert systems.

At a fixed common auxiliary prefix $\mathfrak n$ (not necessarily optimal), write $C_d\subset A_d$ for the span over $R$ of the projected classes of its auxiliary primes, $T_d=A_d/C_d$, and $x_d=e_d\kappa_{d,M}(\mathfrak n)$. Write $\operatorname{ord}(x_d)=p^{n_d}$, where order means additive order, so a zero class has $n_d=0$. Set $D_d=\operatorname{Hom}(R x_d,\mu_M)$, a free cyclic module over $R/p^{n_d}$ (zero when $n_d=0$); the term cyclic here refers to $R$, not to $\mathbf Z/p^N$. Let $c_d(\mathfrak q)\in T_d$ be the projected class of a prime above a new auxiliary prime $\mathfrak q$, and $z_d(\mathfrak q)$ its Frobenius in the Kummer extension of the *entire* $R$-orbit of $x_d$. Its order is precisely the order of the actual local derivative test $\phi_{\mathfrak q}(x_d)$, away from finitely many primes, as proved below. Orders are independent of the choices of primes above $\mathfrak q$.

There is a cyclic common quotient $J_d\simeq R/p^{h_d}$, with surjections $f_d:T_d\to J_d$ and $g_d:D_d\to J_d$; $h_d=0$ denotes the zero module. It is the actual intersection of the two finite fields used for this prefix. For any integers $u,v\ge0$ define $i_d(u)$ by $f_d(T_d[p^u])=p^{i_d(u)}J_d$, with $0\le i_d(u)\le h_d$. If $T_d\simeq\oplus_jR/p^{\lambda_{d,j}}$, write
$$
L_d(u)=\sum_j\min(u,\lambda_{d,j}),\qquad L_d=\sum_j\lambda_{d,j}.
$$
Then the exact relative natural and Dirichlet density, conditional on splitting in $B$, of the simultaneous inequalities
$$
\operatorname{ord}(c_d(\mathfrak q))\le p^{u_d},\qquad
\operatorname{ord}(\phi_{\mathfrak q}(x_d))\le p^{v_d}
\quad(d=137,219)
$$
is
$$
\boxed{\prod_{d=137,219}P^{L_d(u_d)-L_d+\min(v_d,n_d)-n_d+
\min\{i_d(u_d),\,\max(n_d-v_d,0),\,h_d\}}.}\tag{1}
$$
This formula is in terms of the actual intersection, not a claim that its order or position is known independently of the arithmetic. It includes arbitrary finite exponent and arbitrary prefix, without assuming that class and Kummer tests on the same curve are independent.

In particular, suppose $n_d>0$ and $T_d\ne0$. Let $\lambda_d=\max_j\lambda_{d,j}$ and let $m_d$ be its multiplicity. Set $\epsilon_d=i_d(\lambda_d-1)\in\{0,1\}$. (If $h_d=0$ then $\epsilon_d=0$.) The exact probability that both the class order and the preceding derivative order are detected maximally on this curve is
$$
s_d=1-P^{-m_d}-P^{-1}+P^{-m_d-1+\epsilon_d}.
\tag{2}
$$
When $T_d=0$, put $s_d=1-P^{-1}$; when $n_d=0$, remove the Kummer requirement, so $s_d=1-P^{-m_d}$ for nonzero $T_d$ and $1$ otherwise. The simultaneous probability is $s_{137}s_{219}$, and is bounded below by
$$
(1-p^{-2})^4>0. \tag{3}
$$
Consequently one common auxiliary chain attains the entire optimal invariant-factor profile of both *original* systems at every step, also at every sufficiently large inert study prime. If $r_d=\dim_{R/p}A_d/pA_d$ and both $r_d\le2$, the two genuine residual derivatives can be made nonzero on one common support of size at most two. This is a fixed-$p$ simultaneous statement; it does not establish $r_d\le2$ for infinitely many study primes.

## 2. Surjectivity of both actual marginals

Let $H_d/F_d$ be the quotient of the Hilbert $p$-class field with group $T_d$. It is normal over $K$, since the submodule $C_d$ is stable under $\Delta_d$ and the class-field projection is equivariant. Rubin's Lemma 9.2 ensures $H_d\cap F_d(\mu_M)=F_d$: the $p$-part of the cyclotomic extension is totally ramified at primes above $p$, whereas $H_d$ is unramified. Adjoining the other curve's division field afterwards has degree prime to $p$, because both tame division fields have degree $p^2-1$. Thus restriction identifies $\mathrm{Gal}(H_dB/B)$ with $T_d$. No unramified $p$-part is lost by the simultaneous base.

Likewise Rubin's Lemma 9.3 gives injectivity of the exponent-$M$ Kummer quotient of $F_d$ into that of $F_d(\mu_M)$. The further prime-to-$p$ extension to $B$ preserves injectivity by norm. Since the original $e_d$ block is a module over the DVR $R$ and $x_d$ has order $p^{n_d}$, its cyclic $R$-submodule is $R/p^{n_d}$. In particular it has $P^{n_d}$ elements, not $p^{n_d}$. Let $L_d/B$ be obtained by adjoining $M$-th roots of representatives of all members of this submodule. By Kummer duality $\mathrm{Gal}(L_d/B)=D_d$ and $L_d/K$ is Galois. The latter follows from stability of the orbit and normality of $B/K$. No choice of an $M$-th root of just one representative is asserted to give a normal field at inert primes.

At a prime $\mathfrak q$ split in $B$, Frobenius on the Kummer orbit acts through its pairing into $\mu_M$. Each component is the power-residue symbol of a member of $R x_d$. This is the usual residue-field criterion, since $M\mid N\mathfrak q-1$; exclude primes dividing the representatives or ramifying in the finite fields. The additive order of the Frobenius as a functional equals the largest additive order of its values on the orbit. To identify this with the actual local test, note that the reduction map into the product of residue power quotients at the primes of $F_d$ over $\mathfrak q$ is $\Delta_d$-equivariant. For the chosen prime above $\mathfrak q$, the values on the $\Delta_d$-translates of $x_d$ give exactly the values on $x_d$ at all conjugate primes (up to the corresponding automorphisms of roots of unity, which preserve order). The translates generate $R x_d$ as a $\mathbf Z_p$-module, so the largest order on these translates is the order of the functional on the orbit. The residue-field product has additive order equal to the maximum of its component orders, since they are powers of $p$. Rubin's Proposition 8.10 identifies this residue quotient with the local ideal quotient by $\phi_{\mathfrak q}$, preserving order. This proves the asserted identity. Testing a single component of the rational inert orbit instead would give the wrong non-detection probability $1/p$ rather than $1/p^2$.

## 3. Separate the two curves, but not the two fields of one curve

Let $\Gamma=\mathrm{Gal}(B/K)$ and $\Gamma_0$ its prime-to-$p$ part; it is abelian. On the class module $T_d$, conjugation by $\Gamma_0$ acts through the faithful tame character $\widetilde\chi_d$ over $R$. On the Kummer dual $D_d$, the conjugation character over the same splitting ring is the cyclotomic character times the inverse of the source character. At inert primes the mod-$p$ cyclotomic character is the determinant of the two-dimensional CM representation, hence $\chi_d^{p+1}$; on $\Gamma_0$ the equality lifts to Teichmüller characters. Thus the two conjugation eigencharacters of the rational Kummer block are $\widetilde\chi_d^p$ and $\widetilde\chi_d$, exactly the two class eigencharacters in the opposite order. Identify its coefficient ring with that of $T_d$ by coefficient conjugation if necessary. This is the reason not to use the split proof's four distinct characters.

The two rational blocks for *different* curves are distinct, even with coefficient conjugation: at inertia at 137 the first original curve is the twist of the good curve $y^2=x^3-x$ by 137, and its residual CM character restricts to the nontrivial quadratic sign; the second curve has good reduction at 137 and its character is trivial. Cyclotomic inertia there is trivial since $p\ne137$. More explicitly an element of inertia at 137 in $\Gamma$ of order two acts by $-1$ on the entire first class/Kummer pair and by $+1$ on the second. The actions on both fields really are the indicated signs because the division fields and the cyclotomic field comprise $B$.

Consider $G=\mathrm{Gal}(H_{137}H_{219}L_{137}L_{219}B/B)$, a subgroup of the product of the four abelian $p$-groups. It is stable under $\Gamma$, with the action independent of lifts since $G$ is abelian. Apply the two idempotents $(1\pm\tau)/2$ for the above inertia element $\tau$: division by two is valid on finite $p$-groups. Each projected component of an element of $G$ belongs to $G$. Hence $G$ is exactly the direct product of its two projected groups $G_d\subset T_d\times D_d$. Each $G_d$ is a subdirect product, by the preceding marginal surjectivity. Each is an $R$-submodule, since the common rational $\Gamma_0$ character block generates $R$ over $\mathbf Z_p$ (its faithful residual image is $\mathbf F_{p^2}^\times$). This establishes genuine independence between curves, but not necessarily within one curve.

## 4. Goursat intersection and all thresholds

For one curve omit subscripts. Let $J=\mathrm{Gal}(H B\cap L/B)$. The restriction maps $f:T\to J$ and $g:D\to J$ are surjective and $R$-linear by normality and the common character block. The Galois group of the compositum over $B$ is the fiber product
$$G_d=\{(c,z)\in T\times D:f(c)=g(z)\}.$$
This is the elementary Goursat lemma for two surjective projections, or the standard compositum restriction sequence. Since $D\simeq R/p^n$, its quotient $J$ is $R/p^h$ for $0\le h\le n$. In particular no additional hidden higher-rank common quotient is possible.

For uniform elements of this fiber product, impose $c\in T[p^u]$, $z\in D[p^v]$. Their constrained set is the kernel of the difference map on the corresponding product. The difference map's image is the sum of the two images in $J$. The first is the ideal $p^{i(u)}J$ by definition; the second is $p^{\max(n-v,0)}J$. The latter assertion follows by taking a generator of the cyclic source $D$, whose image generates $J$. The sum of two ideals in this cyclic module is the ideal with exponent $\min(i(u),\max(n-v,0),h)$; its size is $P^{h-\min(i(u),\max(n-v,0),h)}$. The unrestricted difference map is onto $J$. Consequently the constrained fraction is exactly
$$
\frac{|T[p^u]|\,|D[p^v]|}{|T|\,|D|}
\frac{|J|}{|f(T[p^u])+g(D[p^v])|},
$$
which is the single-curve factor in (1). For an explicit computation from an actual intersection quotient, choose a Smith basis of $T$, with generators $b_j$ of orders $p^{\lambda_j}$, and put $a_j=v_p(f(b_j))$ capped at $h$ (the zero image has $a_j=h$). Then
$$
i(u)=\min\bigl(\{h\}\cup\{a_j+\max(\lambda_j-u,0):j\}\bigr).
$$
Indeed the $p^u$-torsion subgroup in each summand is generated by $p^{\max(\lambda_j-u,0)}b_j$. Thus (1) includes all finite thresholds, and uses only the actual intersection quotient and its position in the class group, not just its size.

To pass from uniform elements to primes, all order conditions are conjugacy-invariant under the full Galois group over $K$: the action on each original class or Kummer module is an automorphism, and conjugacy over $B$ is trivial. Chebotarev therefore gives natural and Dirichlet density equal to the fraction of $G$ after conditioning on splitting in $B$ (absolute density is this fraction divided by $[B:K]$). Independence between the two curves established in §3 makes the two factors multiply. This proves (1).

If $\lambda>0,n>0$, the two bad events are $c\in T[p^{\lambda-1}]$ and $z\in D[p^{n-1}]$, with probabilities $P^{-m}$ and $P^{-1}$. The first subgroup contains $pT$, so $f(T[p^{\lambda-1}])$ contains $pJ$. Therefore $i(\lambda-1)$ is 0 or 1, with 0 if $J=0$. By (1) the probability of both bad events is $P^{-m-1+i(\lambda-1)}$. Inclusion-exclusion gives (2). Thus the maximal-order event has at least the independent product probability, with equality if $i(\lambda-1)=0$; if $i(\lambda-1)=1$, its probability is exactly $1-P^{-1}$. This possible dependence increases rather than decreases the chance of simultaneous maximal order. The zero-module cases are immediate from the marginals. This establishes (3).

## 5. Return to the original derivative chain

For each curve, the previous invariant-factor proof (70f58785, §§2–3, valid in its single-curve part for the inert coefficient ring) proves at any prefix
$$t_d\le M/p^{\mathrm{length}_R T_d},$$
with equality at the empty prefix by R159. The argument is the exact local divisor relation of Rubin, Proposition 8.10 and proof of Theorem 9.5: if the next auxiliary prime detects the full preceding order and its projected class in $T_d$ has order $s$, the new derivative order is divisible by $t_d s$. For a prefix attaining the bound, the next upper bound is exactly $t_d s$, because the cyclic $R$-submodule generated by that class has length $v_p(s)$. Thus equality propagates. A maximal-order class in a finite module over a DVR removes a single largest invariant factor, so (3) supplies one common prime that preserves optimality on both original systems. Iterate, avoiding all old primes and finite exclusions. This yields at every $k$ the two simultaneous orders $p^{N-\sum_{j>k}\lambda_{d,j}^{(0)}}$, where the superscript $(0)$ refers to the initial $A_d$ rather than the current quotient. After $r_d$ steps the $d$-th derivative has full order $M$; it retains full order at all subsequent steps by the same argument. The canonical exponent compatibility in the registered R159 supplement reduces a full-order derivative to a nonzero residual derivative for that very support. In particular, both can be obtained with at most two auxiliary primes if both initial $r_d\le2$; the supplement relates $r_d\le2$ to zero original usual primary group, not to a modified Selmer condition.

The result supplies joint optimality at a single inert $p$ without assuming the unavailable four-domain independence. It does not estimate either $r_d$ as $p$ varies. The relative densities in (1)–(3) are conditional on a splitting field depending on $p,M,\mathfrak n$; they cannot be interchanged with a horizontal density or with nonvanishing at the prescribed original angle mark. Neither original target is thereby completed.

## Sources and scope of checking

- Karl Rubin, *Elliptic Curves with Complex Multiplication and the Conjecture of Birch and Swinnerton-Dyer*, Cetraro lectures, Lemmas 9.2–9.3, Proposition 9.4, Theorem 9.5 and Proposition 8.10. [Author PDF](https://swc-math.github.io/aws/1999/99RubinCM.pdf). Reread printed pp. 44–46, including original page screenshots.
- R159 main and canonical two-prime supplement (328d32269d169f533deff37791fa0137f76c5699, 6ecf3e53e314f33d732ec703b9cc576866479d5b) read in full; their registered unit-index and usual comparison are reused, not independently reproved.
- 70f5878561ebc94f4eda9d7071357d1f6afc2730, entire previous proof read. The previous split result is not contradicted: at split primes the cyclotomic tame character varies independently, so the four fields there have different blocks. The present inert formula is a genuinely different dependence structure.
