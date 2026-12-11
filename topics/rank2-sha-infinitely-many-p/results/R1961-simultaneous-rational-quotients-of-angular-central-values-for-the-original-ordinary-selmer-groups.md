# R1961 — Simultaneous rational quotients of angular central values for the original ordinary Selmer groups

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-simultaneous-rational-quotients-of-angular-central-values-for-the-original-ordinary-selmer-groups.md)。以下保留全部证明正文。

# Simultaneous rational quotients of angular central values for the original ordinary Selmer groups

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, and let $\psi$ be its primitive CM character, normalized on ideals so that $\psi\bar\psi=\mathbf N$. Write $\ell_n=L_K(\bar\psi^{\,2n+1},n+1)$. For $6\mid n$, let $u_n$ be the $n$th physical derivative at the origin of the fixed degree-ninety section $s_{225}(2z)$ in the $E_1$ differential. These are rational numbers. We use the absolute primitive central-value formula already proved for this exact finite row and period. In particular, for fixed nonnegative $a_i,b_i$ with the same number of terms and $\sum a_i=\sum b_i$, it gives
$$
 \prod_i\frac{(a_iJ)!\,\ell_{a_iJ}}{(b_iJ)!\,\ell_{b_iJ}}
   =\left(\prod_i\frac{u_{a_iJ}}{u_{b_iJ}}\right)^2
 \qquad(6\mid J)
 \tag{1}
$$
whenever the denominators are nonzero. Indeed the normalized central value is $A B^n n!\ell_n=A' B'^{\,n}u_n^2$, and both geometric progressions cancel. This uses the primitive finite characters at $2,3,5$: the finite unit character of $\psi$ has exponent dividing six, so $\psi^{2n+1}$ retains its conductor. The sources for (1) are the notes [on the absolute primitive central values](../notes/2026-12-08-the-absolute-primitive-central-values-in-the-supersingular-newton-formula.md) and [on the physical row in every weight divisible by six](../notes/2026-12-08-the-same-scalar-five-theta-rows-in-all-angular-weights-divisible-by-six.md).

**The local order.** Fix a sufficiently large good rational split prime $p=v\bar v$, and use the embedding in which $\psi(\bar v)$ is a $p$-adic unit. The BK condition for the corresponding CM component is unrestricted at one place and zero at the conjugate place. Let $\mathscr K_p$ denote the anticyclotomic Katz series of $\psi$ and put $e_p=\operatorname{ord}_{\Gamma=1}\mathscr K_p$. It is a finite integer satisfying
$$
 e_p\ \ge\ \operatorname{corank}_{\mathbf Z_p}\operatorname{Sel}_{p^\infty}(E/\mathbf Q)
       =2+\dim_{\mathbf Q_p}V_p\Sha(E/\mathbf Q).
 \tag{2}
$$
We detail why the usual discrete group occurs here. The ordinary anticyclotomic main conjecture for the type $(-1,0)$ character $\psi$ with $\psi^c=\bar\psi$ and root number $+1$ identifies the characteristic ideal of its one-variable torsion Selmer dual with the Katz series after scalar extension and inversion of $p$. Here these are precisely the type, symmetry and sign of the elliptic character. See [Castella, Remark 4.1.2 and Theorem 4.1.3](https://web.math.ucsb.edu/~castella/Kato-Schoen.pdf) and [Agboola–Howard, Theorem 2.4.17 and the ordinary main conjecture](https://aif.centre-mersenne.org/articles/10.5802/aif.2206/). The Katz series is thus nonzero. The restriction of the base finite Selmer group of the CM component to the invariants in the anticyclotomic extension has finite kernel. In fact the global invariants of the discrete representation over that pro-$p$ extension are zero: at the place of connected ordinary torsion the residual tame character is nontrivial and survives the extension. The integral ordinary conditions contain the restricted finite conditions up to finite groups, and away from $p$ the two have the same rational local condition. Alternatively this last assertion follows by ordinary control at good ordinary places and bounded Tamagawa terms at the fixed bad places. The two conjugate CM components of the usual Selmer group over $K$ are exchanged by complex conjugation. Restriction from $\mathbf Q$ and invariants identify its rational corank with that of either component over $K$. Finally the rank of the augmentation quotient of the torsion dual is bounded above by the length of its localization at the augmentation prime. This is (2), using the one-variable theorem before specialization.

**Interpolation in the primitive angular weights.** Choose any positive $N$ divisible by $6(p-1)$. The character $\xi=(\bar\psi/\psi)^N$ is unramified away from $p$ in its $p$-adic realization and factors through the anticyclotomic $\mathbf Z_p$-extension. Indeed the old finite characters have disappeared, and the finite part of the ray group at the two split places has exponent dividing $p-1$, since $K$ has class number one. On principal units in a marked $p$-adic factor it has infinite image, so the analytic map $t\mapsto\xi^t$ has nonzero tangent at $t=0$. Thus the order of $G_p(t)=\mathscr K_p(\xi^t)$ at zero is exactly $e_p$.

For $n=Nt>0$ the formula of [Burungale–Castella–Skinner–Tian, Theorem 4.4](https://doi.org/10.1007/s40316-022-00203-y) with the parameter called $j$ there equal to zero gives
$$
 G_p(t)=A_p B_p^{\,n} n!\ell_n
             \left(1-\frac{\bar\psi(\bar v)^n}{\psi(\bar v)^{n+1}}\right)^2 .
 \tag{3}
$$
The periods in (3) use the common complex and $p$-adic CM comparison as in that theorem. Equivalently, take products with equal total weights before identifying their algebraic values in $\overline{\mathbf Q}_p$. The common scale and the period to the $2n$th power then disappear. To check the $L$-argument, $\psi^{-1}(\bar\psi/\psi)^n=\bar\psi^{2n+1}\mathbf N^{-(n+1)}$. The conductor in the Katz formula can be chosen to be the primitive conductor of $\psi$; the displayed old Euler factors of this imprimitive notation are therefore genuinely absent from the primitive series too. At $p$, self-duality makes the two removed ordinary factors equal. Since $v_p(\bar\psi(\bar v))=1$, their product tends to $1$ as positive integers $n$ tend to infinity in the ordinary Archimedean sense.

**The same rational values at all chosen study primes.** Let $S$ be an arbitrary nonempty finite set of sufficiently large good split primes. Set $N=6\operatorname{lcm}_{p\in S}(p-1)$ and $J_k=N(\prod_{p\in S}p)^k$. For any fixed positive integers $a_i,b_i$ satisfying the two balancing conditions of (1), all relevant central values are nonzero for $k$ sufficiently large. In fact, in any one completion $t=J_k/N$ tends to zero, and $G_p(ct)$ has an isolated zero at zero and no other zeros sufficiently near it for each of the finitely many fixed positive $c$. Comparison via (3) proves the assertion. At each $p\in S$ one has the simultaneous equalities of limits
$$
 \lim_{k\to\infty}
 \prod_i\frac{(a_iJ_k)!\,\ell_{a_iJ_k}}{(b_iJ_k)!\,\ell_{b_iJ_k}}
 =\left(\frac{\prod_i a_i}{\prod_i b_i}\right)^{e_p}
 \quad\text{in }\mathbf Q_p .
 \tag{4}
$$
Indeed the left member before passage to the limit is the one rational square in (1); the Euler factors in (3) tend to one and $G_p(ct)/G_p(t)\to c^{e_p}$. For instance the scale $a_1=1,a_2=3,b_1=b_2=2$ gives $(3/4)^{e_p}$ simultaneously. The formula holds in the indicated completions of a single rational number; it does not compare archimedean and $p$-adic asymptotics of the individual central values.

A version measures the orders exactly by rational valuations at a finite stage and uses angular multipliers at most the largest study prime. Suppose $S\subset[X,2X-2]$, with $X>5$. Use the rational number
$$
 B_{S,k}=\prod_{r\in S}
       \frac{u_{rJ_k}u_{J_k}}{u_{((r+1)/2)J_k}^2}.
 \tag{5}
$$
Each factor balances its total angle. For $r\in S$, $(r+1)/2<X$; at a fixed $p\in S$, only $r=p$ contributes to the $p$-valuation of the ratio $\prod_{r\in S}r/((r+1)/2)^2$. This valuation is exactly one. The nonzero limit in (4) therefore gives, for all sufficiently large $k$ depending on $S$,
$$
 2v_p(B_{S,k})=e_p\qquad(p\in S).
 \tag{6}
$$
In particular $e_p$ is even and the numerator of (5) in lowest terms has precisely this half-order at each chosen prime. For any one prime a stabilized valuation equal to one implies finiteness of the whole usual $p$-primary Tate–Shafarevich group by (2). The cutoffs in (4)–(6) are not asserted to be uniform in $S$, and the denominator and height outside $S$ are not bounded by the local equalities.