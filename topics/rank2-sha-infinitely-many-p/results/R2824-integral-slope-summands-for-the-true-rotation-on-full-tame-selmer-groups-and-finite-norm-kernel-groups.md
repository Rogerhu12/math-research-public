# R2824 — Integral slope summands for the true rotation on full tame Selmer groups and finite norm-kernel groups

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-integral-slope-summands-for-the-true-rotation-on-full-tame-selmer-groups-and-finite-norm-kernel-groups.md)。以下保留全部证明正文。

# Integral slope summands for the true rotation on full tame Selmer groups and finite norm-kernel groups

Let $A:y^2=x^3+225$, $K=\mathbf Q(J)$ with $J=\sqrt{-3}$, and let $p$ be any sufficiently large prime. Set
$$
 D=\Sha(A/\mathbf Q)[p^\infty],\quad c=2+\operatorname{corank}_{\mathbf Z_p}D,
 \qquad d=\dim_{\mathbf F_p}\operatorname{Sel}_p(A/\mathbf Q).
$$
For $e\ge1$ put $m_e$ equal to the multiplicity of $p^e$ as an elementary divisor of $D/D_{\rm div}$. Thus $d=c+\sum_e m_e$. Prescribe any $a\ge1$ and choose one split conductor $s$ by the [flagged single-prime theorem](../notes/2026-12-12-one-mixed-split-heegner-point-reads-all-original-primary-elementary-divisors-at-any-prescribed-finite-set-of-primes.md), with residual Frobenius $-1$ and old local splitting, supporting an angular quotient of order $p^a$. No lower bound on $a$ in terms of the $m_e,e$ is required. Let $L_j/K$ be its coordinate field of degree $p^j$, let $k_j$ be the reflection subfield, $S_j=\operatorname{Res}_{k_j/\mathbf Q}A$ and $H_j=\ker(N:S_j\to A)$ for $1\le j\le a$.

The real rotation
$$
                    z=J\,\frac{\sigma-1}{\sigma+1}
$$
is a genuine prime-to-$p$-denominator endomorphism of each real restriction and norm kernel. Indeed on the odd cyclic orbit $1+\sigma$ has inverse $\frac12\sum_{i=0}^{p^j-1}(-\sigma)^i$, and conjugation inverts $\sigma$ and negates $J$. The integral rational endomorphism $J(\sigma-\sigma^{-1})$ differs from $z$ by a unit of the real rotation order, so all images and kernels of the powers below also give those of this integral endomorphism.

**Theorem.** There is one free $\mathbf Z_p$-module $W$ of rank $d$ with an operator $Z$, representing $z$ for all the displayed identifications at this $s$, and an integral $Z$-stable decomposition
$$
 W=W_\infty\oplus\bigoplus_{e\ge1}W_e,\quad
 \operatorname{rank}W_\infty=c,\quad \operatorname{rank}W_e=m_e,\quad
       Z|_{W_\infty}=0,\qquad Z|_{W_e}=p^e U_e,\quad U_e\in\mathrm{GL}(W_e).
                                                                        \tag{1}
$$
The full actual groups, in their natural dual convention (reversing the rotation orientation has the same powers of ideals), are
$$
 \begin{split}
  \operatorname{Sel}_{p^\infty}(A/k_j)^\vee
       &= W/(p^j ZW)
        \ \simeq W_\infty\oplus\bigoplus_e W_e/p^{e+j}W_e,\\
              \Sha(H_j/\mathbf Q)[p^\infty]^\vee
       &=W/p^j W .
 \end{split}                                                           \tag{2}
$$
The entire usual $\Sha(H_j/\mathbf Q)$ is finite, and $H_j$ has rank zero. The second line uses the full connected norm kernel with its integral Tate lattice. In particular on that finite group, the kernel of the $b$-th rotation power for $b\ge1$ has elementary lengths $j$ on $c$ coordinates and $\min(j,be)$ on the $m_e$ coordinates at each $e$; the image has lengths $\max(0,j-be)$ on those finite slots. On the reduced primary of $A/k_j$ each original finite length $e$ becomes $e+j$, and the $b$-th power has kernel lengths $\min(e+j,be)$ on that slot. The assertions for finite dual groups determine the same kernel and image types on the groups themselves, by (1). The flag primes can be chosen for any finite collection of different $p,a$ simultaneously with the same $s$.

## The real rotation ring and the actual local conditions

For $n=p^j$ put
$$
 \nu_j(z)=\sum_{\ell\ge0}\binom{n}{2\ell+1} J^{-2\ell}z^{2\ell},
              \qquad \mathcal R_j=\mathbf Z_p[z]/(z\nu_j(z)).
$$
The sum stops at $2\ell+1=n$, the last coefficient is a unit, and $\nu_j(0)=n$. Writing $\sigma=(J+z)/(J-z)$ gives the relation from $\sigma^n=1$. This $\mathcal R_j$ is the actual real order $( (\mathcal O_K\otimes\mathbf Z_p)[C_n])^c$. After the unramified quadratic étale coefficient extension it is the full angular group algebra: modulo $p$ the change between $z$ and $X=\sigma-1$ starts with a unit linear term, and both sides are free of degree $n$. Descent proves the real statement, also when the coefficient quadratic algebra is split. The norm element $N_n=\sum_{i=0}^{n-1}\sigma^i$ generates the same ideal as $\nu_j$ in $\mathcal R_j$: both are supported on the trivial rational factor, with the same value $n$ there. Multiplication by $z$ identifies the real quotient $\mathcal R_j/(\nu_j)$ with the real augmentation ideal.

Use the usual compact complex over $\mathcal R_a$ of the Tate lattice of $S_a$ (here $S_a$ denotes the restriction abelian variety). After the unramified étale extension, Shapiro and the two CM characters give [the integral angular Selmer presentation](../notes/2026-12-12-an-integral-alternating-presentation-of-the-actual-angular-selmer-complex-over-every-regular-group-ring.md) in the marked coefficient component over $K$. More explicitly, restricting the real permutation lattice times $T_pA$ to $K$ splits the two CM coefficient lines after coefficient extension; conjugation exchanges them and inverts the rotation. The resulting induced representation over $\mathbf Q$ and its finite local conditions have precisely the stated Shapiro complex. Perfection and the amplitude in degrees one and two descend faithfully flatly. Over the local real ring take a minimal free square matrix $M$ of size $d$. Its cokernel is the Pontryagin dual of the usual discrete Selmer group, by compact Poitou–Tate with the product polarization. The augmented integral kernel and cokernel have free rank $c$ and the positive Smith exponents of $M(0)$ are the $e$ with multiplicities $m_e$, by the usual Kummer sequence.

Projecting to $\mathcal R_j$ gives the actual complex for $S_j$. Projecting to $\mathcal R_j/(\nu_j)$ gives the complex for a full norm factor. To check the lattice, over $K$ the norm kernel on Tate modules is the augmentation ideal and the quotient by the diagonal is the regular lattice modulo $N_n$. Multiplication by $J(\sigma-\sigma^{-1})$ carries the latter isomorphically onto the former at $p$ and descends to $\mathbf Q$. The abelian varieties are dual via the product polarization; this prime-to-$p$ identification removes any difference between their ordinary primary groups. Equivalently use real multiplication by $z$ above. For coefficient change of the finite local conditions, all places above $p$ and the finite fixed bad set are split in the new angular extension over $K$, so their complexes tensor the ordinary bottom finite conditions. At the new conductor the residual local cohomology is zero by Frobenius $-1$ and local duality, and successive extensions of the residual coefficients remain acyclic. At remaining good places use the unramified Frobenius complex, which commutes with projection of the regular coefficient lattice. The same checks apply to the dual quotient lattice. These facts give derived coefficient change of the usual global complex, including on the nonsemisimple integral norm quotient; one may check over the unramified étale coefficient extension by the same Shapiro identification. The second cohomology is the dual usual discrete Selmer group of the dual variety. Its point part vanishes for the norm variety: at every primitive order up to $p^a$ the selected first obstruction is invertible, hence the rational Bloch–Kato group vanishes and the central value is nonzero by [the rank-zero converse calculation](../notes/2026-12-12-a-rank-zero-converse-produces-single-prime-toric-periods-of-exact-selmer-order-without-a-prior-successful-direction.md) and [the high-order pure coordinate argument](../notes/2026-12-12-a-point-stable-mixed-cm-tower-with-a-prescribed-coordinate-at-every-sufficiently-large-degree-prime.md). The real factors have finite full usual groups by rank-zero CM finiteness and the finite isogeny decomposition.

## An integral operator from the lift of the real matrix

Lift the entries to $\widetilde M(z)=M_0+zM_1+z^2 M_2+\cdots$ in $\mathbf Z_p[[z]]$, with $M_0$ the exact augmentation. A polynomial lift suffices. Here $M_0=0\bmod p$ by minimality. The matrix $M_1\bmod p$ is invertible and its first pairing restricts nondegenerately to all flags of liftable bottom and dual classes. Over the CM coefficient extension this is precisely the paired first connecting map prescribed at $s$, scaled by a unit for the real parameter. These assertions are invariant under changes of the two minimal bases: new derivative terms multiplying the constant differential vanish modulo $p$, and the constant basis changes transport kernel and dual flags. Altering a lift by the real cyclic relation changes the linear coefficient by a multiple of $p^a$. No formal lift of a Galois representation is asserted.

Let $W=\operatorname{coker}\widetilde M$ over $\mathbf Z_p[[z]]$. Its reduction modulo $p$ is the cokernel of $z$ times an invertible matrix, so is $\mathbf F_p^d$, with injective reduced differential. The snake lemma gives $W[p]=0$. The determinant is distinguished of degree $d$ up to a unit, hence Weierstrass preparation and the adjugate show that $W$ is finitely generated over $\mathbf Z_p$. It is therefore free of rank $d$, with the images of the standard constant basis as a basis. Write $Z$ for the matrix of $z$ in these coordinates, so $Z=0\bmod p$. The columns of the relation give
$$
              0=M_0+Z M_1+Z^2M_2+\cdots,\qquad
       Z=-M_0(M_1+ZM_2+Z^2M_3+\cdots)^{-1}.                            \tag{3}
$$
The parenthesis is invertible modulo $p$. Thus the Smith valuations of $Z$ are exactly the positive exponents $e$ with multiplicities $m_e$ and $c$ infinite Smith valuations. This statement alone would not determine all powers of $Z$.

The characteristic polynomial $\det(zI-Z)$ equals $\det\widetilde M(z)$ up to a formal unit. Indeed $W$ also has presentation $zI-Z$: evaluation of a series at $Z$ converges, and division of $z^i-Z^i$ by $zI-Z$ (in matrix form) shows that the kernel of evaluation is generated by the columns of $zI-Z$. Alternatively use Weierstrass division by the characteristic polynomial and the standard polynomial presentation of a finite free module with an operator. The two zeroth Fitting ideals coincide.

We specify why the Newton slopes are also exactly the Smith slopes, even for a small $a$ and very large finite elementary lengths. Put $M_0$ into Smith form by constant left and right changes over $\mathbf Z_p$. At degree $k$ in its lifted determinant at least $d-k$ constant entries must be kept, so the coefficient valuation is at least the sum of the $d-k$ shortest Smith lengths, with infinity for an impossible choice. At a break between complete groups of equal finite lengths the unique constant subset attaining the sum consists of those shortest entries. In degree $k$ the remaining term of that valuation is the determinant of the residual tangent between the remaining kernel flag coordinates and their dual flag. It is a unit by our choice of $s$. The same applies at $k=c$ using the free flags and at $k=d$ using all residual coordinates. No terms below degree $c$ occur. Thus all the lower polygon vertices occur integrally for the **lifted** matrix, exactly as in the coefficient proof of the flagged point theorem, now using determinants in the real bases. This argument does not attempt to recover a very large coefficient valuation by reducing an arbitrary representative of a toric scalar modulo a small $p^a$. Multiplying by a formal unit preserves the positive-root valuations and the order at zero. The $d$ eigenvalues of $Z$, over a splitting field, have the same valuations as its Smith entries, counting zero eigenvalues at infinity.

## Integral splitting and the genuine finite quotients

Here is the elementary integral splitting consequence. Divide $Z$ by its smallest finite Smith power $p^e$. The scaled matrix is integral, its residual rank is $m_e$, and precisely $m_e$ eigenvalues are units by the characteristic polynomial valuations. Over $\mathbf F_p$ its invertible Fitting part has dimension $m_e$, and the remaining nilpotent part has rank zero because the total residual rank was already exhausted. Lift the decomposition by Hensel factorization of the characteristic polynomial into the relatively prime residual factors supported at zero and away from zero, using Bézout idempotents. This splits off an integral invariant summand on which $Z/p^e$ is invertible. The Smith lengths and eigenvalue valuations on the complementary summand are the remaining ones. Repeat through all finite lengths. The final summand has only infinite Smith lengths and hence zero operator, proving (1). If there are no finite lengths, (3) already gives $Z=0$. The decomposition and the formal lift may depend on choices; the kernel and image types of every actual endomorphism asserted here do not.

For every $j$ one has $\nu_j(Z)=p^j$ times an invertible integral matrix. In fact its constant is $p^j$, and in the term of positive degree $2\ell$ division of the coefficient by $p^j$ costs at most $v_p(2\ell+1)$ by the binomial identity. The factor $Z^{2\ell}$ supplies at least $2\ell$ powers of $p$. Every such term after division is zero modulo $p$. Taking cokernels after coefficient projection is right exact. The full real layer gives $W/(Z\nu_j(Z))$ and the norm lattice gives $W/\nu_j(Z)W$. Their identifications with (2), including the induced actual rotation, follow. The dual of multiplication by a real rotation may introduce the orientation change $\sigma\leftrightarrow\sigma^{-1}$; it preserves the ideals of every power and the stated elementary divisors. On $W_e$ a rotation power has image given by multiplication by $p^{be}$, up to an automorphism. This proves all kernel and image formulas. On the first line of (2), Kummer identifies the finite reduced part of the discrete Selmer group with $D(k_j)/D(k_j)_{\rm div}$ because the rational point contribution is divisible. On the second line the whole auxiliary primary is homocyclic of rank $d$, including when some original lengths exceed $a$.

Thus the stable reduction of a genuine finite rotation at all exponents can be arranged to reflect every original finite elementary length and its multiplicity, as well as its zero operator on the original compact free directions. For comparison the [higher wild reflection calculation](../notes/2026-12-11-the-original-selmer-group-at-every-finite-exponent-inside-the-complete-primary-group-of-rank-zero-reflection-trace-kernels.md) realizes a different fixed operator on selected inert wild norm factors; here the entire split tame coordinate at either study-prime type admits the integral splitting (1). The size of the zero-operator summand still includes the unknown original divisible corank.
