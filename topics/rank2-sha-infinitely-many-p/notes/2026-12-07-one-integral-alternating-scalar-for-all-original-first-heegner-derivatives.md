# One integral alternating scalar for all original first Heegner derivatives

Keep the fixed curve $E=389\mathrm a1$, $K=\mathbf Q(\sqrt{-7})$, a fixed rational Mordell–Weil basis $P_1,P_2$ and a generator up to fixed index $P_-\in E(K)^-$ as in the [second-to-first theorem](2026-12-07-from-an-original-second-heegner-value-to-a-positive-density-of-first-derivatives.md). One may use $P_1=(0,0)$ and $P_2=(1,0)$ in the model $y^2+y=x^3+x^2-2x$. [Cremona elliptic curve data and its original generator convention](https://www.wstein.org/Tables/cremona/INDEX.html)

For every sufficiently large $p$ there is a **single $\mu_p\in\mathbf Z_p$** with the formula below at every depth and every Kolyvagin prime of that depth. The actual Heegner point, both fixed rational points, the negative point and the orientation of the local pairing enter the formula. No analytic normalization is assigned to $\mu_p$. Set $q=p^j$, and let $\mathcal L_j$ consist of the good primes $r\nmid p\cdot 7\cdot389$ inert in $K$ for which $q\mid n_r=r+1$ and $q\mid a_r(E)$. Keep a generator $\sigma_r$ of the full ring class circle. The first derivative $W_r=\sum_{i=0}^{r}i\sigma_r^iY_r$ has a unique Kummer descent $v_{r,j}\in M_j=\mathrm{Sel}_{q}(E/K)^+$. Indeed $Y_1=0$, and the original norm, conjugation and strict moving-place calculation in the preceding note apply.

## The orientation at one prime

Use $R_j=\mathbf Z/q$. At $r\in\mathcal L_j$ the module $E[q]$ is trivial over $K_r=\mathbf Q_{r^2}$. For a finite local class $z$, write $C_r(z)=z(\mathrm{Frob}_{r^2})\in E[q]$; $F_r$ acts as rational $r$-power Frobenius. Define $\mathcal T_{r,j}(z)$ to be the homomorphism inflated from the totally ramified cyclic ring class extension at $r$, with value $F_r C_r(z)$ on $\sigma_r$. The order of that extension is $n_r$, divisible by $q$. The [opposite-face computation](2026-12-07-from-an-original-second-heegner-value-to-a-positive-density-of-first-derivatives.md) proves that this is exactly the transverse class from the original first derivative in the $r$ direction when the other face is $z$. With the cup product using the Weil pairing from the principal polarization, put
$$
 L_{r,j}(z)=\iota_q\operatorname{inv}_{K_r}
              \big(\mathcal T_{r,j}(\mathrm{loc}_r z)
                         \ \cup_{e_q}\ \mathrm{loc}_r P_-\big),
\qquad
 \iota_q:(q^{-1}\mathbf Z)/\mathbf Z\ \longrightarrow R_j,\quad a/q\mapsto a .
\tag{1}
$$
Here $z\in M_j$ and $P_-$ denotes its $q$-Kummer. In this convention the theorem is
$$
       v_{r,j}=(\mu_p\bmod q)
              \big(L_{r,j}(P_2)P_1-L_{r,j}(P_1)P_2\big)
                      \quad\text{in }H^1(K,E[q]).
\tag{2}
$$
In particular its restriction identifies the *whole* $W_r\bmod qE(H_r)$ with this rational point combination. Replacing $\sigma_r$ by $\sigma_r^u$ multiplies both $W_r\bmod q$ and $L_{r,j}$ by $u^{-1}\bmod q$. The scalar therefore does not depend on the choice of these generators.

For distinct $r,t\in\mathcal L_j$ the genuine $D_rD_tY_{rt}$ descends. Both norm factors are divisible by $q$. Its localizations at $r,t$ are precisely $\mathcal T_{r,j}(\mathrm{loc}_r v_{t,j})$ and $\mathcal T_{t,j}(\mathrm{loc}_t v_{r,j})$, and every other localization is finite. Global Tate reciprocity with $P_-$ yields
$$
                         L_{r,j}(v_{t,j})=-L_{t,j}(v_{r,j}).
\tag{3}
$$
Moreover $L_{r,j}(v_{r,j})=0$ since $v_{r,j}$ itself is strict at $r$.

## Spanning even at higher congruence depth

For every $J\ge j$, the $L_{r,j}$ with $r\in\mathcal L_J$ span the entire $R_j$-dual $M_j^\vee=\mathrm{Hom}_{R_j}(M_j,R_j)$. For if $0\ne z\in M_j$ then, over $K(E[p^J])$, its restricted homomorphism has its exact original order by Sah's lemma applied to the central scalar $2$. Its image is the whole $E[p^s]$ for that order $p^s$ by full linear image. The same applies to $P_-$ with order $q$. Choose rational Frobenius $hc$ with $c$ actual complex conjugation and $h$ in the absolute group of $K(E[p^J])$. On $(hc)^2$ the two homomorphisms project with $(1+c)$ on the positive class and $(1-c)$ on the negative class. Each projected value individually has maximal order with probability $1-1/p$, hence both can do so simultaneously. These conditions involve a finite joint extension. Chebotarev gives primes of $\mathcal L_J$ with the two full orders, as in the preceding note. Since the two Frobenius lines are opposite and the negative finite value is primitive, their local pairing (1) is nonzero. Thus the common annihilator in $M_j$ is zero. For a finite $R_j$-module the evaluation duality with $R_j$ is perfect, as follows by checking cyclic summands or by finite Pontryagin duality. Hence the span is all of $M_j^\vee$.

There is now a unique $R_j$-linear operator
$$
                       A_j:M_j^\vee\longrightarrow M_j,
                 \qquad A_j L_{r,j}=v_{r,j}.
$$
Indeed if $\sum b_r L_{r,j}=0$ then (3) implies every $L_{t,j}$ kills $\sum b_r v_{r,j}$; apply the spanning result. Conversely the same relations give $\lambda(A_j\eta)=-\eta(A_j\lambda)$ on the entire dual. These arguments use the actual globally descended classes, including any a priori possible finite Sha component.

In fact
$$
                           \operatorname{im}A_j\subseteq
                          V_j=E(\mathbf Q)/qE(\mathbf Q).
\tag{4}
$$
If every $v_{r,j}$ is zero there is nothing to prove. Otherwise [R1225](../results/R1225-the-second-inert-heegner-quotient-and-the-exponent-of-the-whole-primary-group.md) applied to that prime kills the whole $\Sha(E/\mathbf Q)[p^\infty]$ by $p^{j-1}$: $(\sigma_r-1)D_r^{(2)}Y_r\equiv-\sigma_r W_r\bmod q$. Now choose $J=2j-1$. For $r\in\mathcal L_J$, the same $W_r$ descends at level $p^J$, and reduction of this global class to level $q$ is $v_{r,j}$ by uniqueness of descent. The transition on the Weil–Châtelet images is multiplication by $p^{J-j}$, as follows from the Kummer diagram. The plus Sha component is identified with the rational one by restriction–corestriction at odd $p$. It is therefore killed in this transition, proving $v_{r,j}\in V_j$ for these higher-congruence primes. Their $L_{r,j}$ still span the entire original dual. This proves (4) for **all** $r\in\mathcal L_j$ with a single finite higher level.

By skew-symmetry, if $\eta$ annihilates $V_j$ then $\lambda(A_j\eta)=-\eta(A_j\lambda)=0$ for every $\lambda$, so $A_j\eta=0$. The restriction $M_j^\vee\to V_j^\vee$ is surjective by exact finite Pontryagin duality. Consequently $A_j$ induces a unique alternating operator from the dual of the fixed free rank-two plane $V_j$ to that plane. Its matrix in the displayed basis is $\left(\begin{smallmatrix}0&\mu_{p,j}\\-\mu_{p,j}&0\end{smallmatrix}\right)$ for a unique $\mu_{p,j}\in R_j$ (the diagonal is zero since $p$ is odd). This establishes (2) at one depth.

## Exact transitions, density and the original exponent

For $r\in\mathcal L_{j+1}$, reducing $E[p^{j+1}]\to E[p^j]$ by multiplication by $p$ carries the higher transverse class of any fixed rational point to its lower one: both are inflated from the same circle and their prescribed generator values reduce compatibly. Likewise its finite Kummer reduces to the lower finite Kummer. The Weil pairing satisfies $e_{p^j}(pX,pY)=e_{p^{j+1}}(X,Y)^p$. The invariant at the lower level is thus $p$ times the higher element of $\mathbf Q/\mathbf Z$, and the two $\iota$ identifications make this ordinary reduction modulo $p^j$. Hence $L_{r,j+1}(P_i)\bmod p^j=L_{r,j}(P_i)$. The $W_r$ descents also reduce compatibly. Since these $r$ span $V_j^\vee$, $\mu_{p,j+1}\equiv\mu_{p,j}\bmod p^j$. Their inverse limit is the scalar in (2).

Put $h=v_p(\mu_p)$, allowing $h=\infty$. Among primes $r\in\mathcal L_j$ for $j>h$, the exact relative density for which $W_r\bmod q$ has the maximal possible order $p^{j-h}$ is
$$
                            (1-p^{-1})(1-p^{-2}).
\tag{5}
$$
Indeed $C_r(P_1),C_r(P_2)$ are independent uniform positive-line coordinates and $C_r(P_-)$ is an independent uniform negative-line coordinate conditional on the Frobenius conjugacy class of $c$ in $K(E[q])/\mathbf Q$. To check independence, over that field the three simultaneous Kummer translations fill $E[q]^3$: the independent classes stay independent mod $p$ by the scalar argument over the level-$q$ field; any proper invariant subspace in $E[p]^3$ would be killed by a nonzero scalar row, and Nakayama lifts the surjectivity. Independence of the three rational point classes over $K$ modulo $p$ follows from their fixed saturations and signs. Squaring $hc$ projects these three independent translations surjectively onto the required three lines. Local Tate and Weil pairings are perfect on opposite lines with the finite–transverse generator, so the content of the row $(L_{r,j}(P_1),L_{r,j}(P_2))$ is the sum of the valuation of the one negative coordinate and the minimum of the two positive valuations, truncated at $j$. It is zero precisely when the negative coordinate is a unit and the two positives are not both multiples of $p$, giving (5). More generally for $0\le k<j-h$ the relative density of order $p^{j-h-k}$ is
$$
 (1-p^{-1})(1-p^{-2})\sum_{a+b=k,\ a,b\ge0}p^{-a-2b}.
$$
The remaining density has zero value mod $q$. For absolute densities multiply by $1/(2\varphi(q)^2)$: $K$ is disjoint from the torsion field, and the centralizer of $\operatorname{diag}(1,-1)$ in $\mathrm{GL}_2(R_j)$ consists of the invertible diagonal matrices.

By the [second-to-first theorem](2026-12-07-from-an-original-second-heegner-value-to-a-positive-density-of-first-derivatives.md), $h+1$ for finite $h$ is exactly the least precision $j$ at which **any** original $D_d^{(2)}Y_d$ for an inert $d$ with $p^j\mid d+1$ survives. Then $p^h\Sha(E/\mathbf Q)[p^\infty]=0$. If $\mu_p=0$ every such original second value vanishes at its permissible precision. Formula (2) has a further integral consequence for actual $Y_r$: its right side can be lifted to a rational point $Q_r$, and $(W_r-Q_r)/q$ is a genuine global point of $E(H_r)$. Thus $(n_r/q)Y_r$ is $(\sigma_r-1)$ times that actual point. This uses the full Mordell–Weil group; its inverse point need not have norm zero. In particular at a supersingular auxiliary prime this holds at the full $p$-depth of $r+1$.

## Exact order of the whole usual primary group at ordinary study primes

For every sufficiently large good ordinary $p$, whether split or inert in $K$, one has
$$
 \begin{split}
 \mu_p\ne0&\quad\Longleftrightarrow\quad
                 \Sha(E/\mathbf Q)[p^\infty]\ \text{is finite},\\
 \#\Sha(E/\mathbf Q)[p^\infty]&=p^{\,2v_p(\mu_p)}
                   \qquad\text{when finite}.
 \end{split}
\tag{6}
$$

Apply Wei Zhang's Theorems 1.1 and 1.2 to this fixed Heegner pair. Here $N^-=1$, $N^+=389$, the fixed discriminants are coprime, and residual surjectivity holds outside a fixed finite set. Hypothesis $\spadesuit$ holds: the displayed minimal model has discriminant $389$ and multiplicative reduction of type $I_1$ there, so the Tate-curve inertia transvection is nontrivial on $E[p]$ for $p\ne389$ (after at most an unramified quadratic twist). Zhang requires ordinary reduction and $p\nmid7\cdot389$ but not splitting in $K$. In his §3.7 the single-prime derivative includes the final term $n_r\sigma_r^{n_r}$, which is zero at precisely the permitted levels $j\le\min(v_p n_r,v_p a_r)$. The class-number factor is one. A fixed change between isogenous modular quotients and a fixed rational normalization preserves these divisibility indices outside its fixed denominator and degree primes; a fixed translation contributes $\binom{n_r}2$ times that translation and so vanishes modulo $p^j$. Alternatively take the same optimal modular quotient and cusp normalization throughout. Changing the chosen Heegner translate does not change its vanishing or order.

If the usual rational primary group is finite, the signed usual Selmer coranks over $K$ are $r^+=2,r^-=1$, using the fixed negative-twist theorem. Zhang's Theorem 1.2 gives Kolyvagin vanishing order $\nu=\max(r^+,r^-)-1=1$. Hence some original single-prime first derivative survives at a permitted precision and $\mu_p\ne0$ by (2). Conversely finiteness follows already from the exponent bound. In this case $\epsilon_\nu=\epsilon(E/\mathbf Q)(-1)^{\nu+1}=+$ and $\nu=r^{-\epsilon_\nu}$. The equality clause in Zhang's Remark 18, stating Kolyvagin's structure theorem, now gives
$$
            \#\Sha(E/K)[p^\infty]=p^{2(\mathcal M_1-\mathcal M_\infty)} .
$$
Here $\mathcal M_\infty=0$ by Theorem 1.1, and $\mathcal M_1=h$ by the definition in §3.8: $h+1$ is the first permitted depth at which any single-prime class is nonzero, including the existence statement from (5). The negative-twist primary group is zero outside the fixed finite exceptions. Quadratic restriction–corestriction then gives the rational cardinality in (6). The input is the higher-rank Kolyvagin structure statement; the rank-one analytic BSD formula in Zhang's Theorem 10.2 is not used. [Wei Zhang, *Selmer groups and the indivisibility of Heegner points*, Theorems 1.1–1.2, §§3.7–3.8 and Remark 18](https://math.mit.edu/~wz2113/math/online/Kconj.pdf)

The argument compares all original circle readouts for a fixed $p$. It supplies no common nonzero rational value for the $\mu_p$ as $p$ varies. In particular it leaves open the required infinitude of primes with finite whole primary group.