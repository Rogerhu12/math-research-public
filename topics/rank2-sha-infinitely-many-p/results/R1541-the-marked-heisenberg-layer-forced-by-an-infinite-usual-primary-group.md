# R1541 — 整个通常主部无限强制的原Heisenberg层

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-09-a-marked-heisenberg-quotient-of-the-unramified-tower-and-the-square-of-the-original-cm-character.md)。以下保留全部证明正文。

# A marked Heisenberg quotient of the unramified tower and the square of the original CM character

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, and let $p$ be a sufficiently large inert rational prime. Write $\mathcal O=\mathcal O_{K_p}$, $S_n=\mathcal O/p^n$, $V_n=K(E[p^n])$, and $G_n=\operatorname{Gal}(V_n/K)$. Fix a CM basis and write $\alpha:G_K\to\mathcal O^\times$ for the character on $T=T_pE$. The local Lubin–Tate action makes $G_n=S_n^\times$. Let $b$ be the usual $\mathbf Z_p$-corank of $\Sha(E/\mathbf Q)[p^\infty]$. It is even by $p$-parity and the sign $+1$.

Let $x$ be the primitive generator of the strict Mordell–Weil line. In terms of the normalized local logarithms $u_P,u_Q$ of $P=(-6,3)$ and $Q=(6,21)$, one can take $p^{-\min(v_pu_P,v_pu_Q)}(u_Q P-u_P Q)$. Multiplication by an $\mathcal O$-unit gives the same fields. Restriction of $x\bmod p^n$ to $V_n$ cuts out an everywhere unramified extension $X_n/V_n$ of group $S_n$, inside the simultaneous $p^n$-division fields of the two actual points. This strict lattice and the rank formula
$$
         \operatorname{rank}_{\mathcal O}\operatorname{Sel}_{\rm str}(K,T)=1+b
$$
are proved in [the division-field calculation](../notes/2026-12-09-the-first-two-higher-class-group-fitting-ideals-on-the-division-fields-and-finiteness-of-the-whole-usual-primary-group.md). Saturating the local kernel preserves its injection modulo $p$ in the global Kummer lattice.

Suppose $b>0$ and put $d=b-1$. At every $n$ there is an everywhere unramified extension $L_n/V_n$ with group
$$
 {\cal H}_d(S_n)=
 \left\{\begin{pmatrix}1&a&z\\0&1&v\\0&0&I_d\end{pmatrix}:
          a\in S_n,\quad v,z\in S_n^d\right\}.                       \tag{1}
$$
All primes above $2,3,5,p$ split completely in this extension. The first entry $a$ is the prescribed character cutting out $X_n$. The fields are compatible in $n$. The two adjacent sets of entries have character $\alpha_n$; the central entries have character $\alpha_n^2$. In particular the case $b=2$ already forces a full Heisenberg group of order $p^{6n}$ at depth $n$.

There is a consequence involving only ordinary ideal classes in the explicitly specified $X_n$. Choose compatible cocycles representing $x$. Their two-dimensional upper triangular representation identifies $\operatorname{Gal}(X_n/K)$ with $S_n\rtimes G_n$. Use its diagonal copy of $G_n$ and let $I_x$ be the augmentation ideal of $\mathbf Z[\operatorname{Gal}(X_n/V_n)]$. Then for every $n$
$$
 S_n\otimes_{\mathbf Z[G_n],\,\alpha_n^2} I_x\mathrm{Cl}(X_n)
                         \ \twoheadrightarrow\ S_n^{\,d},             \tag{2}
$$
whereas
$$
 S_n\otimes_{\mathbf Z[G_n],\,\alpha_n^2}\mathrm{Cl}(V_n)=0.         \tag{3}
$$
Conjugating the chosen diagonal complement when one changes the cocycle gives isomorphic modules. Thus failure of the marked quotient (2) with $d=1$ at even one depth suffices for finiteness of the whole usual primary group. Its failure for an unbounded set of study primes remains unknown.

## The two adjoint summands

Put $Z=\mathcal O(\alpha^2)$ and $Z'=\mathcal O(\alpha^c/\alpha)$, so $Z'=\operatorname{Hom}_{\mathcal O}(Z,\mathcal O(1))$ by the Weil pairing. The trace pairing identifies the $\mathbf Z_p$-linear Tate dual in Poitou–Tate with this convention since $\mathcal O/\mathbf Z_p$ is unramified. After extending coefficients to $\mathcal O$, induction to $\mathbf Q$ realizes $Z$ as one two-dimensional summand of $\operatorname{ad}^0(T_pE)(1)=\operatorname{Sym}^2(T_pE)$, and $Z'$ as one two-dimensional summand of $\operatorname{ad}^0(T_pE)$. Indeed the two CM characters over $K$ are $\alpha,\alpha^c$, and the trace-zero off-diagonal characters before twisting are their two ratios. These integral decompositions are valid for $p>3$.

For clarity, the required vanishing is integral on both sides. Apply Diamond–Flach–Guo to the fixed normalized newform of $E$. Their exceptional residual irreducibility condition holds for large inert $p$: over the quadratic subfield of $\mathbf Q(\mu_p)$ the representation still has a nonscalar norm-one Cartan on restriction to $K$, and an element outside $G_K$ interchanges its two distinct characters. The quadratic subfield is different from $K$, and the norm-one Cartan is in the kernel of the cyclotomic character. Fixed level and weight exclusions remove only finitely many primes. Theorem 2.7 gives rational $H^1_f=0$ for both the adjoint and its Tate twist. Theorem 0.2 (Theorem 3.7) bounds the discrete adjoint Selmer group by the valuation of a fixed nonzero congruence ideal, with the auxiliary set the fixed primes of the level. Hence that group is zero away from finitely many primes. Their finite duality (56), using the preceding rational vanishing, gives the same assertion for the discrete Tate-twisted adjoint. Shapiro and the direct summands now give $H^1_f(K,Z[1/p]/Z)=H^1_f(K,Z'[1/p]/Z')=0$. [Diamond–Flach–Guo, §§0.3, 2.6, Theorems 2.7 and 3.7, and (56)](https://www.numdam.org/item/10.1016/j.ansens.2004.09.001.pdf)

Take $\Sigma$ to consist of the places over $2,3,5,p$ and infinity, using Tate-modified cochains at infinity. At each of the three old rational primes the CM character over $K$ is nontrivial on inertia of order divisible by three, which persists on both $Z$ and $Z'$ because $\alpha^c$ there is $\alpha^{-1}$. For $2,3$ the old conductors of $E_{225}$ are computed in [the marked Hamilton–Robert norm](../notes/2026-12-09-a-fixed-hamilton-shell-whose-isogeny-norm-gives-the-original-robert-function-on-the-curve-with-coefficient-225.md). At $5$ the cubic twist by $15$ has nontrivial tame cubic inertia. At $p$ the tame characters on $Z/p,Z'/p$ are respectively the square of the fundamental character and its $(p-1)$st power, both nontrivial. Thus all local invariants of these residual modules and their Tate duals vanish at the finite places of $\Sigma$.

For either $B=Z$ or $Z'$ the strictly locally zero group $H^1_{\rm str}(K,B/p)$ injects into the discrete finite Selmer group just shown to be zero. Global $H^0(K,B[1/p]/B)=0$ gives injectivity on cohomology, and zero local restriction lies in the finite condition at each place of $\Sigma$. The same argument works at every depth. Global duality and vanishing of local $H^2$ then give $H^2(G_{K,\Sigma},B/p)=0$. The global Euler characteristic over the imaginary quadratic field gives $\dim_{\mathcal O/p}H^1(G_{K,\Sigma},B/p)=1$. Passing to the integral complex gives $H^2(G_{K,\Sigma},B)=0$ by Nakayama and $H^1(G_{K,\Sigma},B)$ free of rank one by reduction and vanishing of $H^0$ modulo $p$. In particular
$$
 H^1_c(K,Z)=0,\qquad H^2_c(K,Z)\simeq\mathcal O.                    \tag{4}
$$
Here compact support means the shifted mapping fiber of restrictions in the convention giving the usual long localization sequence, equivalently $\operatorname{Cone}(C^\bullet(G_{K,\Sigma},Z)\to\bigoplus_{v\in\Sigma}C^\bullet(K_v,Z))[-1]$. In degree one it gives the strict group because the local $H^0$ vanish. In degree two use its Poitou–Tate dual $H^1(G_{K,\Sigma},Z'[1/p]/Z')$, which is $K_p/\mathcal O$ by the preceding calculation.

To obtain (3), an equivariant unramified homomorphism out of $G_{V_n}$ into $Z/p^n$ descends by Sah's lemma for the central tame scalar on $G_n$. At $p$ its unramified local restriction vanishes, since it has to be fixed by the nontrivial scalar acting on $Z/p^n$. The same argument applies to local inertia of the old division field at $2,3,5$, using its nontrivial cubic scalar. At the remaining finite primes the class is unramified downstairs. This gives a strictly locally zero class in the group considered above. Class field theory and the elementary-divisor theorem over $S_n$ prove (3).

## The global lift with a prescribed first entry

Put $M=H^1_c(K,T)=\operatorname{Sel}_{\rm str}(K,T)$; again the old and $p$ local invariants vanish. There is an exact sequence determined by the actual cocycle $x$,
$$
 0\longrightarrow Z\longrightarrow T_x\longrightarrow T\longrightarrow0,
 \qquad
 g|_{T_x}=\begin{pmatrix}\alpha(g)^2&\alpha(g)x(g)\\0&\alpha(g)\end{pmatrix}.
$$
The connecting map $\partial_x:M\to H^2_c(K,Z)$ has target of rank one by (4). Its kernel is saturated of rank at least $b$. It contains $x$: in the three-dimensional extension with both adjacent entries $x(g)$ the upper-right entry $x(g)^2/2$ supplies a lift. This is the symmetric-square formula for unipotent translations; every local coboundary for $x$ gives a split lift using the same formula. Since $x$ is primitive, we may extend $x$ by $d=b-1$ elements $y_1,\ldots,y_d$ to a partial basis of $M$ in this kernel. By exactness they lift to $H^1_c(K,T_x)$. Their cocycle columns give a representation with diagonal blocks $\alpha^2,\alpha,I_d$ and adjacent entries $\alpha x,(y_1,\ldots,y_d)$. Every local restriction of this representation is conjugate to its diagonal at the finite places of $\Sigma$: first split $x$, then use the strict triviality of each lifted column as a $T_x$-cocycle. Outside $\Sigma$ it is unramified. Reduction modulo $p^n$, restricted to $G_{V_n}$, therefore gives the claimed splitting and ramification properties.

For surjectivity the entries $x,y_1,\ldots,y_d$ are independent modulo $p$ in global degree-one cohomology. Indeed reduction of $M/p$ injects in compactly supported degree one with residual coefficients, and this injects in ordinary cohomology by local $H^0=0$. Restriction to $V_n$ preserves this independence at depth one by Sah's lemma on $G_n$. The joint adjacent image in $S_n^{d+1}$ is stable under $\alpha_n(G_n)=S_n^\times$, hence is an $S_n$-submodule. Residual independence and Nakayama give the whole module. Commutators of the translations $(a,0)$ and $(0,v)$ fill every central vector $av$, proving (1) integrally at every $n$. The construction uses single integral cocycles throughout.

Over $X_n$ the group in (1) reduces to the abelian subgroup $a=0$ with coordinates $(v,z)$, hence it is a quotient of $\mathrm{Cl}(X_n)$. Conjugating by a lift of $a$ sends $(v,z)$ to $(v,z+av)$. Differences under this action fill the whole $z$-module, giving a surjection from $I_x\mathrm{Cl}(X_n)$ onto $S_n^d$. On $z$ the diagonal $G_n$ acts by $\alpha_n^2$. This proves (2), with its actual augmentation factor. Transfer of a base ideal from $V_n$ is fixed under $\operatorname{Gal}(X_n/V_n)$ and contributes zero after applying this augmentation ideal.

The fields $V_n$ in (1) grow with $n$. The proof establishes the marked nonabelian extension over the division tower from an infinite primary group. The adjoint vanishing on $V_n$ controls the homogeneous central class, while the lifted upper-right cocycle has an inhomogeneous coboundary. A separate bound on (2) for infinitely many study primes would complete the application.