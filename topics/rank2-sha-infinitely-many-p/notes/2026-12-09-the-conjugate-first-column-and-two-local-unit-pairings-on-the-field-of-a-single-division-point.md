# The conjugate first column and two local unit pairings on the field of a single division point

Fix $E:y^2=x^3+225$, $R=(-6,3)$, $K=\mathbf Q(\sqrt{-3})$, and a sufficiently large inert $p$. Put $N=p^n$, $C_n=\mathbf Z/N$, $S_n=\mathcal O_{K_p}/N$, $T_n=S_n(\alpha)=E[N]$ in the fixed CM basis, and write $b=\operatorname{corank}_{\mathbf Z_p}\Sha(E/\mathbf Q)[p^\infty]$. With compatible division points $[N]R_n=R$, let
$$
 V=K(E[N]),\qquad Y=K(R_n),\qquad X=V(R_n),\qquad r(g)=gR_n-R_n .
$$
In the CM basis $\bar r(g)=\overline{r(g)}$ is a cocycle of character $\bar\alpha$ on the same absolute Galois group. As in [the fixed-point comparison](2026-12-09-the-strict-adjoint-classes-over-one-division-point-of-a-fixed-rational-point.md), $Y/K$ has degree $p^{2n}$, $r(G_V)=S_n$, and $G_n=\operatorname{Gal}(V/K)=S_n^\times$. Compact support and strict localization are taken at $2,3,5,p$ and infinity, with unramified cohomology elsewhere. Over $K$ the integral compact module $M=H_c^1(K,T_pE)$ is free of $\mathcal O_{K_p}$-rank $1+b$, and $M/N$ injects into $M_n=H_c^1(K,T_n)$ and into usual global cohomology. The local $H^0$ for $T_n$ vanish at the specified finite primes.

We construct an injection from the kernel of a single conjugate-coefficient cup on $M_n$ into
$$
 \mathcal U_{\rm str}(Y,N)\otimes_{C_n}S_n,\qquad
 \mathcal U_{\rm str}(Y,N)=\{[u]\in Y^\times/Y^{\times N}:
 \ v_w(u)\equiv0\bmod N\ (w\nmid 30p),\
 [u]_w=1\ (w\mid 30p)\}.                                           \tag{1}
$$
The image of $M/N$ intersected with this kernel has $S_n$-length at least $(b-1)n$. In particular it supplies a free submodule of rank at least $b-1$ in (1) when $b\ge1$, by first taking the kernel on the integral lattice as below. The multiplicative Kummer group in (1) is on $Y$ itself. The result needs no condition on the local divisibility of $R$ at $p$.

## The target of the cup and its lift

Identify $D_n=S_n(\alpha\bar\alpha)$ with $\mu_N\otimes_{C_n}S_n$ by a choice of cyclotomic basis. For the integral comparison choose these bases compatibly. At $2,3,5,p$ the local fields of $K$ contain no $\mu_p$. For the old primes the residue fields have sizes $4,3,25$ and for $K_p$ the extension over $\mathbf Q_p$ is unramified. The kernel of localization of $H^1(K,\mu_N)$ is zero. Indeed $\mathcal O_K$ has class number one, so this Kummer group unramified outside $\Sigma$ is the group of $\Sigma$-units modulo $N$th powers. Strictness forces the valuations at all primes in $\Sigma$ divisible by $N$; the remaining global units are $\mu_6$, all $N$th powers. It follows that $H_c^1(K,D_n)=0$.

Moreover the Kummer sequence on $\operatorname{Spec}\mathcal O_{K,\Sigma}$ and $\operatorname{Pic}(\mathcal O_{K,\Sigma})=0$ embed $H^2(K,\mu_N)$ into the Brauer group of $K$, with local invariants supported on $\Sigma$. Brauer local–global injectivity shows that $H_c^2(K,\mu_N)$ is exactly the cokernel of degree-one localization. Global generators of the prime ideals in $\Sigma$ remove the valuation coordinates independently, the unit groups at $2,3,5$ have trivial quotient by $N$th powers, and the global units give no further relation. Thus the compact connecting homomorphism induces
$$
 U^1(K_p)/U^1(K_p)^N\xrightarrow{\ \sim\ }H_c^2(K,\mu_N),
 \qquad H_c^2(K,D_n)\simeq S_n^2.                                  \tag{2}
$$
Here $U^1$ denotes principal local units. The first group is free of $C_n$-rank two by the local logarithm. All identifications commute with reduction in $n$.

Use the actual extension with action
$$
 0\to D_n\to U_n\to T_n\to0,\qquad
 g\longmapsto
 \begin{pmatrix}\alpha(g)\bar\alpha(g)&\alpha(g)\bar r(g)\\
                  0&\alpha(g)\end{pmatrix}.
$$
Its compact connecting homomorphism on $M_n$ is $y\mapsto\bar r\smile y$, with the inhomogeneous cup convention. In particular the first column uses the original point without imposing strict local triviality upon $r$. Exactness attaches to each $y$ in the kernel a unique compact lift. Over $G_Y$ both $r$ and $\bar r$ are zero, so its first-coordinate projection is a global $D_n$-class whose restrictions at the specified local places vanish. Global Kummer theory over $Y$ and the unramified condition at places away from $30p$ put it in (1). This holds even if local invariants appear after extending to $Y$.

This map is injective, including on finite-coefficient classes. If the projected class vanishes over $Y$, then its cocycle evaluates to zero on $G_X$: the coboundary there is zero for these coefficients. On $G_V$ the three off-diagonal entries $(\bar r,y,z)$ obey the Heisenberg law with cross term $\bar r(g)y(h)$. Every commutator of two elements of $G_V$ lies in $G_X$. Consequently $\bar r(g)y(h)-\bar r(h)y(g)=0$ for every $g,h\in G_V$. Choosing $g$ with $\bar r(g)=1$ forces $y=a\bar r$ there. Both restricted cocycles are homomorphisms. Under the linear group they transform by $\alpha$ and $\bar\alpha$, respectively. There is a Teichmüller scalar with $\alpha-\bar\alpha$ a unit. Therefore $a=0$. The central scalar $-1$ on $T_n$ gives $H^1(G_n,T_n)=0$ by Sah's lemma, whence $y=0$ over $K$ and in $M_n$.

The source $M/N$ has length $(1+b)n$, and (2) has length $2n$, proving the asserted length estimate. On the integral compact group the target is free of rank two, by (2) and the inverse limit (the degree-one compact groups for $D_n$ vanish). The integral kernel is saturated, has rank at least $b-1$, and its reduction injects into the finite kernel. This gives the free submodule assertion. Mapping (1) to $\operatorname{Cl}(Y)[N]$ by dividing the principal ideal divisor by $N$ leaves a kernel of global units modulo $N$th powers with the same local-root conditions. The bound concerns their combined multiplicative Kummer group.

## The two ordinary fields of degree $p^n$

For every sufficiently large $p$ split completely in $K(E[2])$, the same multiplicative assertion holds on each of the fields
$
       Y_{\pi,n}=K(\pi^{-n}R),\qquad
       Y_{\bar\pi,n}=K(\bar\pi^{-n}R)
                                                                    \tag{4}
$
of degree $p^n$, choosing one compatible preimage in each tower. Here $p=\pi\bar\pi$, and each coefficient line is over $C_n$. In each field the strict multiplicative Kummer group itself contains a free $C_n$-submodule of rank at least $b-1$ for $b\ge1$.

Indeed the [one-sided ordinary comparison](2026-12-09-the-strict-adjoint-image-on-the-one-sided-ordinary-division-tower.md) gives the two integral strict modules $M_\pi,M_{\bar\pi}$ of rank $1+b$, their compact identifications and their injective reductions. On $M_\pi$ use the cocycle of the *other* division point, $r_{\bar\pi,n}$ on $E[\bar\pi^n]$, with character $\alpha_{\bar\pi}$. This and the input with character $\alpha_\pi$ have product the cyclotomic character, so the center is exactly $\mu_N$. Formula (2) now has as its units the product $U^1(K_\pi)U^1(K_{\bar\pi})\simeq\mathbf Z_p^2$, by the identical localization argument. Its rank remains two. Both local fields are $\mathbf Q_p$ and contain no $\mu_p$. The compact kernel thus has a saturated integral sublattice of rank at least $b-1$, and each finite lift is unique. The first-coordinate projection takes place over $Y_{\bar\pi,n}$, where the actual first entry vanishes.

For injectivity restrict to the full linear field $V_\pi V_{\bar\pi}=K(E[p^n])$. The ordinary Cartan image is $C_n^\times\times C_n^\times$: at $\pi$ the connected line gives the whole first unit group on inertia while the second is unramified, and the roles interchange at $\bar\pi$. The restriction of $r_{\bar\pi,n}$ to this full field still fills $E[\bar\pi^n]$. For all sufficiently large $p$ the fixed point is nondivisible by $\bar\pi$ over $K$ by finite generation, and restriction of its residual Kummer class to the full linear field stays nonzero by the central scalar $-1$ and inflation–restriction. Lifting the residual image gives surjectivity. A vanishing projected class thus implies on that subgroup $y=a r_{\bar\pi,n}$ by the same commutator calculation, and an element with $\alpha_\pi-\alpha_{\bar\pi}$ a unit forces $a=0$. Sah descends this to $K$. Interchanging the two prime ideals gives the assertion on $Y_{\pi,n}$. Neither ordinary estimate uses $e_p(R)$, and the two conjugate fields in (4) are used individually. Their multiplicative Kummer groups combine possible ideal classes and locally divisible global units as in (1).

## All decomposable norm tests on the original same-character kernel

There is a second interpretation of the two local entries in (2). Here impose the original condition $r\smile y=0$ in $H_c^2(K,S_n(\alpha^2))$, the condition for the [same-character lift](2026-12-09-the-strict-adjoint-classes-over-one-division-point-of-a-fixed-rational-point.md). Put $z=y\smile\bar r\in H_c^2(K,D_n)$. For $Q\in E[N]$ let $u_Q\in H_c^1(V,\mu_N)$ be the restriction of $y$ followed by the Weil coordinate at $Q$. Let $\chi_c=\operatorname{Tr}_{S_n/C_n}(cr)$ on $G_V$ for $c\in S_n$. These are all the characters of the actual group $\operatorname{Gal}(X/V)$. For any $\eta\in H^1(V,C_n)$ the class $\chi_c\smile\eta$ is in the restriction kernel testing the [integral norm obstruction](2026-12-09-the-inflation-pairing-and-the-old-layers-of-the-integral-norm-obstruction-on-the-affine-division-tower.md).

Choose the cyclotomic basis so $u_Q$ has coordinate $\operatorname{Tr}(b_Q y)$ on $G_V$. A primitive $Q$ gives a unit $b_Q$ by perfectness of the Weil and trace pairings. Expand the two traces using the two embeddings of $S_n$. The same-character cups $y\smile r$ and $\bar y\smile\bar r$ both vanish, since the compact connecting cup vanished and the compact cup product commutes up to the usual signed interchange with ordinary classes. The two surviving terms are the restrictions of $b_Q\bar c\,z$ and its coefficient conjugate over $K$. With the degree-one factors ordered as $u_Q,\chi_c,\eta$, the projection formula yields
$$
 \langle u_Q,\chi_c\smile\eta\rangle_V
 = \operatorname{Tr}_{S_n/C_n}
       \bigl(b_Q\bar c\,\langle z,\operatorname{cor}_{V/K}\eta\rangle_K\bigr).
                                                                    \tag{3}
$$
The target invariant $N^{-1}\mathbf Z/\mathbf Z$ is identified with $C_n$. In particular every character $\eta$ unramified at the unique place over $p$ gives zero, including all characters of the entire ideal class group of $V$. Indeed (2) represents $z$ by principal units at that place of $K$, and after restriction their local reciprocity pairing with an unramified character is zero. This applies at the actual top level $V_n$.

Both global test directions in (3) can be realized at the top level without a loss of $p$-power. To verify this, let $K^{(p)}$ be the maximal pro-$p$ extension of $K$ unramified outside $p$, and $F=\operatorname{Gal}(K^{(p)}/K)$. It is free pro-$p$ of rank two. Indeed the strict Kummer group $H^1_{\rm str}(K,\mu_p)$ for this smaller ramification set vanishes by the same class-number and unit argument, and the local $H^2(K_p,\mathbf F_p)$ is zero since $\mu_p(K_p)=1$. Poitou–Tate gives $H^2(G_{K,\{p,\infty\}},\mathbf F_p)=0$. Inflation from the maximal pro-$p$ quotient is injective in degree two: a nonzero invariant homomorphism from its kernel to $\mathbf F_p$ would yield a larger pro-$p$ quotient. The pro-$p$ freeness criterion applies; its rank is two by class field theory and the rank of $U^1(K_p)$. Allowing the three old primes does not change the $C_n$-valued characters of $K$, since their unit groups have trivial $p$-quotients.

The field $V'=V^{\mu_{p^2-1}}$ lies in $K^{(p)}$: the old inertia groups have prime-to-$p$ image in the CM Cartan. Write $H=\operatorname{Gal}(K^{(p)}/V')$, $D=F/H$, and take two free generators $s_1,s_2$ of $F$. For each $i$ form a homomorphism $F\to\mathbf Z_p[D]\rtimes D$ by $s_i\mapsto([1],\bar s_i)$ and $s_j\mapsto(0,\bar s_j)$ for $j\ne i$. This follows from the universal property of the free pro-$p$ group. On $H$ take the identity-coordinate of its first entry, a continuous $\mathbf Z_p$-valued character $\eta_i'$. Its corestriction to $F$ has value one on $s_i$ and zero on the other generator. In fact in the transfer formula, summing over representatives of $D$ cancels the initial and final representative terms by permutation; the remaining sum of translates of $[1]$ has identity-coordinate one. Equivalently, in the covering Cayley graph for these two generators the transfer of $s_i$ runs through every oriented $i$-edge once, and the chosen coordinate counts one such edge. This verifies the integral normalization for any finite quotient $D$, including $D=1$. Restrict these two characters to $V$ and divide by the unit $[V:V']=p^2-1$. Their corestrictions to $K$ are the two dual generators, also after reduction modulo $N$.

Hence for even one primitive $Q$, the pairings (3) for all $c,\eta$ vanish if and only if $z=0$. This uses the perfect compact duality pairing in (2) with $H^1(K,C_n)$, the two explicit corestrictions, and the perfect trace pairing as $c$ varies. It characterizes the entire decomposable family on the specified same-character kernel. General classes in the Hochschild–Serre mixed term need not be such cup products. An upper bound for the specified multiplicative Kummer image (1) for an unbounded set of study primes remains open.
