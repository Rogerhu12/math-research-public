# R3093 — The two quadratic halves of the actual graph have identical division fields at the study places and a global intersection of exact degree

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-the-two-quadratic-halves-of-the-actual-graph-have-identical-division-fields-at-the-study-places-and-a-global-intersection-of-exact-degree.md)。以下保留全部证明正文。

# The two quadratic halves of the actual graph have identical division fields at the study places and a global intersection of exact degree

Take $A:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$ and the [density $1/64$ set of study primes](../notes/2026-12-13-simultaneous-central-units-for-the-original-quadratic-twist-and-the-weight-four-cm-companion-on-a-chebotarev-set-of-density-one-sixty-fourth.md), omitting finitely many exceptions. Mark the connected prime $\pi$ at $p$ and use $\psi,\bar\psi$ for the two CM lines, $\kappa=\psi/\bar\psi$. Write
$$
 n=p-1,\quad k=1+n/2,\quad \chi=\kappa^{n/2}\bmod p
                    \quad\text{with values in }\{\pm1\}.
$$
Then $\chi$ cuts out $F=K(\sqrt p)$ and $k$ is prime to $n$ and congruent to one modulo six. Use $N=p^b$, $L_b=K(\kappa\bmod N)$ and the [actual raw point $X_b$](../notes/2026-12-13-the-specified-raw-heegner-point-generates-the-halfway-orbit-and-its-native-first-moment-has-full-order-over-the-quadratic-base.md). Form the two ordinary integer points on $A(L_b)$
$$
 U_b^\pm=\sum_{\substack{1\le a<N,\ p\nmid a\\(\frac ap)=\pm1}}
                           [a]\sigma_{a^{-1}}X_b ,
       \qquad Y_b=U_b^++U_b^-,\qquad Z_b=U_b^+-U_b^- .
$$
Let $T_b=K(A[N])$ and let $M_b^\pm$ be the splitting fields of the two full $[N]$-division fibers over $T_b$. Put
$$
               k_p=e_p+\tfrac12\ell\Sha(A/\mathbf Q)[p^\infty],
                  \qquad t_b=\min(b,k_p),
$$
allowing infinite length. Then:

* Both $M_b^\pm/T_b$ are cyclic of degree $p^b$. At each prime over $\pi$ they are totally ramified with **identical** local fields in the local algebraic closure. Over $\bar\pi$ both are completely split, and they are unramified away from $p$.
* Globally
$$
             [M_b^+\cap M_b^-:T_b]=p^{t_b},\qquad
             [M_b^+ M_b^-:M_b^+]=p^{b-t_b}.                         \tag{1}
$$
The extension in the second degree is everywhere unramified and completely split over $p$. It is obtained by adjoining the division field of $Y_b$. The two half fields are exchanged by every lift of the nonidentity automorphism of $F/K$.
* There are canonical descents of these two cyclic extensions to the smaller field
$$
                          C_b=K(A[\bar\pi^b],\sqrt p).
$$
They have the same degrees, intersections and local assertions there. At every prime above $\pi$ their upper breaks over $C_b$ are exactly $1,3,\ldots,2b-1$.
* Over $C_\infty=\bigcup C_b$ the descents give two $\mathbf Z_p$-extensions. They coincide if the original usual primary is infinite. Otherwise their intersection has finite degree **exactly** $p^{k_p}$. In particular the original primary is finite exactly when the extension given by the square half fails to be Galois over $K$.

No prescribed old splitting ray is required in addition to the density set. These are two ramified fields obtained by partitioning the terms of the original sum; no displaced frame or auxiliary conductor is used.

## The two one-dimensional characters

Let $T=T_{\bar\pi}A$. In the ordinary point lattice modulo $p^b$, the two sums $Y_b,Z_b$ transform as $\kappa$ and $\kappa\chi$, respectively, by reindexing. Thus their tame field exponents are $1,k$. Both have zero opposite CM projection: the [all-split rank calculation](../notes/2026-12-13-free-integral-orbits-of-direct-heegner-points-and-exact-descent-of-usual-sha-at-half-the-faithful-coefficient-primes-through-every-wild-layer.md) gives rank zero on that coefficient for every faithful tame exponent $1\bmod6$ and all wild characters. This rational statement suffices since $A(L_b)$ has no $p$-torsion, by the scalar $-1$ on division torsion. The nonzero components use $A[\pi^b]$ in Kummer theory.

On $G_{L_b}$ this latter line identifies with both $T/p^b$ and $T\chi/p^b$ by the same coefficient basis. The connected Kummer classes descend uniquely to
$$
       y_b\in H^1(K,T/p^b),\qquad z_b\in H^1(K,T\chi/p^b),
$$
respectively. In fact, transporting the coefficient line multiplies the Galois action on the classes by the inverse of their point character, so they are invariant; inflation-restriction applies because the coefficient invariants over $L_b$ vanish. Use compatible bases with $[p]$ transitions. Restriction of either class to $G_{T_b}$, or even $G_{K^{\rm ab}}$, is injective on cohomology in the sense that it preserves orders: an inflated class vanishes by the central scalar acting by $-1$ on its coefficients. On $G_{C_b}$ these classes are homomorphisms to $\mathbf Z/p^b$. The kernels of $(y_b\pm z_b)/2$ give the asserted descents, and their base changes to $T_b$ are the actual full division fields.

The [original order theorem](../notes/2026-12-13-the-original-integer-point-formula-and-the-full-global-orbit-square-for-every-sufficiently-large-split-prime.md) gives order $p^{b-t_b}$ for $y_b$. It is locally zero at both study places. Here are the details off the strong ray. At $\pi$ the [direct stabilized local coordinate](../notes/2026-12-13-the-direct-ordinary-heegner-logarithm-generates-the-half-katz-ideal-on-every-sufficiently-large-split-prime-without-an-old-ray.md) lies in $(s-\gamma)$, with $s=\sigma_{1+p}$ and $\gamma=1+p$, since the square of the coordinate generates the Katz ideal with vanishing augmentation in $s/\gamma-1$. The weighted norm $\sum_{i=0}^{p^{b-1}-1}\gamma^{-i}s^i$ kills this ideal in the finite group ring modulo $p^b$ by telescoping. Removing the stabilization gives a unit times the weighted norm plus $p$ times a unit times the preceding raw numerator, so induction gives the same local zero. At $\bar\pi$ the $\pi$ coefficient is étale, and the local point lattice there has no such part. Indeed $L_b$ is totally ramified at both study places, and $A(\mathbf F_p)$ has order prime to $p$ since the density set splits $A[2]$ and $a_p=1$ is impossible. The formal points at $\bar\pi$ use the other coefficient. To descend these zeros, the restrictions to $L_b$ are locally injective: at the étale place for the descended line use the nontrivial residual unramified character. At the connected place the two characters agree on $G_{L_b}$ and the other is étale and residually nontrivial.

The same argument at $\bar\pi$ gives local zero for $z_b$. At $\pi$ it is primitive even locally. Indeed modulo $p$ the weighted sum $Z_b$ gives the nonzero scalar $(p-1)a_p^{b-1}$ times the bottom $\theta^k$ projection of $X_1$, by wild trace. Its connected local logarithm attains the minimum valuation $k/(p-1)$ as proved in the [raw halfway theorem](../notes/2026-12-13-the-specified-raw-heegner-point-generates-the-halfway-orbit-and-its-native-first-moment-has-full-order-over-the-quadratic-base.md). The bottom class stays primitive in the larger local field $L_b$: the whole local $p$-torsion is zero there since both lines restrict to the same nontrivial étale character. Thus $z_b$ has order $p^b$ locally at $\pi$.

Away from $p$ at good primes both classes are unramified: the point classes are unramified and $L_b/K$ is unramified there. At the fixed bad places inertia acts by a nontrivial finite character of order prime to $p$ on the CM line, and likewise on its dual with cyclotomic twist, for large $p$. The quadratic twist is unramified there. The local Euler characteristic gives zero cohomology in degree one. This proves all the asserted exclusions of other ramification.

## Ramification and independence

At $\pi$, restriction of $z_b$ to the local field of $C_b$ preserves order by inflation-restriction: the group of this field over the ground local field is abelian with a tame element acting by $-1$ on $T\chi/p^b$. The homomorphism obtained is onto on inertia as well. Indeed the unramified quotient is acted on trivially by conjugation while the target is acted on by this minus sign. Equivalently, the image modulo the inertia image would be killed by two. The same argument after passing to $T_b$ applies: this extension of the ground field is still abelian and the character still takes the value $-1$. Thus the two half homomorphisms are opposite on the full local group and both have full inertia.

The completion of $C_b$ at this place is $D=D_0(\sqrt p)$ with $D_0/\mathbf Q_p$ unramified. Under local reciprocity the surjection for $z_b$ on principal units, in logarithmic coordinates, is an additive surjection
$$
                     \sqrt p\,\mathcal O_D\longrightarrow\mathbf Z/p^b
$$
odd under $\sqrt p\mapsto-\sqrt p$. The logarithm is an isomorphism on these units and on each deeper unit subgroup since $p>3$. The even part is killed and the odd summand $\sqrt p\,\mathcal O_{D_0}$ maps onto. The odd projection of $(\sqrt p)^j\mathcal O_D$ for $j\ge1$ is $p^{\lfloor j/2\rfloor}\sqrt p\,\mathcal O_{D_0}$. Hence the order of the image of the $j$th unit subgroup is $p^{(b-\lfloor j/2\rfloor)_+}$. The local reciprocity description of upper numbering gives precisely the claimed breaks, including the final break $2b-1$.

Over $C_b$ or $T_b$, the joint image of $(y_b,z_b)$ is exactly
$$
                       p^{t_b}\mathbf Z/p^b \ \oplus\ \mathbf Z/p^b .
$$
In fact the second summand is filled by inertia alone, and the first projection has the stated order. The change to $(y_b+z_b)/2,(y_b-z_b)/2$ has unit determinant. Each individual image has order $p^b$, and the joint order gives (1). The composite over either half is obtained by adjoining $y_b$ alone, so all its claimed local properties follow. Under $G_K$ the two projections transform by the same scalar times $1,\chi$, which proves the exchange assertion. All degrees are unchanged over $K^{\rm ab}$ by the same scalar argument for each coordinate and the separation by the quadratic involution: the joint image there is stable under $(v,w)\mapsto(v,-w)$.

## The two towers

The raw points need no stabilization even to obtain nested division fields. For either sign, in $A(L_{b+1})/p^b$ the Hecke relation gives
$$
                U_{b+1}^\pm\equiv a_p U_b^\pm-pU_{b-1}^\pm ,
$$
with the last term interpreted as zero for $b=1$. This is the trace on every lift of a unit label, and the parent is counted $p$ times after collecting labels at the preceding depth. At $b=1$ the horizontal parent coefficient vanishes modulo $p$ on each half by the sum of the labels in a nontrivial multiplicative subgroup or its coset. The same formula holds separately for the sum and difference. Therefore both reductions to the preceding precision use the **same** unit $u_b$, where
$$
                 u_1=a_p,\qquad u_b=a_p-p/u_{b-1}\quad(b>1).
$$
Indeed multiply the preceding congruence by $p$ before using it at the next precision. The cohomological congruences descend by the injectivity already used, now on restriction to $L_{b+1}$. Dividing both sequences at depth $b$ by $\prod_{i=1}^{b-1}u_i$ thus makes the two homomorphisms compatible on $G_{C_\infty}$ without changing their kernels. No degree drops there by the assertion over $K^{\rm ab}$. The two extensions are procyclic with quotients of all orders $p^b$. Any common finite subextension of degree $p^j$ must be the unique degree-$p^j$ layer of both. Formula (1) proves the intersection and Galois assertions.

The two infinite extensions have the same local behavior at the study places for either value of the original corank. To obtain the desired infinitude from this construction one still needs different global fields at infinitely many different study primes.
