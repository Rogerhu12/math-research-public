# R2705 — Two fixed-level cusp form sequences and a half-range Rankin–Cohen return for the complete ordinary first digit

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-two-fixed-level-cusp-form-sequences-and-a-half-range-rankin-cohen-return-for-the-complete-ordinary-first-digit.md)。以下保留全部证明正文。

# Two fixed-level cusp form sequences and a half-range Rankin–Cohen return for the complete ordinary first digit

Put $K=\mathbf Q(\lambda)$, $\lambda=\sqrt{-3}$, $\mathcal O=\mathcal O_K$, $M=720$. Use the strong ray of [the two-column calculation, Section 4](../notes/2026-12-11-the-exact-two-column-hecke-series-and-many-unit-pieces-of-each-ordinary-carry.md) with $\pi\equiv1\bmod M$, $p=\pi\bar\pi$ sufficiently large, $u=\bar\pi$, $a_p=a_p(E_{2025})$. Keep its untraced integer table $w$, its fixed clearing $d$ and its ordinary logarithmic reading $\Lambda_p^*$. The direction embedding is at $(\pi)$. In particular a nonzero first digit certifies finiteness of the [whole usual primary](../notes/2026-12-11-the-ordinary-physical-first-derivative-detects-finiteness-in-both-directions-and-its-mixed-point-height-fixes-the-scale.md) of $E_{225}$.

We give sequences $J_n,B_n$ of classical cusp forms indexed by even $n\ge6$. The input data are a finite list of old theta functions, their fixed sections at the origin and the table $w$ modulo $M$. Both sequences have level dividing $3M^2$ on $\Gamma_1$, of weights $n+2$ and $2n$ respectively. When $n=p-1$ put $j_p=[q^p]J_n$ and $b_p=[q^p]B_n$, using $q$ as the Fourier variable. Then $J_n$ and $B_n$ are integral at the direction place, $j_p\in p\mathcal O_{(\pi)}$, and
$$
           \boxed{\displaystyle
           12u^2\Lambda_p^* \equiv b_p-2a_p\,j_p/p\pmod\pi .}       \tag{1}
$$
Thus the original first digit has a test without level at $p$, second-shell labels, finite-field interpolation, or any variable evaluation direction. The correction uses only bracket orders strictly below $(p-1)/2-1$. Keeping high orders in the same construction would encounter a denominator divisible by $p$.

## Fixed data and the two sequences

For $g=D(a,b)=\left(\begin{smallmatrix}a&-\bar b\\b&\bar a\end{smallmatrix}\right)$ write $h=(A,B)=(a,b)\bmod M$. Use only residues with $NA+NB\equiv1\bmod M$. Let $\mathcal W(g)=W(\bar g)$ on old sections as in [the global sequence, (3)–(6)](../notes/2026-12-11-two-multiplicative-differences-of-one-global-sequence-at-every-index-and-the-complete-ordinary-symbol.md). This depends on $h$ alone. Put
$$
 \begin{split}
  T_h&=d\lambda\,\mathcal W(g)(S_A\boxtimes S_C-S_C\boxtimes S_A),\\
  c_{h,n,t}&=[z_1^{n-t}z_2^t]T_h(z_1,z_2).
 \end{split}                                                       \tag{2}
$$
Here the two sections are those of degree $360$ used in [the cyclic Taylor calculation](../notes/2026-12-12-a-single-sequence-of-cyclic-taylor-determinants-for-the-entire-split-product-and-its-exact-complex-defect.md). In (2) a lift in the old norm-one group is understood. In particular $T_h(0)=w(h)$. Indeed replacing the tensor by its swap at the center gives the conjugate by the graph Fourier identity for primitive lifts of the old residue, including the axes, in Section 1 of the global sequence. The old operators act by inverse argument on the labels, so
$$
                 (\mathcal W(D)T_h)(0)=w(gD)                       \tag{3}
$$
for all norm-one old labels $D$. This order of factors follows also from composing the reduced translations: the argument $U_g z$ in the first operation becomes $U_g U_D z$ after applying the second. The composition here is in the old group, including for a backtracking label. The fixed list (2) uses algebraic sections in the reduced sigma frame: one may use the rational unitary lifts with denominators powers of one fixed split prime from Section 1 of the global sequence. Their finite sums of rigidified torsion translates and pullbacks are defined over a finite extension. Equivalently the intertwiner on the two finite Heisenberg pairs is algebraic up to scalar and has finite order in the old action. We may work in a fixed field of definition with any prolongation of the direction place. The list is integral in formal group coordinates away from finitely many primes, by the ordinary integral sigma and regularity at the origin.

For $A\bmod M$ and $m>0$ define two unary theta series with harmonic coefficients
$$
 \theta_{A,m}^-=\sum_{a\equiv A\bmod M}\bar a^m q^{Na},\qquad
 \theta_{A,m}^+=\sum_{a\equiv A\bmod M}a^m q^{Na}.
$$
Use $\theta_{A,0}=\sum_{a\equiv A\bmod M}q^{Na}$. By the harmonic theta transformation law these have weight $m+1$ at the stated level: the discriminant module for $M\mathcal O$ has level $3M^2$, the cosets used have integral norm, and the diagonal action on $\Gamma_1$ fixes them. Positive degree gives zero constant at every cusp by harmonicity and the zero vector. For equal weight $k$ put $\partial=q\,d/dq$ and
$$
 [F,G]_r=\sum_{i=0}^r(-1)^i\binom{k+r-1}{r-i}\binom{k+r-1}i
                          \partial^i F\,\partial^{r-i}G .
$$
This is the Rankin–Cohen bracket of weight $2k+2r$. Define
$$
 \begin{split}
 J_n&=\sum_h w(h)\theta_{A,0}\theta^+_{B,n},\\
 B_n&=-\sum_h\sum_{1\le t<n/2}
  \frac{(2t-n)(-1)^{t-1}c_{h,n,t}}{\binom{2n-2}{t-1}}
        [\theta^-_{A,n-t},\theta^-_{B,n-t}]_{t-1}.
 \end{split}                                                       \tag{4}
$$
The weights and cuspidality follow. When $n=p-1$, the Taylor coefficients in (2) are integral at $p$: each denominator factorial up to $n$ is a unit, and the fixed formal parametrizations have integral ordinary Amice expansions. Also $\binom{2p-4}{t-1}\equiv\binom{p-4}{t-1}\not\equiv0\bmod p$ in (4). This gives the asserted integrality of both series.

## Interior coefficients of the translated direction polynomials

For each $g$ of norm $p$ with $ab\ne0$ take $f_g$ of degree at most $n=p-1$ interpolating $w(gD_s)$ at finite $s\bmod\pi$, with $D_s$ a norm-$p$ representative of the image line $(1,s)$. In particular (3) applies to each of these old labels. We claim
$$
                 [X^t]f_g(X)=c_{h,n,t}\bmod\pi
                             \qquad(1\le t\le n).                  \tag{5}
$$
For clarity, the common Igusa derivative $v$ of the cyclic Taylor calculation gives the two-variable Amice expansion of $T_h$ with arguments $v^{-1}\log(1+X_i)$. Write $\mu_h$ for its measure. Additive orthogonality on the connected line in (3) reads
$$
                w(gD_s)=\bar\pi\iint{\bf1}_{x+sy\equiv0\bmod p}
                                             \,d\mu_h(x,y).
$$
The torsion translation formula used there is linear on the entire section space: one can decompose $T_h$ in a fixed algebraic tensor basis in the two reduced frames. The scalar equality uses $\pi\equiv1\bmod M$. Replace the indicator by $1-(x+sy)^n$ modulo $\pi$. The coefficient at $s^t$ for $t>0$ is $-\bar\pi n!v^{-n} c_{h,n,t}$, proving (5) by Wilson and $v^{p-1}\equiv\bar\pi$. In particular no vanishing of the translate at the origin was assumed.

Write $r_g=a/\bar b\bmod\pi$ and sum over the same $g$. The term of degree $n$ in the expression $\sum_g r_g f'_g(r_g)/Nb$ contributes zero. Indeed its coefficient in $f_g$ is minus the sum of the finite values. The sum including infinity is $a_p w(g)$ by the old Hecke calculation, and the infinite label gives $w(g)$ since the axis generator can be taken diagonal with entries $\pi,\bar\pi$ in some order. Thus the coefficient is $(1-a_p)w(g)$. The substitution $g\mapsto gD(0,1)$ preserves $w(g)$ and interchanges $Nb$ and $Na$, opposite modulo $p$.

For $1\le t<n$ the same substitution $g'=gD(0,1)$ gives $r_{g'}=-1/r_g$ and $f_{g'}(s)=f_g(-1/s)$ on the nonzero labels. Its interior coefficients therefore obey
$$
                   c_{h',n,t}=(-1)^t c_{h,n,n-t}\pmod\pi .
$$
Writing $I_t=\sum_g c_{h,n,t}r_g^t/Nb$ we obtain $I_t=-I_{n-t}$. In particular the middle term is zero and
$$
       \sum_g r_g f'_g(r_g)/Nb=\sum_{1\le t<n/2}(2t-n) I_t
                                              \quad\bmod\pi .       \tag{6}
$$

## Reading the prime coefficient

Since $Na=-Nb$ modulo $\pi$, for these matrices
$$
                 \frac{r_g^t}{Nb}
              =-(\bar a\bar b)^{n-t}(Na)^{t-1}\pmod\pi .
$$
For a summand of the bracket in (4), set $r=t-1$, $k=n-t+1$. On $Na+Nb=p$ its differential multiplier reduces by Vandermonde to
$$
 \sum_{i=0}^r (-1)^i\binom{k+r-1}{r-i}\binom{k+r-1}i
                    (Na)^i(Nb)^{r-i}
       =(-1)^r\binom{2n-2}r(Na)^r\pmod p .
$$
Terms on the axes are already zero because both harmonic powers have strictly positive degree. This proves that $b_p$ is the entire right side of (6).

Finally the axes in $J_n$ have zero weight and the total weight at norm $p$ is zero by exchange. All other $b$ are units at $\pi$, so $p\mid j_p$ locally and
$$
     -j_p/p\equiv\sum_{Na+Nb=p,\ ab\ne0} w(a,b)\,l_p(b)
                           =l_p(Q_p)\pmod\pi ,
$$
where $l_p=\log_p/\log_p(1+p)$ and $Q_p=\prod b^{w(a,b)}$. This uses $(b^{p-1}-1)/p\equiv-l_p(b)$. Substituting into (5) of the two-column calculation proves (1). In particular if the original usual primary is infinite at all sufficiently large primes on this ray, the two actual fixed-level sequences must satisfy $p b_p\equiv2a_p j_p\bmod p^2$ there. Their separate level and integrality properties do not rule out this congruence.
