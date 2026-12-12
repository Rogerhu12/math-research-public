# R2232 — One fixed point removes the old line from the ordinary class-group quotient at every split study prime

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-one-fixed-point-removes-the-old-line-from-the-ordinary-class-group-quotient-at-every-split-study-prime.md)。以下保留全部证明正文。

# One fixed point removes the old line from the ordinary class-group quotient at every split study prime

Use $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, and a sufficiently large good split prime $p=\pi\bar\pi$. Work with the ordinary first division field $F_m=K(E[\pi^m])$ and put $N=p^m$. Write $\psi,\psi'$ for the first and opposite CM characters on the integral Tate lines $T,T'$, with Weil contraction in the order $T\otimes T'$. Put $S=\{v:v\mid2,3,5,p,\infty\}$. The finite group $A_m$ is the tame $\omega$-part of the ordinary $p$-class group of $F_m$, and $B_m=A_m/ZA_m$, where $Z=\gamma-(1+p)$. Write $X=\varprojlim A_m$ for the norm limit and $C=X/ZX$. We use the identifications $B_m=C/p^mC$ and $D_m=B_m^\vee$, where $D_m$ is the everywhere $S$-strict subgroup of $H^1(G_{K,S},T_m)$ and the finite characters on $B_m$ take values in $\mathbf Z/N$. The character of a strict class $y$ is denoted $Y_y$. These are the integral identifications of [R2152](../notes/2026-12-11-the-entire-artin-matrix-of-a-single-division-slot-and-its-higher-jordan-layers.md).

Fix one nontorsion rational point $P$, for example $(-6,3)$, once for every prime and level. We construct a class $w(P)\in C$ from $P$ and the two CM characters. Its images $w_m(P)\in B_m$ represent ordinary ideal classes computed by cyclic norm equations over the **single** field $F_m$. For every study prime,
$$
  \operatorname{rank}_{\mathbf Z_p}\big(C/\mathbf Z_p w(P)\big)
             =r_p,\qquad r_p=\operatorname{corank}_{\mathbf Z_p}
                                  \Sha(E/\mathbf Q)[p^\infty].       \tag{1}
$$
The quotient is finite precisely when the entire usual primary group is finite. The point $P$ does not depend on a choice of a nonzero column at $p$. More precisely, for constants $s_p,h_p\ge0$ specified below, at every $m$ the dual of $B_m/\langle w_m(P)\rangle$ maps naturally to $\Sha(E/\mathbf Q)[p^m]$, with both kernel and cokernel of length at most
$$
                        \min(s_p,m)+\min(h_p,m).                    \tag{2}
$$
All comparisons with the height on Mordell–Weil points used to prove that $h_p$ is finite take place on the anticyclotomic direction. In particular this construction applies also when the strict cyclotomic self-value in [R2228](../notes/2026-12-12-the-primitive-base-denominator-reads-the-strict-old-point-height-to-double-precision.md) is zero.

## Integral transfer of a second character on the first tower

Use the integral additive character
$$
    d=L_\psi-L_{\psi'},\qquad L_\chi=\log_p\langle\chi\rangle/p .
$$
It is anticyclotomic and has primitive image: the opposite character is unramified at $\pi$ and the connected character on inertia there contains $1+p\mathbf Z_p$. Its ramification is confined to the two places over $p$. We will use $\Delta$-invariant characters $\alpha_m:G_{F_m,S}\to\mathbf Z_p$, with $\Delta$ the tame group of order $p-1$, such that
$$
     \operatorname{cor}_{F_m/K}\alpha_m=d,\qquad
     \operatorname{cor}_{F_{m+1}/F_m}\alpha_{m+1}=\alpha_m.         \tag{3}
$$
The absence of a factor $p^{m-1}$ in the first equality is essential.

Here is the pro-$p$ group calculation. Let $G$ be the maximal pro-$p$ Galois group over $K$ unramified outside the two $p$-places. It is free of rank two. To check the relation assertion, first work with the full $S_p$-ramified Galois group. Local $H^2(K_v,\mathbf F_p)$ vanishes at both $p$-places by local duality, since $K_v=\mathbf Q_p$ has no $\mu_p$. The strict dual localization kernel in $H^1(G_{K,S_p},\mu_p)$ vanishes: its element in $K^\times/K^{\times p}$ has valuations divisible by $p$ away from $p$ and is a local $p$-th power at the $p$-places. The class number is one, and $\mathcal O_K^\times$ has order six. Consequently global duality gives $H^2(G_{K,S_p},\mathbf F_p)=0$. Inflation in degree two from the maximal pro-$p$ quotient is injective here. Indeed a nonzero invariant character of the kernel into $\mathbf F_p$ would give a further pro-$p$ quotient by a central subgroup of order $p$, contradicting maximality; apply the five-term sequence. The pro-$p$ freeness criterion now applies. Global class field theory gives the generator rank two, since the two local principal-unit groups are both $\mathbf Z_p$, the class group is trivial and the global units have order prime to $p$.

Let $U=\langle\psi\rangle$ be the first wild character, identified with a surjection $G\to\mathbf Z_p$. Choose free generators $a,b$ that map to $1,0$ for this map. One can first choose a generating pair with images $1,0$ modulo $p$, scale the first generator by a $p$-adic unit and subtract its appropriate power from the second. The pair still generates freely. Put $n=m-1$, $D=p^n$. The index-$D$ kernel over the quotient $\mathbf Z/D$ is freely generated by
$$
                      a^D,\quad a^i b a^{-i}\quad(0\le i<D).
$$
Define its character $\beta_n$ by the values $d(a)$ on $a^D$, $d(b)$ on $b$, and zero on the remaining displayed generators. Transfer sends the abelianized $a$ to $a^D$ and sends $b$ to the sum of its $D$ conjugates. Between consecutive subgroups the same formula applies to each residue class $i\bmod D$. Thus $\operatorname{cor}\beta_n=d$ down to $K$ and $\operatorname{cor}\beta_{n+1}=\beta_n$ down one step. Inflate $\beta_n$ on the wild subfield $F_m^0=F_m^\Delta$, then restrict to $F_m$ and divide by $p-1$. This defines $\alpha_m$. The tame extension has degree $p-1$, and the squares of wild and tame steps are linearly disjoint over their common corner. Restriction-transfer and base change give (3). The character is invariant under $\Delta$. All these characters are globally unramified away from $p$. Each has primitive image by the first equality of (3).

## The ordinary ideal and its evaluation

Fix the compatible torsion basis $t=(Q_m)$ of $T$. Let $x$ be any integral class in $H^1(G_{K,S},T')$. At level $m$ contract its restriction with $Q_m$, obtaining
$$
              a_m(x)\in H^1(F_m[1/S],\mu_N),\qquad
              v_m(x)=\overline\alpha_m\cup a_m(x)
                          \in H^2(F_m[1/S],\mu_N).                 \tag{4}
$$
Here $F_m[1/S]$ denotes the spectrum of the ring of $S$-integers, and $\overline\alpha_m$ means reduction modulo $N$. For $x=x(P)$ use the opposite Kummer class. Its radical is the actual value at $P$ of the normalized function with divisor $N[Q_m]-N[O]$, or its inverse according to the common Weil convention in [R2155](../notes/2026-12-11-primitive-denominator-ideals-of-two-fixed-points-in-the-entire-division-tower.md).

The class (4) belongs to the image of $\operatorname{Pic}(\mathcal O_{F_m})/N$ and determines a unique class in $A_m/NA_m$. Indeed it has tame type $\omega$: the first factor is $\Delta$-invariant and the contraction in the second factor has type $\omega$. Each decomposition group over a finite member of $S$ has a tame element acting nontrivially modulo $p$ on $T$, by the local calculation in R2152. More explicitly, the decomposition group in $\Delta\times\Gamma_m$ has its prime-to-$p$ part in $\Delta$, so the residual nontriviality supplies a pure tame element in that group. The local Brauer invariant has trivial action of the local field automorphisms. Thus the localization of $v_m(x)$ in the local Brauer group is zero at every such place. It is zero elsewhere since it is an integral étale class away from $S$. The Brauer local-global injection and the Kummer sequence give a unique class in the $S$-inverted Picard group modulo $N$. The same tame stabilizers kill $e_\omega$ of the permutation modules of primes over $S$, so passage from the ordinary class group to the $S$-inverted group is an isomorphism on this part. Denote the resulting class by $\widetilde w_m(x)$ and its projection to $B_m$ by $w_m(x)$.

For every $y\in D_m$, with its compact lift $y_c$, projection and trace give the exact finite identity
$$
             Y_y(w_m(x))=
              \operatorname{tr}_{K,c}(y_c\cup d\cup x_m)
                         \quad\text{in }\mathbf Z/N .              \tag{5}
$$
In fact the left side is evaluation on a first Chern class, which equals the trace of the character $\operatorname{res}y_c/Q_m$ cupped with (4). Contraction cancels $Q_m$ and the middle factor transfers by (3). Use the cup order, trace and arithmetic Artin conventions of R2152. Formula (5) proves that $w_m(x)$ in $B_m$ is independent of the auxiliary characters in (3), because $D_m$ is the entire character group of $B_m$. The compatible torsion basis fixes the coordinates on this quotient; a unit change of basis scales the constructed point class by that unit and preserves its cyclic subgroup.

The $\widetilde w_m(x)$ are already compatible in the respective $A_m/p^m A_m$ under reduction and ideal norm. In fact the reduction of $a_{m+1}(x)$ to $\mu_{p^m}$ is the restriction of $a_m(x)$, since both the coefficient class and the Tate basis are compatible. Apply the projection formula to the second equality of (3). Hence the auxiliary choice gives an element in $X$ itself. To see $\varprojlim A_m/p^mA_m=\varprojlim A_m$ directly, at each fixed level the group is finite, so a sufficiently high $p$-power kills it. Map an arbitrarily high lift down by norm to get its unique value at that fixed level. The resulting element $w(x)\in C$ is independent of the auxiliary choices by (5). We write $w(P)=w(x(P))$.

## A cyclic norm equation for a representing ideal

For completeness one can obtain the class in (4) without computing an étale cocycle. Work over $F=F_m$, let $L/F$ be the degree-$N$ cyclic extension cut out by $\overline\alpha_m$, with generator $\sigma$ sent to $1$, and choose $f\in F^\times$ representing $a_m(x)$. Outside $S$, write $(f)=\mathfrak d^N$. The generic cyclic algebra $(L/F,\sigma,f)$ is split, by the Brauer vanishing just proved. By the cyclic norm criterion there is $b\in L^\times$ with $\operatorname{Nm} b=f$. Find an $S$-ideal $\mathfrak c$ of $L$ with
$$
             (b)=j\mathfrak d\ \mathfrak c^{\,1-\sigma}.            \tag{6}
$$
Indeed the quotient on the right that must equal $\mathfrak c^{1-\sigma}$ has divisor of norm zero. On each orbit of primes the kernel of the norm on divisor groups consists of the sum-zero vectors, which are the image of $1-\sigma$. Up to the uniform sign for projective frames, the class in (4) is represented by $\operatorname{Nm}_{L/F}\mathfrak c$ modulo $N$ and the omitted primes. Project to the indicated ordinary tame component as above.

Here is a verification accommodating $F$ without $\mu_N$. Étale locally the two torsors for $\mathbf Z/N$ and $\mu_N$ give the usual projective representation by a cyclic shift of $N$ basis vectors and the diagonal matrix with entries $1,z,\ldots,z^{N-1}$ for $z\in\mu_N$. Both matrices have determinant one since $N$ is odd. Their commutation scalar is $z$ or $z^{-1}$, according to shift convention. The boundary through $\mathrm{SL}_N\to\mathrm{PGL}_N$ of this projective cocycle is therefore precisely the cup of the two torsors up to that sign; the commutation rule is an identity of group schemes. Its Azumaya algebra is the crossed algebra with cyclic coefficient ring $\mathcal O_{L,S}$ and local shift with $N$-th power $f/d^N$ for a local generator $d$ of $\mathfrak d$. A splitting bundle is the rank-$N$ pushforward of $\mathfrak c$. Indeed multiplication by $b$ after $\sigma$ carries $\mathfrak c$ to $j\mathfrak d\,\mathfrak c$ by (6), so after division by $d$ it acts invertibly and has the indicated $N$-th power. Together with the coefficient ring this gives its endomorphism algebra, as is checked after the cyclic étale cover splits. The obstruction to determinant-one frames is the Kummer first Chern class of its determinant, up to the frame sign. Its determinant is $\operatorname{Nm}\mathfrak c$ times the determinant of the unmodified cyclic pushforward. The latter has its ordered split-basis volume form invariant under the odd cyclic permutation group and is trivial. This proves the formula. The related Kummer calculation over a ground field containing the roots of unity is [McCallum–Sharifi, Theorem 2.4](https://www.math.ucla.edu/~sharifi/publ/pairing.pdf).

## Nonvanishing for the fixed point

Let $M=E(\mathbf Q)\otimes\mathbf Z_p$. As in R2228 the first-slot local point map is one row on the rank-two module $M$, at the connected prime $\pi$. Its target is the free rank-one completed local point group. Choose a basis of this group, write the row as $p^{s_p}\ell$ with $\ell:M\to\mathbf Z_p$ surjective, and choose a primitive generator $R$ of $\ker\ell$. Its first-slot Kummer class $y_R$ is integral strict. The old finite local groups are zero in the point part, and the completed points at $\bar\pi$ belong to the opposite line. For every rational nontorsion $P$ one has $\ell(P)\ne0$, since its local elliptic logarithm is nonzero.

For ordinary Mordell–Weil classes with first entry strict, the trace
$$
              u_p(P)=\operatorname{tr}_{K,c}
                         (y_{R,c}\cup d\cup x(P))                  \tag{7}
$$
is, up to the fixed nonzero convention factor, the ordinary anticyclotomic height between the opposite projections of $R,P$. To check the local condition in this comparison, use the ordinary Bockstein for the first-order deformation in direction $d$ on the second argument. Forgetting its ordinary local data gives the global Bockstein $d\cup x(P)$, up to the sign of the deformation. In the first argument the strict local zero condition maps into the ordinary condition. The compact lift $y_{R,c}$ pairs with the forgotten global class by the same trace: this is functoriality of cup product for the maps from zero to the ordinary local complexes and from their orthogonal complexes to the full local complexes. Equivalently, in the Selmer cones the strict class has zero ordinary local components and the compact trivializations of its local restrictions supply exactly the boundary terms of compact cup. The required local $H^0$ at the removed places vanish, so the compact lift is unique. On ordinary points the Bockstein height agrees with the geometric ordinary height. These are the height construction and comparison of [Nekovář, *Selmer complexes*, §§0.16 and 11.3](https://www.numdam.org/item/AST_2006__310__R1_0/); the two opposite-slot local conditions and the anticyclotomic comparison for this curve are also detailed in [R2092](../notes/2026-12-11-the-sextic-descent-of-the-marked-point-tower-and-its-derivative-on-the-strict-mordell-weil-line.md).

In the two rational bases for the opposite CM slots the anticyclotomic height is a nonzero scalar times the alternating two-by-two determinant. This is the mixed-height theorem [R1484](../notes/2026-12-09-the-mixed-height-of-two-rational-points-and-the-ordinary-hamilton-derivative-of-the-coefficient-225-curve.md): the rational-rational block vanishes by conjugation, while the block obtained by multiplying one rational variable by $\sqrt{-3}$ is alternating by CM adjointness and has nonzero off-diagonal entry. Projecting to opposite idempotents yields the asserted determinant form. Hence (7) is nonzero, because $R$ and $P$ are independent over $\mathbf Q_p$ by $\ell(R)=0$ and $\ell(P)\ne0$. Define $h_p=v_p(u_p(P))$, a finite nonnegative integer by the integral trace. Equation (5) yields
$$
         Y_{y_{R,m}}(w_m(P))=u_p(P)\bmod p^m,\qquad
         p^{\max(m-h_p,0)}\le\operatorname{ord}(w_m(P))\le p^m.    \tag{8}
$$
This proves the fixed-point assertion even if the cyclotomic strict self-pairing vanishes. The ideals computed from (6) can differ from the primitive denominator ideals $z_m(P)$ of R2155: the latter involve the ordinary Kummer-to-Picard map, whereas (6) uses its actual radical and an anticyclotomic cup.

## The complete residual quotient and its finite-level map

Now $C$ is finitely generated of rank $1+r_p$ by R2152. Equation (8) gives a nontorsion element $w(P)$ of $C$, proving (1). With $G_p=(C/\mathbf Z_p w(P))_{\rm tors}$ one gets the exact identity
$$
 \ell\big(B_m/\langle w_m(P)\rangle\big)
                  =m r_p+\ell\big(G_p[p^m]\big)
                        \qquad (m\ge1).                            \tag{9}
$$

For (2), identify the usual first CM Selmer slot over $K$ with the full rational $\operatorname{Sel}_{p^m}(E/\mathbf Q)$ by quadratic restriction and projection; the two slots are interchanged by conjugation. Its subgroup $D_m$ is the kernel of localization in the first-slot local point group at $\pi$, cyclic of order $p^m$. Indeed at the other $p$-place its local point image is zero, the old local point images vanish, and at good places away from $S$ the unramified condition agrees with the point condition. In the finite ordinary Kummer exact sequence the old rational point subgroup is $M/p^m M$ and the quotient is $\Sha(E/\mathbf Q)[p^m]$. Its local image has index $p^{\min(s_p,m)}$ in the full local cyclic group, by the definition of $s_p$. Thus passage from the full Selmer group to $D_m$ loses at most $\min(s_p,m)$ in the length of its image in $\Sha[p^m]$. The old point kernel inside $D_m$ has length $m+\min(s_p,m)$ and contains the full cyclic group generated by $y_{R,m}$.

The character group of the quotient in (9) is the kernel on $D_m$ of evaluation at $w_m(P)$. On the displayed old cyclic subgroup this evaluation has image of length $m-\min(h_p,m)$ by (8). Consequently the remaining old point kernel has length at most $\min(s_p,m)+\min(h_p,m)$. When restricting from $D_m$ to the evaluation kernel, the loss in the image in $\Sha[p^m]$ is bounded by the index in $\mathbf Z/p^m$ of these old evaluations, of length $\min(h_p,m)$. This proves (2) for the natural composite with the usual Kummer quotient. Integrally the same argument gives an injection
$$
        \operatorname{Hom}(C/\mathbf Z_p w(P),\mathbf Z_p)
                        \longrightarrow T_p\Sha(E/\mathbf Q)
$$
with cokernel of length at most $s_p+h_p$: the integral strict old line has zero intersection with the evaluation kernel, and localization followed by old evaluation gives the two stated index bounds. The integral Kummer sequence follows by inverse limit of the finite sequences, with finite kernels. In particular the bounded-error maps at every finite precision and the lattice statement use the whole usual primary group.

Combining (2) with [R2225](../notes/2026-12-12-a-height-bound-for-ordinary-artin-coverage-and-a-linear-multiplier-criterion.md) gives
$$
 |\Sha(E/\mathbf Q)[p^m]|
 \ \le\ |B_m/\langle w_m(P)\rangle|
 \ \le\ p^{\min(s_p,m)+\min(h_p,m)}|\Sha(E/\mathbf Q)[p^m]| .
$$
For the lower bound use $|B_m|\ge p^m|\Sha[p^m]|$ and the exponent $p^m$ of $B_m$. If $s_p=h_p=0$ the finite-level map is an isomorphism for every $m$. In general (9) removes the known Mordell–Weil direction from the ordinary ideal-class quotient. Bounding the rank of the remaining quotient at infinitely many primes is still needed for the original existence assertion.
