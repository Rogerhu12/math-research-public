# R2577 — Exact full primary division on general ray extensions using one short sided character

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-exact-full-primary-division-on-general-ray-extensions-using-one-short-sided-character.md)。以下保留全部证明正文。

# Exact full primary division on general ray extensions using one short sided character

Take $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$. We work over $K$ and need no dihedral condition on any extension. In the dihedral case [the previous division formula](../notes/2026-12-12-exact-division-of-the-full-usual-primary-selmer-group-across-every-successful-tame-step.md) already gives division on the reflection fields, with [angular nonvanishing](../notes/2026-12-12-uniform-primitive-nonvanishing-above-arbitrary-regular-tame-layers-and-their-exact-primary-orders.md) using a quaternionic period. Here the added character is ramified on **just one side**, and we work with general ray characters, using a matrix argument for the full primary and the short one-sided bounds.

Fix a sufficiently large prime $r$ and a regular split prime $q$, so $6r\mid q-1$ and $r\nmid\#E(\mathbf F_q)$. Take an order-$r$ character $\chi$ of the ray group at one of the primes of $K$ over $q$. Suppose its one-sided marked order $u$ for one CM line satisfies $u\le r-2$. By the [density-one half bound](../notes/2026-12-12-a-density-one-half-bound-with-a-square-root-gap-or-an-integral-sparse-excess-for-the-original-selmer-dimension.md) both sides at many such $q$ have
$$
                u\le (r-1)/2+O_\eta(r^{31/102+\eta})               \tag{1}
$$
for a relative density-one set of $r$ of either type, for any fixed small $\eta>0$. On the [positive lower logarithmic density set](../notes/2026-12-12-a-strict-quarter-bound-with-a-square-root-gap-for-the-actual-one-sided-period-and-the-original-selmer-dimension.md) we can use $u\le(r-1)/4-\sqrt r/2+O(r^{1/6})$.

Let $\rho$ be **any** ray character of order $r^m$, $m\ge1$, with conductor supported above regular split primes other than $q$. The two local directions over such a prime are unrestricted. Put $h=r^{m-1}$, $n=h(r-1)$, and for $a\in\mathbf F_r$ let $L_a/K$ be the degree-$r^m$ field of $\rho\chi^a$. All have the same degree-$h$ subfield $D$ cut out by $\rho^r$. We also allow $\rho=1$ with $m=1,D=K$ and $a\ne0$. For a field $F$ write $S_F=\operatorname{Sel}_{r^\infty}(E/F)$, $A_F=\Sha(E/F)[r^\infty]$, $C_F=A_F/(A_F)_{\rm div}$.

**Theorem.** There is a common $d\le hu$ and a nonzero polynomial of degree at most $\lfloor d/h\rfloor$ over the residue field of one CM line such that at every allowed $a$ outside its roots, writing $L=L_a$, one has
$$
       \dim_{\mathbf F_r}\operatorname{Sel}_r(E/L)=2d,
           \qquad E(L)\otimes\mathbf Z_r=E(D)\otimes\mathbf Z_r .
                                                                    \tag{2}
$$
For $M=S,A,C$ restriction is injective, corestriction is onto and
$$
             \operatorname{res}M_D=rM_L,\qquad
             \operatorname{res}\operatorname{cor}=r\ \text{on }M_L .
                                                                    \tag{3}
$$
In particular if $c$ is the corank of $S_D$ and $e_1,\ldots,e_t$ are the positive elementary lengths of $C_D$, then
$$
             C_L\simeq
                \bigoplus_{i=1}^t\mathbf Z/r^{e_i+1}
                   \oplus(\mathbf Z/r)^{2d-c-t}.                    \tag{4}
$$
No finiteness assumption on $A_D$ is needed. For $\rho=1$ every allowed exponent works with $d=u$. Thus if $s_r$ denotes the original rational residual dimension and $T$ is the reduced rational primary, the one-sided degree-$r$ field has reduced primary obtained from **two copies** of $T$ by increasing each positive elementary length by one and adjoining $2(u-s_r)$ factors of order $r$. This is because over $K$ the two signs are identified by the prime-to-$r$ CM isogeny $[\sqrt{-3}]$.

## The primitive specialization in both CM components

Use the compact usual Selmer complexes over the ray group ring with its regular coefficient action, in degrees one and two. We record the inputs to make explicit the change from angular characters. Over the unramified CM coefficient ring $O$ for one line they are represented by square matrices, with cokernel the dual discrete Selmer module for the dual line. Projection of the group gives derived base change, augmentation to a quotient is dual to restriction, and multiplication by the intervening group norm on lifts is dual to corestriction. These are the permutation-module maps in Shapiro's formula. The integral local assertions are those of the [one-sided determinant proof](../notes/2026-12-10-the-quadratic-marked-orbit-at-an-arbitrary-admissible-split-conductor-and-its-simultaneous-rational-divisors.md) and [the full ray cofactor theorem](../notes/2026-12-12-unit-global-cofactors-on-the-entire-tame-ray-algebra-and-the-cm-tower-including-the-unramified-faces.md). Indeed the new ramified places have acyclic residual local complexes, the study places are unramified with free finite and singular summands, and the old nontrivial inertia is unchanged. There is no global $r$-torsion over the fields by the residual CM action and the $r$-group invariant argument.

For clarity, under the ordinary Weil pairing the **dual line on the same field** gives the transpose complex with group elements inverted, up to equivalence. Use the trace-dual group-ring pairing and compact Poitou–Tate duality as in [the integral presentation](../notes/2026-12-12-an-integral-alternating-presentation-of-the-actual-angular-selmer-complex-over-every-regular-group-ring.md), before any use of complex conjugation on the field. Here the pairing extracts the identity coefficient of $x y^\iota$ from the two group factors, pairing equal permutation indices. At split $r$ this exchanges the CM lines. At inert $r$ there is a single unramified quadratic coefficient ring, with its CM conjugation in the duality. The only use of the transpose here is equality of the two primitive determinant valuations, since inversion on the primitive cyclotomic field and unramified conjugation preserve valuation. No alternating matrix over the ray algebra is required.

Project the joint determinant of the chosen line to the product of the groups for $\rho$ and $\chi$ (they are disjoint by ramification). Use the respective coordinates $1+X,1+Y$ in which the generating characters take values $\zeta=\zeta_{r^m}$ and $\zeta^h$. For $\rho=1$ omit $X$. At $X=0$ the determinant has order $u$ modulo $r$ in $Y$ by the one-sided unit comparison, since $u<r-1$. Any omitted Euler factors have unit augmentation by regularity. Write the determinant in standard polynomial representatives $\sum b_{ij}X^iY^j$. Take
$$
       d=\min_{\bar b_{ij}\ne0}(i+hj),\qquad
       P(Z)=\sum_{i+hj=d}\bar b_{ij} Z^j.
$$
Then $d\le hu<n$ and $P\ne0$. This also works with just the $Y$ coordinate. At $\varpi=\zeta-1$ the substitution $Y=\zeta^{ha}-1$ has leading coefficient $a$ in degree $h$ for $a\ne0$, while a coefficient divisible by $r$ costs at least $n$. Thus at each $P(a)\ne0$ the primitive determinant valuation for $L/K$ is $d$. This holds also at $a=0$ when allowed and $P(0)\ne0$. For the other line the same valuation follows by the preceding duality. The construction uses just one exceptional polynomial.

## The integral norm without a reflection

For either component put $R'=O[\operatorname{Gal}(L/K)]$, choose a generator $s$, and write
$$
   T=s-1,\quad Y_0=s^h-1,\quad N=1+s^h+\cdots+s^{(r-1)h},
       \qquad M=\operatorname{coker} B
$$
for the square presentation over $R'$. Let $M_-$ be the lower cokernel over $R'/(Y_0)$, and $M_*$ the primitive one over $R'/(N)=O[\zeta]$. The primitive matrix is injective and $M_*$ has length $d$ over this discrete valuation ring. In particular $r M_*=0$ and $T^d M_*=0$. The natural map $M_-\to M$ by $N$ on lifts is injective: if $N x=B y$, reduction modulo $N$ gives $y=N z$, and then $x-Bz$ lies in the annihilator of $N$, which is $(Y_0)$ by the coefficients in each coset. The projection $M\to M_-$ is plainly onto.

Multiplication by $Y_0$ makes $Y_0 M$ a quotient of $M_*$. Thus $rY_0M=0$ and on this image $Y_0=T^h$ in characteristic $r$. Since $d\le h(r-2)$ we have $Y_0^{r-1}M=0$. Expanding $N$ in powers of $Y_0$ now proves
$$
                              N=r\quad\text{on } M
$$
because the coefficients of $Y_0^j$ for $1\le j<r-1$ are multiples of $r$. Upon dualizing, the map assertions and (3) for $S$ follow.

For the dimension, lift $B$ to a matrix over $O[T]$ and reduce modulo $r$. Its determinant has exact order $d$ at $T=0$ because $d<n$, by the primitive valuation. Over $k[[T]]$, $k=O/r$, its elementary lengths therefore sum to $d$. Reduction modulo $T^{r^m}$ retains these lengths since each is at most $d<r^m$. Thus $M/rM$ has $k$-dimension $d$. Counting both split components or the single quadratic component gives $2d$ over $\mathbf F_r$. Vanishing of global $r$-torsion identifies the discrete $r$-torsion with the residual Selmer group.

Finally the primitive cokernel is finite, so the upstairs Selmer corank equals the downstairs one and the rational Tate module of the discrete Selmer group is fixed by the last subgroup. Indeed after inverting $r$ only the lower group algebra contributes. This applies to its Mordell–Weil subspace, so the points have unchanged rank. The index is prime to $r$, since differences of conjugates of any point whose $r$-multiple descends would be $r$-torsion. Hence restriction identifies the Kummer subgroups, giving (2) and the injection on $A$. The equal coranks and injection also identify the maximal divisible subgroups of $A$. Now (3) passes to both quotients, and $C_L$ has $2d-c$ nonzero elementary factors with $rC_L\simeq C_D$. This proves (4).

The formulas give all positive length changes in the one-sided fields. They do not decide which original groups have divisible corank zero.
