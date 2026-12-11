# R2003 — Repeated inert derivatives, the exact old-prime correction and strict rank bounds

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-repeated-inert-derivatives-the-exact-old-prime-correction-and-strict-rank-bounds.md)。以下保留全部证明正文。

# Repeated inert derivatives, the exact old-prime correction and strict rank bounds

Use the point families and actual local coordinates of [R1996](../notes/2026-12-11-two-cubic-twists-alternate-on-the-self-cm-orbit-and-the-exact-parity-of-the-nontorsion-old-sums.md), and the companion point and scalar of [R2002](../notes/2026-12-11-one-residual-scalar-for-the-complete-self-cm-derivatives-and-the-rank-one-companion.md). In particular
$$
   A_1=A:\ y^2=x^3+225,\quad A_2=B:\ y^2=x^3+2025,\quad
             Q=(-9,36)\in B(\mathbf Q),\quad K=\mathbf Q(\sqrt{-3}).
$$
The old conductor is $c=90$. The finite exclusions of those two results are retained. Repetition here means taking higher binomial weights on a single auxiliary line torsor at conductor $r$. The CM conductor at $r$ is not increased.

Let $S$ be any finite set of auxiliary primes, with $n=\prod_{r\in S}r$. Each is inert in $K$, congruent to $-1\bmod120p$. Write
$$
  d=\dim_{\mathbf F_p}\operatorname{Sel}_p(A/\mathbf Q),\qquad
  a(S)=\dim\ker\left(\operatorname{Sel}_p(A/\mathbf Q)
                           \xrightarrow{(a_r)_{r\in S}}
                            \bigoplus_{r\in S}H^1_f(K_r,A[p])\right),
$$
where $a_r$ is the finite coordinate of R2002 and $b_r$ is the corresponding value of $Q$. Put $b(S)=1$ if every $b_r=0$, and $b(S)=0$ otherwise. Thus $b(S)$ is exactly the rational strict dimension for $B$. Each rational $A$ row costs at most one dimension. For a multi-index
$$
            1\le j_r<p^{v_p(r+1)},\qquad
                        e=\sum_{r\in S}(j_r-1),
$$
we prove vanishing of the full point modulo $p$ in the following ranges.

| Curve | Sufficient strict dimensions |
|---|---|
| $B$ | $a(S)\ge 2e+1$ |
| $A$ | $a(S)\ge 2e+2$ |
| $A$ | $b(S)=1$ and $a(S)\ge 2e$ |

In addition, the vanishing of the single scalar $c_p$ of R2002 forces the second derivative on $A$ to vanish at **every** $r$ with $b_r=0$, without a dimension hypothesis. We also describe the exact singular value at a repeated factor. There is a contribution from the unique division of the lower point, and ignoring it need not preserve the singular coordinate.

## 1. Full point and descent at fixed support

Write $W_{i,n}=Z_i(x_n)\in A_i(H_{cn})$ for the full old torus sum (10) of R1996, transporting a compatible choice of the auxiliary lines. The actual old torus, including its uniformizer at three, maps onto $\operatorname{Gal}(H_c/K)$ and fixes $W_{i,n}$ by permutation of its summands. The auxiliary generators together with this image in $\operatorname{Gal}(H_{cn}/K)$ generate the entire group. This is why we retain the old sum before taking any repeated derivative. Its multiplicity on first derivatives is the unit six of (12) of R1996.

For $r\in S$ put $m_r=r+1$ and choose the same local generator $\sigma_r$ as in R1996. The complete derivative point is
$$
  D_r^{(j)}=\sum_{u=0}^{m_r-1}\binom uj\sigma_r^u,\qquad
  P_{i,\mathbf j}=
                 \left(\prod_{r\in S}D_r^{(j_r)}\right) W_{i,n}.
                                                                  \tag{1}
$$
Take generators coherently via the local unit classes of R1996, so they are the same on forgetting any other prime. The zero-th operator in a present factor is the norm and annihilates $W_{i,n}$ exactly. Indeed (10) of R1996 is an actual sum of old Artin translates of the maps $t_iY'$. The auxiliary group fixes $t_i$, the complete auxiliary quotient sum on $Y'$ is zero since $a_r(X)=0$, and all the Artin elements commute. Deleting a prime from $S$ means using the compatible point of lower conductor, which is a different operation.

The exact integral identity
$$
          (\sigma_r-1)D_r^{(j)}
                      =\binom{m_r}{j}-\sigma_rD_r^{(j-1)}
                                                                  \tag{2}
$$
follows by comparing consecutive coefficients, including the coefficient at one. All the constant terms on the right are zero modulo $p$ in the stated range, by the binomial expansion in characteristic $p$. Suppose that for every $r$ with $j_r>1$
$$
                     P_{i,\mathbf j-\mathbf e_r}
                                      \in pA_i(H_{cn}).           \tag{3}
$$
Then (2) and the exact old invariance imply invariance of (1) modulo $p$ under the entire class group. Since $A_i(H_{cn})[p]=0$ by R1996, its Kummer class descends uniquely to $\kappa_{i,\mathbf j}\in H^1(K,A_i[p])$. This class is zero if and only if the point in (1) is divisible by $p$ in the displayed field. Changing the starting lines by an auxiliary translation preserves the class because of the full invariance.

The local conditions away from $S$ are the same finite conditions as before. Over $H_c$ the extension $H_{cn}/H_c$ is unramified there. At good primes distinct from $p$ this gives the assertion by inertia. At $p$ the unramified point norm is onto as in Section 6 of R1996. At the fixed old primes use the vanishing of the local $H^1$ groups over $K$ for these large $p$. In passing from $H_c$ to $K$ one can use restriction and corestriction since $54$ is a unit modulo $p$.

These arguments also apply when $S$ is empty, with the empty derivative the old torus sum. In that case the result is six times the zero-factor class of R1996.

## 2. The repeated singular coordinate

Fix $r\in S$, and let a hat on $\mathbf j$ delete $r$. Put
$$
  U=\left(\prod_{s\in S\setminus\{r\}}D_s^{(j_s)}\right) W_{i,n}.
$$
If $j_r=1$, put $H=0$. Otherwise let $H\in A_i(H_{cn})$ be the unique point with
$$
                           pH=P_{i,\mathbf j-\mathbf e_r}.
$$
It exists under (3), and uniqueness uses the absence of $p$-torsion. Equation (2) gives
$$
       (\sigma_r-1)P_{i,\mathbf j}
                =p\left(\frac{\binom{m_r}{j_r}}p U-\sigma_rH\right).
                                                                  \tag{4}
$$
All auxiliary operators away from $r$ commute with the reduction of the fresh quotient, with the same transported generators. This follows term by term by reducing at all the transported branches in (13) of R1996. The factors $t_i^{\rho_t}$ in the old torus sum have precisely the same ratio there, including at every old torus translate. Thus
$$
           \bar U=\tau_{d_{i,r}}F_r\,
                            \overline{P}_{3-i,\widehat{\mathbf j}} .
$$
The overline means reduction at the chosen place. If the point of lower conductor has not descended, its reduction in this expression is still defined.

Use an inertia lift of $\sigma_r$ in the local Kummer evaluation. The correction to be subtracted is the parenthesized expression in (4), since there is no ambiguity of $p$-division inside $H_{cn}$. The difference of the chosen division point and its inertia conjugate has zero reduction. We obtain
$$
 \boxed{\quad
       \partial_r\kappa_{i,\mathbf j}
              =\bar H-
                \frac{\binom{m_r}{j_r}}p\,
                      \tau_{d_{i,r}}F_r\,
                            \overline{P}_{3-i,\widehat{\mathbf j}} .
                  \quad}                                       \tag{5}
$$
The difference belongs to $A_i[p]$. The two summands need not individually belong to that group. For $j_r=1$, whenever the predecessor on the smaller support descends, this is the original finite–singular formula with the same invertible transport. We use that first-order formula at freshly appended primes only.

There is also a precise restriction on the usual vanishing of the finite term. At the chosen place the extension over $K_r$ is totally ramified, owing to principal splitting at the conductor $cn/r$. Reduction gives
$$
             \overline{P}_{i,\mathbf j}=\binom{m_r}{j_r+1}\bar U.
$$
If $j_r\le p^{v_p(m_r)}-2$, the right side is divisible by $p$ in the reduced point group. Hence when (5) vanishes, the entire localization is zero, since unramified classes are detected over a totally ramified extension and the formal group is $p$-divisible. At $j_r=p^{v_p(m_r)}-1$ this argument does not apply. None of the dimension bounds below require it.

## 3. Induction in the total number of repetitions

We prove the table in the introduction. At a fixed $e$ we first handle the $B$ row, then the first $A$ row, and finally the second $A$ row using the strict companion. In the initial case $e=0$, statements requiring divisibility of an immediate repeated predecessor are vacuous. This gives the initial step by exactly the same argument, including the case of empty support.

Suppose $a(S)\ge 2e+1$. For the $B$ class (3) follows from the $B$ bound at $e-1$ when $e>0$. Suppose this class is nonzero. Choose a nonzero rational $A$ vector strict at $S$. By Section 7 of R1996 a fresh $t$ can be chosen detecting both it and the $B$ class. This uses a nonzero rational coordinate of the latter, taken after multiplication by $\lambda=\sqrt{-3}$ on the anti-invariant part if necessary. On $S\cup\{t\}$ append $j_t=1$. The continued $A$ class descends. In fact $a(S\cup\{t\})\ge2e$, enough for the first $A$ bound at $e-1$ on all its immediate repeated predecessors. The detection argument used here applies to any nonzero class over $K$, without prescribing a conjugation sign for the repeated weight. Indeed either its sum with its conjugate or $\lambda$ times its difference with its conjugate gives a nonzero invariant rational class. At an inert prime a vanishing localization would force both coordinates to vanish. Equation (5) gives nonzero singular value at $t$. The strict vector and its multiple by $\lambda$ span the full finite space at $t$, and both are zero locally at all of $S$. Pairing with one of them contradicts global reciprocity. This proves the first row.

Now suppose $a(S)\ge2e+2$. The $A$ class descends by its corresponding bound at $e-1$. If nonzero, select a nonzero rational coordinate as above, and a rational $A$ vector strict at $S$ independent of that coordinate. Choose a fresh $t$ detecting the class and killing the vector. Since $a(S\cup\{t\})\ge2e+1$, the just-proved $B$ row gives zero for the continuation. Its singular value at $t$ is nonzero by (5), a contradiction.

Finally suppose $b(S)=1$ and $a(S)\ge2e$. Again the $A$ class descends by the first $A$ bound at $e-1$ when needed. If nonzero, detect it and $Q$ simultaneously at a fresh $t$. The $B$ continuation descends because $a(S\cup\{t\})\ge2e-1$, which gives precisely the $B$ bound at $e-1$ if $e>0$. Equation (5) supplies its nonzero singular value at $t$. The two classes $Q,[\lambda]Q$ are strict at $S$, and their finite values span at $t$. This is again impossible by reciprocity. This proves the third row.

The dimension loss in this induction is explicit. In particular one cannot iterate the argument to arbitrary weight while charging only for $S$ once. A continuation at a new prime must still satisfy (3) on the **enlarged** support.

## 4. Two boundary improvements

The fresh-prime argument can force an extra finite condition at the boundary of the table.

* If $a(S)\ge2e+1$, the $A$ derivative descends and belongs to $\operatorname{Sel}_p(A/K)$.
* If $e\ge1$, $b(S)=1$ and $a(S)\ge2e-1$, both derivatives descend and belong to their respective finite Selmer spaces.

For the first assertion, descent uses the first $A$ bound for the predecessors. If the class is outside the finite space, one of its rational coordinates is outside the entire rational Selmer space of $A$. Detect that coordinate and kill a basis of the rational Selmer space at one fresh prime. This simultaneous prescription follows from exactly the direct-sum proof in Section 7 of R1996. One uses as many copies of the same absolutely irreducible coefficient module as there are independent rational classes. A proper image is killed by a nonzero rational intertwining row, and adjoining $\mu_{p^2}$ cannot remove a simple quotient of order $p^2$. Now $a(S\cup\{t\})=a(S)$, so the $B$ continuation is zero by the first row of the table, contradicting (5).

For the second assertion descent of $A$ uses the last row at $e-1$, and descent of $B$ uses the first row there. If the $A$ class is outside the finite space, detect its nonfinite rational coordinate and $Q$ at a fresh $t$ while killing the entire rational Selmer space of $A$. The $B$ continuation descends by the same first row at $e-1$, with no decrease in $a(S)$, and pairing with $Q,[\lambda]Q$ gives the contradiction. If the $B$ class is outside its finite space, detect its nonfinite rational coordinate, kill $Q$, and detect a nonzero strict rational $A$ class. The latter exists because $2e-1\ge1$. The $A$ continuation descends by the last row at $e-1$, since $b(S\cup\{t\})=1$ and $a(S\cup\{t\})\ge2e-2$. Use the strict $A$ class and its $\lambda$-multiple at $t$ as in Section 3. These prescriptions use the nonisomorphism of the rational $A,B$ modules from R1996, including when $p$ splits.

If all indices satisfy the strict upper bound of Section 2, each of these finite classes is also strict at every factor of $S$. This uses the local calculation after (5).

## 5. The same scalar controls a pure second-derivative zero test

Assume $c_p=0$ in (1) of R2002. For every auxiliary $r$ the first derivative on $A$ vanishes, so the second derivative $D_r^{(2)}W_{1,r}$ descends. If $b_r=0$ and this second class is nonzero, choose a fresh $t$ detecting both it and $Q$. The $B$ continuation with indices $(2,1)$ at $r,t$ has only one repeated predecessor. That predecessor is six times the original $\gamma_{rt}$ and vanishes by (8) of R2002. Thus this continuation descends. Its singular value at $t$ is nonzero by (5), impossible after pairing with $Q,[\lambda]Q$ since $b_r=0$. Consequently
$$
 c_p=0,\quad b_r=0
       \quad\Longrightarrow\quad
              D_r^{(2)}W_{1,r}\in p A(H_{cr}).                  \tag{6}
$$
At every prime with $b_r=0$ the first $A$ derivative already vanishes unconditionally by (1) of R2002. The second class is therefore available without anticipating $c_p$. One nonzero second derivative at such a prime implies $c_p\ne0$ and $\Sha(A/\mathbf Q)[p]=0$.

As concrete consequences of the table, under the bad hypothesis of R1996 we have $d\ge4$. The first two derivatives on $A$ vanish at any $r$ with $a_r=0$ on the rational Selmer space or with $b_r=0$. If both rows vanish, the third derivative vanishes as well. On $B$, at a pair with dependent rational $A$ rows, the derivatives of indices $(1,1),(2,1),(1,2)$ all vanish. For any fixed $p$ one may even choose infinitely many $r$ killing the entire rational $A$ space and $Q$, with $p\parallel r+1$, by the same finite Chebotarev prescription.

These are statements about the actual points (1). The nontorsion of their individual line values from R1996 does not prove nonvanishing of the tested derivative modulo $p$.
