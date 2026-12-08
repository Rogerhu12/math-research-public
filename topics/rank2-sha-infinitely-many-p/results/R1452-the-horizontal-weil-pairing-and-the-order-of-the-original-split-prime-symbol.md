# R1452 — 两有理点的水平Weil配对与原有限域符号的精确主阶

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-08-the-horizontal-weil-pairing-of-the-two-rational-points-and-the-order-of-the-actual-split-prime-symbol.md)。以下保留全部证明正文。

# The horizontal Weil pairing of the two rational points and the order of the actual split-prime symbol

Let $E:y^2=x^3+225$ and use $P=(-6,3)$ and $Q=(6,21)$. Let $K=\mathbf Q(\delta)$, $\delta^2=-3$. Write $R:y^2=x^3-1800$. Keep the integral old vector, all physical torus labels and the integer $W_q\in\mathbf F_q^\times$ of [the finite split-prime symbol](../notes/2026-12-08-a-finite-split-prime-symbol-for-the-ordinary-primary-group-of-the-curve-with-coefficient-225.md). The original rational rank is two and the indicated points are independent by [the 54-curve certificate](../notes/2026-12-08-actions-certificate-for-the-fifty-four-fixed-cubic-twists.md). Complex multiplication by $\delta$ interchanges the two rational conjugation eigenspaces over $K$, so $P,Q$ generate a finite-index $\mathcal O_K$-submodule of the free Mordell--Weil group over $K$. Exclude the primes of this fixed index, the old coefficients and periods, and the finitely many other exceptions of the cited symbol theorem.

Fix any sufficiently large inert $p$, set $O=\mathcal O_{K_p}$, $F=K_p$, and fix compatible primitive $p$-power roots of unity. In the following $q=\mathfrak l\bar{\mathfrak l}$ satisfies the four conditions (1) of that theorem at depth $h$. Write $\varpi=\varphi_E(\mathfrak l)$ with the CM arithmetic Frobenius convention at the chosen prime, and set $a=(\varpi-1)/p^h\in\mathcal O_K$. The two reductions $[a]\widetilde P,[a]\widetilde Q$ belong to $E[p^h](\mathbf F_q)$. Use the same choice of reduction of our root $\zeta_{p^h}$ at $\mathfrak l$ to define $d_q,b_q\in\mathbf Z/p^h$ by
$$
 W_q^{(q-1)/p^h}=\widetilde\zeta_{p^h}^{\,d_q},
 \qquad e_{p^h}([a]\widetilde P,[a]\widetilde Q)
          =\widetilde\zeta_{p^h}^{\,b_q}.
 \tag{1}
$$
Here $e_{p^h}$ is the usual Weil pairing for the principal polarization. All changes of the primitive root apply simultaneously to the two indices.

There are a constant $C_p\in\mathbf Z_p$ and an integer $b(p)\ge0$, independent of $h$ and $q$, such that for every $h>b(p)$ one has
$$
              d_q^2\equiv C_p b_q^2\pmod {p^{h-b(p)}}.                \tag{2}
$$
At each depth a positive-lower-density family of the original rational primes $q$ has $b_q$ a unit. Thus (2) determines $C_p$ uniquely, without a square-root convention. It is a square in $\mathbf Z_p$. If $\Sha(E/\mathbf Q)[p^\infty]$ is infinite, $C_p=0$ and the stronger precision $p^h$ on $d_q^2$ is given by the finite symbol theorem. If it is finite, then
$$
                 v_p(C_p)=v_p\#\Sha(E/\mathbf Q)[p^\infty].
 \tag{3}
$$
In particular at every sufficiently large depth *every* prime $q$ with $b_q$ a unit gives $v_p(d_q)=\tfrac12 v_p\#\Sha(E/\mathbf Q)[p^\infty]$ in this finite case. For general $q$, add $v_p(b_q)$ to this last formula whenever $v_p(C_p)+2v_p(b_q)<h-b(p)$. The claims concern exactly the integer of the original $q$-sphere. Producing primitive Weil pairings is unconditional. To prove finiteness for infinitely many study primes by (2) one must still prove $C_p\ne0$ for infinitely many $p$.

## Normalized Kummer coordinates and primes realizing them

Let $U=T_pE=O(\psi)$ and $T=\operatorname{Hom}_O(U,O(1))=O(\bar\psi)$. The principal polarization and the trace dual of $O/\mathbf Z_p$ identify the second module with the coefficient-conjugate of the first, integrally since $p>3$. Denote the corresponding points for $T$ by $P^c,Q^c$. Choose dual bases once. Up to one fixed unit independent of the place, the Frobenius evaluations of $P^c,Q^c$ are the coefficient conjugates of those for $P,Q$.

For a prime $\lambda$ splitting $U/p^h$ and $\mu_{p^h}$, write
$$
       w_\lambda=(w_\lambda(P),w_\lambda(Q))\in(O/p^h)^2
$$
for the coordinates in a fixed Tate basis of the two Kummer cocycles evaluated on arithmetic Frobenius in a chosen decomposition group. They are independent of changing cocycle representatives. If $\lambda=\mathfrak l$ as in (1), then choosing $p^hP'=P$ gives after reduction $(\mathrm{Fr}_{\mathfrak l}-1)\widetilde P'=[a]\widetilde P$. The same computation applies to $Q$. Take the decomposition groups at $\mathfrak l,\bar{\mathfrak l}$ to be interchanged by one fixed complex conjugation. Since $P,Q$ are rational and conjugation operates semilinearly on $U$, we have $w_{\bar{\mathfrak l}}=u_c\,\overline{w_{\mathfrak l}}$ with one fixed unit $u_c$ of norm one. On the free $\mathbf Z_p$-module $O$ the alternating unimodular Weil form differs by a fixed $\mathbf Z_p^\times$ from $(x,y)\mapsto(x\bar y-\bar x y)/\delta$ in the chosen symplectic root coordinate. Consequently
$$
     \det(w_{\mathfrak l},w_{\bar{\mathfrak l}})
       \overline{\det(w_{\mathfrak l},w_{\bar{\mathfrak l}})}
                      = u_{\rm W} b_q^2 \pmod {p^h}                  \tag{4}
$$
with a fixed rational $p$-adic unit. All row determinants in this note use the indicated order.

The two Kummer values may be prescribed arbitrarily. Here are the field conditions when retaining even the strongest four simultaneous requirements of the original symbol theorem. Let $A_\infty$ be the compositum over $K$ of all $p$-power torsion fields of $E$ and a large enough fixed abelian old ray field. It is abelian over $K$ and contains $\mu_{p^\infty}$. Put $D_\infty=A_\infty(p^{1/p^\infty})$ with compatible radicals. The conjugation action on the procyclic kernel over $A_\infty$ is the cyclotomic character. The abelian Galois group of $A_\infty/K$ has a scalar differing from one by a unit on $U/p$, and contains an element acting nontrivially there and trivially on the cyclotomic kernel character. Indeed inert CM inertia at $p$ acts by the full Lubin--Tate units, and the norm-one residual units have order $p+1$. Sah's lemma and inflation--restriction now give
$$
       H^1(\operatorname{Gal}(D_\infty/K),U/p)=0 .
$$
For the kernel term, every equivariant map from its cyclotomic character into $U/p$ is zero by the norm-one element. On $G_{D_\infty}$ the Kummer map of the two points is a homomorphism into $U^2$. Its image modulo $p$ is stable under all residue-field scalars and hence is a subspace over $O/p$. A linear relation would descend by the last vanishing to a relation in $E(K)/p$, contrary to the integral independence chosen above. The image is compact, hence a closed $\mathbf Z_p$-submodule. Surjectivity modulo $p$ and Nakayama give the whole of $U^2$.

At finite depth start with any Frobenius compatible with the old ray, exact study residue, and splitting of $p^{1/p^h}$ in the finite symbol theorem. Multiplying by elements of $G_{D_\infty}$ changes its two Kummer evaluations arbitrarily modulo $p^h$ without changing those other finite conditions. Chebotarev in the resulting finite extension gives a positive density of prime ideals with a Frobenius in the chosen conjugacy class. Choose a prime above each such ideal to realize the specified representative. Degree-two prime ideals have density zero. Conjugation and a simultaneous change of a Tate basis preserve the condition that (1) has a primitive Weil value. Taking an $\mathbf F_p$-independent pair of Kummer coordinates modulo $p$ proves the density assertion. The same construction provides arbitrarily many auxiliary primes with any prescribed row modulo $p$ for the comparisons below; at other primes any choices of local decomposition data can be kept fixed.

## The actual Robert system and its first Fitting ideal

Use the strict $O$-module $Y=H^2(G_{K,S},T)$ and the canonical Selmer structure (full at $p$) of the finite symbol theorem. For $O_h=O/p^h$ write $\kappa^{(h)}_{\mathfrak n}$ for its actual, smoothed, twisted Robert Kolyvagin system. Its indices range over squarefree products of primes at which $U/p^h$ and $\mu_{p^h}$ split. Each factor uses the *full* maximal ray $p$-group and the full operator $\sum_{a=1}^{|G_\lambda|-1}a\sigma_\lambda^a$, even if $p^h$ strictly divides its order. Dividing out the formal tensor of ray generators means using the original generators themselves.

We record why one needs, and has, equality in the following comparison:
$$
  \sum_\lambda \operatorname{im}(\kappa^{(h)}_\lambda)
              =\operatorname{Fitt}_1^{O_h}(Y/p^h).                 \tag{5}
$$
The image ideal uses all linear evaluations on the actual transverse Selmer group. Apply the proof of [the one-prime Robert theorem](../../rank2-sha-two-curves-infinitely-many-p/Astra-ShaPair-4ec5e805-20261203/results/R13-original-robert-one-prime-derivatives-and-the-first-fine-fitting-ideal.md) to the CM character of this $E$. We spell out the input for this change of curve. At $2,3,5$ the original character of conductor $(90)$ and its dual have a nontrivial finite inertia eigenvalue of order prime to all sufficiently large $p$. All local cohomology at those places vanishes, as does that at any added fixed good smoothing prime after the same finite exclusions. At the inert study place $H^2$ vanishes by the nontrivial residual character. Thus the finite strict dual Selmer group is exactly dual to $Y/p^h$ by Poitou--Tate. The remaining core-vertex hypotheses of Burns--Sakamoto--Sano are verified in the finite symbol theorem; $\mu_K$ has order six and $h_K=1$. At congruent weights all these checks apply with the same residual characters.

For precision about primitivity, take $k=1+(p^2-1)p^{h-1}$ and $T_k=O(\chi_{\rm cyc}\psi^{-k})$. Every marked ray class with this coefficient is congruent modulo $p^h$ to the original class before applying any derivative. This follows by twisting the same norm-compatible Robert units on a common splitting field and corestricting, since $\psi^k\equiv\psi\bmod p^h$. The fixed smoothing factor reduces to the same nonzero $c^2-c$ at the augmentation of every ray $p$-group. On the original character component the non-equivariant main conjecture of [Johnson-Leung and Kings, Theorem 5.2 and Corollary 5.3](https://arxiv.org/pdf/0804.2828) holds also at these inert primes. Indeed the torsion part of the full abelian tower has order prime to $p$: the old ray has fixed bounded class number, and the added inert residue torsion has order dividing $p^2-1$. Its integral character projection is therefore available. The relation between the single-character determinant and the original marked Robert units is JLK §§3.2--3.4 and §§5.1--5.4. One may use the same universal ray module and twist its rank-one coefficients as in their Lemma 6.1.

Concretely the perfect cohomology complex on this component is represented by a matrix with $t$ rows and $t+1$ columns in degrees one and two. To see the amplitude, specialize at the residual augmentation: $H^0=0$ and cohomological dimension is two; a minimal free complex over the local Iwasawa algebra then has no terms outside these degrees. The global Euler characteristic gives the stated rank difference. Over its fraction field its cofactor vector gives the determinant line in its one-dimensional kernel. The original smoothing is a unit on the component, and the JLK determinant equality at every height-one prime identifies this vector with the original Robert class up to an Iwasawa unit. More explicitly, local Smith form over each height-one DVR computes the same valuation for the class and for the cofactor vector from the characteristic ideal of $H^2$; normality of the regular local Iwasawa algebra makes the ratio a unit. This is an assertion at empty auxiliary conductor only. Specialize this matrix and unit at weight $k$. The actual class there is nonzero by the explicit reciprocity formula: the Hecke $L$-value with algebraic character $\bar\varphi^k$ at $s=k$ has absolutely convergent nonzero Euler product for $k>2$, and its local Euler and smoothing factors are nonzero. Thus $Y_k=H^2(G_{K,S},T_k)$ is finite, and Smith form gives an integral $H^1$-basis times $p^{v}$ for this class, with $v=\operatorname{length}_O Y_k$.

At depth $N>\max\{v,h\}$ this class has evaluation ideal $(p^v)$ at the empty index. Its integral $H^1/p^N$ injects as a free and hence split submodule by self-injectivity of $O_N$. Theorem 5.4(i)--(iii) of [Burns--Sakamoto--Sano, accepted version](https://kclpure.kcl.ac.uk/portal/files/345599305/bss-acceptedversion.pdf) makes the Kolyvagin-system module free of rank one and gives exactly this same nonzero empty-index ideal for a generator. Hence the *actual* system at $(k,N)$ generates, and its one-prime ideal is the first Fitting ideal. On reduction to $h$ its high-depth prime set is contained in the full low-depth set. The ray groups and their derivative operators stay unchanged for each such prime. Each high linear functional reduces to an induced map on the actual image of its transverse module at level $h$: the kernel of coefficient reduction is killed by $p^{N-h}$, so its functional values vanish modulo $p^h$. Self-injectivity extends this reduced functional to the whole low transverse module. Base change for Fitting ideals and $H^2(T_j)/p^h=H^2(T_j/p^h)$ thus give the lower inclusion in (5); the converse inclusion is Theorem 5.4(iii). This argument does not transport an unproved generator from a different weight or auxiliary conductor.

At every $h$, the rank-two Mordell--Weil group gives $\operatorname{rank}_O Y\ge1$. The same Fitting inclusion at index zero shows $\kappa_\varnothing^{(h)}=0$. At one prime the corrected class is the raw derivative, and at two primes the correction is the empty-index class times a determinant, hence is zero (BSS §6.4). The finite--singular relation is Theorem 6.15 there. At our primes their polynomial (in §3.1.4) is exactly $Q_\lambda(x)=(1-x)/(x-1)=-1$. Thus the transverse value of a two-index class on the ray generator at $\lambda$ is minus the Frobenius evaluation of the other single class. At a single auxiliary prime the transverse localization itself is zero, since the empty class is zero. In particular each $\kappa^{(h)}_\lambda$ is globally unramified away from the *fixed* $S$ and belongs to $H^1(G_{K,S},T/p^h)$.

## Two independent comparisons from strict reciprocity

The bad case of (2) is already proved by (7) of the finite symbol theorem. Suppose for this section that the ordinary primary group is finite. The finite symbol theorem gives $\operatorname{rank}_O Y=1$. Put $t=\operatorname{length}_O Y_{\rm tors}$. The integral canonical $H^1$ equals the Mordell--Weil lattice for $T$: the Kummer subgroup is saturated, since the local quotient at $p$ is torsion-free, the usual integral Selmer group is the Kummer completion when $\Sha[p^\infty]$ is finite, and the two groups have the same rank two by the global Euler characteristic. Thus the lattice has the indicated basis $P^c,Q^c$. Let $t_0$ kill $Y_{\rm tors}$ in the sense $p^{t_0}Y_{\rm tors}=0$. Reduction of any fixed-$S$ cohomology class from $h$ to $m=h-t_0>0$ then lies in the image of the integral lattice. Indeed, in the universal coefficient sequence the map $Y[p^h]\to Y[p^m]$ is multiplication by $p^{h-m}$. The integral lattice modulo $p^m$ always injects. In particular write the reduced class $\kappa_\lambda$ uniquely as a column $x_\lambda$ in that basis over $O_m$.

Set $\ell_V=(p+1)\log_E(V)/p$ in the Néron differential for rational $V$. It is integral and is nonzero on any non-torsion rational point. Let $l=\min(v_p\ell_P,v_p\ell_Q)$, and set $e=(\ell_Q,-\ell_P)^t/p^l\in\mathbf Z_p^2$. This primitive vector represents a global $p$-adic Mordell--Weil combination with zero localization in the local Kummer lattice at $p$. Denote by $J$ the map $(a,b)\mapsto(b,-a)^t$.

We specify the local signs needed when comparing different primes. For a prime $\lambda$ of norm $n$ with $p^k\parallel n-1$, choose a generator of its maximal ray $p$-group with residual representative $g$ satisfying $g^{(n-1)/p^k}=\widetilde\zeta_{p^k}$. Then reduction at smaller $h\le k$ satisfies $g^{(n-1)/p^h}=\widetilde\zeta_{p^h}$. Local reciprocity sends this unit to the element acting on a $p^h$-root of a uniformizer by $\zeta_{p^h}^{-1}$ (or its inverse throughout with reciprocal Artin). This is the tame Hilbert symbol for a unit and a uniformizer. Local Tate pairing of a transverse value on this generator with an unramified Frobenius evaluation is consequently their product in the chosen dual bases times a common unit independent of $\lambda$, including when $h<k$. This follows also by evaluating the tame invariant formula on these Frobenius and inertia generators. One uses all $O$-multiples of a global point to pass from trace pairings to the $O_m$-valued identity, since $O/\mathbf Z_p$ is unramified.

The one-index zero localization and the global reciprocity pairing of $\kappa_{\lambda\mu}$ with $e$ now give, in $O_m$,
$$
 \overline{w_\lambda}\,x_\lambda=0,\qquad
 w_\lambda(e)\,\overline{w_\lambda}\,x_\mu+
 w_\mu(e)\,\overline{w_\mu}\,x_\lambda=0\qquad(\lambda\ne\mu).       \tag{6}
$$
Here $w_\lambda(e)$ means row times column. The local term at $p$ is zero since $e$ localizes to zero; outside $p,\lambda,\mu$ all products vanish by the original local conditions. Both transverse evaluations carry the same minus sign of $Q_\lambda=-1$. The sign relating the choice of dual basis for $P^c,Q^c$ is also common.

Choose different primes $\mu_1,\mu_2$ with rows independent over $O/p$ and both $w_{\mu_i}(e)$ units. They exist by the Kummer prescription, for example by choosing two independent rows away from the line killing the nonzero reduction of $e$. For an anchor row the first relation gives $x_{\mu_i}=d_i J\overline{w_{\mu_i}}$. Applying the second relation to these two rows gives $d_1/w_{\mu_1}(e)=d_2/w_{\mu_2}(e)$ because the conjugate row determinant is a unit. Call the quotient $c_h\in O_m$. Now apply (6) to an arbitrary $\lambda$ and the two anchors. The two independent linear functionals $\overline{w_{\mu_i}}$ both kill $x_\lambda-c_h w_\lambda(e)J\overline{w_\lambda}$. Hence
$$
                       x_\lambda=c_h w_\lambda(e)J\overline{w_\lambda}
                          \qquad\text{in }O_m^2                       \tag{7}
$$
for every admissible prime. This includes rows vanishing modulo $p$. No division by a coordinate or determinant at the tested prime was used. Two common anchors admissible at a deeper level show that $c_{h+1}$ reduces to $c_h$: the actual one-prime raw class for a fixed prime reduces by the same full ray operator, and its generator and Frobenius are compatible. Thus $c_h$ is the reduction of one $c_*\in O$.

In fact $v_p(c_*)=t$. In $O_h$ the evaluation ideal of a given element of any finite module is the annihilator of its annihilator. This follows by evaluating on its cyclic submodule and using self-injectivity to extend. For a class in $H^1(G_{K,S},T/p^h)$ its free integral $O_h^2$ submodule splits, and the complement is killed by $p^{t_0}$ by universal coefficients. The reduction of the complement may depend on the splitting, but its image in the integral $O_m^2$ is killed by $p^{t_0}$, hence lies in $p^{m-t_0}O_m^2$ if $m>t_0$. Consequently every bounded valuation of the ideal of evaluations at large $h$ is detected by the reduced coordinates in (7), and conversely. More explicitly, below $h-2t_0$ the valuation of a class in $O_h^2$ plus the bounded complement equals the minimum valuation of these two reduced coordinates, truncated at $h-2t_0$. The element has the same annihilator in the full transverse module. An anchor realizes the valuation of $c_*$, and every row has its two coordinates divisible by $c_*$. If $c_*=0$, all evaluation ideals have valuation at least $h-2t_0$. Applying (5), whose right side is exactly $(p^t)$ for $h>t$, excludes zero and gives the claimed exact value.

## The mixed local evaluation and the primary order

For an integral lift of a class at $p$, local Tate duality paired with any Mordell--Weil Kummer class $V$ is, in these dual bases, the trace of $D_E(\operatorname{loc}_p-)\ell_V$ up to one fixed unit. This is the adjunction of $\exp^*$ with the formal logarithm, with the two reciprocal factors $p/(p+1)$ and $(p+1)/p$. Testing also on $O$-multiples yields the corresponding $O$-valued equation. Reduction to $O_m$ is permitted since local $H^2(K_p,T)=0$, and $D_E$ is integral. The sign and trace-dual change of basis between this formula and the common tame symbol of (6) are fixed units independent of the auxiliary primes.

Apply global reciprocity to $\kappa_{\lambda\mu}$ and an arbitrary $V=v_1P+v_2Q$, with $v=(v_1,v_2)^t$. Its $p$-term, modulo $p^m$, equals one fixed nonzero unit times
$$
 \begin{split}
 \ell_V D_E(\operatorname{loc}_p\kappa_{\lambda\mu})
 &\doteq
 w_\lambda(v)\overline{w_\lambda}x_\mu+
 w_\mu(v)\overline{w_\mu}x_\lambda \\
 &=c_*\,\overline{\det(w_\lambda,w_\mu)}
        \{ w_\lambda(v)w_\mu(e)-w_\mu(v)w_\lambda(e)\}\\
 &=c_*\,\overline{\det(w_\lambda,w_\mu)}
                    \det(w_\lambda,w_\mu)\det(v,e).
 \end{split}                                                         \tag{8}
$$
Here and only here $\doteq$ allows that one fixed unit. The evaluation $w_\lambda(v)$ denotes multiplication of the row by $v$, including at the two rational basis points. Since $\det(v,e)=-\ell_V/p^l$, choose $V=P$ or $Q$ realizing $l$. Equivalently one can first divide both sides by $p^l$ over $F$ with precision decreased by $l$. The coefficient $c_*/p^l$ is integral as will also follow from the length formula below. Thus modulo $p^{h-t_0-l}$ the actual local value equals a fixed unit times
$$
       \frac{c_*}{p^l}\operatorname{N}_{F/\mathbf Q_p}
                            \det(w_\lambda,w_\mu).                    \tag{9}
$$
This division uses one global point realizing $l$ independently of the two primes. The pure one-prime $D_E(\kappa_\lambda)$ is zero modulo $p^m$ by its reduction into the Mordell--Weil lattice. The uncorrected two-prime local derivative agrees with (8) since its only nontrivial correction would multiply $\kappa_\varnothing=0$.

In (9) first take the two primes above the rational $q$ in (1). The tame generator defined by the common $\zeta$ at $\bar{\mathfrak l}$ corresponds to the reciprocal of the one at $\mathfrak l$ in their identifications with the residue field of the rational prime: reduction at $\bar{\mathfrak l}$ of $\zeta$ is reduction of its complex conjugate at $\mathfrak l$. Thus changing to the same residual generator on both axes of the finite symbol theorem changes the normalized mixed derivative by a *fixed minus sign*. This follows also from its intrinsic linear term in each of the two augmentation ideals: replacing a generator by its inverse changes a linear coefficient by $-1$. Both axes of the physical two-prime group element have zero coefficients through degree two modulo $p^m$: each axis is the one-prime element times an Euler factor with constant divisible by $p^h$, and the one-prime element has augmentation zero and linear coefficient zero modulo $p^m$. The constant of the first element is zero exactly since $L(\bar\varphi_E,1)=0$. Relations in either cyclic ray group reduce to zero through degree two modulo $p^h$. In the anti-diagonal specialization the sole remaining quadratic coefficient comes from the mixed coefficient, with the fixed sign from $T$ and $(1+T)^{-1}-1$.

There is also a fixed unit in passing from $D_E$ to the *actual* integer. Equation (5) of the finite symbol theorem is an equality of the original two integral group elements after the stated fixed exclusions. Its scalar is the common $C_0q$. The rank-zero reference augmentation is its fixed, nonzero primitive algebraic value in the chosen local coordinate times the two removed Euler factors, both $2\bmod p^h$ on the negative $\chi_{-8}$ ray. The normalization of this fixed value can depend on $p$, is a unit at all sufficiently large $p$, and is independent of $q,h$. Also $q=1\bmod p^h$. The zeroth and first $E$-coefficients drop out at the precision just established. By the reflection $F(\kappa/u)=-\bar F(u)$ for $F=f/i$ and zero total mass, the quadratic term of $\Theta\Theta^\dagger$ is exactly $-d_q^2/4\bmod p^h$ with the index of (1). This proves (2), initially with $C_p$ in the compositum of the coefficient field and $F$. Every factor connecting it to $c_*/p^l$ is a unit, including $u_{\rm W}$ of (4). The positive-density Chebotarev choice with $b_q$ a unit at every depth shows by taking a sequence of depths tending to infinity that $C_p\in\mathbf Z_p$ and is a square: the squares of the ratios $d_q/b_q$ converge to it, and $\mathbf Z_p$ and its square image are compact. This also gives uniqueness. One may increase $b(p)$ by any fixed amount necessary for the displayed congruences at small depths.

It remains to identify $t-l$. Let $S_{\rm us}$ be the discrete usual Selmer module over $K$ for the coefficient $U$ and $Y^\vee$ its strict local kernel. This identification is exact at the fixed bad and smoothing primes by the cohomology vanishings used for (5). The Mordell--Weil divisible submodule of $S_{\rm us}$ is $(F/O)^2$, and its local map to the Kummer line $F/O$ is represented by the row $(\ell_P,\ell_Q)$, up to a unit. The factor $(p+1)/p$ has precisely the lattice normalization needed here: $\log_E$ identifies the local completion with $pO$ as $\#E(\mathbf F_{p^2})=(p+1)^2$. This map of divisible groups is surjective, its kernel having one divisible summand $F/O$ and one finite summand of length $l$. Subtracting a local image from this same divisible submodule lifts every element of the finite usual $\Sha$ quotient to the strict group. One obtains
$$
 0\longrightarrow (F/O)\oplus O/p^l
   \longrightarrow Y^\vee
   \longrightarrow \Sha(E/K)[p^\infty]\longrightarrow0.            \tag{10}
$$
Choosing the decomposition of the left kernel is harmless. Its divisible summand splits in the middle since divisible modules over $O$ are injective. After this splitting the remaining modules are finite. Hence $t=l+\operatorname{length}_O\Sha(E/K)[p^\infty]$.

For clarity, restriction identifies the plus eigenspace of $\Sha(E/K)[p^\infty]$ with $\Sha(E/\mathbf Q)[p^\infty]$: restriction and corestriction in both global and local cohomology are exact on the relevant invariants since $2$ is a unit. The CM map $[\delta]$ interchanges the two eigenspaces and is invertible at $p>3$. The finite group over $K$ therefore has order $(\#\Sha(E/\mathbf Q)[p^\infty])^2$. Since the residue field of $O$ has $p^2$ elements, its $O$-length is exactly $v_p\#\Sha(E/\mathbf Q)[p^\infty]$. This gives (3) with all factors of two retained. Formula (3) describes the scalar on the original row. It provides no proof that the scalar is nonzero at infinitely many study primes.
