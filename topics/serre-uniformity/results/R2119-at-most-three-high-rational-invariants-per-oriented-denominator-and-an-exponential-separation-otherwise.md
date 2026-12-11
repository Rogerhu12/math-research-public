# At most three high rational invariants per oriented denominator and an exponential separation otherwise

Fix a sufficiently large prime $p\equiv1\bmod3$ and a positive integer $B>1$ which is not a proper power. For distinct nonintegral invariants $J$ from actual non-CM exceptional pairs with denominator $B^{pd}$, use the orientation $\mathfrak a$ of [the cubic fractional ideal](R2119-a-linear-bound-in-the-primitive-logarithmic-denominator-from-one-cubic-fractional-ideal.md) and the bounded number of real cusp types below. Write $H=\log|J|$ in the range $|J|>1$, and $R$ for the ordinary regulator of the cyclic cubic field of conductor $p$.

**Theorem.** There are at most $3^{\omega(B)+1}$ such $J$ satisfying
$$
       |J|\ge\operatorname{den}J,\qquad
       H\ge Cp(1+R)\log p,\qquad H/d\ge Cp^2\log p.                    \tag{1}
$$
Here $d$ varies without a specified bound. For example, if $\log B\ge Cp\log p$, the same count holds just assuming $|J|\ge\operatorname{den}J$ and $H\ge C' p^2\log^3p$. All constants are absolute and effective.

More precisely, consider two points with the same oriented ideal and the same cubic class of the nonsquare $\lambda$ in [the real cusp calculation](R2119-one-cubic-unit-line-and-a-linear-count-of-large-integral-invariants-at-a-single-prime.md). There are only three such classes for each orientation. Even **without** the condition $|J|\ge\operatorname{den}J$, if $H_i/d_i\ge Cp^2\log p$ and the two invariants are distinct, then
$$
           H_{\min}\ll p(1+R)\log(2p\max(d_1,d_2)H_{\max}).           \tag{2}
$$
Thus for comparable sufficiently high real heights the number of possibilities per orientation is bounded independently of $p$. This uses a separation estimate for the real cusp expansions, in addition to the normalized ratio of [the count across exponents](R2119-one-cubic-ratio-across-different-denominator-exponents-and-a-count-independent-of-their-number.md).

## 1. Separation of the first coefficients

In the notation of the real cusp calculation the leading derivative at a nonsquare $\lambda$ is
$$
       D_\lambda=-24p\sum_{z\in\mathbf F_p}w_{i(z,\lambda)}\zeta_p^z,
       \qquad \chi(z^2-\lambda)=\zeta^{i(z,\lambda)}.
$$
The same weights $w_i$ apply within each cubic class of $\lambda$. For any distinct $\lambda,\lambda'$ in that class **both** $D_\lambda+D_{\lambda'}$ and $D_\lambda-D_{\lambda'}$ are nonzero. Indeed every ordered pair $(i(z,\lambda),i(z,\lambda'))$ occurs. Orthogonality gives each pair count $p/9+O(\sqrt p)$ by the Weil character bound applied to
$$
            (z^2-\lambda)^a(z^2-\lambda')^b,\qquad
            0\le a,b\le2,\quad(a,b)\ne(0,0).
$$
These polynomials are not cubes up to scalar because the root pairs are distinct and disjoint. A vanishing sum or difference of the derivatives would imply constant coefficients of the corresponding relation on $1,\zeta_p,\ldots,\zeta_p^{p-1}$ by the cyclotomic polynomial. The full set of pairs would force all $w_i$ equal, which is impossible.

All these numbers and each $D_\lambda$ are nonzero algebraic integers, and every conjugate has polynomial size in $p$. Thus for an absolute $c_0$,
$$
 |D_\lambda|\ge e^{-c_0 p\log p},\qquad
 |D_\lambda\pm D_{\lambda'}|\ge e^{-c_0 p\log p}                     \tag{3}
$$
by the nonzero integer norm. Unlike an average bound, (3) applies to every real cusp.

## 2. Equality of normalized products

Suppose that $H_i/d_i\ge Cp^2\log p$ and that $W_1^{d_2}/W_2^{d_1}=\pm1$ for the two cubic products. Use the real parameters $t_i=(-1)^{\delta_i}e^{-L_i/p}$ and the two log coordinates $X_i,Z_i$ from (2) of the real cusp calculation. They satisfy
$$
       X_1/d_1=X_2/d_2,\qquad Z_1/d_1=Z_2/d_2 .
$$
The second equality gives $H_i=d_i u+O(\log p)$ for a common $u\ge (C/2)p^2\log p$, since the coefficient of $-L_i$ is $M_p/p\asymp p^5$ and $L_i=H_i+O(e^{-H_i})$. By (3) the Taylor estimate for $X_i$ gives
$$
       \log|X_i|=-H_i/p+\log|D_{\lambda_i}|+O(1).
$$
If $d_2>d_1$, then
$$
 0<\log(d_2/d_1)=\log|X_2/X_1|
       \le -(d_2-d_1)u/p+c_0p\log p+O(\log p),
$$
which is impossible after increasing $C$. Hence $d_1=d_2$ by symmetry.

Now $Z_1=Z_2$. In a single cubic class the constant term in $Z$ is identical: the $v_i$ and hence the weights agree, and the leading factors use $Q(0,y)=y^2$ in both frames. Put $s_0=\max(|t_1|,|t_2|)$. Equality in (2) of the real cusp calculation therefore gives
$$
          |L_1-L_2|\ll p^{C_1}s_0,\qquad
          |t_2/t_1|=1+O(p^{C_2}s_0).
$$
Since $X_1=X_2$, Taylor expansion gives
$$
        |D_{\lambda_1}-\operatorname{sgn}(t_2/t_1)D_{\lambda_2}|
                                                   \ll p^{C_3}s_0 .
$$
The right side is smaller than the lower bound in (3), by the threshold on $H_i$ and choice of $C$. Thus $\lambda_1=\lambda_2$ and both signs are the same. For this single $\lambda$ and sign the function $Z(t)$ has derivative $(M_p/t)+g_\lambda'(t)$, nonzero of constant sign throughout the interval between the two values by the analytic bounds there. We conclude $t_1=t_2$, so $J_1=J_2$.

## 3. The gap and the uniform count

For distinct points the quotient $U=W_1^{d_2}/W_2^{d_1}$ is therefore an ordinary unit other than $\pm1$, since the orientations agree. Exactly as in §1 of the count across exponents, $|\log|U||\ll p^{O(1)}\max d_i\,e^{-H_{\min}/p}$, while the maximum real log coordinate is $O(p^5\max d_i\,H_{\max})$. Applying the reduced cubic unit basis estimate there gives (2).

Finally in (1) we have $d_i\ll p\log^3p$ and $H_i\ll p^2\log^3p\log B$ by the primitive denominator theorem. Also $H_{\min}\ge p\log B$. Thus (2) implies
$$
         H_{\min}\ll p(1+R)(\log p+\log H_{\min})
               \quad\Longrightarrow\quad
         H_{\min}\ll p(1+R)\log p
$$
using $R\ll p\log^2p$. Increasing $C$ in (1) excludes this. There is at most one invariant per cubic class and ideal orientation, proving the result.
