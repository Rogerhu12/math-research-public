# R2073 — The repeated prime shell at its own study prime and the integral ordinary point quotient

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-the-repeated-prime-shell-at-its-own-study-prime-and-the-integral-ordinary-point-quotient.md)。以下保留全部证明正文。

# The repeated prime shell at its own study prime and the integral ordinary point quotient

Use $A,B,C$ with coefficients $225,2025,25$, $K=\mathbf Q(\lambda)$, $\lambda=\sqrt{-3}$, $\mathcal O=\mathcal O_K$. Let $p$ be any sufficiently large **split** prime. Choose $\mathfrak p=(\pi)$ above $p$, with $\pi\equiv1\bmod3$. Write
$$
 \alpha_D=\psi_D(\mathfrak p),\qquad \delta=\omega({\rm Fr}_{\mathfrak p}),
 \qquad \alpha_A=\delta\alpha_C,\quad \alpha_B=\delta\alpha_A,
 \qquad M'_p=a_p(A)-\delta-\bar\delta .
$$
Use the embedding $\iota:K\to\mathbf Q_p$ at the **opposite** prime, so $u_D=\iota(\alpha_D)$ is a unit. This is the unique unit root of $X^2-a_p(D)X+p$. The remaining root is $v_D=p/u_D$. Each $\#D(\mathbf F_p)$ is a $p$-unit: these curves have rational three-torsion, so Hasse's bound excludes an order divisible by $p$ for large $p$.

We extend [the squarefree shell](../notes/2026-12-11-the-exact-projection-of-the-integer-table-at-every-squarefree-shell-and-eighty-nine-in-every-progression.md) to $p^k$ with the same rule for $Z_{p^k}$, allowing a fixed common enlargement of the denominator when extending the table. Write $d$ for the final integer clearing factor. At $k=1$ the original prime product is raised to the corresponding fixed power. For integers prime to $p$ define
$$
                l_p(j)=\log_p(j)/\log_p(1+p)\in\mathbf Z_p .
$$
This is well defined on residues modulo $p^k$ with values modulo $p^{k-1}$. We use the generator given by the arithmetic local Artin symbol of $(1+p,1)$ in the ring class tower.

There is a single number $\Lambda_p^*\in\mathbf Z_p$ with
$$
 \boxed{\displaystyle
     u_B^{-k}l_p(Z_{p^k})=\Lambda_p^*\bmod p^{k-1}\quad(k\ge2),\qquad
       v_p(\Lambda_p^*)\ge v_p c(p)
          =\tfrac12\log_p|\mathrm{Ш}(A/\mathbf Q)[p^\infty]| .}     \tag{1}
$$
Valuations include infinity. The normalization uses the exact level factor $u_B^{-k}$. We give the exact square of this number in the first coefficient of a quotient of two actual ordinary point systems. In particular if only finitely many primes have finite usual primary for $A$, there must be an invertible progression of split primes $p$ on which
$$
                 Z_{p^k}^{\,M'_p}=1\bmod p^k
                         \qquad\text{for every }k\ge1             \tag{2}
$$
at every sufficiently large prime in the progression. The exponent is deliberately the one at the bottom prime.

## 1. The integer table and its exact recurrence

Use the sections $S_A,S_C$ of degree $360$ on $E_1$ and the notation of [the single integer table](../notes/2026-12-11-one-fixed-integer-brandt-table-and-a-product-of-residue-directions-detecting-every-usual-primary.md). Let $H_k=(\mathbf Z/p^k)^\times$ for $k\ge1$. Use the image line $(1,j)$, $j\in H_k$, now over $\mathcal O/\pi^k$, identified with $\mathbf Z/p^k$. Its image-constraint right ideal has index $p^{2k}$ in the same Euclidean matrix order by the full local matrix identification. A generator $B(a,b)$ has $N(a)+N(b)=p^k$ and its image is the required free line, since its matrix lattice has index $p^k$ on two-dimensional columns and is contained in the lattice giving this line. The other generators are its twelve right unit multiples. As before one reads the image of the whole matrix, even when the first column alone fails to be primitive.

Section 1 of the squarefree shell applies also to these matrices with $U=B(a,b)/\pi^k$. We check composition at the repeated prime. Factor $B(a,b)$ on the left by a generator of the prime image ideal and continue by decreasing the norm. In this procedure the remaining matrix is primitive at $\mathfrak p$ whenever its norm is divisible by $p$, since the original matrix has nonzero reduction. For factors $U_1,U_2$ with denominators $\pi^{k_1},\pi^{k_2}$ the local lattices at $\mathfrak p$ satisfy
$$
             \Lambda^2_{\mathfrak p}
             \subset U_1\Lambda^2_{\mathfrak p}
             \subset U_1 U_2\Lambda^2_{\mathfrak p}
$$
by integrality of the inverses. At $\bar{\mathfrak p}$ both operators are integral. Here $\Lambda$ is the period lattice, identified with a free $\mathcal O$-module. Thus for lifts from the quotient of $U_1$ we may use $v_1\in U_1\bar\pi^{k_2}\Lambda^2$, since $\bar\pi$ is invertible on the quotient. These lifts and $U_1v_2$ from lifts of $U_2$ belong to $U_1U_2\Lambda^2$. At $\mathfrak p$ their sums give exactly the representatives for the two successive quotients of the chain. Their alternating phases are trivial as before. This proves composition of (3) there and the finite old action argument goes through unchanged. For the field of values the same gcd proof works since $\pi^k$ still has a nonzero split component modulo $p$. Apply this to **both** products $S_A\boxtimes S_C$ and $S_C\boxtimes S_C$.

Use the reduced ray values $f_{D,k}$ on $E_1[\pi^k]$ with a common generator in both slots. In particular $f_{A,k}(0)=0,\ f_{C,k}(0)=1$. Define
$$
 \begin{split}
  R_k^{DE}(j)
       &=b_{DE}^{-k}\sum_{x\bmod p^k}f_{D,k}(x)f_{E,k}(jx),
     & b_{AC}&=\alpha_B,\quad b_{CC}=\alpha_C,\qquad
        b_{DE}^2=\alpha_D\alpha_E ,\\
       w_k(j)&=d\,{\rm Tr}_{K/\mathbf Q}(\lambda R_k^{AC}(j)),
     & Z_{p^k}&=\prod_{j\in H_k}j^{w_k(j)}\pmod{p^k}.
 \end{split}                                                       \tag{3}
$$
Only $DE=AC,CC$ are used. Each $R_k^{DE}$ is a table of values in $K$ of fixed finite image, since $\pi/b_{DE}$ is an old sixth root. Thus both tables are integral at the chosen embedding for all sufficiently large $p$, **uniformly in $k$**. No integrality of the separate theta summands at the residue characteristic is needed.

Write $R_k^{DE}$ also for the group ring element with these coefficients, and abbreviate $R_k=R_k^{AC}$. Use ${\rm Inf}$ for coefficient inflation along $H_k\to H_{k-1}$ and ${\rm pr}$ for the group ring projection summing each fiber. At $k=0$ take the trivial group, $R_0^{AC}=0,\ R_0^{CC}=1$. Put
$$
    M_{D,k}=\sum_{x\in H_k} f_{D,k}(x)[x],\qquad
    N_k^{DE}=R_k^{DE}-b_{DE}^{-1}{\rm Inf}\,R_{k-1}^{DE}
       = b_{DE}^{-k} M_{D,k}^{\natural} M_{E,k},                 \tag{4}
$$
where $\natural$ inverts the group argument. Indeed in (3) the labels divisible by $p$ lower the conductor by one with a common invertible rescaling in both slots. For example on the lifts $(\bar\pi/\pi)^k\Omega$ they use the previous generator multiplied by $\bar\pi^2$. At $k=1$ the excluded label is just zero.

For $k\ge2$ the projection of $M_{D,k}$ to level $k-1$ is $\alpha_D M_{D,k-1}$ up to a group translate common to both $D$. To check this use [the split chart and its torus action, Sections 1–2](../notes/2026-12-11-a-single-split-ray-logarithm-with-its-exact-sign-at-every-auxiliary-depth.md). At denominator $p^k$ summing the translates $\mathbf1_{\mathbf Z_p}(y+x/p^k)$ over lifts of $x_0\bmod p^{k-1}$ gives $\mathbf1_{p^{-1}\mathbf Z_p}(y+x_0/p^k)$. This is the $p$-torus action on the preceding translate with the same scalar as on the vacuum. Moving the rational element $\pi/\bar\pi$ in the global evaluation gives $\alpha_D$ exactly as in (5) there. Its residual unit action rescales the preceding label by a common unit. The identity holds also for the zero fiber. In particular the two translates cancel in (4). At the first level the masses of $M_A,M_C$ are zero and $\alpha_C-1$. Hence
$$
       {\rm pr}\,N_k^{DE}=b_{DE}N_{k-1}^{DE}\quad(k\ge2),
       \qquad
       {\rm pr}\,R_k=a_p(B)R_{k-1}-{\rm Inf}\,R_{k-2}
                           \quad(k\ge2).                          \tag{5}
$$
Indeed the first projection contributes $b_{DE}^{-k}\alpha_D\alpha_E=b_{DE}^{2-k}$, since $\natural$ acts only on group elements. For the second identity use ${\rm pr}\,{\rm Inf}=p$ at $k\ge2$. Thus ${\rm pr}\,R_k=\alpha_B N_{k-1}^{AC}+(p/\alpha_B)R_{k-1}$. It gives in particular
$$
        Z_{p^k}\bmod p^{k-1}
                  = Z_{p^{k-1}}^{a_p(B)}Z_{p^{k-2}}^{-p}           \tag{6}
$$
with the last factor one at $k=2$. The $p$-th power of a unit modulo $p^{k-2}$ is well defined modulo $p^{k-1}$, and is the product of all its lifts since $p$ is odd.

## 2. One number for all repeated shells

Let $\Gamma=\varprojlim H_k/\mu_{p-1}$ and $T=\gamma-1$ for $\gamma$ the image of $1+p$. Normalize by another full power of the unit root. Specifically put
$$
      \widehat N_k^{DE}=\iota(b_{DE})^{-k}\iota(N_k^{DE}) .
$$
By (5) these are compatible under projection, including the projection from $k=2$ to $k=1$. After passage to the indicated tame quotients they give integral series $\mathcal N_{AC},\mathcal N_{CC}$ in $\mathbf Z_p[[T]]$, with
$$
              \mathcal N_{AC}(0)=0,\qquad
              \mathcal N_{CC}(0)=(1-u_C^{-1})^2 .
$$
Indeed the first $CC$ mass before normalization is $(\alpha_C-1)^2/\alpha_C$ by (4), with a further factor $u_C^{-1}$ in the measure. The latter augmentation is a unit by the nonanomaly of $C$.

For all $k$ and $j\in H_k$,
$$
                        \overline{R_k(j)}=R_k(j^{-1}).             \tag{7}
$$
Here the bar is complex conjugation. Indeed the Fourier identity of Section 2 of the split chart at denominator $p^k$ reads
$$
       \sum_{x\bmod p^k}\mathbf e(x y) f_{D,k}(x)
                       =\alpha_D^k\,\overline{f_{D,k}(y)}
$$
with a common primitive additive character on $\mathbf Z/p^k$. The same calculation uses $\mathbf e_p(jy/p^k)\mathbf1_{\mathbf Z_p}(y)$ on the opposite axis and the $k$-th power of the torus uniformizer. Its residual unit rescaling is absorbed in $\mathbf e$, and the common phase is one by the full mass $\alpha_C^k$ at the zero frequency. The latter follows by the zero fibers of the projection above. Fourier inversion on the two slots, using $\alpha_A\alpha_C=\alpha_B^2$, evenness and $N(\alpha_B)=p$, proves (7).

For coefficients $D(j)$ at level $k$ write $l_p(D)=\sum_j l_p(j)D(j)\bmod p^{k-1}$, after embedding. Therefore (7) gives $l_p(Z_{p^k})=2d\,\iota(\lambda)l_p(R_k)$. Inflation multiplies the index by $p$ by the lift product in (6), while $u_B^{-k}l_p(N_k^{AC})$ is the reduction of $\mathcal N_{AC}'(0)$. In (4) the result is
$$
        u_B^{-k}l_p(R_k)=\mathcal N_{AC}'(0)
                +\frac{v_B}{u_B}\,u_B^{-(k-1)}l_p(R_{k-1})
                                              \pmod{p^{k-1}} .
$$
At $k=2$ the last summand vanishes modulo $p$, as it depends only on the level-one index modulo one. Since $p\mid v_B$, iteration modulo $p^{k-1}$ gives the geometric sum with exponents $0,\dots,k-2$, equivalent to the full geometric series. This proves the first equality in (1) with
$$
              \Lambda_p^*=\frac{2d\,\iota(\lambda)}{1-v_B/u_B}
                                               \mathcal N_{AC}'(0). \tag{8}
$$

## 3. The ordinary point quotient

Use the old maps with division by six and the normalized second source of [the split point quotient](../notes/2026-12-11-the-split-ring-class-system-of-companion-quotients-and-its-exact-central-value-ratio.md). Their two initial $B$-points, for sources $C,A$ respectively, are zero and $Q=(-9,36)$ after completion. Write $\mathcal R=\mathcal O\otimes\mathbf Z_p$ and use the full CM action on all points. For $k\ge1$ use one compatible path of length $k$ descending at $p$ from the maximal vertex and the old marking. The split local unit group modulo scalars and the order of conductor $p^k$ gives $H_k$. Indeed a primitive line off both horizontal directions has two unit entries at this depth and is determined by their ratio. Quotienting by the tame subgroup of order $p-1$ gives the layer $L_{k-1}/K$ of the anticyclotomic tower, of degree $p^{k-1}$, totally ramified at each prime above $p$. This follows from the idele unit sequence as in the split point quotient, since either of the two local unit groups maps onto the quotient. The tame sum includes every tame translate, without a division.

For either source $D$ write $Y_k$ for its resulting $B$-point, with $Y_0$ denoting the old value. Then
$$
 \begin{split}
   Y_1&=(a_p(D)-\delta-\bar\delta)Y_0,\\
   {\rm Tr}\,Y_2&=a_p(D)Y_1-(p-1)Y_0,\\
   {\rm Tr}\,Y_k&=a_p(D)Y_{k-1}-Y_{k-2}\qquad(k\ge3).
 \end{split}
$$
The first equality subtracts the two horizontal transports of the split point quotient. Each later trace sums exactly the $p$ forward choices, with one return term subtracted from the Hecke operator. The first return occurs $p-1$ times in the tame sum, and subsequent returns retain that same tame sum in $Y_{k-2}$. Multiplication by $p$ in a returning pair preserves the cyclic old marking. The fixed old maps, including the cubic transports outside the Hecke sum, kill the cusp constants.

Put
$$
       \widetilde Y_k=u_D^{-k}(Y_k-u_D^{-1}Y_{k-1})\quad(k\ge2),
        \qquad E_D=(1-\iota(\delta)/u_D)(1-\iota(\bar\delta)/u_D).
$$
These points are trace compatible for $k\ge3$, with trace to $K$ equal to $E_DY_0$ by the second relation. All stabilization scalars are **rational $p$-adic scalars** even when both CM slots are retained. Both $E_C,E_A$ are units: multiplying $u_D$ by $\iota(\delta)$ and $\iota(\bar\delta)$ gives the two other curves' unit roots, neither congruent to one. Denote the two stabilized systems for $C,A$ by $U_k,U'_k$.

For completeness we check the required integral rank control in this ramified tower. For $D=B,C$ the residual Selmer group over $K$ is generated freely over $\mathcal O/p$ by $Q$, or zero, respectively, by [the companion calculation](../notes/2026-12-11-one-residual-scalar-for-the-complete-self-cm-derivatives-and-the-rank-one-companion.md) and [the exchanged source](../notes/2026-12-11-exchanging-the-cm-source-and-target-and-comparing-the-two-cyclic-point-indices.md). There is no residual torsion over these layers by the CM scalar argument. A class invariant over $L_{k-1}$ therefore descends uniquely in global cohomology. Its finite conditions descend away from $p$ by unramifiedness and the usual good local condition, and the lower fixed bad local groups vanish after the fixed exclusions.

At either place above $p$ the local CM idempotents give ordinary summands $V^+,V^-$ of $D[p^h]$ for any $h$, with $V^-$ the unramified étale quotient and $V^+$ the connected summand. For any of these curves $A,B,C$, the ordinary finite condition over the indicated local layer is exactly zero projection to $H^1(V^-)$. Indeed the residue field is $\mathbf F_p$ and has group order a $p$-unit. Kummer classes therefore come from the formal points after clearing that order, and project to zero. Conversely $V^-$ has no invariants by nonanomaly, and $V^+$ has none since its residual inertia has the nontrivial cyclotomic character even over this $p$-power extension. The local Euler characteristic and duality give $|H^1(F,V^+)|=p^{h[F:\mathbf Q_p]}$ for the local field $F$, exactly the order of the local Kummer image by absence of torsion. Thus restriction detects the finite condition by inflation-restriction on $V^-$. This proves the claimed descent.

In each residual CM slot, the dimension of the invariant subspace thus bounds the number of Jordan blocks for the cyclic $p$-group. It is at most one for $B$ and zero for $C$. The trace of $U'_k$ is $E_AQ$, nonzero in both residual slots even over the extension by injectivity on Kummer classes. The trace is the top power $(\gamma-1)^{p^{k-1}-1}$ in the residual group ring, so each of these blocks has maximal size and is generated by $U'_k$. This proves that the completed Mordell–Weil module for $B$ is free on $U'_k$ over $\mathcal R[{\rm Gal}(L_{k-1}/K)]$: reduction gives the full module, Nakayama gives generation, and the ranks over $\mathbf Z_p$ agree by absence of torsion. The corresponding $C$-module is zero. Trace compatibility and freeness now give a unique
$$
       U=\Theta U',\qquad
       \Theta\in\mathcal R[[T]],\qquad \Theta(0)=0.                \tag{9}
$$
Write $\Theta_\iota$ for its component under the chosen embedding.

## 4. Comparison of the two actual series

With $a_0=2\lambda\bar\xi$ and $k_0$ the fixed signed scale of [the common orientation](../notes/2026-12-11-one-orientation-for-all-inert-primes-by-interpolating-in-two-different-wild-towers.md), we have
$$
      \big(\Theta_\iota^\natural\,\mathcal N_{CC}\big)^2
                   =\iota(a_0k_0)^2\,\mathcal N_{AC}^2 .           \tag{10}
$$
We give the comparison at primitive characters, since a stabilization scalar at the wrong component changes the phase.

A character $\chi$ of exact order $p^{k-1}$ on $\Gamma$, $k\ge2$, has conductor $p^k$. Use the original CM coefficient embedding in the point line with the same extension of $\iota$ to algebraic numbers on specialization. Write $\theta(\chi)$ for the ratio of the **unstabilized** original to exchanged $B$-points, with the inverse character on Artin translates. The returning point at level $k-1$ has zero projection here. The exchanged character point is nonzero by freeness. The ratio is algebraic in $K(\chi)$: the two projected points lie on the same one-dimensional CM eigenspace by the rank just proved and scalar extension of the rational point space. Hence
$$
                   \Theta_\iota(\chi)=\iota\big(\delta^k\theta(\chi)\big)
$$
where the left side uses the corresponding $p$-adic character.

The original norm and phase comparisons hold in the form
$$
 \begin{split}
    |\theta(\chi)|^2
        &=D_0 L(\psi_A\chi,1)/L(\psi_C\chi,1),\qquad
                  \overline{\theta(\chi)/a_0}=\theta(\chi)/a_0,\\
    L(\psi_A\chi,1)/L(\psi_C\chi,1)
        &=d_* |R(\chi)|^2,\qquad
      \overline{R(\chi)}=\bar\delta^{\,k}R(\chi),\qquad
       R(\chi)=M_{A,k}(\chi)/M_{C,k}(\chi).                     \tag{11}
 \end{split}
$$
Here $D_0,d_*$ are the constants of the split point quotient and the split chart, respectively, so $D_0 d_*=|a_0 k_0|^2$. We spell out the changes for depth $k$.

* In the Yuan–Zhang–Zhang comparison of Sections 2–4 of the split point quotient, the complementary original CM projection is still zero since $p^k\equiv1\bmod3$. The other complementary projection vanishes by the zero $C$-module in Section 3. Complex conjugation takes the chosen cyclic line to another in its orbit, giving a common translate factor. The two old conjugation scalars are exactly those of Section 3 of [the mixed line](../notes/2026-12-11-the-single-companion-line-on-mixed-wild-layers-and-its-interpolation-in-each-prime.md), hence give the first reality condition in (11). All old toric and infinite data are unchanged. The split local sign cancellation there uses only the two inverse characters and their value one at $-1$, valid also at this depth.
* At $p$ the moved vertex is at depth $k$ off the apartment. Nonzero translation-length shells in the local torus have distance independent of the unit and integrate to zero. Among the units, for ratio $z$ the distance is $2(k-\min(k,v_p(z-1)))$, by the common path of the two lines modulo successive powers of $p$. The primitive character kills each earlier ball, so the raw spherical factor is $(1-\phi_2)/((p-1)p^{k-1})$ with $\phi_2=(a_p(D)^2-p-1)/(p(p+1))$. Thus (7) of the split point quotient becomes $p^{2-k}/(p-1)^2$ for both sources. All period volumes are common. The nonzero exchanged point gives $L(\psi_C\chi,1)L'(\bar\psi_B\chi,1)\ne0$ as in that proof.
* In the Yang comparison of Section 1 of the split chart the sum over unit translates now has support $v_p(y)=-k$, squared norm $(p-1)p^{k-1}$, and the same unit eigencharacter. All nonunit matrix coefficients again vanish by disjointness of supports. This common factor cancels in the ratio and the two ramified local Hecke factors remain one. In particular the denominator in $R(\chi)$ is nonzero. The Fourier identity used in (7) gives the second reality condition by summing against $\chi^{-1}$ on units. The primitive Gauss sum is common and nonzero, and the inner Gauss sum at a nonunit label vanishes by primitivity.

Since $\delta^k R(\chi)$ is real, (11) gives
$$
                 \theta(\chi)^2=(a_0 k_0)^2\delta^{2k}R(\chi)^2 .
$$
On the other hand (4) with the normalization of Section 2 gives
$$
     \mathcal N_{AC}(\chi^{-1})/\mathcal N_{CC}(\chi^{-1})
                      =\iota\big(\delta^{-k} R(\chi)\big).
$$
Indeed the scalar ratio after both normalizations is $(\alpha_C/\alpha_B)^{2k}=\delta^{-k}$. The $M_{C,k}(\chi^{-1})$ factor is nonzero by the same calculation at the inverse character. These equations imply (10) at the indicated specializations since $\delta^{6k}=1$. All series entering (10) are bounded by (4)–(5) and (9). A nonzero bounded integral power series has only finitely many zeros with positive parameter valuation by Weierstrass preparation, proving the identity of series. In particular (8) yields
$$
 \boxed{\displaystyle
 (\Lambda_p^*)^2=
       \left(\frac{2d\,\iota(\lambda)(1-u_C^{-1})^2}
                   {(1-v_B/u_B)\iota(a_0 k_0)}\right)^2
                              \Theta_\iota'(0)^2 .}               \tag{12}
$$
The multiplier in parentheses is a $p$-unit outside fixed exclusions. This argument uses no choice of an independent sign at a finite character.

## 5. A mixed inert derivative detects the full divisibility

Use the fixed $c(p),\xi$, two rational points $P_1,P_2$ on $A$, and detecting rows of [the signed adelic coefficient](../notes/2026-12-11-one-signed-adelic-coefficient-without-precision-loss-and-the-denominators-of-canonical-ring-class-points.md). Suppose $m=p^h,\ h\ge1$ and $c(p)=0\bmod m$. We prove
$$
                              \Theta'(0)=0\bmod m                 \tag{13}
$$
in both slots. Take $k=h+1$ and an inert $r\equiv-1\bmod120m$ with its chosen place and singular generator as in that calculation. In the original system of source $C$ use target $A$ with the extra $r$-line. Use the same old and tame sums as in Section 3 and the same rational stabilization $u_C^{-k}(Y_k-u_C^{-1}Y_{k-1})$, now for these marked $A$-points. Apply $D_r$ and take the Kummer class modulo $m$. This gives a class over $L_{k-1}$: the $r$-norm is zero since $a_r(C)=0$, and $(\sigma_r-1)D_r=r+1-N_r$ gives invariance modulo $m$. The full old and tame sums give invariance under the remaining kernel. The generalized dihedral torsion exclusion for the original system gives the unique descent.

Apply Shapiro with the inverse group element in the action on coefficients, then project by $\gamma\mapsto1+\varepsilon$ with $\varepsilon^2=0$. This projection is defined since $\gamma$ has order $m$ in the layer. Write
$$
      X\in H^1(K,V_\varepsilon),\qquad V=A[m],\qquad
     V_\varepsilon=V\otimes_{\mathbf Z/m}(\mathbf Z/m)[\varepsilon]/
                        (\varepsilon^2)
$$
with the indicated diagonal action. Its augmentation is zero. Indeed taking the full trace in the $p$-direction gives a linear combination of horizontal translates of the original $D_r W_{A,r}$ at the old level by the same backward and horizontal relations as in Section 3. In this calculation the horizontal terms act by their two Artin transports on the remaining conductor. The old $D_r W_{A,r}$ is zero modulo $m$ by the original adelic formula and the assumption on $c(p)$. The lifts of the $r$-action may be taken trivial on the other unit factors, and these norm relations commute with $D_r$. The Kummer trace consequently restricts to zero and is zero downstairs by the same torsion exclusion.

There is thus a unique $x\in H^1(K,V)$ with $X=\varepsilon x$, by the coefficient exact sequence and $H^0(K,V)=0$. This class is finite away from $r$. For good primes off $pr$ the marked field is unramified and descent of unramified classes, Shapiro and projection preserve that condition. To pass from $X$ to $x$ here one can simply restrict to inertia, on which all coefficient actions are trivial. The fixed bad local groups for $V$ vanish by the finite exclusions. We detail the two places above $p$.

Before Shapiro the class over $L_{k-1}$ has zero projection to $H^1(V^-)$ locally. To see this, over the local marked field it is represented by a point. First take the subextension of $p$-power degree over the layer, using abelianity. Taking the trace of the local point over the remaining prime-to-$p$ degree gives a representative on that subextension after dividing by its unit degree. Over any such $p$-extension the residue degree is a power of $p$, and the étale residual Frobenius eigenvalue remains different from one. The same formal point argument as in Section 3 therefore gives zero projection there. Since $V^-$ has no invariants there, restriction detects zero projection already over the layer. It follows by local Shapiro and coefficient projection that $X$ has zero image in $H^1(V^-_\varepsilon)$. The map $H^1(V^-)\to H^1(V^-_\varepsilon)$ induced by multiplication by $\varepsilon$ is injective since $H^0(V^-)=0$ at the lower place. Thus $x$ has zero étale projection, proving finiteness at $p$ by Section 3.

At $r$ the tower splits completely since the ideal $(r)$ is rational principal. Take finite evaluation $a_r$ at arithmetic $r^2$-Frobenius, $b_r=a_r(Q)$, singular evaluation $\partial_r$ at the chosen lift of $\sigma_r$, and the anti-CM transport $J=\tau_{\bar u^{-1}}{\rm Fr}_r:B[m]\to A[m]$ of [the wild linear term, Section 2](../notes/2026-12-11-the-exact-wild-linear-term-of-the-companion-quotient-from-the-original-inert-rows.md), where $\bar u$ there denotes the reduction of $\sqrt[3]3$. Its finite-level calculation gives
$$
                   \partial_r x=E_A\,\overline{\Theta'(0)}J b_r .  \tag{14}
$$
Indeed at each translate the $r$-quotient reduces to relative Frobenius, carrying the old and $p$-markings, and the two singular and finite multipliers are the same $-[(r+1)/m]$. The identical $J$ applies to the returning level since both marked degrees are one modulo three. The rational stabilization commutes with $J$. Shapiro places at $g$ the $g^{-1}$-translate. Hence the array for the original stabilized $B$-point is the one for the exchanged point multiplied by $\Theta$, since translating a point by $a$ multiplies this array by $[a]$. On applying $J$ only the CM coefficients are conjugated. Taking the first term and using the exchanged trace $E_AQ$ gives (14).

Pair $x$ with $[w]P_i$ for $w=1,\lambda$. Global reciprocity leaves only the singular value at $r$, since the other conditions are finite. By the singular-first pairing calculation of the wild linear term, with $T$ the group coordinate held fixed, this says
$$
              E_A\,{\rm coeff}_\lambda(w\Theta'(0))
                                      L_{r,h}(P_i)=0\bmod m .
$$
Here $L_{r,h}$ is the original row of the signed adelic coefficient. It can be chosen unit on $P_1$ at every depth by Section 1 of that result. Since $E_A$ is a unit, the two values of $w$ imply (13). Equations (12)–(13) prove the divisibility in (1), including the case $c(p)=0$.

Finally, under finite prime support, [the progression criterion, Section 5](../notes/2026-12-11-the-complete-order-distribution-of-the-starred-residue-and-a-single-progression-criterion.md) gives a single progression with $Z_p^{M'_p}=1\bmod p$ at every sufficiently large prime $p$ on it. Enlarging the fixed clearing factor preserves this. Omit the finitely many primes with finite usual primary. For each remaining $p$, (1) makes the $p$-part of every $Z_{p^k}$ trivial. By (6) its reduction modulo $p$ is a power of $Z_p$. Reduction modulo $p$ is injective on the prime-to-$p$ part, proving (2).

The converse failure of (2) in every such progression would therefore suffice for the infinitely-many-prime assertion. Formula (12) also isolates the extra issue in trying to deduce an equality of valuations in (1): the ordinary point derivative might have further divisibility beyond the single global coefficient.
