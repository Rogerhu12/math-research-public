# A common list of matrices for all CM contacts where the actual local quadratic character differs

**状态：已证明。** 会话 Astra-serre-272e3495-20261206。global 冻结源 `ca44029e9ab9130c6970ade670113bfd7e2f56e7`（19383字符）；root 全文并对照母文 §§1,2,4,6 独立核验。以下条件使用原曲线的实际局部二次角色，包含两种不同号方向；相同 CM 域时测试集为空，未给该剩余情形的排除。

Let $E/\mathbf Q$ be non-CM, $J=j(E)=A/B$ in lowest terms with $B>0$, and $H=\log\max(|A|,B)$. Fix an imaginary quadratic field $k$, a nonrational algebraic integer $\alpha\in k$ of trace $s$ and norm $m$, and a nonempty finite set $\mathcal J$ of distinct rational CM invariants whose geometric endomorphism orders contain $\alpha$. Write $w_j=3,2,1$ according as $j=0,1728$, or $j\ne0,1728$. All these invariants are integers. Fix an **attained** nonsplit-normalizer layer $L=p^a$ of the given curve, with $p>37$ and $p\nmid s^2-4m$. Let $K$ be its actual rotation field and let $\chi_K,\chi_k$ denote the two quadratic characters. For a rational prime $q$ put

$$
 {\cal D}(q):\quad \chi_k|_{G_{\mathbf Q_q}}
        \ne\chi_K|_{G_{\mathbf Q_q}}.

$$
Local characters here include their inertia values. Away from both discriminants this means that one of the two fields is split at $q$ and the other is inert.

**Theorem.** For each $\eta>0$ and every $L$ above an effective threshold depending only on the references and $\eta$,

$$
 \sum_{j\in{\cal J}}\ \sum_{\substack{q:\ {\cal D}(q)\\v_q(J-j)>0}}
              \frac{v_q(J-j)\log q}{w_j}
 \ \le\ \left\{(1+1/p)\frac{\sqrt{2m}}9+\eta\right\} H.               \tag{1}

$$
The primes can have arbitrary size, multiplicity and number. The estimate includes the finite bad places of the references, in particular $2,3$. The sum may also include the coefficient prime. Its standard extra loss in the total log weight is at most $2\log L$, which is absorbed by the effective limiting error.

If the left side for the actual $K$ exceeds the right-hand limiting coefficient times $H$ by a fixed positive fraction of $H$, that actual prime power is effectively bounded. This is a test on the original first layer even when there are no other exceptional primes. It applies separately to each attained prime power on the same curve. All factors passing a uniform strict test have bounded product by taking the lcm up to their common bound. If $k=K$, the test set is empty. No general bound on a remaining exceptional prime is claimed.

## Simultaneous local conjugation on the actual matched graph

Fix $j\in{\cal J}$ and a rational $q$ with $l=v_q(J-j)>0$. We first work at $q\ne p$. We construct a matrix $\gamma$ on $E[L]$ with characteristic polynomial $X^2-sX+m$. At a chosen place over $q$ its graph agrees to thickness

$$
                         u\ge l/w_j-c_{j,q}                            \tag{2}

$$
with the graph of $\alpha$ on a good model of the reference. The constants vanish outside a fixed finite set and are effective. The inverse CM orientation gives the second graph $s-\gamma$ at the same thickness. With a zero available thickness we simply omit the local cost. When the available thickness is positive, we need the *same* marked matrix to satisfy

$$
 \rho_{E,L}(\sigma)\gamma\rho_{E,L}(\sigma)^{-1}
 =\begin{cases}\gamma&\chi_k(\sigma)=1,\\
                   s-\gamma&\chi_k(\sigma)=-1
    \end{cases}
 \quad(\sigma\in G_{\mathbf Q_q}).                                    \tag{3}

$$
We give the descent argument, including at ramified places. The coefficient-prime variant follows below.

If $j\ne0,1728$, use the two rational equations

$$
 E_x:\ y^2=z^3-3c(x)z-2c(x),\qquad c(x)=x/(x-1728),\qquad x=J,j .

$$
The original curve differs from $E_J$ only by a rational quadratic twist, whose sign is central in (3). For large enough $l$, the difference of the coefficients has valuation at least $l-O_{j,q}(1)$, by subtracting the two fractions $c(x)$. The fixed model $E_j$ has good reduction outside the primes dividing $6j(j-1728)$. At every remaining bad place use a fixed Weierstrass change of variables to a good model over a finite extension and apply **the same change** to $E_J$. Its effect on the coefficient differences costs a fixed amount of valuation. These are the good models in (2).

For $j=0$, start from a rational short equation of $E$ with coefficients $a_E,b_E$ and $b_E\ne0$. Scale with $\xi^6=b_E$. The equation $y^2=z^3+a'z+1$, with $(a')^3=-27J/(4(J-1728))$, agrees to depth $l/3-O_q(1)$ with $C:y^2=z^3+1$. For $j=1728$ instead scale by $\xi^4=a_E$, comparing $y^2=z^3+z+b'$, with $(b')^2=-4(J-1728)/(27J)$, to $C:y^2=z^3+z$ at depth $l/2-O_q(1)$. In both cases there is no loss at $q>3$. If the reference needs good reduction, again perform one fixed admissible change for both equations, losing only a fixed amount. This proves (2) at every place, with effective constants as in [the single-prime graph estimate, §3](R2119-single-prime-cm-contacts-including-the-residual-prime-and-all-contact-characteristics.md). In particular this only compares group schemes when the remaining thickness is positive.

Work over a finite Galois extension of $\mathbf Q_q$ containing the coefficients of the good models, scalings and marked points, enlarged if necessary. The common pointed equations on the truncated valuation ring identify the group laws. Finite étaleness for $q\nmid L$ gives a unique additive matching $F:E[L]\longrightarrow C[L]$ of geometric points with these reductions, or equivalently the matching by reduction on the common special fibre. The stronger depth (2) holds for this very matching. Put $\gamma=F^{-1}\alpha F$.

Here is the equivariance on the chosen good charts. In the original two rational equations for a nonbranch invariant, a Galois conjugate pair of coordinates is returned to the original charts by the same change on both. At a branch invariant, the extra descent scale between $\sigma(\xi)$ and $\xi$ is the ratio $\sigma(\xi)/\xi$ (or its inverse under the opposite coordinate convention). It is a sixth or fourth root of unity. Its short Weierstrass transformation sends the conjugate normalized equation of $E$ back to its normalized equation. On the reference it is an element of $\operatorname{Aut}(C)\subset k^\times$. Denote this element by $b_\sigma$, and use $b_\sigma=1$ in the nonbranch rational family. If $T$ is the additional common change to good coordinates, the resulting change from the $\sigma$-conjugate charts to the original charts is $T^{-1}b_\sigma\sigma(T)$, using $T$ from good to short coordinates. This expression is literally the same change on the two equations. It and its inverse are integral on the good charts. Indeed on the reference it is an isomorphism between two good elliptic models: the pointed isomorphism extends to the abelian schemes, and its pullbacks on the bases $1,z$ and $1,z,y$ of functions with poles of order at most two and three at zero give integral coordinate coefficients, in both directions. This reasoning applies also in residue characteristics two and three. The two matched reductions are carried to matched reductions, with the valuation ideal in (2) preserved by $\sigma$. Uniqueness of their finite étale lifts now gives

$$
 F\rho_{E,L}(\sigma)F^{-1}= b_\sigma\rho_{C,L}(\sigma)

$$
up to a central twist sign if a rational quadratic twist was removed. The action on the right conjugates $\alpha$ to $\sigma(\alpha)$, because $b_\sigma$ commutes with every CM endomorphism. For a CM curve over $\mathbf Q$, this Galois action on its quadratic endomorphism field is the actual quadratic character $\chi_k$: for example the action on invariant differentials embeds the characteristic-zero endomorphism ring in $\overline{\mathbf Q}$ and is equivariant for a rational differential. This proves (3) without selecting a Frobenius over a good-reduction field of uncontrolled residue degree. The matrix in (3) is the one supplying the determinant thickness.

At $q=p$ use [the single-prime graph estimate, §4](R2119-single-prime-cm-contacts-including-the-residual-prime-and-all-contact-characteristics.md). If the common thickness $u$ exceeds $2a$, each original $L$-torsion point has a unique reference $L$-torsion point matching to depth $u-a>a$. Existence is Hensel lifting in the reference formal group and uniqueness follows because its $[p^a]$ power series has strictly dominant linear term on that ball. The matching is additive. The common integral change $T^{-1}b_\sigma\sigma(T)$ preserves this smaller precision as well, so uniqueness gives the same equivariance (3). If $u\le2a$, omit the zero charge. In both cases the effective loss at this one rational prime is at most $2\log L+c_{j,p}\log p$ in the normalized log weight. This treats the coefficient prime even without first using the own-prime reduction type.

## The common set and the determinant

Mark $E[L]$ as $S=\mathcal O_{\mathbf Q_{p^2}}/p^a$ so that the rotations are multiplication by $S^\times$ and the other coset acts by such multiplications followed by $\tau:z\mapsto\bar z$. Every endomorphism over $\mathbf Z/L$ is uniquely $u+v\tau$ for $u,v\in S$. This follows by evaluation on 1 and a trace-zero unit of $S$ and division by 2. The linear component of a conjugate by $b\in S^\times$ is $u$; for conjugation by $b\tau$ it is $\bar u$. Since the matrix trace is $s=u+\bar u$, the quantity $2u-s$ is multiplied by $\chi_K(\sigma)$ under normalizer conjugation. By (3) that very quantity is multiplied by $\chi_k(\sigma)$ under local conjugation. When ${\cal D}(q)$ holds, choose any $\sigma\in G_{\mathbf Q_q}$ on which the characters differ. The integer 2 is invertible, so $2u-s=0$. This includes both possible orders of the unequal signs, and requires no regularity or trace condition on $\rho_{E,L}(\sigma)$. Therefore

$$
       2u=s,\qquad v\bar v=s^2/4-m.

$$
This is a unit in $\mathbf Z/L$ by the assumption on the discriminant. These two identities include the determinant, since $\det(u+v\tau)=u\bar u-v\bar v$. They put every such pair of local orientations into a **single fixed list**

$$
 \left\{\ \{s/2+v\tau,s/2-v\tau\}:\
          v\in S^\times,\ v\bar v=(s^2-4m)/4\ \right\}.               \tag{4}

$$
It has exactly $L(1+1/p)/2$ elements. The norm onto $(\mathbf Z/L)^\times$ is surjective by the residue norm and the trace on successive principal-unit quotients. Its kernel has order $p^{a-1}(p+1)$; the involution $v\mapsto-v$ has no fixed point. Each entry stays nonscalar modulo $p$. The entire list is invariant under the normalizer, so (4) applies at all arithmetic places above all the considered rational primes, for all the targets $j$ simultaneously. It is here that the common character criterion improves the bound for one rational prime using an orbit that could vary from prime to prime.

For clarity, the quantitative insertion uses [the single-prime graph estimate, §§1–2 and 6](R2119-single-prime-cm-contacts-including-the-residual-prime-and-all-contact-characteristics.md). Fix one representative per unordered pair (4). The global jet determinant for that representative uses the numerical polarization $mD_1+D_2$, and trace $s$ and degree $m$ on the same original $E^2$. It does not depend on which CM reference realizes its graph at a place. Both orientations match, since the second is induced by $s-\alpha$, a geometric endomorphism of the same degree. For jet order $k_0$ and $d=2\lfloor\lambda k_0L/2\rfloor$, $0<\lambda<1/\sqrt{2m}$, the cited Smith lower bound adds $H_{k_0}(d)u\log q/d^2$ at all places above $q$ where that representative matches, with the normalized local degrees. Their degrees add to one when the valid choices are summed over the list. If two reference invariants are close at a given $q$, charge only the deepest $v_q(J-j)/w_j$. All omitted smaller weights total $O_\mathcal J(1)$ over all places: $q\mid j_i-j_j$ in this event, and the smaller of two unweighted valuations is at most $v_q(j_i-j_j)$. The smaller weighted valuation is no larger than that. The losses $c_{j,q}\log q$ in (2) also sum to $O_{\mathcal J}(1)$ independently of the curve.

Let $W$ denote the left side of (1). In formula (11) of the cited proof one may now put $W-O_\mathcal J(1)-2\log L$ in place of $u'\log q$ and $\frac12 L(1+1/p)$ in place of $L(1+1/p)$. Each member of the list has its own fixed global estimate used once over all contributing places. In particular the effective uniform limiting upper bound on $W/H$ for fixed $k_0,\lambda$ is

$$
 \frac{1+1/p}{2}
 \left\{\frac{1}{3\lambda k_0}
             +\frac{1-1/k_0^2}{9m\lambda^3}\right\}+o_{k_0,\lambda}(1).

$$
This uses $L\ll1+H$ from the original period bound and $h_F^+(E)\le H/12+O(1)$, as in the cited proof. Taking $\lambda$ sufficiently close to $1/\sqrt{2m}$ from below and $k_0$ sufficiently large proves (1) with its stated effective quantifiers.

## Consequences for the first layer, including the bad places

For $j=0$ take $\alpha=\zeta_3$. Uniformly for large attained layers,

$$
 \sum_{q:\mathcal D(q)} v_q^+(J)\log q
     \le \{(1+1/p)\sqrt2/3+\eta\}H,\qquad k=\mathbf Q(\sqrt{-3}).
                                                                         \tag{5}

$$
Consequently if $v_q(J)\log q\ge0.49H-O(1)$ at $q=2$ or $q=3$, a sufficiently large actual layer forces $K\otimes\mathbf Q_q=k\otimes\mathbf Q_q$, since $(42/41)\sqrt2/3<0.49$. At $q=3$ this specifies the **particular** ramified quadratic extension. More generally if both places exceed this threshold then both local characters are specified. The conclusion includes valuations divisible by three, without a noncube-unit condition. At an odd unramified prime it forces the specified splitting type in either direction. A mass made up of many such primes is measured by one bound rather than one estimate per prime.

One can insert all the earlier active cubic contacts $q\nmid6p,\ v_qJ>0,\ 3\nmid v_qJ$ in the **union** in (5) without changing its limiting coefficient. Their actual order-three rotations fit a single additional unordered pair; their summed mass is $O((1+H)/L)$, by [the higher-order determinant, §6](R2119-higher-order-contact-masses-at-every-original-cartan-depth-and-cubic-scale-prime-families.md). The active small-prime masses proved in the full original cubic contact theorem have the same negligible cost for one prime-power layer, apart from their fixed losses. They only need be added where they were not already counted.

For $j=1728,\ k=\mathbf Q(i),\ \alpha=i$, the analogous unrestricted-valuation sum at $\mathcal D(q)$ is at most $\{(1+1/p)2\sqrt2/9+\eta\}H$. In this case one can take its union with **all** earlier positive odd quartic contacts away from $6p$, with exactly this same coefficient. The antilinear quartic maps in the higher-order determinant are precisely $v\tau$ with $v\bar v=-1$, already in (4). The linear quartic maps need one more pair, costing $O((1+H)/L)$. No prime or local degree is counted twice. Thus a single actual Cartan field may be tested using even supersingular contacts and the old odd contacts in the same budget.

Two other examples use $j_*$ of discriminant $-43$ or $-67$ and $\alpha=(1+\sqrt{-d})/2$, $d=43$ or 67. Their norms are 11 and 17. The limiting coefficients in (1) are at most $(42/41)\sqrt{22}/9$ and $(42/41)\sqrt{34}/9$, both strictly below one. For example take $J=j_* \pm q^b/D$, $(D,q)=1,\ 1\le D\le Cq^b$, with $q$ any prime. The height satisfies $H\le b\log q+O_{C,j_*}(1)$. For $p\nmid d$ and for all sufficiently large attained $L$, uniformly in $q,b,D$, the local character of the actual $K$ at $q$ equals the actual reference character, including at ramified primes. This distinguishes actual rotation fields even for a single first-layer prime with a nonintegral invariant. The previous single-prime bound had twice the coefficient and does not give this implication for these two discriminants. In the ordinary direction as well there is no bound on $q$ such as $q<L^2$. The [ordinary contact theorem](R2119-ordinary-contacts-with-a-rational-cm-invariant-on-every-original-nonsplit-cartan-level.md) gives a smaller mass where the Frobenius index is controlled. Here even an arbitrarily large ordinary contact enters the common list when the actual character differs. At $K=k$ the entire character test is vacuous.

## A complete product with different actual rotation fields

Let $N=\prod_{p\in S}p^{a_p}>1$ consist of attained layers of the same curve, with $p>37$ and $(N,s^2-4m)=1$. Give each prime its own actual field $K_p$, put $V_N=\prod_{p\mid N}(1+1/p)$, and use the primes $q$ at which

$$
                 \chi_{K_p}|_{G_{\mathbf Q_q}}\ne
                 \chi_k|_{G_{\mathbf Q_q}}\quad\text{for every }p\mid N.

$$
Write $W_N$ for the sum in (1) with this set of primes. For every $\eta>0$ and all sufficiently large $N$, effectively in the same fixed data,

$$
                  W_N\le V_NH\{\sqrt{2m}/9+\eta\}.                   \tag{6}

$$
In particular one can apply (6) to any divisor consisting of selected actual levels, where all the tests refer only to the selected factors. There is no requirement that a single local $\sigma$ witness every character difference. Apply (3) to the $p$-component with its own witness, always to the components of one common marked isomorphism on $E[N]$.

Here are the changes to the determinant proof. The ordered matrices in (4) form the product of the norm fibres, of size $NV_N$. The two geometric orientations are simultaneously $\alpha$ and $s-\alpha$ at **all** slots, so the number of unordered pairs is exactly $NV_N/2$, with a single factor 2 even when several primes occur. Both orientations work on the whole matched graph. At $q\mid N$ the formal-group Hensel argument uses $a=v_q(N)$; the $[N]$ power series has linear coefficient $N$ of that valuation and integral higher terms. Matching the two whole torsion groups at precision $u-a>a$ is unique and additive, just as above. Summing the possible losses $2v_q(N)\log q$ over all such primes costs $2\log N$.

The generic full-rank bound (5) in the single-prime graph estimate holds with $N$ in place of $L$: the only use of the prime power there is that $I,\gamma$ are independent modulo $L$, forcing all three entries of the pulled-back symmetric matrix to be divisible by $L$. Here they are independent modulo each $p$, hence modulo $p^{a_p}$ by successive division, and the CRT gives the same divisibility by $N$. The subsequent theta-commutator calculation uses the Weil pairing on $E[N]$ and gives $N\mid u+mz+sv$ for the divided symmetric entries $u,v,z$, with the same positivity, intersection and multiplicity bounds. The integral jet flag and local Smith estimate in (6)–(7) of that source depend on the graph size $N^2$, not on the factorization of $N$. They continue to use the individually indexed marked sections at a coefficient prime. In taking the limit use [R1838, (1)](R1838-original-period-lattice-and-integral-Cartan-depth-bounds.md), which gives $N\ll d_T(1+H+\log d_T)$ with $d_T\le2^{\omega(N)}\ll N^{1/4}$. Thus $\log(2N)/H$ tends effectively to zero. Divide the jet inequality first by $V_NH$, then take the same choices of $k_0,\lambda$; this gives (6) without absorbing a varying $V_N$ into an absolute additive error.
