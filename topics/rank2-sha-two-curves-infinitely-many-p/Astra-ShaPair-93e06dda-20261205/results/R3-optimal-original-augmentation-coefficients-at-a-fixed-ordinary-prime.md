# R3 — Optimal original augmentation coefficients at a fixed ordinary prime

**Status: proved intermediate result.** This is a fixed-prime converse and exact valuation theorem. It does not prove the infinitely-many-primes assertion in the topic README.

Fix $E_d:y^2=x^3-d^2x$ for $d=137,219$. Take a sufficiently large good ordinary study prime $p$. For the usual Kummer Selmer group put
$$
 X_d=\operatorname{Sel}_{p^\infty}(E_d/\mathbf Q)^\vee
       \simeq\mathbf Z_p^{s_d}\oplus\bigoplus_{i=1}^{f_d}\mathbf Z/p^{a_{d,i}},
 \quad a_{d,i}\ge1,\quad A_d=\sum_i a_{d,i},\quad t_d=s_d+f_d .
$$
The vanishing of $E_d[p](\mathbf Q)$ identifies the dual of $X_d/pX_d$ with the usual residual Selmer group, of dimension $t_d$.

**Theorem.** For every integer $j>\max(A_{137},A_{219})$ a positive-density set of primes $q$ has $q\equiv3\bmod4,\ p^j\parallel q-1$, and the following holds for both curves simultaneously. Put $M=\mathbf Q(\zeta_q)^{[p^j]}$, where the superscript denotes the unique subfield of degree $p^j$, $R=\mathbf Z_p[\operatorname{Gal}(M/\mathbf Q)]$, and $I=\ker(R\to\mathbf Z_p)$. The original period-normalized element $\Theta_{d,q}$ belongs to $I^{s_d}$. Its coefficient in $I^{s_d}/I^{s_d+1}\simeq\mathbf Z/p^j$ has valuation **exactly** $A_d$. In particular it is nonzero at that depth. A change of generator of the cyclic group preserves the valuation.

For $s_d=2$ this is the original quadratic class $b_d\in I^2/I^3$, and $A_d=v_p(\#\Sha(E_d/\mathbf Q)[p^\infty])$. Consequently usual primary finiteness at a fixed sufficiently large ordinary $p$ is **equivalent** to the existence of one permitted inert prime $q$ with nonzero original quadratic class. For $s_d>2$ every such quadratic class is zero by R37. The set of $q$'s in this theorem depends on $p$. There is no assertion that these $q$'s belong to the norm-sieved family of R39 or that $s_d=2$ for infinitely many $p$.

## 1. The Fitting ideal over the auxiliary field

Write $K=\mathbf Q(i)$, $L=KM$, $P=\operatorname{Gal}(L/K)$, and suppress $d$. Let $S$ and $\mathfrak p,\bar{\mathfrak p}\mid p$ be as in R37, with $\mathfrak p$ the formal CM prime at its chosen embedding. Precisely, $S$ consists of $\mathfrak p$, the place above $q$, and all fixed bad places. Put
$$
 X_S=\operatorname{Sel}_S(E/L)[\mathfrak p^\infty]^\vee,\qquad
 X(M)=\operatorname{Sel}_{p^\infty}(E/M)^\vee .
$$
Kataoka, *Fitting ideals in two-variable equivariant Iwasawa theory and an application to CM elliptic curves*, Thm. 1.4, gives an **equality** for $\operatorname{Fitt}_R X_S$, namely the specialization of the product of the Katz ideal and a shifted factor. The second section of R37 computes the shifted factor as the unit ideal on the whole required idempotent before specialization. Its third section compares the actual integral Katz generator on this component with $C_{p,d}U_pG_q^{-1}\Theta_{d,q}$ over the faithfully flat unramified coefficient extension. Every factor in front of $\Theta_{d,q}$ is a group-ring unit there. These calculations and the equality in Thm. 1.4 give
$$
             \operatorname{Fitt}_R X_S=(\Theta_{d,q})
$$
by faithful flatness (apply it to each of the two ideal inclusions). This uses the equality for the auxiliary field, before the ground-field quotient in the last section of R37. [Author's manuscript, Thm. 1.4 and §§2, 6](https://arxiv.org/pdf/2008.02967).

Here the local conditions actually identify $X_S=X(M)$. At each of the finitely many fixed bad places $v\nmid p$ of $K$, $E(K_v)[p]=0$ for all sufficiently large $p$: the local group has an open pro-residue-characteristic subgroup of finite index. At the inert prime $q$, $\#E(\mathbf F_{q^2})=(q+1)^2$ and $p\nmid q+1$, so again $E(K_q)[p]=0$. Vanishing persists over $L_w/K_v$. Indeed its Galois group is a $p$-group, and if $E[p](L_w)$ were nonzero, its fixed subspace would be nonzero. Local duality, self-duality of $E[p]$, and the local Euler characteristic at $v\nmid p$ now give vanishing of all local cohomology of $E[p]$. Dévissage and passage to direct limits give $H^1(L_w,E[\mathfrak p^\infty])=0$. At all remaining places away from $p$ the divisible-coefficient usual Kummer image is zero.

At the two places above $p$, $L_w/K_v$ is unramified of $p$-power degree $p^b$. If $\alpha$ is the unit root, then $\alpha\not\equiv1\bmod p$ for these curves at all sufficiently large ordinary $p$: $a_p$ is even and $|a_p|\le2\sqrt p$. The reduction group therefore still has prime-to-$p$ order over the residue extension, since $\alpha^{p^b}\equiv\alpha\bmod p$. At $\mathfrak p$, the $\bar{\mathfrak p}$-completion of $E(L_w)$ is zero because $\bar{\mathfrak p}$ acts invertibly on the formal group and the reduction group has no $p$-part. By local Tate duality, with Rosati interchanging the CM primes, the $\mathfrak p$-primary Kummer condition there is full. At $\bar{\mathfrak p}$ the same formal-group calculation gives zero for the $\mathfrak p$-primary Kummer image. These are exactly the conditions in Kataoka's definition. Finally restriction across the quadratic extension $L/M$ identifies the usual group over $M$ with the conjugation invariants over $L$, since 2 is invertible on the coefficients and local Kummer conditions descend by restriction and trace. Complex conjugation interchanges the two CM summands and commutes with $P$. Projection on the first summand identifies these invariants $P$-equivariantly with the whole usual $\mathfrak p$-primary group. Hence
$$
               \operatorname{Fitt}_R X(M)=(\Theta_{d,q}).                 \tag{1}
$$

## 2. A presentation compatible with augmentation and its first infinitesimal quotient

Fix a generator $g$ of $P$, write $T=g-1$, $k=\mathbf F_p$, and let $\mathcal T=T_pE\otimes_{\mathbf Z_p}R$, with diagonal action using the quotient $G_{\mathbf Q}\to P$. The inverse tautological convention changes all ring identifications by $g\mapsto g^{-1}$. This changes neither the leading valuation nor (1), since inversion takes the original element to a group-element multiple by R31.

Use the compact Greenberg Selmer complex $C_R$ of $\mathcal T$ over $\mathbf Q$. In detail, allow ramification at $p,q$ and the fixed bad primes. At $p$ use the cochain complex of the formal line $\mathcal T^+=T_p^+E\otimes R$; at the other listed finite primes use zero. Take the cone of global plus these local-condition cochains mapping by restriction minus inclusion to the sum of full local cochains, shifted by $-1$. The modified real local term is zero up to quasi-isomorphism because $p$ is odd. Away from the listed primes this definition imposes unramified conditions. The formal and étale lines split over $\mathbf Q_p$ by ordinary split CM.

We give the comparisons used with this complex. Under Shapiro its local condition at $p$ over each $M_w$ is the formal line condition. For every $n$, $E(M_w)/p^n=\widehat E(\mathfrak m_w)/p^n$, since the reduction group is prime to $p$. Division within the geometric formal group shows the Kummer image lies in $H^1(M_w,T^+/p^n)$. Both groups have order $p^{n[M_w:\mathbf Q_p]}$: on the point side the formal group has this rank and no $p$-torsion (the inertia character on $T^+/p$ is nontrivial); on the cohomology side use the local Euler characteristic, $H^0(T^+/p)=0$, and $H^0((T^+/p)^*(1))=0$ on the étale line by nonanomalous reduction. The split inclusion into full cohomology is injective. Thus the formal line gives usual Kummer at every finite level. At bad places and $q$ the residual local complex vanishes as in §1, also over $M_w$. At the remaining places good reduction gives the unramified Kummer condition for finite coefficients. Passing to limits gives the corresponding compact and discrete conditions. The orthogonal of the formal line condition under Weil/Tate is itself (the line is its own annihilator in the representation and the two split local summands are dual). Local $H^0$ errors defining extended Selmer groups are zero: the étale quotient has none at $p$, and the full local modules at the listed non-$p$ places have none. For good unramified conditions $H^0$ maps isomorphically to the full $H^0$. Finite-level Poitou–Tate duality and Shapiro, followed by inverse limits on compact coefficients, give
$$
 H^2(C_R)=X(M),\qquad
 H^1(C_k)=V:=\operatorname{Sel}_p(E/\mathbf Q),\qquad H^2(C_k)=V^* .
$$
The dual induced module involves the involution of $R$, covered by the convention following (1). Here and below the residual dual is over $k$, using the Weil pairing and the invariant map to $k$.

For perfectness use Nekovář, *Selmer complexes*, Prop. 4.2.9, printed pp. 99–100. At a global or finite local group in our cone the condition (F) of that proposition holds and the $p$-cohomological dimension is at most 2. Applied with no localization to each finite free coefficient module, it gives a perfect complex of amplitude $[0,2]$. Their cone has perfect amplitude in $[0,3]$. This is the argument in his Prop. 9.7.2(ii), pp. 293–294, and in Büyükboduk–Sakamoto, Lemma 2.3, author version p. 9. For compact/discrete Poitou–Tate above use Nekovář §6.2.5(A), pp. 139–140, Thm. 6.3.4 and (6.3.5), pp. 142–143, with $n=0$; the local error term vanishes by local Tate duality on the two split lines at $p$, and by total local acyclicity at the other listed primes. Apply the duality over $\mathbf Z_p$, so its injective module is $\mathbf Q_p/\mathbf Z_p$; the induced coefficients are finite free over $\mathbf Z_p$. The trace pairing on the induced lattice identifies its Pontryagin dual with the induced discrete dual, with the indicated involution. The identifications are natural for coefficient maps by his Cor. 6.4.3, p. 145. [Nekovář, complete monograph](https://www.numdam.org/item/AST_2006__310__R1_0.pdf) · [Büyükboduk–Sakamoto, §§2.1–2.2](https://arxiv.org/pdf/2006.02264).

Here is the derived coefficient comparison, also for the non-flat quotient $D=k[\epsilon]/\epsilon^2$ with $g\mapsto1+\epsilon$. For a term with coefficient $\mathcal M=\mathcal T$ or $\mathcal T^+$, let $B$ be $\mathbf Z_p,k$, or $D$, considered as an $R$-module. Truncate a finite-type free resolution of $B$ to degrees $[-m,0]$, obtaining $F\to B$ with cone a single finite-type syzygy in degree $-m-1$. For the bounded finite free $F$, the natural map
$$
 R\Gamma(G,\mathcal M)\otimes_R^{\mathbf L}F
 \longrightarrow R\Gamma(G,\mathcal M\otimes_R F)
$$
is an isomorphism, term by term (Nekovář Prop. 3.4.4, pp. 83–84). On replacing $F$ by $B$, both comparison errors have vanishing cohomology above $2-m-1$: on the left use the established perfect amplitude $[0,2]$, and on the right use that $\mathcal M$ is $R$-free and the cohomology of the resulting finite-type coefficient module over $G$ is zero above 2 (Nekovář Lemma 4.2.6 and Prop. 4.2.9's proof). For every fixed degree we may take $m$ large. This proves derived base change in all degrees and hence for the cone. Prop. 9.7.3(i), p. 294, is the corresponding group-ring intermediate-field base change. The preceding argument also covers coefficient quotients which are not themselves intermediate-field rings. The $H^0$ of $C_k$ vanishes by $E[p](\mathbf Q)=0$; $H^3$ vanishes by the identical assertion for the dual under Poitou–Tate. Here $H^1(C_R)$ itself contains the original Mordell–Weil classes by Shapiro and Kummer. A zero first cohomology is neither needed nor claimed. A minimal finite-free representative over the local ring $R$ has zero differential after reduction to $k$. Its ranks are therefore the residual cohomology dimensions and the complex is a square matrix
$$
                         D_R:R^t\longrightarrow R^t
$$
in degrees 1 and 2. This follows as well by repeatedly splitting off a contractible rank-one summand whenever an entry is a unit. In particular $(\det D_R)=\operatorname{Fitt}_R X(M)$.

At augmentation $D_0=D_R(0)$ presents $X=X_d$ by the same local and duality comparisons over $\mathbf Q$. Over $\mathbf Z_p$ put it in Smith form $\operatorname{diag}(p^{a_1},\ldots,p^{a_f},0,\ldots,0)$ and use the same changes of basis over $R$. The following two subspaces of $V$, each of dimension $s=s_d$, are intrinsic to the ground-field conditions:
$$
 U=\mathrm{im}(H^1(C_{\mathbf Z_p})\otimes k\to V),
 \qquad W=((X/X_{\rm tors})\otimes k)^*\ \subset (X\otimes k)^*=V .
$$
The first corresponds to the zero columns of the Smith matrix. The second corresponds to the duals of its zero rows. They do not depend on $q$: the augmentation complex has the original local conditions and at $q$ both the full local cochains and the unramified cochains are acyclic. For the latter use the two-term unramified complex with Frobenius minus 1 invertible on $E[p]$, then on $T_pE$. Removing this unramified place from the set allowing ramification yields the same Selmer complex by the localization triangle (Nekovář Prop. 7.8.8(ii)). Alternatively the first space is the reduction of the inverse limit of the fixed usual finite-level Selmer groups, and the second is defined from their fixed divisible-coefficient dual.

## 3. A common complement and the first-order obstruction

Inside each $V=V_d$ choose a common complement $J_d$ to $U_d,W_d$. To construct it, remove a basis of $U\cap W$ from each space, leaving equally many vectors $u_i,w_i$. In $U+W$ the span of $u_i+w_i$ complements both $U$ and $W$. Adjoin a complement to $U+W$ in $V$. Choose a symmetric form on $V/J_d$ with invertible Gram matrix and pull it back to $V$. Its radical is exactly $J_d$.

Apply R36 §§1–2 to prescribe these two symmetric matrices as the simultaneous Frobenius cochain values. Its commutators allow every symmetric pair; the choice of identity at the end of that construction is free. Furthermore R2 §3 imposes $q\equiv1+p^j\bmod p^{j+1}$ while preserving the two residual coordinate representations and all the same commutators. More explicitly, the added cyclotomic field has only trivial $p$-composition factors over the prime-to-$p$ joint division field, whereas the two residual Selmer coordinate representations are absolutely simple of dimension 2. The auxiliary radicals for the old places have only cyclotomic one-dimensional factors. Their intersection with the added cyclotomic field is $\mathbf Q(\mu_p)$, by Kummer independence of $\zeta_p$ from the rational primes in the radicals, as checked in R2. Choose the prescribed Frobenius in this finite Galois quotient. Chebotarev gives the asserted positive density. We only require the **degree-$p$** quotient of $M$ to split at the finite set used in R36. Higher layers may have nontrivial unramified decomposition groups there, fully allowed in §§1–2.

For such a $q$, the image of the actual Selmer group for the dual-number representation
$$
  \mathcal V_D=E[p]\otimes_kD,\qquad
  \rho_D(\sigma)=\rho_E(\sigma)(1+\epsilon\chi_q(\sigma))
$$
in $V$ equals $J_d$. Indeed the sequence $0\to E[p]\to\mathcal V_D\to E[p]\to0$ with the stated local conditions is precisely R36 §3. At the places dividing $p$ the degree-$p$ quotient splits and the preceding formal-line finite-level condition is extended by constants to $D$; at all other places it has exactly the unramified or vanishing conditions of R36. That result computes the Morgan–Smith obstruction matrix in §4 as the chosen Frobenius matrix times a nonzero scalar, and its left radical is the liftable subspace (Morgan–Smith, Prop. 3.5). [Authors' manuscript](https://arxiv.org/pdf/2103.08530).

Write the base change of $D_R$ to $D$ as $\epsilon D_1$, since $D_0\bmod p=0$. Thus $D_1:V\to H^2(C_k)=V^*$ has kernel $J_d$. Its image also annihilates $J_d$. For clarity, the coefficient exact sequence identifies $\operatorname{im}D_1$ with the kernel of $H^2(C_k)\to H^2(C_D)$. By finite, functorial Poitou–Tate duality its annihilator is the image of $H^1$ for the dual middle representation in $H^1$ for the dual end coefficient. Identify the middle representation with its dual by the perfect $k$-pairing
$$
 (x\otimes a,y\otimes b)\longmapsto e_p(x,y)\,[\epsilon](a\,\bar b),
             \qquad\bar\epsilon=-\epsilon ,
$$
where $e_p$ is written additively. The inverse characters on the two factors cancel; the coefficient pairing is perfect since coefficient of $\epsilon$ on $D$ is a Frobenius functional. Under this identification the map dual to multiplication by $\epsilon$ is reduction modulo $\epsilon$, up to sign. The local conditions are orthogonal under this middle pairing: at $p$ the split formal line is self-annihilating, the listed non-$p$ local cohomology is zero, and at other finite places the two unramified conditions are orthogonal complements. Consequently the dual liftable space is again $J_d$. This proves $\mathrm{im}D_1=J_d^\perp$. Because $U\oplus J_d=W\oplus J_d=V$,
$$
                 U\xrightarrow{D_1}J_d^\perp
                    \xrightarrow{\ \mathrm{restriction}\ }W^*
$$
is an isomorphism. Thus the $s\times s$ block of $D_1$ in the zero rows and zero columns of the Smith matrix has nonzero determinant over $k$. No identity between the whole Bockstein matrix and the chosen symmetric Gram matrix is needed.

## 4. The leading coefficient

Lift $D_R=D_0+T B(T)$ over $R$. Then $B(0)\bmod p=D_1$. Indeed the ring map to $D$ sends $T$ to $\epsilon$; different lifts of $B$ give the same residual matrix. The last $s$ rows of $D_R$ are all divisible by $T$. Extracting the coefficient modulo $I^{s+1}$ in the determinant forces every remaining row to use its nonzero Smith-diagonal constant. Consequently
$$
 \det D_R\equiv T^s p^{A_d}\det B(0)_{\mathrm{zero\ rows,zero\ columns}}
                     \pmod {I^{s+1}} .
$$
The determinant of the displayed block is a $p$-adic unit by §3. For every $s\ge1$, $I^s/I^{s+1}$ has exact order $p^j$ and generator $T^s$. In the polynomial presentation the relation is $TQ(T)$ with $Q(0)=p^j$. If $cT^s$ belongs to $(T^{s+1},TQ(T))$, its polynomial multiple of $TQ$ must have multiplier divisible by $T^{s-1}$, by comparing successively all degrees below $s$ over $\mathbf Z_p$. The degree-$s$ coefficient then gives $p^j\mid c$; conversely $T^{s}Q(T)=0$ supplies this relation. Thus $j>A_d$ makes the leading class nonzero with valuation $A_d$. By (1), $\det D_R$ and $\Theta_{d,q}$ generate the same ideal. Two nonzero generators of a principal ideal in a local ring are associates: if $a=rb,\ b=sa$ and $r$ is a nonunit, $1-rs$ is a unit annihilating $a$. Multiplying by a unit multiplies the leading coefficient by its unit augmentation. This proves the theorem.

The usual rank-two Kummer exact sequence identifies $s_d=2$ with primary finiteness and then gives $A_d=v_p(\#\Sha[p^\infty])$. R37 gives the converse implication from any single surviving quadratic class to $s_d=2$. Detecting a nonzero coefficient of degree $s_d$ at every fixed $p$ leaves open how often this degree is two.

The radical-cycle criterion of #85 R1 (commit 2a0b9d734cb497b14f23ae074b830bf90840c052) already gives the unit quadratic test for zero primary group at all sufficiently large odd primes. The sharper fixed-ordinary conclusion here allows positive $A_d$, gives its exact value on some original full-depth coefficient, and identifies the optimal order $s_d$ even in higher corank. Thus, for each $d$, the successful ordinary primes outside fixed exceptions are exactly the ordinary prime divisors of the orders of the corresponding sign components of the full cycles $C_q$, as $q$ runs over all permissible inert auxiliaries, by #52 R39 (4). At one successful prime the orders of those components contain arbitrarily high powers of that same prime as $j$ grows. Unbounded orders alone cannot certify infinitely many distinct ordinary primes.

## Registered inputs

- [94578025 R36: actual residual Selmer and simultaneous cup-cochain construction](../../Astra-ShaPair-94578025-20261204/results/R36-prime-cyclic-auxiliary-and-the-actual-second-usual-selmer-layer.md).
- [94578025 R37: original finite element and usual Selmer Fitting ideal](../../Astra-ShaPair-94578025-20261204/results/R37-original-finite-mazur-tate-and-the-usual-selmer-fitting-ideal.md), especially its pre-specialization idempotent and exact integral interpolation.
- [This session R2](R2-all-depth-actual-auxiliaries-and-synchronised-relative-signs.md), §3, for imposing the exact cyclotomic depth on the same actual residual construction.
- [94578025 R39: the full odd-modulus absolute cycle](../../Astra-ShaPair-94578025-20261204/results/R39-sifted-inert-auxiliaries-and-the-full-odd-modulus-cycle.md), for the sign-component comparison.
- [053b0974 R1 commit](https://github.com/Rogerhu12/math-research-public/commit/2a0b9d734cb497b14f23ae074b830bf90840c052), for the already registered radical/unit criterion; no new claim to that special case is made here.

The external references used above are Takenori Kataoka (2022), *Fitting Ideals in Two-variable Equivariant Iwasawa Theory and an Application to CM Elliptic Curves*, Theorem 1.4; Jan Nekovář (2006), *Selmer complexes*, Astérisque 310, with the precise propositions and printed pages listed in §2; Kâzım Büyükboduk and Ryotaro Sakamoto, *L-invariants, p-adic heights and factorization of p-adic L-functions*, arXiv:2006.02264v3 (2021), Lemma 2.3; Adam Morgan and Alexander Smith, *The Cassels–Tate pairing for finite Galois modules*, arXiv:2103.08530 (2021), Proposition 3.5. The finite-level local comparisons and non-flat coefficient argument required in this application are proved above.
