# Positive sums on disjoint multiplicative cosets recover the complete inner-disk polynomial and the original quadratic coefficient without a period

Take the fixed rational derivatives $J_n=\partial^nG_0(O)$ on $A:y^2=x^3+225$. Let $p$ be a sufficiently large ordinary prime, $e=p-1$, $h\ge0$, and $L=ep^h$. Represent nonzero residues by $j=1,\ldots,p-1$. Use the positive rational readings
$$
                Q_j=\frac{J_{Lj}}{J_{Lj+6}} .
$$
Write $C_p(X)=\sum_{k\ge2}a_kX^k$ for the original connected trivial tame series. Put
$$
 b_h=\min_k\{v_p(a_k)+(h+1)k\},\qquad
 N_h=\max\{k:v_p(a_k)+(h+1)k=b_h\}.
$$
Let $H\subset\mathbf F_p^\times$ have order $M>N_0$, and use any coset $B$ of $H$. One can always take $M=(p-1)/3$, by the [original closed-disk bound](2026-12-13-the-entire-first-closed-disk-of-the-original-ordinary-series-has-a-totient-bound-and-at-most-one-quarter-of-the-first-digits-can-underread-the-central-order.md). Then at every depth
$$
 \begin{split}
       b_h&=\min_{j\in B}v_p Q_j,\\
       R_{B,h}&=\frac1M\sum_{j\in B}\frac{Q_j}{j^2}>0,\\
       R_{B,h}&\equiv
             \frac{(ep^h\log(1+p))^2}{e_6J_6}\,a_2
                                       \pmod{p^{b_h+1}}.              \tag{1}
 \end{split}
$$
Here $e_6=1-\pi^7/p$ in the ordinary CM generator convention. All three disjoint cosets give the same marked residue. With $M=e$ at least $e-N_h$ of the individual readings attain $b_h$. The test $v_p(R_{B,h})=b_h$ implies finiteness of the entire usual $\Sha(A/\mathbf Q)[p^\infty]$ and gives
$$
                         v_p(a_2)=b_h-2(h+1).                          \tag{2}
$$
It holds for all sufficiently large $h$ if $a_2\ne0$ and for no $h$ if $a_2=0$. The earlier [rational interpolation window](2026-12-13-one-rational-window-converges-to-the-actual-quadratic-central-coefficient-at-every-ordinary-prime-and-has-an-explicit-real-harmonic-limit.md) recovers this coefficient with an absolute precision from signed inputs. The precision in (1) adjusts to the measured common content, and all summands are positive.

## The residue polynomial

Over the ordinary coefficient integers write $X_z=\exp(z\log(1+p))-1$ and
$$
     F_h(Y)=u_p^{-6}\frac{C_p(X_{LY})}{C_{6,p}(X_{LY})},
$$
where $C_{6,p}$ is the unit measure weighted by $x^6$ before taking the wild variable and $u_p^{-n}J_n$ is the moment before unit restriction. The denominator has unit constant $e_6u_p^{-6}J_6$ after excluding fixed primes. The series $X_{LY}/p^{h+1}$ is integral on the closed $Y$-disk and reduces to the nonzero linear polynomial $\overline{e\log(1+p)/p}\,Y$. For instance the $k$th coefficient is $(L\log(1+p))^k/(k!p^{h+1})$, which has positive valuation for every $k\ge2$. Consequently $p^{-b_h}F_h(Y)$ is integral there. Its reduction $P_h$ is a nonzero polynomial of degree exactly $N_h$, obtained by substituting that linear polynomial in the initial polynomial of $C_p(p^{h+1}Y)$ and multiplying by the reduction of $1/(e_6J_6)$. In particular $N_h\le N_0$, since increasing the slope in the minimum defining $b_h$ can only decrease the largest minimizing index.

At each label, $Q_j=F_h(j)e_{Lj+6}/e_{Lj}$, where $e_n=1-\pi^{n+1}/p$ is congruent to one modulo $p$ at all the exponents used. It follows that
$$
                             P_h(j)=\overline{p^{-b_h}Q_j}.            \tag{3}
$$
Since the number of labels in each coset exceeds $\deg P_h$, at least one attains the minimum and at most $N_h$ entries in the full multiplicative group fail to attain it. The coefficients of $P_h$ lie in $\mathbf F_p$ by interpolation from these rational data. For every $0\le k\le N_0$ the complete coefficient is
$$
                   [Y^k]P_h=\frac1M\sum_{j\in B}j^{-k}P_h(j) .        \tag{4}
$$
Indeed every nonzero exponent difference in this range has absolute value less than $M$ and the corresponding character sum on the coset is zero. Thus every one of the disjoint subsets recovers the entire polynomial and its exact degree from actual rational entries, including at $h=0$ where the largest derivative index is $e^2+6$.

The coefficient of $Y^2$ before reduction is exactly
$$
             [Y^2]F_h=\frac{(ep^h\log(1+p))^2}{e_6J_6}\,a_2.
$$
No derivative of the denominator enters, since the original constant and linear coefficients vanish. Equation (4) and the rational representatives $j^{-2}$ give (1). If $a_2\ne0$, the index two is the unique minimizer defining $b_h$ for $h+1>v_p(a_2)$, by integrality of all higher coefficients. Equations (1) and (2) follow. Finally $X^{2+t_p}\mid C_p(X)$ for the actual usual primary corank $t_p$, proving the finiteness implication.

## Complex size and arbitrarily many disjoint readings

With the real period lattice $\Omega\mathcal O_K$, the old absolutely convergent products give
$$
 Q_j=(\Omega/90)^6
       \frac{1+O(7^{-Lj/2})}{(Lj+1)\cdots(Lj+6)}.
$$
The Euler quotient in the numerator is positive, by conjugation of ideal factors. In particular all the claimed positive rational sums exist. Uniformly in $h$ and the choice of $B$,
$$
       \frac{M L^6}{(\Omega/90)^6} R_{B,h}
             =\sum_{j\in B}j^{-8}+O(L^{-1}).
$$
For the full group the right side tends to $\zeta(8)$ as $p\to\infty$. Given any fixed index $k$, impose $p\equiv1\bmod k$ and impose $p\equiv1$ modulo enough fixed small primes, including $2,3$, that the resulting uniform upper bound on $\varphi(e)/e$ makes $N_0<e/k$ by the closed-disk estimate. Infinitely many such primes exist in positive density, so all $k$ disjoint sums of index $k$ independently give (1).

One can also prescribe a real size gap between these same readings. Given $B_0$ fixed, require in addition that $p$ split completely in the fixed Kummer extension obtained by adjoining $\mu_k$ and the $k$th roots of the integers $1,\ldots,B_0$. Intersect by complete splitting with the cyclotomic conditions just described. Chebotarev gives positive density, and every one of those small integer labels belongs to $H=(\mathbf F_p^\times)^k$. The principal coset then contributes at least $1$ to the real main term while every other coset contributes at most $\sum_{j>B_0}j^{-8}\ll B_0^{-7}$. At all of those cosets the genuine measured content and the central coefficient modulo its next power of $p$ are still identical. This size gap supplies no bound on the nonmarked numerator factors of the sums.
