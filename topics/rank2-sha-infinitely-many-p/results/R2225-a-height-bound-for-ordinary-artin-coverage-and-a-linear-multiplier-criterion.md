# R2225 — A height bound for ordinary Artin coverage and a linear multiplier criterion

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-a-height-bound-for-ordinary-artin-coverage-and-a-linear-multiplier-criterion.md)。以下保留全部证明正文。

# A height bound for ordinary Artin coverage and a linear multiplier criterion

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, let $p$ be a sufficiently large good split prime, and put $L=p^m$. With the notation of [R2152](../notes/2026-12-11-the-entire-artin-matrix-of-a-single-division-slot-and-its-higher-jordan-layers.md), put $B_m=A_m/ZA_m$, the finite group dual to the integral strict character tests at this level. For a finite list $\mathcal W$ of nontorsion rational points use
$$
                       H(\mathcal W)=\sum_{W\in\mathcal W}(1+\hat h(W)).
$$
In the pure primitive ideal $I_m(W)$ of [R2155](../notes/2026-12-11-primitive-denominator-ideals-of-two-fixed-points-in-the-entire-division-tower.md), each $\mathfrak l$ has a unique first-slot marker. Count the distinct classes in $B_m$ of the individually marked primes of all these ideals, after first applying the ordinary tame projector. Divide this count by $|B_m|$, and denote the resulting fraction by $\rho_{\rm pure}(\mathcal W;p,m)$. Membership here ignores multiplicity. Define $\rho_{\rm diag}$ in the same way with the inert rational factors of the fully primitive diagonal ideals from [R2218](../notes/2026-12-12-primitive-mixed-denominator-ideals-and-the-exact-loss-on-return-to-one-division-slot.md), retaining the first-slot marker.

**Theorem.** There is a constant depending only on this fixed curve such that, at every indicated $p,m$,
$$
 \begin{split}
    |B_m|&\ge L\,|\Sha(E/\mathbf Q)[L]|,\\
    \rho_{\rm pure}(\mathcal W;p,m)
       &\ll_E \frac{H(\mathcal W)}{\log L\,|\Sha(E/\mathbf Q)[L]|},\\
    \rho_{\rm diag}(\mathcal W;p,m)
       &\ll_E \frac{L H(\mathcal W)}{\log L\,|\Sha(E/\mathbf Q)[L]|}.
                                                               \tag{1}
 \end{split}
$$
The same upper bounds apply if the fractions use the whole $A_m$ as denominator and count classes there. In particular the following sufficient criteria concern the **entire usual primary group**.

* At infinitely many distinct study primes, suppose $\rho_{\rm pure}$ is bounded below by a positive constant for lists with $H(\mathcal W)=O(p^2)$ at $m=1$. Then $\Sha(E/\mathbf Q)[p^\infty]=0$ at all sufficiently large such primes. One may use a single $n(p)P$ with $n(p)=O(p)$ for a fixed point $P$, or the square of rational linear combinations of two fixed points with coefficients of size $O(\sqrt p)$. For a single fixed list independent of $p$, even a lower bound $c p^{-2}$ on this fraction suffices. For the diagonal inert fraction of a fixed list it suffices to have a lower bound $c p^{-1}$.
* At a fixed study prime, if $\rho_{\rm pure}$ is bounded below along unbounded $m$ for lists with $H(\mathcal W)=O_p(p^{2m})$, then the original usual $p$-primary group is finite. In particular a single-point multiplier $O_p(p^m)$ is enough at those precisions. For a fixed list the lower bound $c_p p^{-2m}$ suffices.
* Conversely, writing $\delta$ for the original divisible corank, a single multiplier $n$ giving pure coverage proportion at least $\eta>0$ must satisfy
$$
                  1+n^2\hat h(P)\gg_E
                        \eta\,\log L\,|\Sha(E/\mathbf Q)[L]|
                        \ \ge\ \eta\,\log L\,p^{\delta m}.          \tag{2}
$$
Thus any full-coverage multiplier must grow at least on the scale $\sqrt{\log L}$ even at primes of finite primary, and at least on the scale $p^m\sqrt{\log L}$ if the primary is infinite. The corresponding diagonal inert lower bound has an extra factor $L^{-1}$ on the right hand side. These comparisons allow a fixed $P$ in translating the displayed bound to a multiplier bound.

Positive whole-spectrum coverage in the pure problem is possible on **every finite window** with a possibly large single multiplier, as proved below by a split-prime variant of [R2221](../notes/2026-12-12-one-fixed-multiple-realizes-every-ordinary-artin-class-on-finitely-many-primitive-diagonals.md). Independently, Streng's CM primitive divisor theorem gives nonempty actual pure supports, simultaneously through every precision at all sufficiently large study primes. The density and multiplier thresholds in (1) do not follow from mere nonemptiness.

## Length and height

The full unrestricted opposite group $W_m=H^1(G_{K,S},T'_m)$ contains the corresponding CM slot of the usual $L$-Selmer group over $K$. The latter slot is isomorphic as abelian group to $\operatorname{Sel}_L(E/\mathbf Q)$: quadratic restriction identifies the rational group with the reflection invariants over $K$, and projection onto either of the two interchanged CM slots identifies the invariants with that slot. The finite local conditions are compatible by quadratic restriction and averaging since $p$ is odd. The rational Mordell–Weil rank is two with no $p$-torsion. The elementary finite Kummer exact sequence therefore gives size $L^2|\Sha(E/\mathbf Q)[L]|$ for this subgroup. R2152, equation (1), identifies the image of the unrestricted $W_m$ with $A_m[Z]$ with kernel of exact order $L$. On the finite group $A_m$, kernel and cokernel of $Z$ have equal size. This proves the first inequality without any asymptotic defect depending on $p$.

Let $\mathfrak d(R)$ be the denominator ideal of $x(R)$ with the square removed over $K$. There is a uniform bound
$$
                   \log N_{K/\mathbf Q}\mathfrak d(R)
                                  \le C_E(1+\hat h(R)).
$$
This follows from the definition of absolute Weil height, the fixed degree of $K$, and the bounded difference between $\tfrac12h(x(R))$ and the canonical height on the given equation. For the pure marker $R=[\pi^m]W$ one has $\hat h(R)=L\hat h(W)$ by the CM degree. At every prime in $I_m(W)$ the primary reduction of $W$ has order $L$. The rational prime $q$ below is split in $K$ and $\#E(\mathbf F_q)\ge L$. The Hasse bound gives $q\ge(\sqrt L-1)^2$, so $\log q\gg\log L$ uniformly here. Each eligible prime of $K$ supplies just one first-slot marker and has multiplicity at least one in the denominator. The number of possibly distinct Artin readings for the list is consequently at most $C_E L H(\mathcal W)/\log L$. For the diagonal inert primes use $R=[L]W$, of height $L^2\hat h(W)$, and $L\mid q+1$. A rational inert $q$ again supplies one mark; the norm of its prime in $K$ is $q^2$. This gives the diagonal numerator bound and proves (1).

The finite reduced usual primary group has even elementary-divisor multiplicities by its alternating Cassels–Tate pairing. For this curve the divisible corank $\delta$ is also even by parity, as used in R2176. Thus nonzero $\Sha[p]$ has size at least $p^2$, and an infinite primary has $|\Sha[p^m]|\ge p^{2m}$ at every $m$. Apply these inequalities in (1); the logarithm tending to infinity gives each strict contradiction in the criteria. If $\Sha[p]=0$, the entire primary is zero by elementary torsion-group theory. Finiteness at fixed $p$ follows from cofinite generation and zero divisible corank. In the rational coefficient square, the number of points is $O(p)$ and each height is $O(p)$ by the canonical height quadratic form; including repeated combinations or removing zero and torsion points does not affect this bound.

## Obtaining the full pure spectrum on a finite window

For clarity, the finite-window lower side of (2) concerns a nonempty construction. Given a fixed nontorsion $P$ primitive modulo the sufficiently large study primes, and a finite list of pairs, a single $n\equiv1$ at all the study powers can realize **every element of $A_m$** among the *pure* marked factors of $I_m(nP)$ at each pair. Individual intersection multiplicities may again be prescribed modulo arbitrary integers.

Keep the common quotient, level choices $B=m+e$, $D=2m+e+1$, and joint image
$$
          \{(a,yQ_B):\lambda(a)=y\bmod p^d\}
$$
from R2221, where $\exp A_m=p^e$. For the requested $a$, choose $t$ and $u$ there so that $0\le t\le d\le e$, $u$ is a unit, and $p^tu$ represents $\lambda(a)$. Put $h=m+t$. This time choose an actual Frobenius over $K$ whose first division coordinate is $1+p^hu$ modulo $p^{h+m}$ and whose opposite division coordinate is $-1$ modulo $p$. Use the zero-translation lift in the centralizer of the common scalar $-1$, as in R2221. It acts trivially on the first Hilbert quotient because it is trivial on $F_m$, and fixes the selected $p^B$-division of $P$. Multiply it by a division-kernel element whose first translation data are $(a,p^tuQ_B)$. Its Frobenius at the selected place $\mathfrak l$ gives the Artin class $a$ and the indicated Kummer value. This is a degree-one rational split prime, since the prescribed Frobenius lies over $K$. If the full first Frobenius is $\alpha$, the finite Kummer coordinate of the primary reduction $bQ_h$ is $((\alpha-1)/p^h)bQ_B\bmod p^h$. Thus its first primary component is $Q_m$. There is no primary point in the opposite residue slot since its Frobenius minus one is a unit. These facts prescribe precisely the pure marker at this place; the conjugate place gives the opposite CM annihilator.

At an additional distinct study prime $r$ in the finite window one may require the chosen Frobenius to act as $-1$ on $E[r]$. This ensures $r\nmid\#E(\mathbf F_q)$. To see simultaneous availability, over $K$ the full split $r$-Cartan division field is generated in the Galois group by the inertia at the two primes over $r$: the connected ordinary slot has the full cyclotomic tame inertia there and the other slot is unramified, with the roles exchanged at the other prime. All the governing fields for the first study prime (including the good point Kummer field and the Hilbert quotient) are unramified at these primes. Consequently there is no intersection, and the same argument handles distinct $r$'s successively. Conjugate fields can be included to apply rational Chebotarev. This proves availability of all needed split $q$ outside any finite exclusions.

Choose finitely many primes, one for every requested class. The orders of the prime-to-$p$ components of $\bar P$ at these primes are coprime to all study primes. Take one $n$ clearing all those orders and preserving the studied primary markers. At a selected rational prime $q$ the multiplicity can be augmented by any sufficiently large $v_q(n)$, since in the formal group multiplying a nonzero formal point by $v$ raises its valuation by $v_q(v)$ at these unramified good odd places. At the pure marker use $[\pi^m]$ instead of $[p^m]$; the complementary CM scalar is a formal unit away from $p$. Chinese remaindering gives arbitrary prescribed exponent congruences with the same $n$, including weights one modulo $\exp A_m$. The count lower bound in (2) therefore measures the size of an actual finite-window multiplier needed for full ordinary coverage.

## Fixed points have genuine pure support at all large split primes

Fix a rational nontorsion point $P$, let $T=(0,15)$, and fix $H\ge1$. For every sufficiently large split $p$, simultaneously for every $j\ge1$, at least $(2H+1)j$ distinct good rational split primes have the entire reduction of $3^HP$ of exact order $p^j$. More precisely all the points
$$
                          P,\qquad 3^rP\pm T\quad(0\le r<H)
$$
have a primitive divisor of each exact CM type $(\pi^j\bar\pi^b)$, $0\le b<j$. Each such point also has an exact diagonal divisor $(\pi^j\bar\pi^j)$, whose rational splitting type is not specified by this argument.

Indeed Streng's Main Theorem gives a primitive divisor at every invertible ideal outside a fixed finite set for each of these fixed points. Here the full CM order is a PID and all its endomorphisms are defined over $K$. At good reduction a primitive divisor of this ideal-indexed sequence has annihilator exactly the indicated ideal: the ideals whose multiples reduce to the identity are precisely the subideals of that annihilator. Taking $p$ outside the finite union of the supports of the excluded indices works for **all** $j,b$ at once. Finitely many old excluded places cannot be primitive at unbounded indices since their local point groups modulo the formal group are finite and have just one ideal of apparition for each point. The places above $p$ do not contribute: for large split $p$, $\#E(\mathbf F_p)$ is prime to $p$, since $a_p\equiv1\bmod p$ would give $a_p=1$ by Hasse, whereas the group retains its rational three-torsion. Also the finitely many fixed point denominators can be avoided in choosing $p$. [Streng, *Divisibility sequences for elliptic curves with complex multiplication*, Main Theorem](https://msp.org/ant/2008/2-2/ant-v2-n2-p04-p.pdf).

Each off-diagonal prime is split rational by conjugation of the exact annihilator of a rational point. A rational prime accounts for at most one of the ordered types with $j>b$, since conjugation exchanges $(j,b)$ with $(b,j)$. Different labels of points are distinguished by the 3-primary component of $\bar P$, exactly as in R2215. This proves the count with uniformity in $j$. If $P$ is taken in the formal neighborhoods of R2215, that result additionally supplies an inert diagonal prime of odd multiplicity for every point in the list and every $j$ in any prescribed finite range, on a positive-density set of study primes. The number of marked supporting primes gives no lower bound of the same size on the number of **different** classes in $B_m$. Establishing the coverage in (1) at the required height and infinitely many $p$ remains open here.
