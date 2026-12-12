# R2321 — Determinants of evaluation and pairwise descent give actual reduced norms at every odd depth

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-determinants-of-evaluation-and-pairwise-descent-give-actual-reduced-norms-at-every-odd-depth.md)。以下保留全部证明正文。

# Determinants of evaluation and pairwise descent give actual reduced norms at every odd depth

The [integral marked cycle](../notes/2026-12-12-the-integral-relative-zero-cycle-of-a-sha-torsor-its-norm-kernel-and-universal-incidence.md) vanishes in the Chow group itself at every depth. We give an explicit reduced-norm construction. It works beyond the prime-index case of the [semiabelian identity](../notes/2026-12-12-every-centered-rank-one-isogeny-test-on-the-fixed-elliptic-square-vanishes-by-a-semiabelian-norm-identity.md) and does not use a converse to the norm–cup implication. In particular it does not require a hypothesis on a higher Rost kernel.

## A statement over arbitrary characteristic-zero fields

Let $T$ be a torsor of an elliptic curve $E$ over a field $F$ of characteristic zero. Choose a line bundle $\mathcal L_0$ of odd degree $n\ge3$ on $T$ and identify $\operatorname{Pic}^n_{T/F}=E$ using this bundle. Write
$$
     \delta:E(F)\longrightarrow\operatorname{Br}(F)
$$
for the obstruction on degree-zero classes of $T$. Take $R,S\in\ker\delta$ and any $x\in E(F)$. Put $D$ equal to the division algebra in class $\delta(x)$, $H=F(E_y)$ and $f(y)=x+ny$. Write $u(a)=[a]-[O]$ as a divisor, over the field of definition of $a$. The divisor
$$
              f^*([R]-[S])-n([R]-[S])                                  \tag{1}
$$
is principal by the dual isogeny. For any function $h$ with divisor (1), we prove
$$
              h\in F^\times\operatorname{Nrd}(D_H^\times).                \tag{2}
$$
If the leading coefficient of $h$ in a uniformizer at $O$ is one, it is an actual reduced norm. Indeed, over $F((t))$ the initial coefficient of a reduced norm is the reduced norm of the initial coefficient in $D((t))$, as in the normalized injection of the preceding note. Changing $D$ to its opposite has no effect.

Let $\mathcal N$ denote the subgroup of divisors on $E_y$ of the form $\operatorname{div}(\operatorname{Nrd} d)$ for $d\in D_H^\times$. For any finite $L/F$ splitting $D$, the pushforward of a principal divisor over $L$ lies in $\mathcal N$, by the reduced norm principle ([Hu and Wu, Section 2](https://arxiv.org/abs/1904.03635)). Also $n$ times every principal divisor lies in $\mathcal N$. In fact the obstruction has index dividing $n$, by taking sections of the geometric line bundle of class $\mathcal L_0+x$ as below.

## One evaluation determinant for each divisor

Choose a reduced effective divisor $D_R$ of class $\mathcal L_0+R$ on $T$. Such a divisor exists over $F$ by base point freeness, characteristic zero and infinitude of $F$. Likewise choose $D_S$. Set
$$
    g:T\to E,\qquad t\longmapsto n[t]-\mathcal L_0
$$
using the Picard scheme. The Poincaré bundle $\mathcal P$ on $E\times E$ is normalized so that its restriction at $a$ on the first factor has class $u(a)$ on the second. Write $\mathcal M$ for a geometric line bundle of class $\mathcal L_0+x$ on $T$, with descent isomorphisms up to scalar. The scalar two-cocycle represents $\delta(x)$ up to convention. Work on $T\times E_y$ with
$$
        \mathcal M_y=\mathcal M\otimes(g,\mathrm{id})^*\mathcal P .
$$
This notation suppresses the first projection. The family has class $\mathcal L_0+x+ny$ because $g$ has linear part $[n]$. It has the same scalar descent cocycle as $\mathcal M$. All uses of twisted spaces below mean ordinary vector spaces after a common finite Galois splitting extension, with these descent isomorphisms. Homomorphisms between spaces with the same cocycle have honest descent. In particular the endomorphism algebra of a descended-up-to-scalar space of dimension $n$ is central simple of degree $n$ in the indicated class up to sign. Two such spaces of equal dimension are isomorphic respecting descent. Indeed their Hom space descends and invertibility cuts out a nonempty open in that affine space over the infinite field $F$. These facts apply in particular to $H^0(T,\mathcal M)$ of geometric dimension $n$.

The evaluation maps on the parameter curve are
$$
       e_R:W\longrightarrow B_R,\qquad
       W_y=H^0(T,\mathcal M_y),\qquad
       (B_R)_y=H^0(D_R,\mathcal M_y|_{D_R}).
$$
All spaces have geometric rank $n$, by positive degree and by the length of $D_R$. The determinant of $e_R$ has divisor precisely $f^*[R]$. Its vanishing locus consists of the parameters where $\mathcal M_y(-D_R)$ is trivial. At each such parameter the kernel and cokernel are one-dimensional, identified with $H^0(\mathcal O_T)$ and $H^1(\mathcal O_T)$ geometrically. The derivative from kernel to cokernel sends the constant section to its obstruction to a first-order lift. This is the tangent class of $y\mapsto \mathcal M_y(-D_R)$ in the Picard scheme. Explicitly the differences between first-order local lifts of $1$ are the infinitesimal parts of the transition functions. The tangent map is multiplication by $n$, hence nonzero. This proves multiplicity one everywhere.

For each closed $t$ in $D_R$, put $L_t=F(t)$. This field splits $D$ because $T$ has a point over it. On this component the evaluation target is the fixed twisted line $\mathcal M|_t$ tensored with $\mathcal P_{g(t)}$ in the $y$ variable. Divide by an $L_t$-rational meromorphic section of the latter of divisor $u(g(t))$. Over all components this gives a rational isomorphism from $B_R$ to the constant target $V_R=H^0(D_R,\mathcal M|_{D_R})$ with the same twist. Denote the composite with $e_R$ by $b_R$. Its determinant as a rational map of determinant lines has divisor
$$
         f^*[R]-\sum_{t\in D_R}\operatorname{Tr}_{L_t/F}u(g(t)).          \tag{3}
$$
Here and below $\operatorname{Tr}$ means cycle pushforward and the sum is over closed points.

Choose a descent-compatible isomorphism $V_R\simeq V_S$. Then $b_R b_S^{-1}$ after identifying the targets is an invertible element of their descended endomorphism algebra over $H$. The determinant computed over the splitting field is exactly its reduced norm. Passing between a matrix algebra and its division representative preserves the reduced norm group, by elimination over a division ring. Consequently the difference between (3) for $R$ and $S$ lies in $\mathcal N$.

## Descent on ordered pairs

We now prove
$$
        \sum_{t\in D_R}\operatorname{Tr}_{L_t/F}u(g(t))
                      \equiv n u(R) \pmod{\mathcal N}.                   \tag{4}
$$
Over $L_t$, the point $g(t)-R$ equals the sum of $t-t'$ over all geometric $t'$ of $D_R$. The difference is taken in the elliptic curve acting on the torsor. Additivity of $u$ modulo principal divisors on $E_{L_t}$ gives the equality of divisor classes
$$
       u(g(t))-u(R)\ \sim\
            \sum_{t'}\operatorname{Tr}_{L_{t,t'}/L_t} u(t-t').
$$
In this formula $t'$ runs through the closed points of the base change of $D_R$ to $L_t$, with corresponding residue fields $L_{t,t'}$. Equality holds over $L_t$ since both sides have degree zero and the same point sum there. Transfer to $F$ gives a congruence modulo $\mathcal N$ because $L_t$ splits $D$.

The remaining sum $J$ is over the closed points of $D_R\times_F D_R$. Swapping the factors sends each difference to its negative. Since $u(a)+u(-a)$ is principal over the field of $a$, and every ordered pair field splits $D$, we have $2J\in\mathcal N$. On the other hand $J$ itself is principal over $F$, since its degree and its full geometric point sum vanish. Thus $nJ\in\mathcal N$. Oddness of $n$ gives $J\in\mathcal N$, even for Galois orbits fixed under the swap. This proves (4). Subtracting (4) for $S$ from (4) for $R$ in the determinant difference proves (2).

## Consequences for the fixed curve

For the torsor of an exact-order $p^e$ usual class, take $F=k(E_x)$ and base change from $k$ as in the integral marked cycle construction. The points $O,P$ have zero obstruction over $k$ by local solubility and Brauer reciprocity. The fiber has class $\pm\delta(x)$, so (2) and the cycle description give
$$
               Z_P=0\quad\text{in }\mathrm{CH}_0(A\times E_F).
$$
For a usual class of order dividing $n=p^e$, an actual degree $n$ line bundle still exists. For every centered slope $a$ of the semiabelian identity use the theorem at $x'=ax+(1-a)P/2$. The obstruction of $x'$ is $a\delta(x)$ since $(1-a)P/2$ is an integral multiple of $P$. As $a$ is prime to $p$, the splitting fields of these two Brauer classes over $H$ agree. The norm principle therefore identifies their reduced norm groups, proving (2) for every such slope with the **original** algebra. This addresses all higher prime powers without inferring equality of a general Rost kernel and a reduced norm group.

The vanishing is geometric and also holds for many classes without any local solubility assumption, as specified in the theorem. Keeping the integral cycle instead of its degree-three realization in this family cannot separate the primes of finite usual primary group from the others.
