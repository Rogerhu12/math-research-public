# Individual prime divisors in every CM rectangle stay at bounded Frobenius depth on one axis while the other axis splits arbitrarily deeply

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, $\mathcal O=\mathcal O_K$. Fix a finite abelian extension $J/K$. There is a fixed integer $c>0$ depending only on $J,E$ such that, for every fixed rational nontorsion $P$, every sufficiently large rational study prime $p=\pi\bar\pi$ split in $K$ and **every** pair of positive integers $u,v$, there is a degree-one good prime $w$ of $K$ over a rational prime $\ell$ with
$$
 \begin{split}
 &\operatorname{Ann}_{\mathcal O}(\overline{[c]P})=(\pi^u\bar\pi^v),\\
 &u\le v_\pi(\psi(w)-1),\qquad v_{\bar\pi}(\psi(w)-1)\ge v,\\
 &v_p\!\left(d_w([\pi^u\bar\pi^v c]P)\right)+v_\pi(\psi(w)-1)
                               \le u+t_p(P)-1.                       \tag{1}
 \end{split}
$$
Here $\psi$ is the actual CM Frobenius character, $\pi=\psi(\mathfrak p)$ for the first study place, $d_w$ is integral formal intersection depth, and $t_p(P)=v_p(\log_E([d]P))$ with $d=\operatorname{ord}(\bar P\in E(\mathbf F_p))$. The rational prime $\ell$ splits completely in the normal closure of $J$. All valuations at either study place have $v(p)=1$. Interchange the two axes to obtain (1) in the other direction, potentially at a different prime.

For fixed $p,u$ the primes obtained as $v>u$ varies are rationally distinct. Their opposite Frobenius coordinates tend to one, whereas the first coordinates remain outside the fixed neighborhood $1+\pi^{u+t_p(P)}\mathcal O_\pi$. If $v\ge u+t_p(P)$, the same prime satisfies
$$
          v_p(\ell-1)=v_\pi(\psi(w)-1),\qquad
          E[\bar\pi^v]\subset E(\mathbf F_\ell)            \tag{2}
$$
using good reduction to identify the torsion with the special-fiber group. At any $p$ for which $t_p(P)=1$, the shallow Frobenius valuation is exactly $u$ and the multiplicity is a $p$-unit. The claim holds at all large split study primes with the indicated finite $t_p(P)$.

The [marked mixed-ideal theorem](2026-12-12-primitive-mixed-denominator-ideals-and-the-exact-loss-on-return-to-one-division-slot.md) already treated these rectangles. For this very point $[c]P$ its tame projected class on descending the full, positively weighted mixed ideal to the first division field is $\varphi(p^v)z_u([c]P)$ and vanishes for $v>u$. Conclusion (1) concerns individual prime factors of that positive mixed ideal in precisely this zero-class range. The [fixed finite family for the diagonal](2026-12-14-a-fixed-finite-family-of-elliptic-units-reads-the-exact-first-artin-digit-of-the-full-two-sided-primitive-denominator-at-every-wild-level.md) gave a cyclotomic norm valuation at square levels. Here the auxiliary product can be nonrational, the controlled coordinate is one specified CM character, and its upper bound is independent of how deep one forces the other coordinate.

## The nonrational product and its two base disks

Take the fixed functions $F_i$ and support integer $c$ of the finite family. In particular, each is rational and normalized by $F_i(O)=1$, its divisor has only fixed torsion support with nonconjugate annihilators at a fixed split tag prime, and those annihilators are divisible by the conductors of $J$ and of its conjugate. Fix a sufficiently large $p$. For $u,v\ge1$ define
$$
   C_{u,v,i}(P)=
       \prod_{\substack{T\in E[\pi^u\bar\pi^v]\\
                     T\ {\rm primitive\ on\ both\ axes}}}
                              \frac{F_i(P+T)}{F_i(T)}\ \in K^\times.
$$
The product is fixed by $G_K$. The primitive set is generally exchanged with the transposed one by complex conjugation. The two actual Frobenius multipliers $\pi,\bar\pi$ permute the old divisor, so the normalized kernel-product formula applied on the four neighboring corners gives
$$
 C_{u,v,i}(P)=
 \frac{F_i([\pi^u\bar\pi^v]P)F_i([\pi^{u-1}\bar\pi^{v-1}]P)}
      {F_i([\pi^u\bar\pi^{v-1}]P)F_i([\pi^{u-1}\bar\pi^v]P)}.
                                                                    \tag{3}
$$
The rational reduction order $d$ is prime to $p$ and tends to infinity with the study prime. Let $P_0$ be its prime-to-$p$ torsion lift at the connected place $\mathfrak p$. Then $[\pi]P_0=P_0$, and $L=\log_E(P-P_0)$ has valuation $t=t_p(P)$. At $P_0$ (3) equals one. Write $g_i=(d\log F_i)/\omega_E$, and abbreviate $f_{i,j}=g_i([\bar\pi^j]P_0)$. The four formal increments in (3) have the common factor $z=\pi^{u-1}\bar\pi^{v-1}L$. The numerator base disks have indices $v,v-1$ with increments $p z,z$. The denominator disks have indices $v-1,v$ with increments $\pi z,\bar\pi z$. Thus
$$
  \log_\pi C_{u,v,i}(P)
      =z(\pi-1)(\bar\pi f_{i,v}-f_{i,v-1})+
                              O\big(p^{\,2(u-1+t)}\big).              \tag{4}
$$
By finite detection in the diagonal theorem, for each $v$ at least one $i$ gives a unit coefficient in (4). Its choice is independent of $u$. Specifically the two residue points have order $d\to\infty$, and the would-be common ratio $\bar\pi\bmod\pi$ is outside $\mu_3$ because the rational three-torsion is fixed by both CM Frobenius and cube roots of unity. We conclude that for this $i$ and all $u\ge1$,
$$
                v_\pi(\log_\pi C_{u,v,i}(P))=u+t-1.                 \tag{5}
$$

## Factoring over the CM base

At any good exterior prime with nonzero valuation in $C_{u,v,i}$ there is a unique collision of the reduction of $P+T$ with a divisor point $S$. Two such collisions differ in both old and study order, hence coincide. The support annihilator of $\bar P$ is $(\pi^u\bar\pi^v)\operatorname{Ann}(S)$. Its fixed asymmetric tag proves that $w$ is split over $\mathbf Q$. The CM Frobenius fixes $\bar P$ and its whole $\mathcal O$-span. Therefore $\psi(w)\equiv1\bmod \pi^u\bar\pi^v\operatorname{Ann}(S)$ and $\ell$ splits completely on the prescribed abelian ray. The point $[c]P$ has the exact mixed annihilator in (1). The signed valuation of $C_{u,v,i}$ at $w$ is the order of the old divisor at $S$ times the formal depth in (1), by étaleness at $w$ of $[\pi^u\bar\pi^v c]$. At either study place one whole primitive component survives reduction, while all fixed old points and the rational point have reduction of order prime to $p$. At the finitely many old exceptional places all primitive $p$-torsion survives after potential good reduction for all large $p$ and cannot hit the fixed old difference. Thus the entire prime ideal factorization is supported at the described exterior places.

Since $K$ has class number one, each $\psi(w)$ is a generator of its prime ideal. The fractional ideal factorization of $C_{u,v,i}$ can be read as an element factorization using these very generators, up to a CM unit. Every CM unit has zero $p$-adic logarithm. Consequently
$$
      \log_\pi C_{u,v,i}(P)=
              \sum_w \operatorname{ord}_w(C_{u,v,i}(P))\,
                                             \log_\pi\psi(w).         \tag{6}
$$
The left hand side has valuation (5) and every $\psi(w)$ is one modulo $\pi^u$. At least one summand in (6) has valuation at most $u+t-1$. Removing its fixed old divisor multiplicity does not change the $p$-valuation for large study primes. This is (1). If $v\ge u+t$, the opposite coordinate differs from one by strictly higher valuation than the selected first coordinate. The identity $\ell=\psi(w)\overline{\psi(w)}$ yields (2).

For distinct values $v,v'>u$ the ordered pairs of annihilator exponents $(u,v),(u,v')$ are different even up to interchange, so the rational primes are distinct. In the full positive mixed divisor of the old theorem use its uniquely marked prime above this $w$. Its multiplicity is precisely the depth used in (1). Thus the individual-prime assertion still holds after identifying the containing positive ideal; it does not need a nonzero descended class.

For the actual moving Heegner numerator the [local division and primitive-norm identity](2026-12-13-the-full-local-division-of-the-original-stickelberger-point-and-the-exact-denominator-digits-left-by-the-primitive-torsion-norm.md) already proves local full division at each study place. For these normalized units the underlying distribution relation has no pole at the identity: the two-sided primitive product $B_b$ satisfies $B_b([p^r]Z)=B_{b+r}(Z)$ from complete fibers of each full generator. Over any finite extension $L/K_\pi$ each $G_L$-orbit in the latter product is a norm from $L(T)$ containing $E[p^{b+r}]$, because its label is an $\mathcal O/(p^{b+r})$-generator. Transitivity of norms and local reciprocity give a rational unit part congruent to one modulo $p^{b+r}$. This comparison specifies the limit of using the same products after taking a local norm of a locally $p^r$-divisible point.
