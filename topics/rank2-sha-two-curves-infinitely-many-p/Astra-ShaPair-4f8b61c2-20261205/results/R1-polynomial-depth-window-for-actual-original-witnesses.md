# R1 — A polynomial auxiliary-prime window for simultaneous actual original witnesses

**Status: proved intermediate result.** This is a uniformity theorem in the auxiliary depth, not in the number or size of the study primes. It does not prove the infinitude of successful study primes.

Retain the actual full absolute cycle $C_q$ of #52 R39, on good inert auxiliary primes $q$, and put $h_q=\operatorname{ord}C_q$, $n_q=(q-1)/2$. In particular $h_q\mid n_q$. All comparisons are with the original curves over $\mathbf Q$ and the usual Kummer conditions.

Fix a finite nonempty set $\mathcal P$ of distinct odd study primes in the range of the registered original comparisons #84 R3/R7. Write $k_p$ for the number of the two original curves with zero usual $p$-primary Sha. For $\mathbf j=(j_p)_{p\in\mathcal P}$, $j_p\ge1$, put
$$D_{\mathbf j}=\prod_{p\in\mathcal P}p^{j_p}.$$

**Theorem A (uniform unit counts).** For each $\epsilon>0$ there are $\delta>0$ and $X_0$, depending on the fixed set and its fixed cochain fields, such that for $X\ge X_0$ and every $\mathbf j$ with $D_{\mathbf j}\le X^\delta$,
$$
\#\{q\le X:\ q\equiv3\bmod4,\ v_p(n_q)=v_p(h_q)=j_p\ \forall p\in\mathcal P\}
=\frac{\operatorname{Li}(X)}{2D_{\mathbf j}}
 \prod_{p\in\mathcal P}(1-p^{-k_p})(1+O(\epsilon)).
\tag{1}
$$
Here and below omit the fixed finite bad and ramified auxiliary primes. If one $k_p=0$, the counted event is empty by R7. The implicit constant can be taken absolute after choosing $\delta,X_0$; equivalently the relative error can be made at most $\epsilon$. For $D_{\mathbf j}\le X^{o(1)}$ it tends uniformly to zero. In particular the window is polynomial, not just polylogarithmic in $X$.

**Theorem B (nonunit ordinary witnesses).** More generally, for each $p\in\mathcal P$ choose one original curve with finite usual primary group, write $A_p=v_p\#\Sha(E_d/\mathbf Q)[p^\infty]$, and assume that if $p$ is supersingular then $A_p=0$. No hypothesis is imposed on the other curve's usual primary group. There are constants $c,\delta>0$, $X_0$, and fixed depth floors $J_p>A_p$ such that whenever $X\ge X_0$, $j_p\ge J_p$, and $D_{\mathbf j}\le X^\delta$,
$$
\#\{q\le X:\ q\equiv3\bmod4,\ v_p(n_q)=j_p,\ 
                  v_p(h_q)\ge j_p-A_p\ \forall p\in\mathcal P\}
\ \ge\ c\,\frac{X}{D_{\mathbf j}\log X}.
\tag{2}
$$
These are actual simultaneous full-depth witnesses, not characterwise central nonvanishing. As a consequence,
$$
 \sum_{\substack{q\le X\\q\equiv3\bmod4}} h_q
       \gg_{\mathcal P,\,E_{137},\,E_{219}} X(\log X)^{|\mathcal P|-1}.
\tag{3}
$$
The constants depend on the fixed fields and primes and are not estimated uniformly as the study primes increase. A finite set of successful primes already permits (3), so it is not the fractional-moment lower bound demanded by #84 R6.

## 1. Fix the arithmetic field before the auxiliary depths

Use [#84 R7](../../Astra-ShaPair-93e06dda-20261205/results/R7-distribution-of-original-unit-classes-on-all-inert-auxiliaries.md), commit 50dcca87a9d25a55c9504adce77129b106d8fbcb. For each fixed $p$ it chooses actual residual cocycles $x_{d,i}$ and cup primitives $b_{d,ij}$ from the two usual Selmer groups, their fixed finite Galois quotient fields, the two division fields, and the $p$th roots of the finitely many old primes in the cochain support. Include all these fields, $\mathbf Q(i)$, and each $\mathbf Q(\mu_p)$ in a single fixed finite Galois field $F/\mathbf Q$.

R7's equation (2) identifies the true obstruction matrix, after making $x(g)=0$ by conjugation, with the Frobenius reading of the fixed cochains plus a function of the old unramified character values. Those old values are read from the fixed old-prime $p$th-root fields. The simultaneous coordinate surjectivity in #84 R4 allows this conjugation for all $p$; the rank tests are invariant under the conjugacy and generator choices. In particular the property "at least one color has a unit original quadratic coefficient mod $p$" on good inert $q\equiv1\bmod p$ is a union of conjugacy classes in $\operatorname{Gal}(F/\mathbf Q)$, with no extra field required for the larger depth $j_p$. Indeed R7 proves the equivalence with $t_{d,p}=2$ and the nondegenerate obstruction form for the *actual* degree-$p$ trace kernel, including the original usual local conditions and the period-normalized comparison. A unit of that coefficient is exactly $p\nmid\gcd(n_q,c_{+,q},c_{-,q})$, hence gives $v_p(h_q)=j_p$ at depth $j_p$.

For Theorem A only adjoin the new cyclotomic field:
$$
m_{\mathbf j}=\prod_{p\in\mathcal P}p^{j_p+1},\qquad
L_{\mathbf j}=F\,\mathbf Q(\mu_{m_{\mathbf j}}).
$$
The exact depth and unit conditions are thus a conjugacy-invariant subset of $G_{\mathbf j}=\operatorname{Gal}(L_{\mathbf j}/\mathbf Q)$. By R7, conditional on all the exact depths and inertness, the unit events are independent, of probability $1-p^{-k_p}$. The congruences for the depths have respective unconditional prime densities $p^{-j_p}$ (the difference between $1/\varphi(p^{j_p})$ and $1/\varphi(p^{j_p+1})$), and $q\equiv3\bmod4$ independently has density $1/2$. Thus the precise proportion of the conjugacy subset of $G_{\mathbf j}$ is
$$
 \frac{1}{2D_{\mathbf j}}\prod_{p\in\mathcal P}(1-p^{-k_p}).
\tag{4}
$$
This is a finite-group proportion, obtained for each depth separately by R7 and Chebotarev. The new step is a quantitative estimate uniform in the depths, which does not follow by taking a limit in the fixed-depth density formula.

## 2. A fixed-degree abelian subgroup for the moving fields

Fix any conjugacy class $C\subset G_{\mathbf j}$ and $g\in C$. Let $g_0=g|_F$ and let $H$ be the inverse image in $G_{\mathbf j}$ of $\langle g_0\rangle$. The kernel $Z=\operatorname{Gal}(L_{\mathbf j}/F)$ is central: under the embedding of $G_{\mathbf j}$ in $\operatorname{Gal}(F/\mathbf Q)\times\operatorname{Gal}(\mathbf Q(\mu_{m_{\mathbf j}})/\mathbf Q)$ it has first component 1 and the second factor is abelian. Hence $H$ is abelian (every element is a power of a lift of $g_0$ times a central element). Its fixed field is exactly $K=F^{\langle g_0\rangle}$. All such $K$ belong to a *fixed finite list*, so their degrees, discriminants and all relative fixed-field data of $F/K$ are bounded independently of the depths.

A character of $H$ extends to the finite abelian product
$$
 \langle g_0\rangle\times\operatorname{Gal}(\mathbf Q(\mu_{m_{\mathbf j}})/\mathbf Q)
$$
in which $H$ embeds: this is the surjectivity of restriction on character groups of finite abelian groups (or extend cyclic generators successively using roots in $\mathbf C^\times$). By class field theory the resulting Hecke character of $K$ is the product of a character of the fixed cyclic extension $F/K$ and a Dirichlet character of conductor dividing $m_{\mathbf j}$ pulled back along the norm from $K$. The norm of its finite conductor is at most $B_0m_{\mathbf j}^{[K:\mathbf Q]}$ for a fixed $B_0$. In fact local units congruent to 1 modulo $m_{\mathbf j}\mathcal O_K$ have local norm congruent to 1 modulo the rational modulus, by the determinant formula for the norm; the finite conductor of a product divides the lcm of the two finite conductors. Infinite places do not enter the conductor norm. Consequently for the maximum conductor $\mathcal Q(L_{\mathbf j}/K)$ used in Thorner–Zaman,
$$
 D_K\mathcal Q(L_{\mathbf j}/K)[K:\mathbf Q]^{[K:\mathbf Q]}
           \le B D_{\mathbf j}^{B}
\tag{5}
$$
with a fixed $B$, enlarged to cover the fixed product $\prod p$ in $m_{\mathbf j}$.

There is also no moving exceptional real character. Since $F$ contains each $\mu_p$, the group $Z$ injects into $\prod_p\operatorname{Gal}(\mathbf Q(\mu_{p^{j_p+1}})/\mathbf Q(\mu_p))$, an odd-order group. Every real character of $H$ therefore kills $Z$ and is the pullback of one of the finitely many fixed real characters of $F/K$. Their Hecke $L$-functions, including the trivial character's zeta function, have a fixed zero-free real neighborhood immediately to the left of 1. This follows from nonvanishing at 1 for nontrivial real Hecke characters and the simple pole for the trivial character. Thus any exceptional real zero occurring in the theorem below has $\beta_1\le1-\eta_F$ with $\eta_F>0$ fixed. No ineffective uniform Siegel bound in a moving field is being assumed.

## 3. Apply the published quantitative Chebotarev theorem

Use Jesse Thorner and Asif Zaman, *A unified and improved Chebotarev density theorem*, Algebra & Number Theory 13 (2019), 1039–1068, **Theorem 1.4, p.1042**, [published PDF](https://msp.org/ant/2019/13-5/ant-v13-n5-p02-p.pdf). For an abelian subgroup $H$ meeting a conjugacy class $C$, that theorem counts primes in $C$ for $X\ge (D_K\mathcal Q n_K^{n_K})^{c_2}$, $K=L^H$, $n_K=[K:\mathbf Q]$. Its main term is
$$
 \frac{|C|}{|G_{\mathbf j}|}
   \big(\operatorname{Li}(X)-\theta_1\operatorname{Li}(X^{\beta_1})\big)
$$
(with the second term omitted if the exceptional zero does not exist), and its relative error is
$$
 O\left(\exp\left(-\frac{c_3\log X}
                              {\log(D_K\mathcal Q n_K^{n_K})}\right)
       +\exp\left(-\sqrt{\frac{c_3\log X}{n_K}}\right)\right).
$$
The constants are absolute and effective. The theorem does not require Artin holomorphy or GRH. The subgroup in Section 2 contains $g$ and meets $C$, so it meets the stated hypothesis; it need not be the largest abelian subgroup.

By (5), for sufficiently small $\delta>0$ and sufficiently large $X$, $D_{\mathbf j}\le X^\delta$ ensures the required range. For each specified relative error target $\epsilon$ we decrease $\delta$ so that the first exponential has arbitrarily small bound, and then increase $X_0$ for the second exponential. The exceptional term divided by $\operatorname{Li}(X)$ tends to zero uniformly by the fixed $\eta_F$. These choices do not depend on $C$ or $\mathbf j$. If $\log D_{\mathbf j}/\log X\to0$ the same error tends to zero without a fixed $\epsilon$ loss. The fields $K$ and the finite list of characters in Section 2 are actual fixed fields, though they may have very large degree; no numerical exponent $\delta$ is asserted.

We obtain, uniformly for every conjugacy class of $G_{\mathbf j}$,
$$
 \pi_C(X)=\frac{|C|}{|G_{\mathbf j}|}\operatorname{Li}(X)(1+O(\epsilon)).
\tag{6}
$$
This is a *relative* class-by-class bound, so summing even a growing number of classes does not increase the relative error. All ramified primes belong to a fixed set (those of $F$ and the fixed study primes); the other omitted bad primes form a fixed set as well. Any finite omission contributes $O(1)$, negligible relative to $\operatorname{Li}(X)/D_{\mathbf j}$ when $\delta<1$. Summing (6) over the classes from Section 1 and using (4) proves (1).

## 4. Extend the window to ordinary finite nonzero primary groups

For Theorem B, choose the fixed first-layer cochain fields of [#84 R3](../../Astra-ShaPair-93e06dda-20261205/results/R3-optimal-original-augmentation-coefficients-at-a-fixed-ordinary-prime.md), commit 1d2aa2b0d2324696435e88ba30b736c9bfba6865. In its Sections 1–4, the usual auxiliary Selmer complex is valid at an arbitrary depth even if the old primes do **not** split completely in the higher layers: only the degree-$p$ quotient must split at the old cochain places in Section 3. Its determinant's free-zero Smith block is a unit modulo $p$ whenever the prescribed first-order obstruction forms have the indicated common-complement radicals. The resulting original $I^2/I^3$ coefficient at depth $j_p$ has valuation exactly $A_p$ for a color with usual corank 2 and $j_p>A_p$. Alternatively the nondegenerate full forms of #84 R5 Section 3 also make the free block invertible. All the needed first-order data are in the fixed fields of Section 1 plus the fixed $p$th roots of the old places. For a supersingular color with $A_p=0$ use R7's unit criterion instead; do not use the upstairs supersingular determinant at nonsplit higher old places.

We give the simultaneous compatibility with the increasing cyclotomic moduli explicitly. Enlarge $F$ once by the finitely many fields just used. Let $U_\infty=\bigcup_{\mathbf j}\mathbf Q(\mu_{m_{\mathbf j}})$. The intersection $F\cap U_\infty$ is finite and is contained in one $\mathbf Q(\mu_{m_{\mathbf J}})$, since $F$ is finite and the directed union contains all of a finite generating set. For all $\mathbf j$ with sufficiently large coordinate floors $J_p$, the intersection has stabilized to this fixed field and every residue of exact depth $j_p$ acts trivially on it.

Now apply the simultaneous actual Frobenius prescription of #84 R4 and R5 at one sufficiently deep tuple. Their construction, with all old places split in the higher auxiliary extensions, in particular supplies a Frobenius element in $F$ satisfying the **first-layer** conditions for every chosen color. At ordinary $p$ these are the fixed full-form/free-block requirements of R5 Section 3 (or the common-complement requirements of R3 Section 3); at supersingular zero-primary $p$ they include a nondegenerate $t=2$ obstruction. This chosen element $g_*$ acts nontrivially on $\mathbf Q(i)$ and fixes $F\cap U_\infty$ because of the exact depths at which it was chosen. Call its conjugacy class in $\operatorname{Gal}(F/\mathbf Q)$ $C_*$.

For every further tuple $\mathbf j$ with all $j_p\ge J_p$, every cyclotomic residue $a$ of those exact depths extends together with every element of $C_*$ to $L_{\mathbf j}$: the only compatibility condition in the fiber product of the two finite Galois groups is equality on their intersection, on which both are the identity. Hence the density of this explicit subset is
$$
 \frac{|C_*|}{[F:\mathbf Q]}\frac{[F\cap U_\infty:\mathbf Q]}{D_{\mathbf j}}.
$$
Indeed the Galois group's order is $[F:\mathbf Q]\varphi(m_{\mathbf j})/[F\cap U_\infty:\mathbf Q]$ and the number of exact-depth residues is $\prod_p(p-1)$. For primes in the subset, the original coefficient on the chosen ordinary color has valuation $A_p$ by the first-layer version of R3; the chosen supersingular color gives a unit by R7. The integral comparison to the $d$-sign coordinate of the original $C_q$ is by fixed units as in #84 R5 Section 6. Therefore $p^{j_p-A_p}\mid h_q$ simultaneously for every $p$; the other color can only increase $v_p(h_q)$. Applying (6) gives (2). No moving higher Kummer radical field was needed; using the full-depth Kummer fields in place of $F$ would not justify (5).

For (3), restrict each $j_p$ to $J_p\le j_p\le\lfloor\delta\log X/(r\log p)\rfloor$, $r=|\mathcal P|$. There are $\gg_{\mathcal P,\delta}(\log X)^r$ different tuples for large $X$. The sets of primes in (2) are disjoint for different exact-depth tuples, and every prime counted in one has $h_q\ge D_{\mathbf j}/\prod_p p^{A_p}$. Each tuple therefore contributes $\gg X/\log X$ to the sum with a fixed positive constant. Summing proves (3).

## 5. Scope and remaining issue

The estimate is genuinely uniform in a polynomial window of the *depth product* at a fixed finite set of study primes. For example, a single fixed admissible zero-primary study prime gives $\gg X/(p^j\log X)$ actual full-order witnesses simultaneously for all $p^j\le X^\delta$, and the first moment grows at least on the scale $X$. This does not follow from separate qualitative densities with a potentially arbitrarily slow depth cutoff.

The fixed-prime seeds computed in [Astra-ShaPair-85a4227b R1](../../Astra-ShaPair-85a4227b-20261205/results/R1-exact-large-study-prime-original-cycles.md), commit 90eef189f9415ef7c09c370bbee6f85feec8a6ea, are an available finite supply of actual zeros; their period checks must be retained if applying the generic admissible-prime theorem at any explicitly specified $p$. We have not independently rerun those computations or sharpened the fixed exceptional set in R7 here.

Nothing in the above produces new successful study primes. For fixed $\mathcal P$, the factor $D_{\mathbf j}^{\alpha-1}$ in the analogous contribution for $0<\alpha<1$ is summable over all depth tuples. In particular (3) is consistent with the exact finite-support obstruction in #86 R2 and #84 R6. To finish the original problem one still needs a cross-study-prime nonvanishing input, or a genuinely divergent normalized fractional moment of the actual $h_q$. The polynomial depth window here cannot be extrapolated to a varying $\mathcal P$ without new estimates of the arithmetic fields and of the actual nonzero-prime supply.

**Sources:** #84 R3, R4, R5, R7 (all public registered results, their usual local conditions are unchanged); Thorner–Zaman Theorem 1.4 (published theorem, no conjectural input). No use is made of the specified RH/GRH Lean results. No private material is copied into this proof.
