# R2293 — Prescribed alternating matrices multiply the genuine modular-symbol moments on every face of an old auxiliary conductor

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-prescribed-alternating-matrices-multiply-the-genuine-modular-symbol-moments-on-every-face-of-an-old-auxiliary-conductor.md)。以下保留全部证明正文。

# Prescribed alternating matrices multiply the genuine modular-symbol moments on every face of an old auxiliary conductor

Fix $E=389\mathrm a1$. We give a simultaneous realization theorem for the actual integral modular-symbol moments on all subproducts of an auxiliary conductor. At any finite list of admissible study primes and precisions, a prescribed alternating matrix controls all the additional transverse Selmer groups. Its principal determinants multiply all the corresponding modular-symbol moments, with the same local units for every old subproduct. In particular there are arbitrarily high genuine moments whose nonvanishing is equivalent to that of a chosen pair, and an integral four-slot equation and cross-conductor equations among the moments. The construction also identifies what is still needed to use such high moments for the finiteness of the whole usual primary group.

## Setup and assertions

Fix an odd good ordinary, non-anomalous study prime $p$ as in the [integral two-place Fitting identity](../notes/2026-12-12-one-mixed-modular-symbol-integer-reads-the-usual-primary-lengths-at-several-primes-on-the-same-conductor.md). Put $R=\mathbf Z/p^e$, $T=E[p^e]$. For simultaneous prescriptions use any finite set of sufficiently large such primes, allowing different $e=e_p\geq1$. One can include $5$ at depth one as in the same reference. An auxiliary prime has single unipotent Jordan Frobenius on each specified $T$; in particular $\ell\equiv1\bmod p^e$ and $T/(\mathrm{Fr}_\ell-1)T\simeq R$. Use distinct good primes away from the study primes throughout. Write $S(c)$ for the usual Selmer group on $T$ with transverse conditions at the primes of $c$. At each auxiliary the unramified and transverse lines are complementary self-annihilating free lines. They are paired perfectly by a symmetric local Tate pairing, using the Weil self-duality and identifying $p^{-e}\mathbf Z/\mathbf Z$ with $R$.

The integer at squarefree conductor $d$ is
$$
 M(d)=D_E\sum_{u\in(\mathbf Z/d)^\times}
       [u/d]^+_E\prod_{\ell\mid d}\operatorname{ind}_{h_\ell}(u).
$$
Use the fixed real-period normalization, common denominator prime to the study primes, and primitive root $h_\ell$ at each auxiliary. The same roots are used for every conductor containing that prime. At $d=1$ the rank-two curve has $M(1)=0$. At all these auxiliary conductors the actual class of $M(d)$ generates $\operatorname{Fitt}_{0,R}(S(d)^\vee)$. We use the full rank-zero Kolyvagin system giving this identity, since equality of ideals does not give equality of the scalars used below. See the [integral transition result](../notes/2026-12-12-integral-transverse-selmer-transitions-and-simultaneous-optimal-kurihara-components-on-one-conductor.md) for the local hypotheses, the proof at every $d$, and the prime selection lemma.

Let $C$ be any fixed squarefree product of common auxiliaries, possibly $1$. Let $H_C$ be the finite group of global classes with unrestricted local conditions at all primes of $C$ and the classical conditions elsewhere. Thus $S(c)\subset H_C$ for every $c\mid C$. Given $t\geq0$, prescribe independently at the several study primes an alternating $t$ by $t$ matrix $B=(b_{ij})$ over the respective $R$. There exist infinitely many successive choices of distinct new common auxiliary primes $\ell_1,\ldots,\ell_t$, with local coordinates as specified below, such that, writing $\ell_J=\prod_{i\in J}\ell_i$ and $B_J=(b_{ij})_{i,j\in J}$, simultaneously for every $c\mid C$ and $J\subseteq\{1,\ldots,t\}$,
$$
 S(c\ell_J)=S(c)\oplus\ker(B_J:R^J\longrightarrow R^J).             \tag{1}
$$
The first summand is the original subgroup of global cohomology. The second is embedded using the very same global classes for all $c$ and $J$. Also, there are units $w_i\in R^\times$ depending on the new local coordinates and generators, but independent of $c,J$, with
$$
 M(c\ell_J)= M(c)\Big(\prod_{i\in J}w_i\Big)\det(-B_J)\quad\text{in }R.       \tag{2}
$$
The determinant is one on the empty set, zero on odd sets, and the square of the principal Pfaffian on even sets. All prescriptions refer to one common tuple of actual rational primes. Density statements below are successive Chebotarev densities, with the earlier primes fixed when choosing the next.

## Choosing one block for all old subproducts

At a new place choose coordinates $f_i,v_i$ for the finite and singular projections, respectively, so that the local pairing takes the form
$$
   f_i(x)v_i(y)+v_i(x)f_i(y).
$$
Here the transverse line identifies with the singular quotient. First require the finite localization of every class of $H_C$ to vanish at $\ell_i$. All of $H_C$ is unramified there. Poitou–Tate with the strict conditions at $C$, whose dual conditions are relaxed at $C$, provides a global lift $x_i$ of singular coordinate $1$ at $\ell_i$. Indeed the obstruction to prescribing an element of the singular quotient while keeping the classical conditions at the other new places is precisely its pairing with the localization of the dual group $H_C$. Thus $x_i$ has zero localization at every old auxiliary, satisfies the classical conditions elsewhere away from $\ell_i$, and is unramified at every other new auxiliary. Global reciprocity applied to $x_i$ with itself gives $2f_i(x_i)v_i(x_i)=0$, hence $f_i(x_i)=0$. Two choices of $x_i$ differ by an old-strict class in $H_C$. Their finite coordinates at every selected new place agree.

For $i\ne j$, set $b_{ij}=f_i(x_j)$. Reciprocity applied to $x_i,x_j$ gives $b_{ij}=-b_{ji}$. In the group for $c$ with the new conditions relaxed on $J$, every class has a unique expression
$$
      s+\sum_{i\in J}a_i x_i,\qquad s\in S(c),\ a_i\in R,            \tag{3}
$$
since the singular coordinates recover the $a_i$ and subtracting these lifts restores the original finite conditions. Every old condition is preserved by subtraction since all the $x_i$ are old-strict. The new finite coordinates of (3) form $B_J(a_i)_{i\in J}$. This proves (1).

To prescribe $B$, after step $i-1$ consider the subgroup of genuine global classes
$$
             H_C\oplus\bigoplus_{j<i} R x_j .
$$
The sum is direct by singular coordinates. The uniform Frobenius evaluation lemma in the integral transition result applies to this finite submodule as well: restriction to the common linear torsion field is injective by the central $-1$, and the evaluation image there is the entire dual module tensored with $T$, by the matrix units and perfect finite duality. Hence, conditional on the required Jordan classes, the new finite row can vanish on $H_C$ and take the prescribed values $b_{ij}$ on all earlier $x_j$. Choosing the other row entries is unnecessary, as reciprocity gives them. For simultaneous study primes the translation groups have relatively prime orders. Chebotarev gives positive successive density at every step. More precisely for oriented choices, identifying the finite local line with $R$ uniformly among its generators and taking the dual singular coordinate, the conditional successive proportion of a given prescription is
$$
        \prod_p |H_{C,p}|^{-t}\,|R_p|^{-\binom t2}.                 \tag{4}
$$
The displayed proportion conditions on the common Jordan classes at each step, and includes the requirement to annihilate the full old relaxed group. To see why orientation suffices, fix a linear representative $J_0$ of the Jordan class and a generator of its coinvariant line. Haar-uniform lifts of $J_0$ give uniform rows before conjugacy; conjugation changes the row only by rescaling the target line. Passing to conjugacy orbits and then orienting the line uniformly has the same row distribution. Alternatively one may work with conjugacy-invariant row orbits and select a compatible orientation after choosing the prime. In that interpretation (4) still proves positive density for the prime prescription with compatible orientations. No rate as the lengths, depths, or study primes vary is required.

## Calibrating the scalar across conductors

Work for one $p,e$ and choose the generator of the $p$-power quotient $G_\ell$ of $\operatorname{Gal}(\mathbf Q(\mu_\ell)/\mathbf Q)$ to be the image of $h_\ell$. Components of the Kolyvagin system take values in $R\otimes_{\mathbf Z}\bigotimes_{\ell\mid d}G_\ell$, now consistently identified with $R$ by these generators. The exponent of the image of $u$ in this quotient agrees mod $p^e$ with $\operatorname{ind}_{h_\ell}(u)$, regardless of the prime-to-$p$ factor of $\ell-1$.

For clarity we verify the conductor-dependence of the normalization. Send the image of each generator in the group ring to $1+X_\ell$ with $X_\ell^2=0$, over $R$. The raw Mazur–Tate element maps to $D_E^{-1}M(d)\prod_{\ell\mid d}X_\ell$. The top coefficient formula is just expansion of $\sigma_u$; the absence of other coefficients follows by induction on all the faces. On forgetting $\ell$ the norm relation introduces $a_\ell-\sigma_\ell-\sigma_\ell^{-1}$, whose augmentation is zero, and the smaller element is already annihilated by the augmentation ideal of all remaining variables. With inverse Artin generators the indices instead have one minus sign per local factor, which is absorbed by the same local-unit convention in (2).

In Sakamoto, Remark 3.1, the ordinary stabilization acts on the surviving top product by the constant unit $(1-\alpha^{-1})^2$, where $\alpha$ is the ordinary root. In the modification $\widetilde\xi$ of Section 3.1 the transfers from all proper divisors vanish: each contains a local norm $\sum_{j=0}^{k-1}(1+X)^j=k+\binom{k}{2}X=0$ over $R$, since $p$ is odd and $p^e\mid k$. One can take the full cyclic order before projecting, with the same conclusion. The identity-divisor term at full conductor carries the multiplier $\prod_{\ell\mid d}(-\ell^{-1}\sigma_\ell)$, of augmentation $(-1)^{\nu(d)}$ since $\ell=1$ in $R$. Lemma 3.13 identifies the top coefficient with $(-1)^{\nu(d)}$ times its Kolyvagin derivative scalar. Definition 3.15 then tensors that scalar with the product of the chosen generators, and Theorem 3.17 identifies it with the scalar $\delta_d$ of one genuine rank-zero system. In the direct Artin and symbol conventions this gives $\delta_d=(1-\alpha^{-1})^2D_E^{-1} M(d)$. A fixed period normalization can multiply the equality by one common unit. Changing local log conventions rescales by a product of individual local units. These are the only dependences used in passing from the following identities to (2).

Source: [R. Sakamoto, *p-Selmer group and modular symbols*, Documenta Mathematica 27 (2022), Sections 2.4 and 3.1–3.5](https://ems.press/content/serial-article-files/29299).

## Determinants from the rank-zero relations

Use $v_i$ as the singular trivializations in Sakamoto's definition. With the tensor factors already trivialized the finite-singular isomorphism is $\varphi_i^{fs}=\lambda_i f_i$ for a unit $\lambda_i$ depending only on that place. For a fixed $c\mid C$ abbreviate $\delta_{c\ell_J}$ by $\delta_J$. For $q\notin J$ a new index, let $A_j(J;q)$ be the singular coefficient of $x_j$ in the global class $\kappa_{c\ell_J,\ell_q}$ for $j\in J\cup\{q\}$, with its old and new tensor factors trivialized. The class is unrestricted at $q$, transverse on $J$ and finite elsewhere among the new places. Consequently it lies in the group described by (3) for $J\cup\{q\}$ and the remainder is in $S(c)$. This remainder has zero localization at every new place.

The definition of $\delta$ gives $A_q(J;q)=\delta_J$. The first relation of Sakamoto's Definition 2.18, applied with the newly inserted factor $i\in J$, gives
$$
 A_i(J;q)=\lambda_i
   \sum_{j\in(J\setminus\{i\})\cup\{q\}} b_{ij}A_j(J\setminus\{i\};q).       \tag{5}
$$
The last relation in that definition gives
$$
          \delta_{J\cup\{q\}}=-\lambda_q\sum_{j\in J}b_{qj}A_j(J;q).           \tag{6}
$$
Indeed the left side is the singular coordinate at any fresh dummy prime of the class indexed by $c\ell_J\ell_q$ and that dummy prime; the right side is minus the finite-singular value at $q$ of $\kappa_{c\ell_J,\ell_q}$. Here $b_{qq}=0$ and the old remainder localizes to zero. In particular a singleton new set gives zero.

Expand (6) with (5). An individual term begins at $q$, goes through an ordered list of distinct members of $J$, and closes when the next index is $q$. Distinctness follows because (5) deletes the current index at each step. On returning to $q$ one has $A_q(J';q)=\delta_{J'}$ for the unused indices. Each directed cycle of this form contributes one minus sign, all its $b_{ij}$ factors, and precisely the $\lambda_i$ for its own vertices. Continuing with an arbitrary fixed vertex of the unused set enumerates every permutation once, with its decomposition into directed cycles. Fixed points have weight zero. In $\det(-B)$ the sign of a permutation times the minus sign from each matrix entry is $(-1)^{\#\text{cycles}}$. We obtain
$$
            \delta_J=\delta_\varnothing
                     \Big(\prod_{j\in J}\lambda_j\Big)\det(-B_J).
$$
No scalar has been cancelled, so this remains an equality when the initial component is zero or a zero divisor in $R$. The normalization above now proves (2) with place-by-place units. This computation is stronger than comparing truncated Fitting lengths, which would lose the scalar identities even over a field.

## Equations and what high-degree nonvanishing would imply

For any two divisors $c,c'$ of $C$ and any $J$ the same integers satisfy
$$
       M(c\ell_J)M(c')=M(c)M(c'\ell_J)\pmod {p^e}.                   \tag{7}
$$
In particular products of moments on the old and new subset grids have all their two-by-two minors zero, including when no old value is a unit. There are also equations internal to the new grid. Take four new indices, abbreviate $M(c\ell_J)$ by $m_J$, and set
$$
 T_0=m_\varnothing m_{1234},\qquad
 A=m_{12}m_{34},\qquad B'=m_{13}m_{24},\qquad D=m_{14}m_{23}.
$$
Then
$$
 \big((T_0+A-B'-D)^2-4T_0A-4B'D\big)^2
                       =64T_0AB'D\pmod {p^e}.                        \tag{8}
$$
In fact all four entries equal the same factor $m_\varnothing^2\prod_i w_i$ times, respectively, $(x+y+z)^2,x^2,y^2,z^2$, where $x=b_{12}b_{34}$, $y=-b_{13}b_{24}$, $z=b_{14}b_{23}$. With $t_0=x+y+z$ use $t_0^2+x^2-y^2-z^2=2t_0x+2yz$, then square and subtract $4t_0^2x^2+4y^2z^2$. A final squaring yields (8), a homogeneous identity requiring no square roots or inversions.

Alternating kernels of prescribed allowable type are available. For example an orthogonal sum of $p^{a_i}\left(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}\right)$ with $0\leq a_i<e$ and a zero matrix adds the paired cyclic factors of lengths $a_i$ and the free factors of the zero block. All principal subgroups are given by (1); arbitrary assignments to different faces must obey their common-matrix constraints. If $t$ is even and $B$ is unimodular, $M(c\ell_1\cdots\ell_t)$ and $M(c)$ have exactly the same truncated valuation for every $c\mid C$. The construction thus extends any designated quadratic detector to arbitrarily high even degree and recovers its vanishing or nonvanishing at every chosen precision. It supplies this implication simultaneously for all old subsets and several study primes, including choices with different alternating kernels at those primes.

There is also a one-sided implication without imposing the block construction. For any auxiliary tuple $D$, denote by $u_D:S(1)\longrightarrow R^{\nu(D)}$ the collective finite localizations on the **entire** original Selmer group. If its rows are in the $R$-span of $k$ functionals, the strict kernel of these $k$ functionals lies in $S(D)$, since its classes are zero at every changed place. Writing $a_1\geq a_2\geq\cdots$ for the cyclic lengths of $S(1)$, we have
$$
       \operatorname{length} S(D)\ \geq\ \sum_{i>k}a_i.             \tag{9}
$$
Indeed the map through $R^k$ has image generated by at most $k$ elements, as a submodule of $R^k$ over the principal ideal ring $R$. Its cyclic lengths, in decreasing order, are at most the respective $a_i$ because it is a quotient of $S(1)$ (apply the maps on the successive $p$-graded pieces). Remove the image length from the length of $S(1)$.

If $k=2$ and the usual $\Sha(E/\mathbf Q)[p^\infty]$ has positive corank, $S(1)$ has at least three free summands at every depth, by the two Mordell–Weil directions and the divisible part of $\Sha$. Then (9) and the Fitting formula force $M(D)=0$ in $R$, independently of $\nu(D)$. Thus one genuine high-degree nonzero with this two-functional constraint at any one depth implies finiteness of the entire primary group at that $p$. For an old pair $C$, every extra place in our construction kills $H_C\supset S(1)$, so the hypothesis holds even while all the compatible high-order kernels are prescribed. When the new block is unimodular, (2) identifies exactly the old pair moment that must survive. The same constraint merely on the two rational points supplies no bound on the row span on all of $S(1)$. The unrestricted high-degree nonvanishing in the integral transition result permits independent evaluations on the additional original classes and does not by itself furnish a nonzero integer modulo $p^e$ on this constrained family for infinitely many distinct $p$.
