# R2247 — Three conjugate values in one division-point field recover every truncated usual primary group

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-three-conjugate-values-in-one-division-point-field-recover-every-truncated-usual-primary-group.md)。以下保留全部证明正文。

# Three conjugate values in one division-point field recover every truncated usual primary group

Take $E:y^2=x^3+225$, $P=(-6,3)$, $K=\mathbf Q(\sqrt{-3})$, a sufficiently large good split prime $p=\pi\bar\pi$ and $N=p^m$. Denote the two CM lines by $T_m,T'_m$. Use the actual opposite division point and fields of [R2241](../notes/2026-12-12-a-fixed-division-point-field-bounds-the-whole-usual-primary-by-its-virtual-units-and-true-capitulation.md):
$$
      [\bar\pi^m]U=P,\qquad J=K(U),\qquad F'=K(T'_m),\qquad M=JF'.
$$
Thus $[J:K]=N$, $M$ is its Galois closure,
$$
 C_0=\operatorname{Gal}(M/F')\simeq\mathbf Z/N,\qquad
 H=\operatorname{Gal}(M/J)\simeq\operatorname{Gal}(F'/K).
$$
Choose a generator $\sigma$ of $C_0$, put $T_0=\sigma-1$ on multiplicative classes written additively, and write $V_N(J)$ for $a\in J^\times/J^{\times N}$ whose valuation at each finite place is divisible by $N$.

Define $\mathcal A_m(J)$ by the following two tests on $a\in V_N(J)$.

1. For each $v\mid p$ in $K$ there is **one** unit class $u_v\in\mathcal O_{K_v}^\times/\mathcal O_{K_v}^{\times N}$ whose restrictions give $a$ at every place of $J$ above that $v$.
2. For a representative of $a$ in $J^\times$ one has
$$
                \frac{a\,\sigma^2(a)}{\sigma(a)^2}\in M^{\times N}.
                                                                    \tag{1}
$$

Let $\mathcal A_m^0(J)$ use the same second test and set both local classes in the first test equal to $1$. There is no condition at old places beyond the virtual-unit valuations in this definition. The second test means $T_0^2\operatorname{res}_{M/J}a=0$; changing a representative has no effect. For another generator the kernels of the two squared differences are the same: $\sigma^i-1$ is a multiple of $\sigma-1$, and $\sigma-1$ is in turn a multiple of $\sigma^i-1$ if $(i,p)=1$.

The normalized point map of R2241 gives exact isomorphisms
$$
 \boxed{\quad
 D_m\simeq\mathcal A_m(J),\qquad
       (B_m/\langle z_m(P),w_m(P)\rangle)^\vee
                           \simeq \mathcal A_m^0(J).
       \quad}                                                       \tag{2}
$$
Here $D_m=B_m^\vee$ is the original finite strict Selmer group in the first line, $z_m(P)$ is the projection to $B_m$ of the positive primitive denominator class, and $w_m(P)$ is the anticyclotomic ideal class of [R2232](../notes/2026-12-12-one-fixed-point-removes-the-old-line-from-the-ordinary-class-group-quotient-at-every-split-study-prime.md). The right sides of (2) have been defined entirely in the division-point fields and their completions.

In particular let $b_1\ge b_2\ge\cdots$ be the elementary exponents of $\mathcal A_m(J)$, with zeros appended. Then $b_1=m$ and
$$
  \Sha(E/\mathbf Q)[p^m]\simeq
      \bigoplus_{i\ge2}(\mathbf Z/p^{b_{2i-1}})^2 .                \tag{3}
$$
In particular the third exponent equals the logarithm to base $p$ of the exponent of the entire truncated usual primary group. The cutoff $b_3<m$ at any one precision proves finiteness of the full usual primary at that $p$. A simpler sufficient test using only locally trivial classes is
$$
                         |\mathcal A_m^0(J)|<p^m                    \tag{4}
$$
at any single $m$. Thus high-degree virtual units which fail the three-conjugate power condition need not be controlled when applying (4).

## Local and global descent without a wild kernel

Neither $F'$ nor $M$ contains $\mu_p$. For $F'$ the opposite division field is unramified at $\pi$ and $\mu_p$ is ramified there. Passing from $F'$ to $M$ is a $p$-extension and cannot add the missing prime-to-$p$ degree. We need the stronger fact
$$
                     \mu_p(M_w)=0\qquad(w\mid p).                  \tag{5}
$$
In this formula $0$ denotes the trivial group. At $v=\pi$ the field $F'$ is unramified and $M/F'$ is split there by the vanishing of the opposite local point Kummer class; see R2241. At $v=\bar\pi$ the residual connected line has character $\psi'=\chi_{\rm cyc}\psi^{-1}$ modulo $p$. The character $\psi$ is unramified and nontrivial modulo $p$ at this place by nonanomalous good reduction. The degree-$p-1$ local field of the connected residual line differs from $\mathbf Q_p(\mu_p)$. Indeed equality would mean the two surjective residual characters differ by raising to one fixed unit power modulo $p-1$. Their equality on inertia, where both are surjective, makes that power one, contradicting the nontrivial unramified twist. Higher opposite division and translation layers have $p$-power degree over this residual local field. This proves (5).

As a consequence $H^1(K_v,\mu_N)\to H^1(M_w,\mu_N)$ is injective at $v\mid p$ by inflation-restriction. The same holds with coefficient $T_m$: on $G_{M_w}$ the line $T'_m$ is trivial, so the Weil contraction identifies $T_m$ there with $\mu_N$, which has no invariants by (5). Globally restriction in degree one into $M$ identifies cohomology over the smaller field with the relevant invariants whenever the coefficient has no $G_M$-invariants. This uses the two outer terms of inflation-restriction, also in extensions of degree divisible by $p$.

## Reconstructing the strict class from one difference

Fix a cocycle $x$ for the opposite $N$-point class of $P$ which is zero on $G_J$, and write $t'=x(\sigma)$ for the primitive generator of $T'_m$, using any lift of $\sigma$ in $G_{F'}$. For $a\in\mathcal A_m(J)$ let $A=\operatorname{res}_{M/J}a$ in $H^1(M,\mu_N)$ and $b=T_0 A$. The element $A$ is $H$-invariant, with the usual action on the multiplicative coefficient. By (1) the element $b$ is $C_0$-invariant. For $h\in H$ one has $h\sigma h^{-1}=\sigma^{\psi'(h)}$. Consequently
$$
                   hb=(\sigma^{\psi'(h)}-1)A=\psi'(h)b .           \tag{6}
$$
The last equality is exact modulo $N$ since $T_0^2 A=0$.

From $H^0(M,\mu_N)=0$ the class $b$ descends uniquely to $b'\in H^1(F',\mu_N)$, retaining the transformation law (6). The isomorphism $T_m\to\mu_N$ over $F'$ given by $v\mapsto e(v,t')$ converts it into an invariant class with coefficients $T_m$: the basis $t'$ itself has character $\psi'$. Since $H^0(F',T_m)=0$, inflation-restriction now gives a unique $y\in H^1(K,T_m)$ whose contraction restricts to $b$. Fix the possible sign once so that (7) of R2241 gives $T_0\operatorname{res}a_J(y)=b$ for the normalized lift in that note.

This $y$ is strict. At $v\mid p$ the local tuple of $A$ at all the places of $M$ over $v$ is the restriction of one base unit class, hence is unchanged by $\sigma$. All localizations of $b$ there vanish, and the local injectivity for $T_m$ just proved gives $y_v=0$. At any good place away from $S$ the extension $M/K$ is unramified and the virtual-unit Kummer classes at residue characteristic different from $p$ are unramified. The contraction of $y$ is unramified there; descent adds no inertia since the extension is unramified. At the old finite places over $2,3,5$ the groups $H^1(K_v,T_m)$ are zero, by the absence of invariants for the line and its Tate dual and the local Euler characteristic. This is the old local calculation of [R2152](../notes/2026-12-11-the-entire-artin-matrix-of-a-single-division-slot-and-its-higher-jordan-layers.md). The infinite terms vanish for odd $p$. Hence $y\in D_m$.

Subtract the normalized virtual unit $a_J(y)$ of R2241 from $a$ in additive notation and restrict the difference to $M$. It is killed by $T_0$ and is $H$-invariant. Since $M/K$ is Galois with these two groups generating the full affine group, global inflation-restriction gives a unique base class $k\in K^\times/K^{\times N}$ for this difference. Restriction from $J$ to $M$ is injective as well, so already on $J$ the difference is the restriction of $k$. For every prime away from $p$ its valuation downstairs is divisible by $N$. Indeed both point-field elements are virtual units, and the ramification indices of $M/K$ at these primes are prime to $p$: the translation part is unramified outside the connected prime, and the opposite division field has only fixed prime-to-$p$ inertia at the old places. At each $v\mid p$ both point-field classes come locally from base units. By local injectivity (5), $k$ itself has valuation zero modulo $N$ there, even when the degree-$N$ root is totally ramified. Thus $k$ is a virtual unit of $K$, and is zero since $h_K=1$ and $|\mathcal O_K^\times|=6$. This proves $a=a_J(y)$.

Conversely R2241 gives the common base-unit property for each $a_J(y)$, and its translation formula makes $T_0\operatorname{res}a_J(y)$ the restriction of the contraction of $y$ over $F'$. This is $C_0$-invariant and hence (1) holds. The common unit at either $p$-place is unique by (5); setting it equal to $1$ is exactly the vanishing of the two local coordinates of R2241, equation (8) there. The normalized map is injective, by the reconstruction just given (or by the faithful commutator in R2241). This proves both parts of (2). In particular all elements of $\mathcal A_m^0(J)$ automatically become local $N$th powers at the old places, although that assertion was not imposed in their definition.

For (3) apply [R1598](../notes/2026-12-10-the-complete-usual-sha-at-every-exponent-in-the-odd-smith-positions-of-the-bare-division-class-groups.md) to the elementary divisors in the first identity of (2). The argument is that a cyclic local quotient interlaces the exponents of $D_m$ with those of the usual finite Selmer group. The latter come in equal pairs, with the first pair equal to $m$ from the two old points. This keeps each odd position and gives (3). If the divisible corank $r_p$ were positive, it would be at least two by parity. Then $|B_m|\ge N|\Sha[p^m]|\ge N^3$ by [R2225](../notes/2026-12-12-a-height-bound-for-ordinary-artin-coverage-and-a-linear-multiplier-criterion.md), while the subgroup generated by $z_m,w_m$ has order at most $N^2$. This proves (4). More precisely, at fixed $p$ the length of $\mathcal A_m^0(J)$ is $bm+O_p(1)$ with $r_p=2\lceil b/2\rceil$ by the second identity of (2) and R2241, equation (9). In particular finiteness is equivalent to bounded size of these three-conjugate locally trivial classes as $m$ increases.

## Actual norms in the nonnormal point tower

Choose compatible $U_m$ with $[\bar\pi]U_{m+1}=U_m$ and set $J_m=K(U_m)$. For a strict coefficient-compatible pair $y_{m+1}\mapsto y_m$, the virtual units themselves satisfy
$$
 \operatorname{Nm}_{J_{m+1}/J_m}a_{J_{m+1}}(y_{m+1})
     = a_{J_m}(y_m)^p
        \quad\text{in }J_m^\times/J_m^{\times p^{m+1}}.           \tag{7}
$$
The right side uses any representative at precision $p^m$. In particular the ordinary classes of their root ideals satisfy
$$
 \operatorname{Nm}_{J_{m+1}/J_m}
           [\sqrt[p^{m+1}]{(a_{J_{m+1}}(y_{m+1}))}]
          =[\sqrt[p^m]{(a_{J_m}(y_m))}]
            \quad\text{in }\mathrm{Cl}(J_m).                      \tag{8}
$$
The brackets in (8) denote ideal classes; roots exist integrally in the fractional ideal group because the inputs are virtual units. There is no degree factor left in the norm of these ideals.

For (7), choose the actual opposite point cocycles at all levels compatibly, e.g. by using the compatible full-Tate-coordinate opposite cocycles on a compatible division sequence. Equivalently in the expression via $gU_m-U_m$ use the inverse of $[\pi^m]$ on the opposite line at level $m$; the reduction from the next cocycle multiplies the division-point difference by $p=\pi\bar\pi$ and yields exactly the preceding cocycle. The extensions $H_{x,m}$ of (5) in R2241 are then compatible under coefficient reduction, including the two Weil-pairing orders. The globally normalized lifts are compatible by uniqueness, since a local unit reduces to a local unit.

Over $J_m$ there are $p$ embeddings of $J_{m+1}$ over $J_m$, parametrized by the lifts of $U_m$ under $[\bar\pi]$. For each lift the higher $H_{x,m+1}$ has the distinguished split projection to $\mu_{p^{m+1}}$ over its stabilizer. The induced trace of the projection is the sum of its $p$ conjugates as coefficient maps. Indeed the projection defines by adjunction a map into the module of coefficient functions on the $p$ embeddings; summing the functions implements cohomological corestriction by Shapiro. Relative to the projection for $U_{m+1}$ the other projections differ by contracting the second coordinate with the differences of their chosen division roots, with the same opposite-line unit scaling as in the cocycle. These differences range over the entire cyclic group of order $p$, whose sum is zero for odd $p$. Thus on the underlying pairs $(z,v)$ the induced trace of projections is exactly $p z$. This is the reduction of $H_{x,m+1}$ to $H_{x,m}$ followed by its split projection over $J_m$ and the inclusion $\mu_{p^m}\hookrightarrow\mu_{p^{m+1}}$. On multiplicative Kummer representatives that inclusion raises the value to the $p$th power. This proves (7), even though the point-field step is generally nonnormal. Equality of fractional ideal divisors in (7), allowing the $p^{m+1}$th power of a principal ideal, gives (8).

Consequently every integral strict class gives a norm-compatible sequence of genuine ordinary $p$-classes in these degree-$p^m$ point fields. Its image there is zero precisely when all of the corresponding reconstructed virtual units are represented by actual units. The three-value condition and (8) identify the remaining arithmetic problem inside one concrete tower. They do not yet give (4), or the third-exponent cutoff in (3), for infinitely many distinct study primes.
