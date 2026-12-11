# R2155 — Primitive denominator ideals of two fixed points in the entire division tower

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-primitive-denominator-ideals-of-two-fixed-points-in-the-entire-division-tower.md)。以下保留全部证明正文。

# Primitive denominator ideals of two fixed points in the entire division tower

Keep the ordinary situation and notation of [R2152](R2152-the-entire-artin-matrix-of-a-single-division-slot-and-its-higher-jordan-layers.md). In particular $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, $p>37$ is split, $\pi$ denotes also a generator of the chosen prime, $F_m=K(E[\pi^m])$, $A_m$ is the tame $\omega$-part of its ordinary $p$-class group, and $Z=\gamma-(1+p)$ on $X=\varprojlim A_m$. Choose compatible generators $Q_m$ of $E[\pi^m]$ with $[p]Q_{m+1}=Q_m$. Set
$$
 P_1=(-6,3),\qquad P_2=(6,21),\qquad S=\{2,3,5,p,\infty\}.
$$

## Two explicit ordinary ideals

For a nontorsion $P\in E(\mathbf Q)$ take just the primes $\mathfrak l$ of $K$ away from $S$ at which the annihilator of the reduction of $P$ over the CM ring is exactly $(\pi^m)$. This means that $[\pi^m]P$ reduces to zero and $[\pi^{m-1}]P$ does not. Write
$$
 b_{\mathfrak l}(P,m)=-\tfrac12 v_{\mathfrak l}(x([\pi^m]P)).
$$
This is the multiplicity of the prime in the denominator ideal of $[\pi^m]P$ with the usual square removed. Each such prime is split over $\mathbf Q$ and has **exactly one** prime $\mathfrak L$ of $F_m$ above it with
$$
                             Q_m\equiv P\pmod{\mathfrak L}.
$$
Form
$$
 I_m(P)=\prod_{\mathfrak l}\mathfrak L^{b_{\mathfrak l}(P,m)},\qquad
 z_m(P)=e_\omega[I_m(P)]_p,\qquad
 L_m=\langle z_m(P_1),z_m(P_2)\rangle.
$$
The notation $[\,]_p$ takes the $p$-part of the ordinary class. There are no chosen Frobenius tests on the factors. The displayed reduction picks the prime. In particular the two products can be obtained from denominator divisors and reduction alone.

We prove the following.

1. The $z_m(P)$ lie in $A_m[Z]$ and are norm coherent. The association to $P$ is additive.
2. At least one of the **two fixed** $P_i$ has $z_m(P_i)$ of order $p^{m-c}$ for every sufficiently large $m$, for an integer $c\ge0$ independent of $m$. In fact this holds for all nontorsion rational points outside at most one rational line modulo torsion, with $c$ allowed to depend on the point.
3. For some integer $b\ge0$ and constant $d$ depending on $p$, at **every sufficiently large** $m$ one has
$$
 \ell(A_m[Z]/L_m)=bm+d,\qquad
 \boxed{\ \operatorname{corank}_{\mathbf Z_p}\Sha(E/\mathbf Q)[p^\infty]
                        =2\lceil b/2\rceil.\ }                    \tag{1}
$$
In particular the two explicitly generated classes have bounded index precisely in the case of finiteness of the whole usual primary group. If the index is unbounded it grows at least proportionally to $p^m$. In the bounded case at least one of the two single classes already has bounded index.

## Identification with the opposite Kummer map

Reduction away from $S$ is injective on all $p$-power torsion. At a prime in the product, the Frobenius fixes a generator of $E[\pi^m]$ in the special fiber and hence acts trivially on that entire line. The prime splits completely in $F_m/K$. The transitive free action on generators gives the unique $\mathfrak L$. If $\mathfrak l$ were inert over $\mathbf Q$, conjugation on the residue field would also give annihilator $(\bar\pi^m)$ for the same rational point, which is impossible. Equally, the two conjugate primes cannot both occur in this product. Thus $\mathfrak L$ has absolute degree one.

Let $x_m(P)\in W_m=H^1(G_{K,S},T'_m)$ be the **opposite** projection of the usual $p^m$-Kummer class of $P$. We claim
$$
                  z_m(P)=\pm\kappa_m(x_m(P)),                      \tag{2}
$$
with the same convention sign for every $P,m$. Here contraction in R2152 uses the basis $(Q_m)_m$ of $T$. To check this directly put $N=p^m$ and take the rational function $f$ over $F_m$ with divisor $N[Q_m]-N[O]$, leading coefficient one at $O$ in the parameter $-x/y$. The pullback by $[N]$ of $[Q_m]-[O]$ is principal, since it represents $NQ_m=0$ under $\operatorname{Pic}^0 E=E$. Take its function $g$ with leading coefficient $1/N$ at $O$. Thus $f\circ[N]=g^N$. For $[N]R=P$ the Galois ratios of $g(R)$ are $g(R+U)/g(R)$ with $U=\sigma R-R$. This is the defining function formula for the Weil pairing of $Q_m$ and $U$, up to inversion if the arguments are interchanged. The other component of $U$ pairs trivially with $Q_m$. This proves the Kummer assertion with representative $f(P)$ up to inversion.

At a finite place away from $S$ the horizontal sections $Q_m,O$ are disjoint on the smooth proper model. The leading coefficient normalization at $O$ makes the vertical divisor zero, as is seen in its formal parameter and using the irreducibility of the good fiber. Consequently the valuation of $f(P)$ divided by $N$ is the intersection with $Q_m$ minus the intersection with $O$. The latter comes by extension from $K$, so its divisor is killed by $e_\omega$. For the former intersection, translation by $-Q_m$ and the étale homomorphism $[\pi^m]$ preserve parameter valuations. The positive intersections are exactly the selected primes with the multiplicities $b_{\mathfrak l}(P,m)$ above. The primes above $S$ give zero on this projector by R2152. This proves (2), including when $P$ has denominators. It also proves additivity.

For norm compatibility, corestrict the contracted Kummer class at level $m+1$ to $F_m$ using coefficients $\mu_{p^{m+1}}$. The conjugate sum of $Q_{m+1}$ under $\operatorname{Gal}(F_{m+1}/F_m)$ is $pQ_{m+1}$ since the sum of $1+i p^m$ for $0\le i<p$ is $p$ modulo $p^{m+1}$. The projection formula therefore gives precisely the inclusion by $\mu_{p^m}\hookrightarrow\mu_{p^{m+1}}$ of the contracted class at level $m$. Its Kummer representative is raised to $p$, so taking root ideals gives the ordinary class norm with **no extra factor**. This same argument works for any compatible system of classes on the opposite line.

## Universal classes and the finite-level defect

Write $f_m=\gamma^{p^{m-1}}-1$, $C=X/ZX$, $H=X[Z]$ and $W=H^1(G_{K,S},T')$. By (1) of R2152 and the norm computation there is an exact sequence
$$
                  0\longrightarrow U\longrightarrow W
                        \xrightarrow{\kappa}H\longrightarrow 0.     \tag{3}
$$
Indeed the transition on the $W_m$ is coefficient reduction. Inverse limits are exact here by finiteness, and $\varprojlim A_m[Z]=X[Z]$. In (3), $U$ consists precisely of those classes with unit Kummer representatives at **every** level, not merely in the first field. Both $W$ and $U$ are free, since the residual invariants of $T'$ vanish and integral cohomology is finitely generated.

Let $n=\operatorname{rank}_{\mathbf Z_p} C$. We have $\operatorname{rank}H=n$. For example $H$ is a finite type module over $\Lambda/Z=\mathbf Z_p$ for $\Lambda=\mathbf Z_p[[\Gamma]]$, and at $(Z)$ the kernel and cokernel of $Z$ on the torsion $\Lambda$-module $X$ have equal length. By R2152,
$$
  \ell W_m=m+\ell(C/p^m C)=(1+n)m+O_p(1).
$$
Reduction of $W$ into $W_m$ has bounded cokernel by the coefficient exact sequence. Thus $\operatorname{rank}W=1+n$ and **$U$ is one integral line**. Even its failure of saturation is controlled: $U^{\rm sat}/U=H_{\rm tors}$, which is therefore cyclic.

Here is an exact formula at every $m$ for the difference between finite and universal classes. Let $J_m$ be the image of $X[f_m]$ in $C$. Then
$$
               A_m[Z]/\operatorname{im}(H)\simeq C[p^m]/J_m.          \tag{4}
$$
In fact $A_m=X/f_m X$ by R2152. Apply the kernel-cokernel sequence of $Z$ to $0\to f_m X\to X\to A_m\to0$. The quotient on the left of (4) is the kernel of $f_m X/Zf_m X\to C$. The domain identifies by multiplication by $f_m$ with $C/J_m$, and the arrow is multiplication by $(1+p)^{p^{m-1}}-1$, a unit times $p^m$. This proves (4). In particular the discrepancy is bounded at fixed $p$.

## The growth for actual point ideals

Let $F$ be the largest finite $\Lambda$-submodule of $X$, which exists by noetherianity. For each $m$ the kernel $X[f_m]$ is finite. Indeed $X/f_m X$ is finite, so localization at each height-one divisor of $f_m$ kills $X$ by Nakayama, and the kernel is supported at the maximal ideal only. Conversely $f_m$ kills $F$ for all large $m$ by continuity. Hence $X[f_m]=F$ eventually.

Let $V$ be the inverse image of $(X/F)[Z]$ in $X$. It contains $H$ with finite index since $ZV\subset F$, and $V/F$ is free of rank $n$. For all sufficiently large $m$
$$
                  H\cap f_m X=f_m V=p^m V.                         \tag{5}
$$
Indeed $f_m w\in H$ is equivalent to $Zw\in X[f_m]=F$. Write $c_m=(1+p)^{p^{m-1}}-1$. Then $f_m w-c_m w\in F$ for $w\in V$. For $m$ so large that $f_m F=0$, the action of $f_m$ on $V$ satisfies $f_m^2=c_m f_m$. Using $f_{m+1}=(1+f_m)^p-1$ gives $f_{m+1}=(c_{m+1}/c_m)f_m$ there. The ratio has valuation one, so after finitely many more steps the discrepancy $f_m-c_m$ on $V$ vanishes uniformly. This proves (5).

For any finitely generated $\mathbf Z_p$-submodule $L\subset H$ of rank $a$, (5) implies
$$
              \ell\operatorname{im}(L\to A_m)=am+c(L)
                      \quad(m\text{ sufficiently large}).           \tag{6}
$$
To see this, use Smith form on the image of $L$ in $V/F$. For large $m$, projection embeds $p^m V$ into $V/F$ with image $p^m(V/F)$. For each nonzero Smith direction with exponent $s$, the corresponding generator lifted to $L$ has torsion coordinate killed by $p^{m-s}$, in a fixed splitting of $V$ over $\mathbf Z_p$. The length is thus the sum of $m-s$ over these directions plus the fixed length of $L\cap F$.

The Kummer classes of $P_1,P_2$ span a two-dimensional plane in $W\otimes\mathbf Q_p$. Indeed the points are independent over $\mathbf Q$ as in the original rank calculation. A relation over $K$ in the CM ring would, by conjugation and subtraction, give an integral relation. Alternatively, on the rational Kummer classes over $\mathbf Q_p$ as coefficient field, restriction to $K$ is injective and the two components are exchanged by conjugation, so projection to either is injective. By (2) and (3) the image $L$ of their $\mathbf Z_p$-span in $H$ has rank $a=1$ or $2$. The points killed in $H\otimes\mathbf Q_p$ span at most one rational line. Formula (6) on a single nonzero direction now proves assertion 2, since $A_m[Z]$ is killed by $p^m$.

Finally $\ell A_m[Z]=\ell(C/p^m C)=mn+\ell C_{\rm tors}$ eventually. Subtract (6) to get $b=n-a$. By the original strict comparison $n=1+r$, with $r$ the usual primary corank, even by parity. Thus $b=r$ or $r-1$, giving (1). For $r=0$ every point outside the exceptional line already gives bounded index, by assertion 2. This proves assertion 3.

## A consequence for individual primitive prime factors

For a fixed $p$ and any $P$ covered by assertion 2, **every sufficiently large $m$** has a prime $\mathfrak l$ in the displayed primitive product with
$$
 v_p(b_{\mathfrak l}(P,m))=O_{p,P}(1),\qquad
 \operatorname{ord}(e_\omega[\mathfrak L]_p)\ge p^{m-O_{p,P}(1)}.   \tag{7}
$$
Here the order in (7) is taken in the ordinary class group at $F_m$. To check this, $A_m$ has exponent dividing $p^{m+C_p}$ for a constant $C_p$. Indeed $X$ is finitely generated torsion over $\Lambda$. Its $p$-power torsion is killed by a fixed power of $p$ by noetherianity. The quotient is free of finite rank over $\mathbf Z_p$ by Weierstrass preparation applied to an annihilator with its common $p$-power removed. On this free module some $\gamma^{p^{m_0-1}}$ is the identity modulo $p$. The corresponding $f_{m_0}$ has finite cokernel by control. Thereafter the binomial formula gives $f_{m+1}=p f_m$ times an automorphism congruent to the identity modulo $p$ on the free module, proving the exponent bound including the fixed torsion cost. At least one summand of $z_m(P)$ must have order at least that of $z_m(P)$ itself. Combining this fact with the exponent bound proves (7).

Thus high-order classes occur among very specific degree-one primitive factors at every split study prime. What remains for the horizontal question is control of the index in (1) on infinitely many different study primes. High order of a single factor does not bound the number of independent directions.
