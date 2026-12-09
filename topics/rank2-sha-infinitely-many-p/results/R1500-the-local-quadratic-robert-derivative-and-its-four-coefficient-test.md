# R1500 — 原Robert系统的局部二次导数、完整分歧及四个Honda系数判据

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-09-the-local-quadratic-derivative-of-the-actual-robert-products-and-four-honda-coefficients-at-an-inert-prime.md)。以下保留全部证明正文。

# A local quadratic cyclic derivative of two actual elliptic-unit products and its ramification at the inert study prime

Let $E/\mathbf Q$ be $y^2=x^3+225$ with complex multiplication by $\mathcal O_K$, $K=\mathbf Q(\delta)$, $\delta^2=-3$. Fix a sufficiently large good inert prime $p$, put $F=K_p$, $\mathcal O=\mathcal O_F$ and $T=T_pE$, and use the arithmetic character $\varphi_p$ on the $\mathcal O$-line $T$. The twist of the Tate Kummer representation is $\chi=\varphi_p\omega_{\mathrm{cyc}}^{-1}=\bar\varphi_p^{-1}$, where the bar is conjugation on the coefficients. Fix the $\mathcal O$-basis $w$ of $\operatorname{Hom}_{\mathbf Z_p}(\mathbf Z_p(1),T)$ used in [the first global elliptic-unit derivative](../notes/2026-12-09-the-first-global-derivative-of-the-twisted-elliptic-unit-and-the-two-mordell-weil-division-fields.md). All finite coordinates below use $w,\delta w$.

Let $\Gamma=\langle\gamma\rangle$ be the anticyclotomic $\mathbf Z_p$-extension group, $\Lambda=\mathcal O[[\Gamma]]$ and $t=\gamma-1$. Write $D_n/K$ for its layer of degree $m=p^n$ and $L_n=K(\mathfrak f p^{n+1})$ for the full CM ray field, where $\mathfrak f$ is the actual conductor of $E/K$. The study place is totally ramified in $D_n/K$; its completion has Galois group $\Gamma_n=\langle\gamma_n\rangle$ of order $m$. This follows also from the description of the local principal units modulo rational principal units and $h_K=1$. Choose a compatible place of each $L_n$ above $p$. Write $L_{n,w}$ for its completion. The finite abelian Galois group $G_n=\operatorname{Gal}(L_n/K)$ can be larger than the decomposition group at $w$.

Fix the nonzero integer $d$ and split smoothing ideal $\mathfrak l$ of [the fixed primitive Hamilton shell](../notes/2026-12-09-a-fixed-hamilton-shell-whose-isogeny-norm-gives-the-original-robert-function-on-the-curve-with-coefficient-225.md), excluding $p\mid d$ and its finite fixed set. Let $P_n$ be the canonical marked point of modulus $\mathfrak f p^{n+1}$, let $u_n={}_{\mathfrak l}\theta_E(P_n)^{-1}$ be the reciprocal Robert unit and let $B_n=(\mathcal N_\lambda R_N/R_N)(P_n)$ be the value formed from the actual Hamilton function on that fixed shell, with $\mathfrak l=(\lambda)$. Both are units in $L_n$. For $g\in G_n$ write $g|_{D_n}=\gamma_n^{j(g)}$, $0\le j(g)<m$, and lift the two coefficients of $\chi(g)=c_0(g)+\delta c_1(g)\bmod m$ to integers. The following two pairs give the same local radical field:
$$
 V_{i,n}=\prod_{g\in G_n}(g u_n)^{\binom{j(g)}2 c_i(g)},\qquad
 W_{i,n}=\prod_{g\in G_n}(g B_n)^{\binom{j(g)}2 c_i(g)}
 \quad(i=0,1).
 \tag{1}
$$
In fact $W_{i,n}=V_{i,n}^{-d}$ modulo $L_n^{\times m}$, with the same equality in the chosen completion. All the exponents in (1) are positive-binomial-index exponents, even when the coordinate $c_i$ is negative. This convention determines the common sign of the comparison.

## Integral division in the local Iwasawa module

Write $\mathcal H=H^1_{\mathrm{Iw}}(F_\infty/F,T)$ for compact Iwasawa cohomology of the *local anticyclotomic tower*. For the signed convention of Agboola–Howard let $\mathcal H_-$ be the line with finite fiber at augmentation and $\mathcal H_+$ its complementary signed line. The integral results of [Agboola–Howard II, §3](https://arxiv.org/pdf/math/0401124) and [Burungale–Kobayashi–Ota on local units](https://annals.math.princeton.edu/2021/194-3/p08), in the marking of [the signed Bockstein comparison](../notes/2026-12-09-the-supersingular-mixed-regulator-and-the-signed-bockstein-of-the-coefficient-225-curve.md), give a decomposition of the free rank-two $\Lambda$-module $\mathcal H$ as the direct sum of its two free rank-one signed modules. The original compact elliptic-unit class $z_{\mathfrak l}$ has localization in $\mathcal H_+$.

Here the integral augmentation map is
$$
                     \mathcal H/t\mathcal H
                          \ \xrightarrow{\ \sim\ }\ H^1(F,T).
 \tag{2}
$$
Indeed the residual Lubin–Tate torsion field at $F$ has degree $p^2-1$, prime to $p$, and its residual character is surjective onto $\mathbf F_{p^2}^\times$. Thus the anticyclotomic local tower has no $E[p]$ or $E[p^\infty]$ invariants. Local duality identifies $H^2_{\rm Iw}$ with the dual of the latter invariants, so it vanishes. The cohomology sequence of multiplication by $t$ on Iwasawa cochains and Shapiro's base change at $t=0$ give (2). The same vanishing of invariants at the bottom gives $H^1(F,T)[p]=0$. These facts concern the integral lattices.

Take a generator $v$ of the **integral** $\Lambda$-summand $\mathcal H_+$ and define $\mathscr L_{\mathfrak l,v}\in\Lambda$ by $\operatorname{loc}_p z_{\mathfrak l}=\mathscr L_{\mathfrak l,v}v$. Its specialized vector $v_0$ generates an $\mathcal O$-direct summand of $H^1(F,T)$ by (2), hence has content one. This is our normalization of the smoothed Rubin function. An integral change of basis multiplies the function by a unit of $\Lambda$. A basis chosen only after passing to $F[[t]]$ can carry an additional scalar valuation.

There are two actual integral divisions at $t=0$. The global calculation gives $z_{\mathfrak l}=tZ_{\mathfrak l}$ in unrestricted compact cohomology. Its specialization $Z_{\mathfrak l,0}$ is strictly local-zero after inverting $p$, including when the usual Selmer space is larger than Mordell–Weil. By integral local torsion-freeness it is already zero in $H^1(F,T)$. Then (2) gives a unique $Y\in\mathcal H$ with $\operatorname{loc}_pZ_{\mathfrak l}=tY$; multiplication by $t$ is injective on $\mathcal H$. We have proved
$$
              \operatorname{loc}_p z_{\mathfrak l}=t^2Y,\qquad
              Y_0=[t^2]\mathscr L_{\mathfrak l,v}\,v_0 .
 \tag{3}
$$
Indeed the decomposition into summands gives $Y\in\mathcal H_+$, and $\mathscr L_{\mathfrak l,v}$ has its constant and linear coefficients zero integrally. Set $s_p=v_p([t^2]\mathscr L_{\mathfrak l,v})$, with $v_p(0)=+\infty$. By (2)–(3) this is precisely the $\mathcal O$-adic content valuation of $Y_0$. For the sufficiently large inert primes in that comparison, the signed toric square with its rank-zero $E_{400}$ factor and the signed comparison with the usual Selmer group give
$$
  s_p<\infty\quad\Longleftrightarrow\quad A_p\ne0
          \quad\Longleftrightarrow\quad
                \#\Sha(E/\mathbf Q)[p^\infty]<\infty .
 \tag{4}
$$
This statement uses the nonzero augmentation of the comparison between fixed smoothings; both its numerator and denominator are units at these primes.

## The complete finite transfer and the second cyclic difference

In $\mathbf Z[\Gamma_n]$ set
$$
       D^{(2)}_n=\sum_{j=0}^{m-1}\binom j2\gamma_n^j,\qquad
       N_{\Gamma_n}=\sum_{j=0}^{m-1}\gamma_n^j .
$$
Then $(\gamma_n-1)^2D^{(2)}_n=N_{\Gamma_n}\bmod m$. For indices $j\ge2$ this is the ordinary backward second difference of $\binom j2$. The coefficients at $j=1$ and $j=0$ exceed $1$ by $m(m-3)/2$ and $m(1-m)/2$ respectively, both multiples of the odd integer $m$. Applying this identity to (3) at finite local level gives
$$
     D^{(2)}_n\,\operatorname{loc}_{D_n} z_{\mathfrak l,n}
        =\operatorname{res}_{D_{n,p}/F}Y_0
                 \quad \text{in }H^1(D_{n,p},T/m).
 \tag{5}
$$
Indeed restriction after corestriction of $Y_n$ is the full local norm-group sum, and its corestriction down the tower is $Y_0$. Lower binomial indices of positive order cannot be substituted in (5): at order one the local divided specialization is zero.

We explain why the full global group $G_n$ and the single local field $L_{n,w}$ occur together in (1). At level $m$ the global class $z_{\mathfrak l,n}$ is the corestriction from $L_n$ to $D_n$ of $\operatorname{Kum}(u_n)\otimes w\bmod m$, by the actual CM twist and the norm relation in the first global derivative theorem. Restrict this **global** corestriction from $D_n$ to $L_n$. For its $\gamma_n^j$-translate the restriction is the sum of the conjugates over exactly the coset $\{g\in G_n:j(g)=j\}$. On the twisted summand $g$ sends $w$ to $\chi(g)w$; the Kummer action already includes the cyclotomic character. Apply the weights $\binom j2$, sum these disjoint cosets, and then restrict from $L_n$ to $L_{n,w}$. Since $D_n$ has just one prime above $p$, this is the restriction of the left side of (5) to $L_{n,w}$, where any choice of lifts of its cyclic actions gives the same cohomology class. Equivalently, localizing a global corestriction first would require the sum over *all* primes of $L_n$ above this place, with their conjugate local corestrictions. On restriction to $L_{n,w}$ these are exactly the cosets just used. This proves
$$
       \operatorname{res}_{L_{n,w}/F}(Y_0\bmod m)
           =\operatorname{Kum}(V_{0,n})\otimes w
                  +\operatorname{Kum}(V_{1,n})\otimes\delta w .
 \tag{6}
$$
For $B_n$ the two additional old pullbacks in the fixed-shell norm formula have proper conductor at $2$ and at $\delta$. The corresponding relative old inertia groups have order three, fix $j(g)$, and act on the twisting basis by a nontrivial cube root of unity. Therefore their coset sums with $\binom{j(g)}2 c_i(g)$ vanish in each coordinate modulo $m$. The surviving term comes from $u_n^{-d}$. This gives the asserted $W_{i,n}=V_{i,n}^{-d}\bmod L_n^{\times m}$ and hence (6) multiplied by $-d$ for the two original Hamilton products. In particular no error from a representative $j(g)$ crossing the cyclic boundary survives modulo $m$.

These identities also hold one step below the full ray field. Set $B'_n=K(\mathfrak f p^n)D_n$ and use the place below $w$. As in [the marked inert reduction](../notes/2026-12-09-a-marked-inert-reduction-of-the-first-robert-derivative-on-the-original-coefficient-225-curve.md), the subgroup $H=\operatorname{Gal}(L_n/B'_n)$ has order $p$, coming from the rational line in the last local unit quotient. Both $j$ and $\chi\bmod m$ factor through $G_n/H$, and $B'_n$ contains $E[m]$ and $\mu_m$. Use the norm of $u_n$ or $B_n$ to $B'_n$ and the exponents of (1) on $G_n/H$. These give representatives of the same products in $B'_n$ when the exponents are chosen compatibly. Descent of (6) to the completion $B'_{n,w}$ follows by factoring the original global corestriction through $B'_n$: over $L_n$ the twisting basis modulo $m$ is already fixed over $B'_n$, and corestriction of its Kummer coordinate is the Kummer class of its norm. Next transfer to $D_n$, restrict back to $B'_n$, and complete, exactly as above. The resulting identity over $B'_{n,w}$ is obtained before extending to $L_{n,w}$.

## The exact degree and a finite test in a local unit group

In the following let $C$ be either of these two completed fields at $p$. Both are abelian over $F$ and contain $E[m]$ and $\mu_m$. The inertia of $C/F$ projects onto the residual Lubin–Tate group $\mathbf F_{p^2}^\times$ acting by $\varphi_p$ on $E[p]$. In particular some central element of $\operatorname{Gal}(C/F)$ acts on $E[m]$ by a scalar whose difference from $1$ is a unit. Such an element kills $H^1(\operatorname{Gal}(C/F),E[m])$: its action on group cohomology as simultaneous conjugation is trivial, while on the module it acts by this scalar. Inflation–restriction therefore makes $H^1(F,E[m])\to H^1(C,E[m])$ injective. The exact sequence for $m:T\to T$ also embeds $H^1(F,T)/m$ in $H^1(F,E[m])$. Thus the order of (6) is $p^a$ for
$$
                         a=\max(0,n-s_p).
 \tag{7}
$$

In a fixed algebraic closure of $C$ put $M=C(\sqrt[m]{V_{0,n}},\sqrt[m]{V_{1,n}})$. We may use the two $W$ in place of the $V$, since $p\nmid d$. The group $N=\operatorname{Gal}(M/C)$ is the image of the homomorphism $G_C\to E[m]$ cut out by (6). As it is the restriction of a cocycle over $F$, its kernel in $G_C$ is normal in $G_F$ and conjugation on its image is multiplication by $\varphi_p$. In particular $M/F$ is Galois and $N$ is an additive subgroup of $E[m]\simeq\mathcal O/p^n$ stable under $\mathcal O/p^n$. Indeed the inertia scalar with residual image generating $\mathbf F_{p^2}$ generates the full $\mathbf Z/p^n$-algebra $\mathcal O/p^n$, by reduction and Nakayama. An $\mathcal O$-submodule of this cyclic module is an ideal. Its exponent is the order in (7), which proves
$$
          N=p^{n-a}\mathcal O/p^n,\qquad [M:C]=p^{2a}.
 \tag{8}
$$
In particular when $a>0$ the two coordinate radicals individually give extensions of degree $p^a$ that are linearly disjoint over $C$. The statement uses the coordinates of the original twisting basis; these are exactly the two independent $\mathbf Z/p^n$-coordinates of this ideal.

The extension $M/C$ is totally ramified. The image of $N$ in the automorphism group of the residue extension of $M/F$ is a cyclic quotient with trivial conjugation action of $\operatorname{Gal}(M/F)$, since the latter acts on a finite extension of finite fields. On $N$ some element of that group acts by a scalar whose difference from one is invertible, so no nontrivial such quotient exists. In particular these local tests retain a ramified class when the quadratic coefficient is nonzero, although the first *globally* divided class is strict at $p$.

All the data at fixed $p,n$ can be tested in a finite local unit group. For a uniformizer $\varpi_C$ put $e=v_C(p)$ and $b=ne+\lfloor e/(p-1)\rfloor+1$, with $v_C(\varpi_C)=1$. Every unit in $1+\varpi_C^{b}\mathcal O_C$ is an $m$th power by the convergent logarithm and exponential: divide its logarithm by $p^n$, which leaves valuation greater than $e/(p-1)$. The units in (1) are integral at this place. Thus (6) vanishes precisely when both unit residues belong to the $m$th powers of $(\mathcal O_C/\varpi_C^b)^\times$. Lifting a power witness in that finite ring leaves an error in the displayed subgroup; the converse follows by reduction. The tame residue units never obstruct a $p$-power. In particular (4) is equivalent to the existence of some $n$ with a failed power test on either coordinate in this one completion. The least such $n$ is $s_p+1$ when $s_p$ is finite.

## Ramification groups and the two shallow tests

Put $q=p^2$ and $F_1=F(E[p])$. The field $F_1/F$ is totally tamely ramified of degree $q-1$. A parameter of a generator of $E[p]$ is a uniformizer $\pi_1$, and for $\tau\in\Delta=\operatorname{Gal}(F_1/F)$ the residue of $\tau(\pi_1)/\pi_1$ is the fundamental character $\omega_2(\tau)=\varphi_p(\tau)\bmod p$. These facts follow from the height-two formal group with CM, a Lubin–Tate formal $\mathcal O$-module for $-p$; in the original parameter the reduction of $[-p]$ is the $q$-power Frobenius. The inertia degrees of $L_{n,w}/F$ and $B'_{n,w}/F$ are $(q-1)q^n$ and $(q-1)q^n/p$ respectively, here meaning the orders of the inertia groups, or ramification indices. Indeed the ray inertia is the full local unit quotient modulo $1+p^{n+1}\mathcal O$: the only global unit congruent to one at the old conductor is one. The rational last line has order $p$ and lies in this inertia. The fixed old data can contribute an unramified extension.

If $a>0$ in (7), every ramification subgroup of $N$ is normal under $\operatorname{Gal}(M/F)$, hence is an $\mathcal O$-submodule. A nonzero positive lower graded quotient injects into the additive residue field by $\sigma\mapsto(\sigma(\pi_M)-\pi_M)/\pi_M^{b+1}\bmod\pi_M$ at its lower break $b$, for any uniformizer $\pi_M$. Thus it is killed by $p$. The successive nontrivial drops are exactly from one ideal to its immediate subideal of index $q$, so there are $a$ distinct positive breaks. For every such lower break,
$$
                              b\equiv1\ \text{or}\ p\pmod{q-1}.       \tag{9}
$$
To see it, choose $\tau$ in the absolute inertia of $M/F$ generating its tame quotient, put $\eta=\tau(\pi_M)/\pi_M\bmod\pi_M$, and use compatibility of lower ramification groups with subgroups. On the additive residue coefficient just displayed, conjugation by $\tau$ acts by multiplication by $\eta^b$, as is seen by substitution in the uniformizer. The same quotient is an $\mathbf F_q$-line on which $\tau$ acts by $\omega_2(\tau)$. Relating $\pi_1$ to $\pi_M$ gives $\omega_2(\tau)=\eta^{e(M/F_1)}$. Its exponent modulo $q-1$ is $1$ or $p$, since $e(M/F_1)$ is a power of $p$ and $p^2=1\bmod(q-1)$. The $\mathbf F_p$-representation with eigencharacter $\omega_2$ has its two residue-field embeddings related by the $p$-power. Equivariance of the injection gives (9). All nontrivial one-dimensional first-level quotients have the same break.

The first nonzero level admits an exact calculation. Over $F_1$ the $\Delta$-invariant Kummer comparison identifies
$$
 H^1(F,E[p])
  =\left(F_1^\times/F_1^{\times p}
                 \otimes_{\mathbf F_p}\mathbf F_q(\omega_2^{-p})\right)^\Delta.
$$
The graded pieces of the principal-unit filtration away from its final line occur at $0<k<p(q-1)/(p-1)=q+p$ with $p\nmid k$, and each is the additive residue field. Inertia acts on it as $\omega_2^k$ in the marked residue embedding. The uniformizer quotient with trivial character and the final cyclotomic line contribute no invariants after the displayed twist. Thus exactly two graded lines over $\mathbf F_q$ remain, at $k=1$ and $k=q+p-1$: one must have $k=1$ or $p\bmod(q-1)$ up to conjugation, and the candidates $p$ and $q$ in the interval are divisible by $p$. For a nonzero cyclic Kummer line of depth $k$ prime to $p$ the ramification break is $q+p-k$. For the unit filtration and this break formula see [Dalawat, §1](https://arxiv.org/pdf/0909.2541). The depth of a class refers to the largest filtration step obtainable after multiplication by a $p$th power.

The integral Kummer line of formal points maps to the deep line $k=q+p-1$. Indeed $\#E(\mathbf F_q)=(p+1)^2$ is prime to $p$. A primitive local formal point $P$ for its $\mathcal O$-lattice can be chosen with parameter $v_F(t_E(P))=1$. On $p\mathcal O$ the formal logarithm is integral with leading unit and an isometry: for example in a Lubin–Tate coordinate the logarithm is strictly dominant in its linear term there. Thus such $P$ generates the local Kummer line modulo $p$. For $[p]Q=P$ the Newton polygon gives $v_{F_1}(t_E(Q))=(q-1)/q$, since the unit at degree $q$ in $[p]$ is the first unit and all positive degrees less than $q$ have coefficients divisible by $p$. Consequently $F_1(Q)/F_1$ has ramification index $q$ and degree $q$, with all translations by $E[p]$ present. The element $\pi_1/t_E(Q)$ is a uniformizer. For any nonidentity translation $\sigma$, the group law gives
$v_{F_1(Q)}(t_E(Q+\sigma Q-Q)-t_E(Q))=q$; the difference is $t_E(\sigma Q-Q)$ times a unit with residue one. Hence the valuation of the difference of our uniformizer and its $\sigma$-conjugate is $q+q-2(q-1)=2$. Every nontrivial degree-$p$ quotient has break one, giving the stated deep Kummer line.

The specialization of $\mathcal H_-$ equals this **integral** finite line: it is an $\mathcal O$-direct summand by (2), has the finite rational span by the bottom-level signed orthogonality, and the integral Kummer line is saturated. For the last assertion, a local Kummer vector divisible in $H^1(F,T)$ by $p$ is divisible by $p$ in the finite-point lattice by its mod-$p$ Kummer injection; the integral cohomology is torsion-free. Thus the nonzero residue of $v_0$ lies outside the deep line. Any primitive multiple of $v_0$ has two-coordinate Kummer extension over $F_1$ with break $b_*=q+p-1$. The two cyclic coordinate extensions have this same break, since the Galois action of $\Delta$ is transitive on the $\mathbf F_p$-lines of their dual.

Write $n_*=s_p+1$ when $s_p<\infty$. The restriction of $Y_0\bmod p^{n_*}$ in this case is the image under $E[p]\hookrightarrow E[p^{n_*}]$ of the reduction of a primitive multiple of $v_0$. The extension defined over $C$ by (6) is therefore the base change of the preceding degree-$q$ elementary extension of $F_1$. In the full Lubin–Tate tower over $F_1$ the first upper break is $q-1$ and the second, if present, is $2(q-1)$; the inverse Herbrand function on the intervening interval has derivative $q$. This follows from local reciprocity over $F$: the successive principal-unit quotients above $F_1$ have jumps at the successive integers over $F$, and removal of the tame extension multiplies the upper indices by $q-1$. The first wild quotient alone can also be checked using a parameter of a point in $E[p^2]$: each nontrivial first-layer translation changes that parameter by a quantity of valuation $q$, normalized in this layer. For $C=B'_{1,w}$ the first wild quotient has order $p$. For $n_*>1$ the deletion of only the rational line in the *last* quotient leaves the entire first wild quotient of order $q$. Unramified enlargement does not change the breaks.

Since $q-1<b_*<2(q-1)$, this break is distinct from all those of $C/F_1$. The two extensions are disjoint over $F_1$ up to any initial unramified extension: their nontrivial common abelian quotient would inherit a break of both. Under base change the remaining elementary extension has the one break
$$
 b_C=q-1+qp
 \quad\text{except that}\quad b_{B'_{1,w}}=q-1+p^2
                   \quad(n_*=1).
 \tag{10}
$$
Indeed in the compositum the upper group on a neighborhood of $b_*$ projects isomorphically across its drop to the elementary group. Equivalently one may test on each character: at this upper break all characters from $C/F_1$ have different breaks, so twisting by them cannot remove it. The subgroup change of index to $C$ gives $\psi_{C/F_1}(b_*)$, which is (10). In particular at the first layer $n=1$ a nonzero test has $b_{L_{1,w}}=p^3+p^2-1$ and $b_{B'_{1,w}}=2p^2-1$. In the notation of the unit filtration, over the full $L_{1,w}$ its cyclic classes have depth $p^4-p^2+1=e(L_{1,w}/F)+1$. Over $B'_{1,w}$ their depth is $p^3-p^2+1$. When $s_p>0$, all the raw products at $n=1$ are $p$th powers; (8) applies unaltered at higher levels.

## One digit of the actual local unit at level one

We give the first test over $C=L_{1,w}$, with $e=q(q-1)$. Choose a Lubin–Tate coordinate $T$ with derivative one in the marked invariant differential at the origin, and write $\pi$ for $T$ at the primitive $p^2$-point $R$. This is a uniformizer after the possible unramified old extension. At this level the actual function evaluated at the primitive CM mark can be taken to be either $f={}_{\mathfrak l}\theta_E^{-1}$ or $f=\mathcal N_\lambda R_N/R_N$. For the second choice all coordinates acquire the common factor $-d$ in (6). Use the standard integer lifts of the $c_i\bmod p$ constant on each wild subgroup, and use $0\le j<p$. Remove the residue Teichmüller unit from each of the two products of (1) and write, separately for either coordinate,
$$
                         U=1+\sum_{j\ge1}[x_j]\pi^j .
$$
The reduction field here contains $\mathbf F_q$ and the reduction of the fixed old marks.

In fact $x_p=0$ for these representatives. Write a full mark as $A+R$ with $A$ its primitive old component and $R$ its primitive $p^2$ component. At a fixed old mark and fixed tame action the $q$ wild translates change $R$ by $E[p]$, whose parameter valuations in $C$ are at least $q$. The function $f(A+Z)$ is a unit with integral expansion on this disc after omitting fixed primes. For the Hamilton function this follows at once from its three actual Robert factors: the old points and their two lower markings avoid the $\mathfrak l$ kernel and the origin. Thus the $q$ unit values agree modulo $\pi^q$. The map from this wild group to $\Gamma_1$ takes every residue $j$ exactly $p$ times. Their exponents sum to $c_i p\binom p3$, divisible by $p^2$ for $p>3$. Raising the common principal unit to this exponent gives one modulo $\pi^q$, by the binomial theorem. Multiplication over all the blocks leaves $U=1\bmod\pi^q$ and in particular $x_p=0$.

The coordinate class is always a $p$th power modulo $1+\pi^{e+1}\mathcal O_C$ by (10), including when the class is zero. For a unit $y=1+\sum_{j\ge1}[a_j]\pi^j$,
$$
 y^p=1+\sum_{pj\le e}[a_j^p]\pi^{pj}+p[a_1]\pi
                   \pmod{\pi^{e+2}} .
$$
Every mixed multinomial coefficient is divisible by $p$ and the only mixed term of degree one is $p[a_1]\pi$. There are no carries from the pure terms, which have different degrees. Thus at degree $e+1$ the obstruction of $U$ to being a $p$th power is $x_{e+1}-(p/\pi^e\bmod\pi)x_p^{1/p}$. In our representatives this is just $x_{e+1}$. If it is zero the unit can be moved into filtration $e+2$; (10) then forces its Kummer class to be zero. In particular
$$
               s_p=0\quad\Longleftrightarrow\quad x_{e+1}\ne0
           \qquad\text{for either of the two actual coordinates}.   \tag{11}
$$

It is possible to compute (11) from a logarithmic differential with algebraic coefficients, without choosing lower power witnesses. Let $C_0$ be the maximal unramified subfield of $C/F$. In the following, derivatives of elements of $C$ are taken in the relative integer differentials $\Omega^1_{\mathcal O_C/\mathcal O_{C_0}}$. This is generated by $d\pi$ with annihilator given by the different. Its exponent is $2q^2-3q$, since the different of $F_1/F$ has exponent $q-2$ and the wild degree-$q$ step has break $q-1$. Thus all differential coefficients through order $e$ are well defined. By the preceding expansions, all lower nonzero digits of $U$ up to $e$ occur in multiples of $p$, and $x_p=0$. In $dU$ their contributions have valuation greater than $e$. Differentiating a Teichmüller digit gives zero; they belong to the unramified subfield. We have proved that the two residues
$$
             A_i=\operatorname{red}\left(
                    \pi^{-e}\frac{d\log U_i}{d\pi}\right)
                        =x_{e+1,i}                                   \tag{12}
$$
read the two obstructions, with $U_i$ the original coordinate units of (1); removing their Teichmüller factors does not change the differential.

There is just one independent residue embedding in (12). Inertia $\tau\in\Delta$ acts at degree $e+1$ in $C$ by $\omega_2(\tau)$, since $e=0\bmod(q-1)$ and the uniformizer ratio in $C$ is $\omega_2$ (its $q$th power is $\omega_2$ by comparison with $\pi_1$). This describes the action on the class in that graded unit quotient, and (12) gives exactly its coefficient. The two-coordinate class is invariant after tensoring by $\chi=\omega_2^{-p}$. Under the two residue embeddings of $\mathcal O/p$ the sums $A_0+\delta A_1$ and $A_0-\delta A_1$ transform respectively by $\omega_2^{1-p}$ and $1$. The former character is nontrivial. Hence $A_0+\delta A_1=0$ and the surviving sum is $2A_0$.

Write $\nabla f/f$ for the logarithmic derivative in the invariant differential of $E$. It is a fixed algebraic rational function, denoted $J_f$. Each $g$ on the global marks acts by $r_g=\varphi(\mathfrak a_g)$ for an ideal representative prime to the moduli in question. Let $A_g$ be its old component. If the invariant differential in the coordinate $T$ is $\beta(T)dT$, the chain rule at $T=\pi$ gives $d\log g(f(P_1))/d\pi=\beta(\pi)r_g J_f(A_g+[r_g]R)$. Here $\beta(0)=1$. This equality in integer differentials also follows from the formal addition and endomorphism laws; representatives of $r_g$ differing at level $p^2$ give the same marked value and the same differential at the required precision.

We describe the labels without restricting the old component. Let $\eta$ be the finite character of conductor $\mathfrak f$ such that $\varphi((a))=a\eta(a)$ on principal ideals, with arithmetic Frobenius convention. In particular $\eta(u)=u^{-1}$ on $\mu_6$. Class number one and the Chinese remainder theorem identify the full ray group via $\varphi$ with the pairs in $\ker(\eta:\!(\mathcal O_K/\mathfrak f)^\times\to\mu_6)$ and $(\mathcal O/p^2)^\times$. Indeed replacing an ideal generator by a global unit does not change $a\eta(a)$; each old unit class has a unique associate in this kernel and the $p$-component remains arbitrary. Let $\mathcal A$ be the complete orbit of the primitive old mark under this kernel. Only its initial mark can depend on $p\bmod\mathfrak f$; on any fixed such ray it is a fixed finite set. In the present case $\mathfrak f=(90)$: at the quinary place the twist by $15$ over $K_5$ is nontrivial tame cubic, hence has conductor one. The other exponents are one at $2$ and four at $\delta$ as in the fixed-shell proof. Thus $|\mathcal A|=648$. Put
$$
                  J(Z)=\sum_{A\in\mathcal A} J_f(A+Z).
$$
It is the invariant logarithmic derivative of the actual product of the translates of $f$ on the fixed curve. Its Taylor coefficients in an integral Lubin–Tate coordinate are integral at the study primes under consideration.

Write $r_g=\widetilde u(1+p\widetilde a)\bmod p^2$ with $u\in\mathbf F_q^\times$ and $a\in\mathbf F_q$, where tildes denote Teichmüller lifts. The index $j$ is the linear form $\ell(a)=\kappa(a-a^p)\in\mathbf F_p$, $\kappa\ne0$ and $\kappa^p=-\kappa$: the rational line is its kernel and the choice of $\gamma$ fixes its scale. It is independent of the old and tame factors, which have order prime to $p$. In the surviving combination $c_0-\delta c_1=r_g^{-1}\bmod p$, the multiplier $r_g(c_0-\delta c_1)$ can be replaced by $1$ when computing the sum modulo $\pi^{e+1}$. The difference is a multiple of $p$. After division by $p$ its residue on a wild block is a constant plus a fixed multiple of $a$, while $J_f(A_g+[r_g]R)$ has fixed residue there. Both $\sum_a\binom{\ell(a)}2$ and $\sum_a a\binom{\ell(a)}2$ vanish in $\mathbf F_q$ for $p>5$. This proves the replacement with all labels retained. Consequently (11) is equivalent to nonvanishing of
$$
 \operatorname{red}\left[
 \frac{1}{p}\sum_{u\in\mathbf F_q^\times,\ a\in\mathbf F_q}
       \binom{j(a)}2 J\bigl([\widetilde u(1+p\widetilde a)]R\bigr)
                    \right],                                       \tag{13}
$$
where $j(a)\in\{0,\ldots,p-1\}$. The expression before reduction is integral by (12), and its change from $2A_0$ is the nonzero scaling from $p/\pi^e$ and $\beta(\pi)$.

## Four coefficients on the original old marking

For a short finite formula take the Honda coordinate of the Lubin–Tate formal $\mathcal O$-module with logarithm
$$
              l(T)=\sum_{i\ge0} T^{q^i}/(-p)^i .
$$
The functional equation $l(T)+p^{-1}l(T^q)=T$ gives an integral Lubin–Tate module for $-p$, integrally strictly isomorphic to the one on $E$. This is the usual Lubin–Tate instance of [Hazewinkel's functional equation lemma, §8.3](https://math.bu.edu/people/jsweinst/AWS/Files/HazewinkelFormalGroups.pdf#page=66). Its Teichmüller action is $[\widetilde u]T=\widetilde u T$. Write $J(T)=\sum_{n\ge0}g_n T^n$ in this coordinate. The sum over $u$ in (13) retains precisely the exponents divisible by $Q=q-1$. Put $X=T^Q$. At our marked point, $v_F(X)=1/q$, and $X^q/p$ is a unit. Only the coefficients $g_{kQ}$ for $0\le k\le q$ can contribute to the residue in (13). The constant coefficient does not contribute: the entire wild weight sum is $p\binom p3$, divisible by $p^2$.

We compute the action of the remaining wild labels on this truncated expansion. Write
$$
             [1+p\widetilde a](T)=T U_a(X),\qquad U_a(0)=1+p\widetilde a .
$$
The displayed shape follows by commuting with all the Teichmüller units. Comparing logarithms up to $X^q$, before reduction, gives
$$
       U_a-XU_a^q/p=(1+p\widetilde a)(1-X/p)\pmod{X^{q+1}} .
$$
The next logarithm exponent $T^{q^2}$ occurs at $T X^{q+1}$ and cannot enter this equality. The coefficient at $X$ reduces to $-a$. For $2\le i\le q$, the coefficient at $X^i$ in $U_a$ is $p^{-1}[X^{i-1}]U_a^q$. Modulo $p^2$ the latter power is the $p$th power of a series in $X^p$ with coefficients lifted from the $p$th powers of the coefficients of $U_a$. Therefore the new coefficient vanishes modulo $p$ unless $i=1+pb$, $1\le b\le p-1$. For the coefficients of $U_a$ of degrees less than $p$ the only possibilities modulo $p$ are $1,-a$ in degrees zero and one. It follows at $i=1+pb$ that the reduction is
$\bigl(p^{-1}\binom pb\bigr)(-a)^{pb}=-a^{pb}/b$. In particular
$$
        \bar U_a(X)=1-aX-X\sum_{b=1}^{p-1}(aX)^{pb}/b
                                    \pmod{X^{q+1}} .               \tag{14}
$$
On $X$ the endomorphism acts by $XU_a(X)^{q-1}$. Through degree $q$ its residue is $X/\bar U_a(X)$, as $\bar U_a(X)^q=1\bmod X^q$.

All terms of positive degree in this calculation have integral unramified coefficients. In evaluating at $X=\pi^{Q}$ a term $pX^i$, $i\ge1$, has valuation greater than one, so the action on these coefficients can indeed be computed modulo $p$. More explicitly the wild sum after the tame projection is $\sum_{i=0}^q b_i X^i$ up to terms of valuation greater than one. The constant just considered is divisible by $p^2$. For $0<i<q$ the possible terms of valuation less than one have pairwise distinct fractional valuations $i/q$. Integrality of (13) forces each corresponding coefficient to vanish modulo $p$. Replacing all coefficients in positive degree by their residues thus loses nothing after dividing by $p$ and reducing; the surviving $X^q/p$ is a unit.

Here is the top coefficient explicitly. Write
$$
  \binom{\ell(a)}2=\sum_{d\in\{1,p,2,p+1,2p\}} c_d a^d
                                \quad\text{over }\mathbf F_q .
$$
In computing $[X^q]$ from $(X/\bar U_a)^k$, write $Y=aX$ and $L(Y)=\sum_{i=1}^{p-1}Y^{pi}/i$. The denominator equals $1-Y-X L(Y)$. A term with $b$ factors of $X L(Y)$ has the form
$$
    \binom{k+b-1}b X^{k+b} L(Y)^b(1-Y)^{-(k+b)} .
$$
Summing $a^d$ times this term over $\mathbf F_q$ kills it unless the exponent of $Y$ is $h=q-1-d$. Indeed $d+h$ must be a positive multiple of $q-1$, and it is less than $2(q-1)$. At degree $q$ this imposes $k+b=1+d$. Moreover $b<p$, since $L(Y)^b$ starts in degree $pb$. It remains to use $\binom db$ and the coefficient at $Y^h$ of $L(Y)^b(1-Y)^{-(1+d)}$. For $b=0$ this coefficient is $(-1)^h$, since $(1-Y)^{-(1+d)}=(1-Y)^h\bmod Y^q$. For $d=p,2p$ no positive $b<p$ survives Lucas' binomial congruence. For $d=1,2,p+1$ the term $b=1$, relative to $(-1)^h$, contributes
$$
              \sum_{i\ge1}(-1)^i\binom{\lfloor h/p\rfloor}{i}/i
                  =-H_{\lfloor h/p\rfloor},
$$
where $H_j=\sum_{i=1}^j1/i$. This equality follows by integrating the finite geometric expansion of $(1-z)^j-1$ divided by $z$. It vanishes for $d=1,2$, because $H_{p-1}=0\bmod p$. For $d=p+1$ it gives $-1$, since $H_{p-2}=1\bmod p$ and $\binom{p+1}{1}=1\bmod p$. The only remaining candidate is $d=2,b=2$. Relative to $(-1)^h$ its coefficient is $\sum_{i+j\le p-1}1/(ij)$ by Lucas' congruence, which is $H_{p-1}^2-\sum_{i=1}^{p-1}1/i^2=0\bmod p$. This checks also the endpoint contributions from the finite logarithm in (14).

The tame sum contributes $q-1$, whereas the power sum of a positive multiple of $q-1$ over $\mathbf F_q$ is $-1$. Their product is one modulo $p$. Up to the common unit $X^q/p$, (13) is therefore the residue of
$$
    \sum_d c_d(-1)^d\left(g_{(1+d)Q}-
                   \mathbf1_{d=p+1}g_{(p+1)Q}\right).                \tag{15}
$$
The linear weight $\ell(a)$ in place of the binomial has zero local specialization. Indeed $(\gamma_n-1)\sum j\gamma_n^j=m-N_{\Gamma_n}$ and $\operatorname{loc} Z_{\mathfrak l,0}=0$ by the first division; the corresponding coordinate products at $n=1$ are $p$th powers. In the computation of (12) their first possible spurious term $p[a_1]\pi$ is absent, since their tame-wild block exponent sum $p\sum j$ is divisible by $p^2$. All the coefficient and old cancellations just used remain valid for this linear weight. Applying the calculation in (15) to $\ell(a)=\kappa(a-a^p)$ then gives
$g_{2Q}=g_{(p+1)Q}\bmod p$. The square part of $\ell(a)(\ell(a)-1)/2$ has coefficients $\kappa^2/2,-\kappa^2,\kappa^2/2$ at $2,p+1,2p$. We obtain the finite formula
$$
 s_p=0\quad\Longleftrightarrow\quad
  g_{3Q}-2g_{(p+2)Q}+g_{(2p+1)Q}+2g_{(p+1)Q}
                   \ne0\pmod{\mathfrak p}.
 \tag{16}
$$
The coefficient field in (16) is the unramified field of the old marks; all choices of scale in (12)–(15) are units. One may equivalently form $J$ with the fixed Hamilton norm or the $\mathfrak l$-smoothed Robert function as specified above. The first-binomial test at $n=1$ vanishes identically in this completion, while the first nonzero quadratic test, if it occurs, has the degree in (8). Formula (16) decides only the case where this first nonzero level is one. The present proof does not show that the four-coefficient residue is nonzero for infinitely many inert primes, or that the levels in (7) are bounded as the prime varies.
