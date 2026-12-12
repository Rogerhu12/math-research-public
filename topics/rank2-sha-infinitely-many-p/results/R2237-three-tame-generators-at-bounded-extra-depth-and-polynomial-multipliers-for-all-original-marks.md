# R2237 — Three tame generators at bounded extra depth and polynomial multipliers for all original marks

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-three-tame-generators-at-bounded-extra-depth-and-polynomial-multipliers-for-all-original-marks.md)。以下保留全部证明正文。

# Three tame generators at bounded extra depth and polynomial multipliers for all original marks

Let $E:y^2=x^3+225$, $F=\mathbf Q(\sqrt{-71})$ or $\mathbf Q(\sqrt{-239})$, and let $p$ be sufficiently large, split in $F$ and in $\mathbf Q(\sqrt{-3})$. Put $d=\dim_{\mathbf F_p}\operatorname{Sel}_p(E/\mathbf Q)$. As in [the actual tame orbit](../notes/2026-12-12-one-actual-tame-heegner-orbit-for-all-original-marks-and-conductor-independent-complete-trace-operators.md) assume $d\ge4$. In the other case $d=2$ the original usual primary is already zero. Write $\kappa_b$ for the $p^b$-Kummer map.

There are integers $c\ge0$, $K\ge1$ independent of $b$ such that at **every** thickness $b\ge1$ one can take a tame ring class extension $L/F$ with
$$
       H=\operatorname{Gal}(L/F)\simeq(\mathbf Z/p^{b+c})^3,
       \qquad
       \operatorname{res}_{L/F}\operatorname{Sel}_{p^b}(E/F)
             =\big((\mathbf Z/p^b)[H]\,\kappa_b(P_L)\big)^H.           \tag{1}
$$
Here $P_L$ is one actual Heegner point traced from the full chosen squarefree conductor. The conductor primes can all be split in $F$, inert in the CM field of $E$, and have the mutual splitting of the actual tame orbit theorem. The extension is a quotient of their product field. Its number of generators is three even when the conductor has many prime factors. In particular all original usual classes at this thickness become zero over $L$.

More precisely, take generators $\sigma_1,\sigma_2,\sigma_3$ in the displayed decomposition. For each original class a multiplier of $\kappa_b(P_L)$ giving its restriction can be chosen of the form
$$
      \sum_{0\le n_i<p^{b+c}} u(n_1,n_2,n_3)
                            \sigma_1^{-n_1}\sigma_2^{-n_2}\sigma_3^{-n_3},
       \qquad
      u(n)=\sum_{|\alpha|\le Kb} u_\alpha
                             \prod_{i=1}^3\binom{n_i}{\alpha_i} ,        \tag{2}
$$
with $u_\alpha\in\mathbf Z/p^b$ and, for $a=|\alpha|>0$,
$$
                         u_\alpha\in
                  p^{\lfloor(a-1)/K\rfloor}(\mathbf Z/p^b).
$$
Thus both the number of variables and the depth excess are bounded independently of the target thickness. The multiplier is polynomial in the three exponents in the integer-valued binomial basis. This is a bound on its description and on its high differences, not a bound on the real spectral size in the height inequality.

## Keeping a bounded number of initial coordinates

Use the [codimension-three proof](../notes/2026-12-10-all-original-finite-level-selmer-classes-in-one-compact-orbit-over-a-deep-split-field.md), with the two fields as in the [actual Heegner theorem](../notes/2026-12-10-the-actual-heegner-point-is-a-unit-times-the-integral-pfaffian-over-every-acyclic-split-field.md) and the inert-CM prescriptions of the actual tame orbit. We recall exactly which information from those proofs is used. At any sufficiently large auxiliary conductor depth $B'$ the group $G$ is a product of cyclic groups of order $p^{B'}$. At wild variable zero the alternating graph matrix has size $d+1$. Its signed Pfaffian vector $f$ times a group-ring unit is the parameter of the actual Heegner trace $P_D$ over the product field $D$. For an original class the parameter of restriction is $N_G y$, where $N_G=\sum_{g\in G}g$ and $y$ is killed by the augmented matrix modulo $p^b$. In the reduction modulo $p$, with weights $w_i=1$ for $1\le i\le d$ and $w_{d+1}=0$, the entries of the matrix have order at least $w_i+w_j$ in augmentation variables. The Pfaffians of the homogeneous matrix of those degrees generate an ideal of height at least three. We can take $B'$ arbitrarily large compared with $b$, since we will trace to a smaller extension.

The number of initial variables can be bounded in terms of $d$. Indeed start with $d$ independent row directions spanning $V$. In the construction of the larger space, a fresh direction with zero linear row contributes, by differentiation of the quadratic block along that direction on $V$, a linear map
$$
                    V\longrightarrow\operatorname{Alt}(S),
                   \qquad S=\operatorname{Sel}_p(E/\mathbf Q).
$$
Take a basis from the available list of these maps. Even if arbitrarily many directions were first used, only $d\binom d2$ are necessary. Their restrictions still span all the normal variations on $\ker l$ at each geometric point of $\mathbf P(V)$, by extension of scalars and evaluation. This works as well if row-zero directions were first formed as linear combinations: take the span of $V$ and the selected directions and restrict the matrix to that subspace. The projective intersection argument of the codimension-three proof is unchanged. Any residual linear subspace of directions gives a quotient on group variables by lifting a basis to a split matrix over $\mathbf Z_p$. Therefore after this first projection the number $m$ of variables lies between $3$ and $d+d\binom d2$. A coordinate convention $(\sigma-\sigma^{-1})/2$ or $\sigma-1$ gives the same initial forms up to its invertible tangent change.

Lift the projected alternating matrix to $\mathbf Z_p[[T_1,\ldots,T_m]]$, where $T_i$ denotes a group generator minus one. Use $B'$ large enough that the initial degrees just used are unaffected by the group relations. The Pfaffians of this lift reduce in $k[[T_1,\ldots,T_m]]$, $k=\mathbf F_p$, to generators of an ideal $I$ of height at least three: the initial ideal contains the indicated homogeneous Pfaffians, since their terms occur in degrees $d-w_i$ and all earlier terms vanish. The dimension inequality follows by passing to the associated graded for the maximal ideal (equivalently comparing the lengths of all maximal-ideal truncations).

## Three formal multiplicative variables over the actual finite field

For this step write $R_m=k[[\mathbf Z_p^m]]=k[[T_1,\ldots,T_m]]$. If $I$ has height at least three and $m>3$, a quotient by a primitive group direction preserves height at least three in $R_{m-1}$. To see this, consider the minimal primes $\mathfrak q$ of $I$ of dimension $m-3$. For any one of them
$$
          B_{\mathfrak q}
              =\{a\in\mathbf Z_p^m:[a]-1\in\mathfrak q\}
$$
is a closed $\mathbf Z_p$-submodule, by continuity, where $[a]$ denotes the group element. It is saturated: in characteristic $p$, $[pa]-1=([a]-1)^p$, and $\mathfrak q$ is prime. It is proper as $\dim R_m/\mathfrak q=m-3>0$. Therefore each is contained in a proper $\mathbf Q_p$-linear subspace after taking spans. Their finite union cannot contain the primitive vectors, an open set. Choose a primitive $a$ outside them and impose $[a]=1$. Each component of dimension $m-3$ drops dimension by at least one, and the others already have dimension at most $m-4$. In the resulting power series ring on $m-1$ variables the desired height follows. Iterating gives a split group quotient to $\mathbf Z_p^3$ on which the Pfaffian ideal contains $\mathfrak n^K$ for some $K\ge1$, where $\mathfrak n=(X_1,X_2,X_3)$.

The exponent can be taken uniform in the lifted matrix. For fixed $m$ all reduced alternating matrices with the stated initial properties form a compact space in the coefficient topology: the conditions use finitely many coefficients over the finite field. For a fixed group quotient and $K$, the inclusion $\mathfrak n^K\subset I_{\rm image}$ is open. It suffices to have the inclusion modulo $\mathfrak n^{K+1}$, by Nakayama applied to $(\mathfrak n^K+I_{\rm image})/I_{\rm image}$. A finite subcover and the finitely many values of $m$ give a common $K$. This avoids requiring any bound on $d$ relative to $p$, or a linear three-plane avoiding a projective variety over the finite field.

## A weighted relation estimate

Write $\mathcal A$ and $f$ now for the resulting alternating lift and its signed Pfaffian vector on three variables. Use bars for reduction modulo $p$. Over $k[[X_1,X_2,X_3]]$ one has
$$
                      \ker\bar f^{\,t}=\operatorname{im}\bar{\mathcal A}.
                                                                    \tag{3}
$$
Indeed $\ker\bar{\mathcal A}$ is generated by $\bar f$, by the fraction-field rank and the absence of any common prime divisor of its entries in this factorial ring. Off the closed point some Pfaffian is a unit and the corresponding even submatrix is invertible, giving exactness in (3) there. Any discrepancy at the closed point would be a finite-length submodule of the cokernel of $\bar{\mathcal A}$. That cokernel has a free resolution of length at most two by the kernel description. Over the regular local ring of dimension three its depth is at least one by the depth lemma, excluding such a submodule. This is also the local argument for the second syzygy in the codimension-three proof.

In $R=\mathbf Z_p[[X_1,X_2,X_3]]$ put
$$
        J_b=(p^b)+\sum_{j=0}^{b-1}p^j\mathfrak n^{K(b-j)+1},
                 \qquad \mathfrak n=(X_1,X_2,X_3).
$$
Then
$$
         f^t\lambda\in J_b\quad\Longrightarrow\quad
          \lambda(0)\in\operatorname{im}\mathcal A(0)\bmod p^b .
                                                                    \tag{4}
$$
In fact $\bar f^{\,t}\bar\lambda\in\mathfrak n^{Kb+1}$, and
$\mathfrak n^{Kb+1}\subset \mathfrak n^{K(b-1)+1}(\bar f_i)_i$ by the uniform inclusion. Subtract a vector $\bar h$ in $\mathfrak n^{K(b-1)+1}$ to obtain an exact relation in characteristic $p$. By (3) lift this to
$$
                 \lambda=\mathcal A v+h+p\lambda',
                           \qquad h\in\mathfrak n^{K(b-1)+1}R^{d+1}.
$$
Here the tensor weights of the first projection are no longer needed. For $b=1$ this proves the assertion. For $b>1$ we have $p f^t\lambda'\in J_b+\mathfrak n^{K(b-1)+1}$, by the exact Pfaffian identity. Dividing the ideal condition by $p$ gives $f^t\lambda'\in J_{b-1}$, as is seen by comparing individual coefficients. Induction proves (4).

Choose $c$ so large that $p^{c+1}>K$. Take $B=b+c$ and take the initial depth $B'\ge B$ as large as necessary above. Then
$$
                  (1+X_i)^{p^B}-1\in J_b\qquad(i=1,2,3).              \tag{5}
$$
For $1\le j\le p^B$ the coefficient has valuation at least $B-v_p(j)$. If $v_p(j)\le c$ this is at least $b$. If $v_p(j)=c+t$ with $t\ge1$, the valuation is at least $b-t$ and the degree $j\ge p^{c+t}>Kt$ since $p^{t-1}\ge t$. These are precisely the two ways to enter $J_b$. In particular $R/J_b$ is a quotient of $R_H=(\mathbf Z/p^b)[H]$, with $H$ the three-generator quotient truncated at depth $B$. The use of $J_b$ allows the depth excess to be constant rather than increasing with the number of digits.

## Actual trace and a controlled representative

Let $L$ be the fixed field of $\ker(G\to H)$ in $D$, and $P_L=\operatorname{Tr}_{D/L}P_D$. For the projected unit $v$ of the actual Heegner theorem write $g=v f$ in $R_H^{d+1}$, also taking its image in $R/J_b$. Fix an original parameter $y$ as above. On the submodule of $R/J_b$ generated by the entries of $g$ define a scalar functional by
$$
             \lambda^t g\longmapsto \lambda(0)^t y
                                      \quad\text{in }\mathbf Z/p^b.
$$
It is well defined: the unit is invertible, (4) applies to any lifted relation, and $y$ is killed by $\mathcal A(0)$, which is alternating. Extend this $\mathbf Z/p^b$-linear functional to all of $R/J_b$. For example, identify the values with $p^{-b}\mathbf Z/\mathbf Z$ and extend the additive character to the finite group, whose exponent divides $p^b$. Such extension follows successively by adjoining one cyclic generator and solving the resulting multiple equation in $\mathbf Q/\mathbf Z$. Denote its pullback to $R_H$ by $\varphi$.

The element $u=\sum_{h\in H}\varphi(h)h^{-1}$ has
$$
                             u g=N_H y.
$$
Indeed the identity coefficient in $\lambda^t u g$ is $\varphi(\lambda^t g)=\lambda(0)^t y$, the identity coefficient in $\lambda^t N_H y$. Testing all translates in every coordinate proves the equality. Finally $\varphi(\sigma_1^{n_1}\sigma_2^{n_2}\sigma_3^{n_3})$ expands exactly as (2), with $u_\alpha=\varphi(X^\alpha)$. The degree bound follows from $\mathfrak n^{Kb+1}\subset J_b$. For $1\le a\le Kb$ the monomial $p^{b-\lfloor(a-1)/K\rfloor} X^\alpha$ belongs to $J_b$, giving the stated divisibility.

To verify the interpretation in actual points without any choice of lifts of a quotient graph, send the equality back to $(\mathbf Z/p^b)[G]$ by the additive map taking each group element to the sum of all its lifts. This sends $N_H$ to $N_G$ and takes products with a projected parameter to products with its original parameter. Thus for any group-ring lift $\widetilde u$,
$$
                  \widetilde u\, N_{\ker(G\to H)}\, v_D f_D(0)=N_G y,
$$
where $0$ here denotes specialization at the wild origin in the initial graph. The left side is the restriction of $u\kappa_b(P_L)$, by the actual trace and Kummer functoriality. Restriction from $L$ to $D$ on coefficient cohomology is injective since $E(D)[p]=0$ as in the actual tame orbit theorem. This proves the required representation over $L$. Conversely an invariant in the orbit over $L$ restricts to a $G$-invariant in the actual orbit over $D$, so belongs to the image of the original Selmer group by that theorem and injectivity. This proves (1). The initial full conductor depth can be taken to satisfy all depth hypotheses of that theorem even though the final quotient has smaller depth.

The existence of (1) uses the true tame points, not just an element of the compact Selmer group. The resulting degree has valuation $3b+O_p(1)$. The transfer lower bound for two independent original classes in the actual tame orbit theorem is $b-O_p(1)$. In particular the new degree alone does not contradict the existence of those classes. Formula (2) constrains all their multipliers simultaneously to a module of bounded-degree growth, but the binomial values range over long intervals and their archimedean size still requires an estimate to force finiteness.
