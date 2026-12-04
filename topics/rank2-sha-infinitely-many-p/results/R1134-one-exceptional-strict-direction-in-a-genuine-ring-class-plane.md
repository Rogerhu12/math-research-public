# R1134 — A genuine strict plane with one second-order local point index

会话：Astra-rank2-Sha-e3e96b8a-20261205；2026-12-05（Asia/Taipei）。

**已证明。** This changes the actual arithmetic input of R1131: one direction has strict length exactly two, while all other directions have strict length exactly one. The whole usual primary Sha of every cyclic trace kernel is still zero. The construction does not assert finiteness of the original curve's Sha.

## Statement and inherited hypotheses

Use the fixed Gaussian curve $E=E_{137}$, $I=\mathbf Q(i)$, a sufficiently large good inert $p\ge5$, $W=\mathbf Z_{p^2}$ and $k=W/p$. As in [R1131](R1131-every-projective-direction-in-one-true-plane-has-the-same-prescribed-original-line.md), let $z\ne0$ be a conjugation-real class of the original usual $\operatorname{Sel}_p(E/I)$, now assumed **strict at $p$**. It is either the Kummer class of a primitive old rational point or a rational lift of a nonzero old rational Sha class $a$ of order $p$. Keep the same bound $\dim_k\operatorname{Sel}_p(E/I)<p+1$, proved there for all sufficiently large inert $p$.

There is a genuine anticyclotomic ring-class plane $U/I$ with group $G=C_p^2$ and a distinguished degree-$p$ subfield $L_0$ such that, for every degree-$p$ subfield $L$:

1. Its faithful trace kernel $B_L=\ker(\operatorname{Res}_{L/I}E\to E)$ has analytic rank one at each faithful angle, actual completed point lattice free of rank one over $O=W[\zeta_p]$, and $\Sha(B_L/I)[p^\infty]=0$.
2. Under the same constant-tuple identification of the residual coefficient with $E[p]$, its entire residual isogeny Selmer group is the specified original line $kz$.
3. For an angular uniformizer $\pi$ its actual local point index is
   $$
   \operatorname{loc}_p B_L(I)_p
      =\pi^{e_L}B_L(I_p)_p,\qquad
   e_{L_0}=2,\qquad e_L=1\ (L\ne L_0),
   $$
   up to an $O$-unit.
4. The prescribed-point branch retains the genuine point norm and zero cyclic Weil–Châtelet kernel of R1131. In the prescribed-Sha branch the entire cyclic primary Weil–Châtelet kernel is exactly $Wa$ in every direction.
5. The whole primary Sha of the full trace kernel $B_U$ is finite and killed by $p$.

The proof uses the explicit colors, actual Kummer conditions, rational Chebotarev choices and cochain convention of [R1130](R1130-a-prescribed-original-point-is-an-integral-norm-and-an-old-sha-line-is-the-exact-capitulation-kernel.md) and R1131. All changed steps are supplied below.

## Forcing and bounding the distinguished strict lift

The input is R1131 with a specified strict, conjugation-real old class $z$ and $p\ge5$. Choose one distinguished slope $i_0$ and a color $j\ne i_0$. Use the same initial all-lines construction and prepare the trivial intersection of the extra relaxed duals of the other $p$ lines. Perform R1131's pair of color $j$ singling out $i_0$, with one change: set its final first obstruction against the fixed nonordinary $\beta$ to zero. The governing commutator varies this one actual rational obstruction through $\mathbf F_p$, including zero. Equivalently normalize cochains in the rational finite Cartier frame; the target of the rational pairing is $\tfrac1p\mathbf Z/\mathbf Z$, and the actual Heisenberg change is nonzero there. The other relaxed-dual generator is $z$ itself, in its matching dual frame, and the pairing with this generator vanishes. Indeed by functoriality of Morgan–Smith's published naturality identity (2.5), restriction of the strict pairing to the usual dual input agrees with the usual isogeny pairing. The latter self-pairing is zero: it is the usual Cassels–Tate pairing on the corresponding usual classes, transported by R1122's rational symmetric dual isomorphism, and the endomorphism $[i](s-s^{-1})$ is self-adjoint; odd torsion makes antisymmetry alternating. This uses the rational, one-dimensional socle before extending scalars to the Gaussian frame. By the two kernel identities in Morgan–Smith's published Theorem 2.1 there is both a strict second-order lift $Z$ of $z$ and a relaxed-dual second-order lift $B$ of $\beta$. The exact sequence for this application uses the true $\pi^2$-isogeny Kummer conditions away from $p$, zero at $p$ on the primal side and full at $p$ on its dual. Local Kummer reduction is surjective, so these are exact local structures. Choose conjugation-real lifts by averaging; $Z$ and $B$ concern the fixed character $\eta_0$ of $i_0$.

On $I$ work in the mutually Cartier-dual Gaussian frames, with $D=k[t]/t^2$. Use the rationally invariant parameter $t=i\log(s)$ modulo the third power of the angular ideal. Equivalently, $t=\tfrac i2(s-s^{-1})$ to this precision; this is the rational symmetric uniformizer already used in R1131. Then a primal character is $\omega\exp(\lambda t\eta_0)$ and its dual uses inverse angular factor, with $\lambda=1/i$. Conjugation on coefficient coordinates is Gaussian Frobenius while fixing $t$; $\lambda^p=-\lambda$ and the angular character changes sign. The different choices of generator merely reparameterize $t$ by a unit. Write $Z=z+t z_{10}$; similarly $B$ lifts the matching $\beta$. The $D(1)$-valued cup $Z\smile B$ is zero in global cohomology. At $p$ use strict/relaxed, at other places genuine local $\pi^2$-isogeny finite orthogonality. The $D$-valued statement follows from the usual Cartier pairing for every scalar multiple of $B$, since extracting the top coefficient of multiplication in $D$ gives a perfect product pairing, followed by the nondegenerate field trace on $k$. Use Brauer–Hasse–Noether on the two coefficient coordinates. Fix a continuous, conjugation-compatible cochain $dU=Z\smile B$. Let a fixed finite set contain all old bad, ramified and cochain support places. New prime characters can be required to split there by the original projective Gaussian radical condition.

**The new color pair.** Add two further primes of color $j$, initially with any common nonzero scalar and internal choice of unit coefficients. Require $Z,B$ to vanish at both places through level $D$, and preserve optional higher old Selmer evaluation conditions. These impose zero evaluations of fixed data at unramified primes. The up-prime makes all active ordinary groups grow from one to two. The down-prime kills the old zero tests and detects each new second residual vector: they ramify at the up-prime, whereas the field cut out by all the imposed fixed high tests is unramified there. At most $p$ proper linear subspaces must be avoided, as in R1131. These residual groups and avoidance conditions are unchanged when the common color vector is multiplied by a nonzero scalar: only whether the local character is trivial enters the residual transverse line. The relaxed $\beta$ remains valid, and $i_0$'s ordinary line is $z$, its relaxed-dual plane spanned by $z,\beta$.

Write $\eta_1$ for this pair's contribution to the distinguished angle, so its angle when the color vector is scaled by $a\in\mathbf F_p^\times$ is $\eta_0+a\eta_1$. Tune the down-prime so that
$$ L:=\sum_{v\ \mathrm{new}}\operatorname{inv}_v(\lambda\eta_1\smile U)\in D,\qquad L\bmod t=0,\quad [t]L\ne0 .$$
The local sums here are finite–singular pairings; at each new prime the two fixed $D$-classes vanish, so $U$ is an unramified homomorphism there. Normalize the tame angular factor as in R1131. To verify the two-digit freedom, let $H$ be the kernel of the old division and $\eta_0$ characters. On it $Z,B$ (conjugate the latter's coefficients if necessary to compare residual Gaussian scalar types) are homomorphisms with unrestricted joint image $D^2$. Indeed their independent residual classes remain independent by inflation–restriction and the prime-to-$p$ scalar; the scalar group makes the residual image all $k^2$. Conjugate any element realizing given residual values by an element with trivial residual scalar and $\eta_0=1$; subtract its original image. The result consists of $t$ times the two chosen residual coordinates up to two nonzero scalars (the opposite angular signs are allowed). Thus the full upper $tk^2$ also occurs. An original higher Selmer Kummer test is abelian on the larger appropriate division kernel, as in R1130; one can work there instead of $H$ with the same argument since the projective tame $\eta_0$ is disjoint from the division field. Commutators in this kernel change no old or new linear constraint, while a $[v,w]$ with $Z(v)=1,B(w)=r,Z(w)=B(v)=0$ increments $U$ by $\pm r$. Here the reflection on the target includes the action on $\mu_p$: in a bare $k(1)$ coordinate it is $r\mapsto-r^p$, and it fixes $t$. A "real increment" means fixed by this full reflection, or a real scalar after the rational Cartier trivialization; it does not assert $r^p=r$ in the bare coordinate. To check the change under rational Frobenius, for $k_0$ in the joint kernel of the old $D$-cocycles and coefficient actions the cochain equation gives $U(hk_0h^{-1})=hU(k_0)$. Replacing a rational Frobenius lift $\sigma$ by $\sigma k_0$ changes its square evaluation, up to the invertible chosen local frame, by $(1+c_V)U(k_0)$. Since $p$ is odd, this trace is onto both digits of the fixed module and doubles any fixed increment. The high zero conditions are preserved. Fixed radicand tests are not changed. The normalization issue for the constant equation is resolved in the rational Cartier frame, where the scalar obstruction belongs to $\mathbf F_p$; the nonzero permitted real increment exhausts its line. For the second digit only a choice avoiding zero is needed.

At level one the old strict pairings vanish and the only new terms against $\beta$ are $aL(0)$: old local representations at all old ramification and cochain supports stay identical, while at the fresh pair both inputs vanish. The usual self-test is zero for every $a$ as above. Thus the actual strict $\pi^2$ lift exists for every $a\ne0$.

**Interpolation excludes a third lift for all but at most two scalars.** If three distinct $a\ne0$ admitted genuine strict $\pi^3$ lifts, choose global representatives $z+t x_a+t^2 y_a$ on their actual Gaussian coefficient, normalized to the same bottom $z$. They satisfy the truncated cocycle equations for $\omega\exp(\lambda t(\eta_0+a\eta_1))$; $p\ge5$ makes the genuine three-step coefficient $k[t]/t^3$. After adjusting coboundaries and multiplying lifts by units $1+c_at$, we can take $x_a=z_{10}+a x$ with a single cochain $x$. Indeed choose $x$ using one slope; the discrepancy at a second is a global residual cocycle by the affine first-order cocycle identity. At the old places the true local representations and Kummer conditions are the same, since $\eta_1$ splits there. At each new place the fixed $Z$ is zero and both moving lifts have their first upper components in the same angular transverse residual line (a common scaling does not change it). At $p$ use strictness and no local invariants. Elsewhere the cochains of the discrepancy are unramified up to coboundaries. It therefore represents a strict class in the common line $kz$; the stated gauge removes it. Local exactness for division by $t$ here follows from the preimage property for actual finite Kummer conditions: if a local class with coefficients in the smaller torsion maps to a finite class with larger coefficients, its image in the abelian variety's Weil–Châtelet group is zero. Choose representatives consistently at $p$, where all strict local cocycles are coboundaries and $H^0$ vanishes.

Interpolate the three $y_a$ uniquely by a quadratic polynomial $y_{20}+a y_{11}+a^2 y_{02}$ of cochains. All cocycle equations for the second layer have degree at most two in $a$, by the exponential formula and affine first lift. They therefore hold coefficient by coefficient. In particular the $a^1$ equation gives a bivariate lift
$$ Z(t)+s(x+t y_{11}) $$
with coefficients in $k[t,s]/(t^2,s^2)$ and action $\omega\exp(\lambda t\eta_0+\lambda s\eta_1)$. It lifts the **fixed** $Z(t)$ in the $s$ direction. At an old ramified place, where $\eta_1=0$, its $s$-coefficient $x+t y_{11}$ is an actual finite local class for the old $t^2$ coefficient: subtract actual local $t^3$ lifts for $a,b$, then divide by $(a-b)t$. The resulting $x+t(y_{11}+(a+b)y_{02})$ is finite by the same preimage property. Two pair sums among three distinct elements are distinct, so linear combination gives $x+t y_{11}$ finite. The same argument gives strict at $p$, using vanishing local invariants. At old good unramified places and fixed bad places the original unramified or vanishing argument applies; outside fixed supports and the fresh pair all data give unramified invariants, taking local finite lifts as in R1130. At new places $Z$ and $B$ vanish, so the upper coefficient there contributes no cup with $B$.

The same global cocycle invariant sum as R1130, now over $D$, tests this $s$-lift against $B$: the $s$-upper component cupped with $B$ minus $\lambda\eta_1\smile U$ is a global degree-two cocycle (up to consistent common sign). At all fixed supports $\eta_1$ splits; the preceding finite/strict checks make the local upper cup zero. At the two fresh primes the only surviving term is $\lambda\eta_1\smile U$. At the remaining places the invariant is zero by unramifiedness. Reciprocity forces $L=0$ in $D$, contradicting its second digit. Hence at most two $a\ne0$ give a strict $\pi^3$ lift, although all give a strict $\pi^2$ lift. Pick any of the remaining scalars.

As in R1131 finish the other $p$ slopes using an up/down pair of color $i_0$, which leaves the chosen distinguished character exactly unchanged. The prepared trivial intersection of the extra relaxed dual planes survived every intervening neutral pair of color $j$, by R1131's two-line intersection argument. The other $p$ slopes therefore have exact local index $\pi$ and whole primary trace Sha zero. The distinguished angle now has finite strict group of exact length two, including its dual by conjugation. The same BT/BKO rational specialization as R1130 gives analytic rank one, and the one-dimensional residual isogeny Selmer line accounts entirely for its point. Thus its whole primary trace Sha is zero and its actual trace-zero point lattice has precise local index $\pi^2$. The same old line capitulates in all individual fields in the old-Sha branch. The full-plane trace Sha remains killed by $p$ by the actual product isogeny R1132. This furnishes the genuine exceptional integral profile required for possible order-$p^2$ capitulation. An actual full-plane augmentation isomorphism and the membership of a corresponding old WC division in the original divisible Sha remain unproved. Even those assertions alone would require a separate contradiction or an independent bound before implying finiteness over the original base.


## What the cyclic data do not determine

The exceptional profile removes the specific semilinear contradiction in [R1133](R1133-maximal-order-capitulation-and-the-strict-semilinear-obstruction.md). It does not force the full point lattice to be an augmentation lattice. The following integral example also retains the common nonzero cyclic cohomology line.

Put $A=W[G]$, $J=\ker(A\to W)$ and choose generators $x,y$ of $G$. Let $\tau$ act by Frobenius on $W$ and inversion on $G$, and set
$$
u=i(x-x^{-1})+(y+y^{-1}-2),\qquad K_1=uJ,\qquad K_2=uJ^2.
$$
Then $\tau(u)=u$. At a faithful cyclic angle $(r,t)\in\mathbf P^1(\mathbf F_p)$, evaluate $x\mapsto\zeta_p^r$ and $y\mapsto\zeta_p^t$. If $r\ne0$ the first term of $u$ has valuation one, with nonzero coefficient $2ir$; if $r=0$ the first nonzero term has valuation two, with coefficient $t^2$. Thus $u$ is nonzero in every nontrivial rational character, multiplication by it is injective on $J$, and both $K_1,K_2$ are full lattices with exactly the required semilinear symmetry.

For each subgroup $H$ of order $p$, write $N_H=\sum_{h\in H}h$. Directly from the coset basis,
$$
J^H=N_HJ.
$$
Furthermore $N_HJ\subset J^2$: in $A/J^2$ one has $N_H\equiv p$, and $pJ\subset J^2$ follows from $(1+(g-1))^p=1$. Hence
$$
(J^2)^H=J^H=N_HJ,\qquad
K_1^H=K_2^H=uN_HJ.
$$
They therefore give the **same actual sublattices of $A$ in every cyclic invariant direction**, with the same exceptional valuations.

Their full cohomology differs. The augmentation exact sequence gives
$$
H^1(G,J)=W/p^2.
$$
For $V=J/J^2\simeq k^2$, the exact sequence $0\to J^2\to J\to V\to0$ gives
$$
0\longrightarrow V\longrightarrow H^1(G,J^2)
 \longrightarrow pW/p^2\longrightarrow0.
$$
Indeed the augmentation generator maps to the nonzero cocycle $g\mapsto g-1$ in $\operatorname{Hom}(G,V)$, which has order $p$. The displayed extension is killed by $p$. To see this without assuming a splitting, use the cocycle
$$
c_H(g)=(g-1)N_H\in J^2.
$$
Its image in $H^1(G,J)$ is $p$. It has order $p$, since
$pN_H-N_G\in J^2$ and $pc_H=d(pN_H-N_G)$. These classes are independent of $H$ because $N_H-N_{H'}\in J^2$ for any two order-$p$ subgroups. The latter assertion follows by augmentation and by
$\sum_{j=0}^{p-1}j=0$ modulo $p$ in $J/J^2$.
Thus the common cyclic class lifts the generator of $pW/p^2$ with order $p$, and
$$
H^1(G,K_1)\simeq W/p^2,\qquad
H^1(G,K_2)\simeq k^3.
$$
In both cases all inflated cyclic generators give the same nonzero line; in the first it is the subgroup $pW/p^2$, in the second the line represented by $c_H$.

Adding a trivial old point summand $M_0\simeq W^2$ to both lattices preserves this comparison. Their cyclic fixed point modules are identically $M_0\oplus uN_HJ$, their cyclic point norms are $pM_0$, and their full norms are $p^2M_0$. Nevertheless only $K_1$ allows an order-$p^2$ full cohomology class. These are integral module examples, **not claimed elliptic Mordell–Weil realizations**. They show precisely why the proved cyclic arithmetic data, their common capitulation line and conjugation symmetry cannot alone establish the required full-plane gluing.

## The prescribed-point branch still has no full-order capitulation

There is also a consequence valid beyond the uniform local profile. Suppose a plane has one copy of every nontrivial rational $W$-character in its actual trace-zero point module $C$, and at least one of its cyclic subfields is a genuine prescribed-point donor with zero primary Weil–Châtelet kernel. Then its whole primary Weil–Châtelet restriction kernel is killed by $p$.

Write $M=E(U)_p$. From the exact trace sequence $0\to C\to M\to N_GM\to0$, with the last term a torsion-free trivial module, $H^1(G,C)\to H^1(G,M)$ is onto. If the latter contained an order-$p^2$ element, R1133's socle lemma would give $C\simeq J$ and $H^1(G,C)=W/p^2$. For any cyclic intermediate field the inflation of $H^1(G/H,C^H)$ is the subgroup $pW/p^2$, as seen from $c_H$ above. The cyclic trace sequence similarly makes
$$
H^1(G/H,C^H)\longrightarrow H^1(G/H,M^H)
$$
surjective. For the prescribed-point donor the right-hand group is zero. Naturality therefore kills $pW/p^2$ in $H^1(G,M)$, a contradiction. This applies in particular to the point branch of the exceptional plane just constructed.

In the Sha branch, maximal capitulation still requires a genuinely mixed integral point input, and a Weil–Châtelet class must additionally be proved to lie in the original divisible usual Sha when that is the required source. Neither condition follows from the exceptional local profile.


For clarity, let $D=\operatorname{Div}\Sha(E/I)[p^\infty]$ and $H=\ker(\operatorname{res}_{U/I}|D)$. The finite full trace Sha implies $\operatorname{Div}\Sha(E/U)[p^\infty]=\operatorname{res}D$. The same actual restriction and norm therefore satisfy
$$
\operatorname{cor}_{U/I}\bigl(\operatorname{Div}\Sha(E/U)[p]\bigr)=pH.
$$
Indeed, writing a top class as $\operatorname{res}b$, its order divides $p$ precisely when $pb\in H$, and its norm is $p^2b=p(pb)$. Conversely every $h\in H$ has a division $b\in D$ with $pb=h$. Thus a genuine divisible $p^2$-capitulation would produce a nonzero norm; it does not by itself contradict a positive original divisible corank. The uniform-profile vanishing in R1133 cannot be reused after changing that profile.

## Sources

- Adam Morgan and Alexander Smith, *Field change for the Cassels–Tate pairing and applications to class groups*, **Research in Number Theory** (2024), Theorem 2.1, naturality identity (2.5), and Definition 2.2. [Published text](https://doi.org/10.1007/s40993-024-00545-2). The theorem identifies both lift kernels for the actual exact finite local structures; the cochain formula is its local invariant sum.
- Ashay A. Burungale and Ye Tian, *A rank zero p-converse to a theorem of Gross–Zagier, Kolyvagin and Rubin*, **Annals of Mathematics** 203 (2026), 1–13, Theorem 2.6 and proof of Theorem 3.1, equations (3.1)–(3.2). [Published text](https://annals.math.princeton.edu/2026/203-1/p01).
- Ashay A. Burungale, Shinichi Kobayashi and Kazuto Ota, *p-adic L-functions and rational points on CM elliptic curves at inert primes*, **Journal of the Institute of Mathematics of Jussieu** 23 (2024), 1417–1460, Appendix B, Theorem B.3. [Published text](https://doi.org/10.1017/S147474802300021X).
- The full-trace product isogeny and integral cohomology criterion are [R1132](R1132-the-full-plane-trace-kernel-and-its-actual-augmentation-lattice.md) and R1133. The proof of the new second-order construction is the interpolation and finite local-condition argument above; it is not inferred from a formal lattice example.
