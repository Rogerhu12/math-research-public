# All elementary divisors of the high-level Selmer invariants and the full Galois coinvariants

Keep $E,p,t,K_m,\Delta_m,\Sigma,D,S_l(m),V_l$ of [the invariant theorem](R2119-the-full-galois-invariants-of-the-selmer-groups-at-high-projective-levels.md), including the infinite-order projective Frobenius hypothesis. Write $V_\infty=T_t\otimes\mathbf Q_p/\mathbf Z_p$ and put
$$
                   A_q=V_\infty^{G_{\mathbf Q_q}}\quad(q\in D).
$$
These groups are finite since the receiving factor has good reduction at $q\ne p$. Use $\Delta=\varprojlim\Delta_m$ and
$$
                    X=\left(\varinjlim_{m,l} S_l(m)\right)^\vee
$$
as in [the Iwasawa rank theorem](R2119-the-iwasawa-rank-the-entire-torsion-killed-by-powers-of-the-coefficient-prime-and-weak-leopoldt.md). Write $C$ for an additive group of order $p$.

**Theorem.** For all the $m,l$ of (1) of the invariant theorem, there are abstract group isomorphisms
$$
                 S_l(m)^{\Delta_m}
                       \simeq\mathbf Z/p^l\oplus C^2
                                      \oplus\bigoplus_{q\in D} A_q[p^l].
                                                                            \tag{1}
$$
The full Galois coinvariants satisfy
$$
                X_\Delta\simeq\mathbf Z_p\oplus C
                                      \oplus\bigoplus_{q\in D} A_q^\vee .    \tag{2}
$$
These assertions hold for every indicated receiver. In particular
$$
        |(X_\Delta)_{\rm tors}|
                    =p\prod_{q\in D}p^{v_p(1+q-a_q(t))},                    \tag{3}
$$
where $a_q(t)$ is the trace of arithmetic Frobenius on $T_t$.

The height condition cannot be removed. For $l\ge2$, to realize even all the rational classes unramified outside $p,t$ at height $l$ as Selmer classes by restriction to $K_m$ requires
$$
                       v_p([K_{m,v}:\mathbf Q_p])\ge l\qquad(v\mid p).
                                                                            \tag{4}
$$
In particular $m\ge1+\lceil l/3\rceil$ in general, and $m\ge l+1$ in the good-reduction-up-to-twist case.

## 1. The rational groups and their local detection

Put $\Sigma_0=\{p,t,\infty\}$, and abbreviate
$$
                    H_l=H^1(G_{\mathbf Q,\Sigma},V_l),\qquad
                    H_l^0=H^1(G_{\mathbf Q,\Sigma_0},V_l).
$$
The invariant theorem identifies $H_l$ with the left side of (1). At $p$ and globally the full torsion in $V_\infty$ is exactly the rational line $C$ by §2 there. The same holds at $t$: the residual invariants have order $p$ since $t\not\equiv1\bmod p$, and the lower-left extension class $\Lambda_p[t]/q_p(t)$ has nonzero valuation modulo $p$ there, excluding fixed points of order $p^2$ as in that argument.

The localization $H_l^0\to H^1(\mathbf Q_p,V_l)$ is injective for all $l$. Indeed at $l=1$ project to $\mu_p$. The rational Kummer classes of $p,t$ have independent local images since $q_p(t)\ne0$. Thus a class zero at $p$ is additive, and still zero at $p$ as an additive class by absence of $\mu_p$ there. The only global additive line unramified outside $\Sigma_0$ is the degree-$p$ cyclotomic character by Kronecker–Weber and $t\not\equiv1\bmod p$. It is nonzero locally at $p$. This proves the base case. For $l>1$ reduce to $V_{l-1}$ and apply induction. A class in the kernel now comes from the residual module. Its local residual preimage at $p$ is a boundary from $H^0(\mathbf Q_p,V_{l-1})=C$. This same invariant is available globally, so subtract its global boundary and use the base case.

It follows also that a class of $H_l$ locally zero at all places of $\Sigma$ is zero. Indeed it is unramified at $D$, so lies in $H_l^0$ and is detected at $p$. By self-duality and Poitou–Tate this gives an exact sequence
$$
          0\to H^2(G_{\mathbf Q,\Sigma},V_l)\to
             \bigoplus_{v\in\Sigma}H^2(\mathbf Q_v,V_l)
                                      \to H^0(\mathbf Q,V_l)^\vee\to0 .
$$
The local orders from $p,t$ are each $p$. The others at finite places are $|A_q[p^l]|$ by local duality. Hence
$$
              |H^2(G_{\mathbf Q,\Sigma},V_l)|
                               =p\prod_{q\in D}|A_q[p^l]|.
$$
The global Euler characteristic gives
$$
                           |H_l|=p^{l+2}\prod_{q\in D}|A_q[p^l]|,           \tag{5}
$$
since the invariants have order $p$ and complex conjugation has one negative direction of length $l$ by the cyclotomic determinant. The same calculation without $D$ gives $|H_l^0|=p^{l+2}$. Here we use Milne, [Arithmetic Duality Theorems](https://www.jmilne.org/math/Books/ADTnot.pdf), Chapter I, §§4–5.

## 2. The elementary divisors

Put $H_\infty=H^1(G_{\mathbf Q,\Sigma},V_\infty)$. The kernel of $H_l\to H_\infty[p^l]$ is the boundary of $C=H^0(\mathbf Q,V_\infty)$ for multiplication by $p^l$, and the map is onto. Under the projections from $H_l$ to $H_1$ the boundary of a generator maps to the corresponding nonzero boundary at height one, by naturality using multiplication by $p^{l-1}$ in the middle of the coefficient sequence. Consequently the kernel is a direct summand in $H_l$: it is an order-$p$ subgroup meeting $pH_l$ trivially, and a linear functional on $H_l/pH_l$ splits it.

Now
$$
                 |H_\infty[p^l]|=p^{l+1}\prod_{q\in D}|A_q[p^l]|.
$$
These orders for all $l$ determine the abstract group, since $H_\infty$ is discrete $p$-primary with finite subgroup killed by $p$, so its dual is finitely generated over $\mathbf Z_p$. We obtain
$$
                      H_\infty\simeq\mathbf Q_p/\mathbf Z_p
                                      \oplus C\oplus\bigoplus_{q\in D} A_q.
                                                                            \tag{6}
$$
This proves (1) by the splitting just shown. In particular the same argument for $\Sigma_0$ gives $H_l^0\simeq\mathbf Z/p^l\oplus C^2$.

For the direct limit of the Selmer groups the $\Delta$-invariants are exactly $H_\infty$. Indeed the invariants at fixed height stabilize by restriction by the invariant theorem. In taking either direct limit, an element fixed in the limit has a representative at a finite stage with only finitely many translates under $\Delta$. Their equalities hold together at some higher finite stage, giving a fixed representative. The restriction isomorphisms in (2) there commute with coefficient inclusion, so this proves the identification. Dualizing (6) gives (2). At $q\in D$ the endomorphism $\operatorname{Frob}_q-1$ of $T_t$ has nonzero determinant $1+q-a_q(t)$ by good reduction and finiteness of the local $p$-power torsion. Its elementary divisors give the kernel on $V_\infty$, proving (3).

## 3. A lower bound for the necessary field height

We recall the rational Selmer calculation needed for (4). At height one the local condition at $p$ projects into the unit subgroup with coefficients $\mu_p$. For instance restrict to the field of index $p+1$ of good reduction and use (2) of [the local multiplicative calculation](R2119-exact-local-multiplicative-descent-at-every-good-exceptional-level.md), at $d=1$. This local assertion uses only the receiving factor's model, and a nonunit valuation class stays nonunit by the prime-to-$p$ index. Equivalently use the local isogeny conditions in [the isogeny theorem](R2119-exact-local-isogeny-selmer-conditions-and-the-moving-ray-class-group.md). A rational Selmer class thus has multiplicative projection in the line of $[t]$, since it is unramified outside $\Sigma_0$. This line is attained by the Kummer class of the rational generator of $C$ by [the rigidity theorem](R2119-rigidity-of-the-second-galois-layer-across-non-wieferich-auxiliary-levels.md).

Subtract a multiple of that class to leave an additive one. At $t$ the localized point completion is the torsion $C$ by §1 and the open pro-$t$ subgroup of the local points. Its Kummer image projects nontrivially to $\mu_p$ by the same valuation at $t$. Hence the residual additive class must be zero locally there, also as an additive character since $\mu_p(\mathbf Q_t)$ is trivial. The rational additive line of §1 has nonzero value at $t$ by $q_p(t)\ne0$. This proves that the rational height-one Selmer group consists exactly of the torsion class. By the Kummer sequence the localized Mordell–Weil rank and the $p$-primary Tate–Shafarevich group over $\mathbf Q$ are zero. Thus at every height the rational Selmer group is just the image of $C$ and intersects $p H_l^0$ trivially by §2.

Choose $z\in H_l^0$ of order $p^l$. Suppose its restriction is Selmer over $K_m$. Let $b=v_p([K_{m,v}:\mathbf Q_p])$. Local corestriction at $p$ makes $p^b z$ locally Kummer at $p$, since the omitted factor is prime to $p$. At $t$ the local cohomology modulo Kummer is killed by $p$ by self-duality and the order-$p$ Kummer subgroup. At all remaining finite places $z$ is unramified with good receiving reduction. It follows that $p^{\max(1,b)}z$ belongs to the rational Selmer group, so vanishes by the preceding trivial intersection. Since $l\ge2$ this forces $b\ge l$. The projective principal groups give $b\le3(m-1)$. In the good-twist case $b=m-1$ by §1 of [the two-block theorem](R2119-two-full-cyclic-blocks-of-actual-points-at-every-depth-of-the-exceptional-prime.md). This proves (4).
