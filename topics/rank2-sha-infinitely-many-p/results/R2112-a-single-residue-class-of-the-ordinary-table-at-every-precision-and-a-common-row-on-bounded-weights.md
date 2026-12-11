# R2112 — A single residue class of the ordinary table at every precision and a common row on bounded weights

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-a-single-residue-class-of-the-ordinary-table-at-every-precision-and-a-common-row-on-bounded-weights.md)。以下保留全部证明正文。

# A single residue class of the ordinary table at every precision and a common row on bounded weights

Use the fixed rational curve map $Y:X=X_0(N)\to B=E_{2025}$, integer table $w_0$, split direction $(\pi)$, $l_p=\log_p/L_p,\ L_p=\log_p(1+p)$, and unit $S_p$ of [the linear shell test](../notes/2026-12-11-linear-shell-length-at-every-precision-for-the-original-ordinary-derivative-and-one-global-product.md). The choices of $N$ and the fixed ray of sufficiently large split primes remain the same. Put $\mathcal O=\mathbf Z[(-1+\sqrt{-3})/2]$ and $k=\mathcal O/(\pi)=\mathbf F_p$. In particular $p\equiv1\bmod12$. For **every** $u\in k^\times$ and $h\ge1$ choose any lift $s_u\in\mathcal O$ of $u$. Consider
$$
 \begin{split}
       D_u(q)&=\sum_{b\equiv u\bmod\pi}\ \sum_{a\in\mathcal O}
                       w_0(a,b)\,q^{Na+Nb},\\
       C_u(q)&=\sum_{b\equiv u\bmod\pi}\ \sum_{a\in\mathcal O}
                   w_0(a,b)\,l_p(b/s_u)\,q^{Na+Nb}.                \tag{1}
 \end{split}
$$
The sum over $b$ runs through the indicated coset in $\mathcal O$. There exists a **single** integral row $\mathcal R_{p,h}$ on the first $O(p^3h)$ Fourier coefficients such that simultaneously
$$
 \boxed{\displaystyle
      \mathcal R_{p,h}(D_u)=0,\qquad
      (p-1)\mathcal R_{p,h}(C_u)=S_p\Lambda_p^*
                                    \quad\bmod p^h .}             \tag{2}
$$
This row comes from an integral projection of ordinary differentials. It is independent of $u$, all the lifts, and the value of the unknown first derivative. It does not use the separate input logarithms of the $s_u$.

In (1) one may replace $l_p(b/s_u)$ at this precision by the polynomial
$$
       \frac1{L_p}\sum_{j=1}^{2h}
                   \frac{(-1)^{j-1}}j\left(\frac{b-s_u}{s_u}\right)^j .
                                                                    \tag{3}
$$
In particular each single coset test can use classical theta forms of weights from two through $2h+2$ and level dividing $Np$, with a fixed initial enlargement of $N$ if needed. At the first precision it just uses the **first additive carry**
$$
     \frac{b-s_u}{\pi}\frac1{\bar\pi s_u}\pmod\pi
$$
in (1), and weights two and three. The row in (2) works independently on each of the $p-1$ classes. There is also a version with only $O(p^2 h)$ coefficients including one explicit correction, given below. Merely performing the first projection without that correction would leave an inhomogeneous term from the changing weight.

## 1. A finite lattice for each angle, including the correction

Write $\mathscr L$ for the line bundle of weight two on $X$. This is the bundle of differentials allowing simple poles at the cusps. There are no elliptic stabilizers in the projective group for our fixed level. Use the normalized Hasse lift $A=E_{p-1}$, $r=(p-1)/2$, and put
$$
                    \mathcal L(q)=\frac{\log A(q)}{(p-1)L_p}
                                             \in\mathbf Z_p[[q]] .
$$
Let $\tau$ be the Teichmüller character of $k^\times$ in the direction completion. For each even $e$, $0\le e\le p-3$, define
$$
 \begin{split}
     M_e(q)&=\sum_{\pi\nmid b,a\in\mathcal O}
                    w_0(a,b)\tau(b)^e q^{Na+Nb},\\
     J_e(q)&=\sum_{\pi\nmid b,a\in\mathcal O}
                w_0(a,b)\tau(b)^e(l_p(b)-\mathcal L(q)) q^{Na+Nb}.
 \end{split}                                                       \tag{4}
$$
Here only $b$ has a unit condition; $a$ is unrestricted. The weight is even in $b$ by the two independent rotations of the old table. Thus both corresponding odd angular sums are identically zero. By the zero sums of the linear shell test, $M_0=0$ and $J_0=H_0$ is its original traced logarithmic series. In particular $L_Y(J_0\,dq/q)=S_p\Lambda_p^*$ by its formula (4).

Set $m=4h+8$. Write $V_e$ for the finite $\mathbf Z_p$-lattice of series
$$
                A(q)^{-m-e/(p-1)}G(q),
       \qquad G\in S_{2+e+m(p-1)}(\Gamma_0(N),\mathbf Z_p).        \tag{5}
$$
Take integral cusp forms on the smooth model. The fractional power uses its binomial expansion at one and has integral coefficients. We claim $M_e,J_e$ belong to $V_e$ modulo $p^h$, i.e. admit such integral representatives.

For the unit labels put $X_b=b^{p-1}/A(q)$. Then
$$
   b^e A(q)^{-e/(p-1)} X_b^{-e/(p-1)}=\tau(b)^e,\qquad
   \frac{\log X_b}{(p-1)L_p}=l_p(b)-\mathcal L(q).
$$
Use either $G_1(X)=X^{-e/(p-1)}$ or
$G_2(X)=G_1(X)\log X/((p-1)L_p)$.
Replace it at $X_b$ by
$$
         X_b^{m/2}
                 \big[X^{-m/2}G_i(X)\big]_{<m/2,\,X-1}\!(X_b).
$$
As in (6) of the linear shell test, the omitted tail at units has valuation at least $m/2-1-\lfloor\log_p(m/2)\rfloor$, and the polynomial vanishes to this precision at the nonunits. Binomial coefficients with exponent in $\mathbf Z_p$ are integral, and the logarithm has exactly the indicated denominator allowance. After multiplication by $b^e A(q)^{-e/(p-1)}$, sum over the whole lattice. All monomials use positive harmonic degrees $e+j(p-1)$. The same diamond calculation as in the linear shell test applies in every even harmonic degree: the finite action is unchanged under harmonic insertion, since the Fourier transform of the Gaussian with the homogeneous polynomial supplies the corresponding change of weight. Clearing $A(q)^{m+e/(p-1)}$ leaves the integral-weight cusp form required in (5). It is integral by its integral expansion and the good-model expansion principle. This proves the claim, with the same bound for all $e$.

## 2. Separating the angles in characteristic $p$

On the special fiber write $\mathcal A$ for Hasse and take the finite cover $I$ on which a weight-two section $b_*$ satisfies $b_*^r=\mathcal A$. This cover has degree $r$ and is geometrically integral: in a local trivialization at a simple Hasse zero the equation is Eisenstein. It is smooth, by the simple zero and $p\nmid r$, and étale off the zeros. At the rational cusp there is a branch with section expanded as one, since Hasse expands to one. Thus the reduction of (5) is evaluated on that branch as $b_*^{-rm-e/2}\bar G$. Multiplying all these forms by the same $b_*^{rm+r-1}$ gives regular sections of the pullback of $\mathscr L^{rm+r}$, of degree
$$
                        d_I=r(rm+r)\deg\mathscr L=O(p^2h).
$$
The different $e$'s are independent over the base function field after trivialization: the powers $b_*^{r-1-e/2}$ form its full power basis. Hence the sum of the $V_e$ has independent reductions, already on any Fourier truncation longer than $d_I$. A section with larger vanishing order would be identically zero. Vanishing of an individual reduction implies divisibility by $p$ in its lattice, by the integral expansion principle.

This gives a first integral row. On $V_0$ take $G/A^m\,dq/q\mapsto L_Y(G/A^m\,dq/q)$ with the bounded residue functional in [the complete ordinary linear coefficient](../notes/2026-12-11-the-complete-ordinary-linear-coefficient-as-a-residue-on-one-fixed-elliptic-curve.md). On each $V_e$, $e\ne0$, take zero. A basis of the direct sum maps under the indicated truncation to vectors independent modulo $p$. An invertible minor over $\mathbf Z_p$ therefore extends this functional to a row on the truncated series, integral at $p$. One may always take integer representatives of its entries modulo $p^h$. Its value on the $V_0$ representative of $J_0$ is the actual $S_p\Lambda_p^*$ modulo $p^h$: the congruence in the expansion holds on the formal ordinary open by clearing the powers of the Hasse lift and comparing with the earlier integral approximants. The functional is bounded for that lattice.

Consequently on this shorter row $\mathcal R_{p,h}^{\,0}$ the formulas are
$$
  \mathcal R_{p,h}^{\,0}(D_u)=0,\qquad
  (p-1)\mathcal R_{p,h}^{\,0}(C_u-\mathcal L D_u)
                                 =S_p\Lambda_p^*\pmod {p^h}.      \tag{6}
$$
Indeed Fourier inversion on $k^\times$ uses all $p-1$ characters; the odd ones are zero. The term $l_p(s_u)D_u$ does not affect the result. On $M_0$ the functional is zero and on $J_0$ it has the value just computed. The correction in (6) cannot be discarded by that argument: multiplication by the logarithm of the Hasse lift is not among the homogeneous operations used in (5).

## 3. The correction is a new Artin–Schreier coordinate

We now prove that the larger truncated module
$$
                       \bigoplus_{e\ {\rm even}}
                                       (V_e+\mathcal L V_e)       \tag{7}
$$
is a direct sum with independent reductions, including independence of the two copies in each summand. We only need a second cover over the special fiber. We give the equation, its pole order and the zero count explicitly.

Write $\theta=q\,d/dq$. For a modular form of weight $k'$ let
$\partial_{k'}f=\theta f-(k'/12)E_2 f$ be its Serre derivative. Modulo $p$ let
$$
      B_*=-\frac{12}{p-1}\partial_{p-1}A\bmod p,\qquad
      \Theta f=\mathcal A\partial_{k'}f+(k'/12)B_* f .
$$
Then $B_*$ has weight $p+1$ and expansion $E_2\bmod p$, while $\Theta$ has weight increment $p+1$ and acts as $\theta$ on expansions. The Serre derivative preserves modularity by the transformation of $E_2$, and these constructions are integral at $p>3$. At each Hasse zero $B_*$ is nonzero. Indeed $p\equiv1\bmod12$ makes $j_{\rm mod}=0,1728$ ordinary, also immediate from the middle coefficient in the $(p-1)/2$-th power of the Weierstrass cubic. Elsewhere in the interior $j_{\rm mod}$ is a local parameter on the unramified level cover. Write Hasse as $E_4^{(p-1)/4}$ times a rational function of $j_{\rm mod}$. The function has a simple zero there and the derivative of $j_{\rm mod}$ is $-E_4^2 E_6/\Delta$, nonzero there. This gives the claimed value of the Serre derivative.

The series $\overline{\mathcal L}$ on the cusp branch satisfies
$$
          \overline{\mathcal L}^{\,p}-\overline{\mathcal L}
                 =\rho,\qquad
       \rho=\frac{\Theta^{p-2} B_*}{12\mathcal A^{p+1}}
                                  \in\mathbf F_p(X).              \tag{8}
$$
For the expansion, $p B_{p-1}\equiv-1\bmod p$ for the Bernoulli number, so
$$
 \overline{\mathcal L}
        =2\sum_{n\ge1}\left(\sum_{d\mid n,\ p\nmid d}d^{-1}\right)q^n .
$$
Raising to the $p$-th power and subtracting leaves minus twice the sum supported on $p\nmid n$. On this support $\sum_{d\mid n} d^{-1}=n^{-1}\sigma_1(n)$, giving (8) from $E_2=1-24\sum\sigma_1(n)q^n$. The numerator has weight $p^2-1$, matching the denominator. At any Hasse zero the successive applications of $\Theta$ multiply the values by $k' B_*/12$ with $k'\equiv1,2,\ldots,p-2\bmod p$. None vanishes. Therefore $\rho$ has pole order exactly $p+1$ at each such point. On $I$ the pole order is $r(p+1)$, prime to $p$.

A function of the form $Z^p-Z$ with a pole has pole order divisible by $p$. Thus (8) has no solution in the geometric function field of $I$, and its Artin–Schreier extension has degree $p$, since the additive translation group has prime order. Let $I'$ be its smooth projective normalization and denote the new function by $L_*$. The formal branch at the cusp with constant term zero is exactly $\overline{\mathcal L}$; the derivative of the Artin–Schreier polynomial with respect to its unknown is $-1$. The polar divisor of $L_*$ on $I'$ has degree equal to the polar degree of $\rho$ on $I$: take degrees after pullback in (8) and divide by $p$. It is $O(p^3)$ since the Hasse zeros on $X$ have total degree $r\deg\mathscr L$.

On multiplying an element of (7) in reduction by $b_*^{rm+r-1}$ we thus obtain a section $A_1+L_*A_2$ on $I'$, with the $A_i$ pulled back from the same line bundle on $I$ used in Section 2. It cannot be zero unless both sections vanish by the degree-$p$ field extension. This in turn forces all the individual reductions to vanish. A nonzero section has order at the chosen cusp at most
$$
                 p\,d_I+\deg\operatorname{div}_\infty(L_*)
                                                 =O(p^3h)
$$
by allowing the poles of $L_*$. The multiplier used to clear the weights is a unit at this cusp. This proves the required integral independence on that truncation.

## 4. The common row and the bounded-weight readings

Extend the row on $V_0$ as before, now by zero on **all** the other summands of (7), including $\mathcal L V_0$. The independent reductions just proved give an integral extension on a truncation longer than the last bound. This is $\mathcal R_{p,h}$. It annihilates all $M_e$ modulo $p^h$, and also $\mathcal L M_e$ by the boundedness of $\mathcal L$ and the representatives in (5). Thus the raw $l_p(b)$ sums in the $e$-th character have the same image as $J_e$, including at $e=0$. Inverting the characters establishes (2). In particular the cancellation in a single residue class now follows for the uncorrected physical weight. The construction needs neither a relation among the $l_p(s_u)$ nor a simultaneous nonvanishing assertion at any of the other characters.

For (3), $b/s_u-1$ is divisible by $p$ in this completion. The $j$-th term has valuation at least $j-v_p(j)-1$, at least $h$ for $j>2h$ and $p>3$. The terms of degree at least two disappear already modulo $p$. Since $L_p/p\equiv1\bmod p$ the first carry in the statement follows. The modular inputs for (3) are the individual series
$$
              \sum_{b\equiv u\bmod\pi}\sum_{a\in\mathcal O}
                         w_0(a,b)b^i q^{Na+Nb},\qquad 0\le i\le 2h .
$$
These have weights $2+i$. Splitting the old congruences and the one new coset uses $720\mathcal O\oplus720\pi\mathcal O$ with the sum of norms. Its second binary factor is the old one scaled in the quadratic form by $p$, hence the discriminant level divides $Np$. Poisson summation gives the harmonic theta transformation law, with the subgroup $\Gamma_1(Np)$ fixing each integral-norm coset. The individual coefficients in the expansion of (3) need not be integral after splitting the polynomial. The terms are combined before reducing, as (3) requires. At the first digit the degree-one minus the degree-zero contribution must similarly be subtracted before the division by $\pi$.

For each fixed coset the terms used on the longer row can be parametrized by $b=s_u+\pi c'$ with $Nc'\ll p^2h$ on choosing $|s_u|\ll\sqrt p$ in a fundamental region of $\pi\mathcal O$. The shell length is larger than in the linear shell test, while the maximal harmonic degree in the actual input here is independent of $p$. A proof of nonvanishing may select any one residue class in (2). In the other direction, vanishing at the desired precision forces the same row to vanish on every one of these coset sums with its own first carry and higher corrections.
