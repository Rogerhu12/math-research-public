# The two genus rows of one quartic Katz measure at the doubly inert ring prime

**已证明。** 对固定容许研究素数 $p$ 及每个预定深度 $a$，可在同一正密度辅助素数集合上，把无字符参考与原 $137$ 属角色同时读作同一个完整模数上的 Katz 测度。在这些 $q$ 上，参考行的完整中心二阶矩估值恰为只依赖 $p$ 的 $c_p$。原坏条件迫两个 $137$ 属陪集各自的中心二阶矩有同一估值，并在深度 $a+c_p$ 同余。原属角色行单独非零尚未证明。

Put $K=\mathbf Q(\sqrt{-7})$, $I=\mathbf Q(i)$, $H=KI$, $F=\mathbf Q(\sqrt7)$, $r=137$ and $\gamma=\chi_r\circ N_{K/\mathbf Q}$. Use $E_1=X_0(32)$, its primitive Gaussian Hecke character $\psi$, the original horizontal $32$ flag, and the ordinary CM type $\Sigma$ of $H$ induced by a fixed ordinary type of $K$. Fix one of the study primes of the [simultaneous local Selmer theorem](R1082-a-study-relaxed-class-makes-the-companion-derivative-primitive-and-recovers-the-original-second-coefficient.md). Thus $p>137$, $p\equiv7\bmod8$, $p$ splits in $K$ and $\chi_r(p)=-1$, with the fixed exceptions in that theorem excluded. For each $m=p^a$, choose $q$ from its Chebotarev set, with $\chi_r(q)=-1$. In particular $q$ is inert in both $K$ and $I$, splits in $F$, and $p^a\Vert q+1$. Write $C=\langle Z\rangle$ for the true order-$m$ ring quotient at $q$, oriented with $d_q(\mathfrak p)=1$, $d_q(\mathfrak p_2)=0$ for the selected primes of $K$ over $p$ and $2$. The coefficients below are taken in a common ring of $p$-adic integers $\mathcal O$ containing the periods or evaluations in question. The valuations use $v_p(p)=1$.

Fix the primitive reference at $c_0=5r$, with ring character $\epsilon_0=\gamma\delta_5$, $\delta_5=\chi_5\circ N_{K/\mathbf Q}$. Let $K_0,B_0$ be the actual quartic Katz boundary value and the actual square of the elliptic depleted logarithm at this reference. Their nonvanishing, and their definitions before the choice of $q$, are in the [fixed boundary comparison](R1082-a-nonzero-quartic-katz-boundary-value-and-the-centered-moment-of-the-original-split-ray.md). Set
$$
                           c_p=v_p(K_0/B_0).
$$

## One measure with both tame characters

At each classical weight $j\ge0$ use
$$
 \chi_{j,\epsilon}=\mathbf N_K\Lambda_{j+1}\epsilon,\qquad
 \lambda_{j,\epsilon}=(\psi\circ N_{H/I})
                         (\chi_{j,\epsilon}^{-1}\circ N_{H/K}).
$$
Use $\Lambda_n((z))=(z/\bar z)^n$ with the orientation of the [original quartic comparison](R1082-the-second-angular-coefficient-of-a-single-quartic-katz-measure-on-the-original-split-ray.md). At $j=-1$, $\lambda_{-1,1}=(\bar\psi\circ N_{H/I})^{-1}$. Put $\mathfrak C$ equal to the common full tame modulus in $H$ consisting of the original Gaussian conductor over $2$, the four primes over the completely split prime $r$, and the two primes over $q$, of exponent one away from $2$. For the last assertion, the two $F$-primes over $q$ are inert in $H/F$. Both completions of $H$ are $K_q=I_q=\mathbf Q_{q^2}$, and the norm to $K$ on each completion identifies the local field with $K_q$. Hence every nontrivial angular character pulled back to $H$ is ramified at both primes and has exact exponent one. At $r$ the genus $\gamma$ is ramified at every prime above $r$, while the trivial genus has no conductor there. At $5$ the separate comparison uses its actual exponent-one quadratic characters. These decompositions retain all original ramification at $2$.

Take Hida–Tilouine's standard measure at $\mathfrak C$, with common polarization and period frames. Its definition (5.5) and its interpolation formula (5.6a) for **all** characters modulo $\mathfrak C p^\infty$ of type $m_0\Sigma+d(1-c_H)$ with $m_0>0$, $d\ge0$, apply also to the trivial genus on this same enlarged modulus. Here $m_0=1$ and the two entries of $d$ are $j,j+1$. Use this first interpolation formula throughout. [Hida–Tilouine, Theorem 5.1, pp. 229–230](https://www.numdam.org/item/10.24033/asens.1671.pdf).

Twist once by $\lambda_{-1,1}$ and record both the moving digit (with the inverse sign in $\lambda$) and the quadratic value $\gamma\circ N_{H/K}$. This defines a single pushforward in $\mathcal O[C\times\{\pm1\}]$. Its two character specializations on the second group will be denoted $K_{q,1}$ and $K_{q,\gamma}$. In particular the unweighted row at $r$ still sums all residue classes prime to the four primes over $r$.

For a prime $\mathfrak R\mid r$ of $H$, let $z_{\mathfrak R}\in C$ represent the inverse $q$-Artin digit of $N_{H/K}\mathfrak R$. Put
$$
    E_r(Z)=\prod_{\mathfrak R\mid r}
       (1-\lambda_{-1,1}(\mathfrak R)z_{\mathfrak R}).
$$
Formula (5.6a) first gives this deletion at every positive classical weight, with $\lambda_{j,1}$ in place of $\lambda_{-1,1}$. Along $2(j+1)=(p^2-1)p^k$ the conductor units converge to their displayed boundary values. At a finite character of $C$ this identifies the unweighted row at the larger modulus with $E_r$ times the row without $r$, including at the trivial angle. It identifies the full polynomials by extension to characteristic zero. Each $\lambda_{-1,1}(\mathfrak R)$ is the inverse of a conjugate of a primary Gaussian generator $\pi$ of norm $137$. The norm of $1-\pi$ is a nonzero even integer at most $(1+\sqrt{137})^2<164$. It has no prime divisor exceeding $137$. Every factor of $E_r(1)$ is a $p$-unit, and therefore $E_r$ is a unit in the whole group ring. This proof keeps all four Frobenius monomials.

## Comparison at the nontrivial angles

Let $A_{q,1},A_{q,\gamma}$ be the actual one-flag elliptic log arrays, at ring conductors $q,rq$ respectively, with the $p$-depletion of the original comparison. At the trivial genus the $r$-parent is the single maximal-order point; at the nontrivial genus all its $136$ primitive $r$-labels occur. The Hall traces at $q$ are full. At every nontrivial character of $C$ the equality of primitive complex factors follows from
$$
       (\operatorname{Ind}_I^{\mathbf Q}\psi)|_{G_K}
                =\operatorname{Ind}_H^K(\psi\circ N_{H/I}).
$$
The study prime, its two Euler factors and both ordinary/Hodge period frames are the same as in the original quartic comparison. In particular the two study factors are $(1+p\,\chi_{j,\epsilon}(\bar{\mathfrak p})^{-2})^2$. The complex conductor dependence for an unaveraged torus-period square at either an inert or a split good prime of exact character-conductor one is its norm $v$, by Proposition 3.12 and the two factors of $v-\chi_K(v)$ in passing to unaveraged sums. At the prime $q$ here these are **two factors of $q+1$**, and the normalized local integral is $q/(q+1)^2$. Their product is $q$. This is the actual nonsplit test at the descendant vertex; continuing the split norm-fiber calculation of BDP §4.6.2 to this prime would give the wrong cost. The covolume power is $-2(j+1)$ and the conductor differential-period exponent is $4(j+1)$; in ratios both tend to the unit $1$ along the above weight progression. The phase is BDP (5.1.11), applied at both actual oriented conductors. [Cai–Shu–Tian, Theorem 1.8 and Proposition 3.12](https://arxiv.org/pdf/1408.1733). [BDP, §§5.1–5.3, in particular Theorems 5.9 and 5.13](https://sites.lsa.umich.edu/kartikp/wp-content/uploads/sites/1326/2024/07/BDP1.pdf).

Consequently, with $X=Z-1$ and the same fixed normalization for the two rows,
$$
 \begin{aligned}
 X B_0 K_{q,1}      &= X K_0 U_{q,1} E_r A_{q,1}^2,\\
 X B_0 K_{q,\gamma} &= X K_0 U_{q,\gamma} A_{q,\gamma}^2 .
 \end{aligned}                                                    \tag{1}
$$
Here $U_{q,1}$ is $5r/q$ times the ratio of the marked finite phases for $\mathbf N_K\eta$ and $\mathbf N_K\epsilon_0$, and $U_{q,\gamma}$ is $5/q$ times the analogous ratio for $\mathbf N_K\gamma\eta$ and $\mathbf N_K\epsilon_0$. The prescribed inverse norm-$32$ ideal represents the angular phase, and all its study weight powers tend to one. Thus each expression interpolates as an integral unit times its actual Artin monomial. Formula (1) uses the primitive finite-angle identities with $X$ annihilating the sole remaining rational character. Neither identity divides by $m$.

The two elliptic augmentations vanish: the unaveraged sum of all $q+1$ descending lines is $T_q$ of the corresponding parent and $a_q(E_1)=0$. In the full Katz group the two Euler factors at the omitted $q$ on either angular augmentation are $(1+q^{-1})^2$. Indeed $N_{H/I}\mathfrak Q=(q)$, whose primary generator is $-q$, and $N_{H/K}\mathfrak Q=(q)$, of norm $q^2$ and trivial ring-class character. This holds for each of the two $\mathfrak Q$. The target augmentation therefore vanishes by the fixed genus base, and the reference augmentation is $E_r(1)(1+q^{-1})^2K_1$, where $K_1$ is the fixed integral quartic boundary at Gaussian conductor and trivial genus. The reference augmentation belongs to $m^2\mathcal O$.

## The complete quadratic moment

Define
$$
  L_m\left(\sum_{j=0}^{m-1}t_jZ^j\right)=
       \sum_{j=0}^{m-1}\left\{\binom j2-
                   \frac{(m-1)(m-2)}6\right\}t_j .
$$
It kills $N_C=\sum Z^j$, so (1) gives both corresponding exact equalities after applying $L_m$ and dropping $X$. For a zero-augmentation polynomial $A$ and any integral $V$, its use on $VA^2$ gives
$$
                L_m(VA^2)\equiv V(1)M_1(A)^2 \pmod m ,
       \qquad M_1(A)=\sum_{j=0}^{m-1} j[Z^j]A .
$$
This follows from $(1+X)^m-1=0\bmod(m,X^3)$ for odd $p$ and the exact zero augmentation.

The full local reciprocity theorem cited above gives a unit for the moment of the signed reference logarithms divided by $p$ on this same $q$. The two-mark to one-mark factor has augmentation $4$ by the Fricke relation. Even a change of origin does not affect the first residue of a zero-augmentation array. The study depletion of the raw one-flag log is $1+p^{-1}[\bar{\mathfrak p}]^{\mp2}$, which on the log divided by $p$ has augmentation $p+1$. Thus $M_1(A_{q,1})$ is a unit. The integral finite-character comparisons in (1) now give
$$
                   v_p L_m(K_{q,1})=c_p .
$$
This also proves $c_p\ge0$ since the measured array is integral. Under the original bad hypothesis the signed target digit has zero study coordinate modulo $m$. The same one-flag and depletion factors at augmentation show $M_1(A_{q,\gamma})=0\bmod m$. Hence
$$
                   v_p L_m(K_{q,\gamma})\ \ge\ c_p+a .
$$
In fact (1) now gives the whole unweighted polynomial comparison modulo $m$: the integral polynomial $K_{q,1}-(K_0/B_0)U_{q,1}E_rA_{q,1}^2$ is a multiple of $N_C$ and its augmentation lies in $m^2\mathcal O$. Its coefficient multiplying $N_C$ belongs to $m\mathcal O$. For the target the same difference without $E_r$ vanishes exactly by its zero augmentation.

Let $T_+$ and $T_-$ be the actual two quadratic genus-coset fibers of the single measure, so $K_{q,1}=T_++T_-$ and $K_{q,\gamma}=T_+-T_-$. As $2$ is a unit, under the bad hypothesis **both** $L_m(T_\pm)$ have valuation $c_p$, and they agree modulo the ideal of valuation at least $a+c_p$. Thus the unweighted unit cannot arise by ignoring either entire fixed genus fiber. This does not establish that their difference is nonzero for any study prime. The Gaussian slope swap in the marked lattice sum interchanges $A-B$ with $A+B$ and reverses the mixed quadratic coefficient. The $137$-character and the local test at $137$ are held fixed in that identity.

The fixed low-weight reduction can be used on both rows on this same $q$. Here is the finite-measure reason. In the [complete Eisenstein–Kronecker comparison](R1082-the-complete-two-coordinate-eisenstein-kronecker-test-at-the-split-ring-prime.md), the replacement of the boundary avatar by a critical avatar of parallel type $(1,1)$ on the selected CM embeddings uses only its ratio $R$ on the two study-unit coordinates. The ratio is independent of the finite character $\epsilon$ and of $q$, and takes values in $1+p\mathcal O_{\mathbf Q_{p^2}}$. The finite expansion there approximates $R$ pointwise modulo $p^b$ by a sum of actual finite characters at $p$, with integral coefficients. All tame character masks and all angular fibers are external variables for this identity. Integrating first on each fiber of $C\times\{\pm1\}$ proves the same congruence on the present double-inert modulus. The linear functional $L_m$ preserves precision. Therefore if $b>c_p$ the resulting finite sum of true critical angular periods on the unweighted row is nonzero modulo $p^b$; if also $a\ge b$, under the bad hypothesis the corresponding target sum is zero modulo $p^b$. This conclusion uses the simultaneous study-unit test and the true full genus fibers in each summand. The split-prime residue-coordinate description of $q$ in the cited comparison is unnecessary for this pointwise identity.
