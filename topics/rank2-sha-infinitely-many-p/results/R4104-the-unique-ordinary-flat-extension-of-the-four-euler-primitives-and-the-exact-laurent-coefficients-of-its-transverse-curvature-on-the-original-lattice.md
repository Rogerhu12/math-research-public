# R4104 — The unique ordinary flat extension of the four Euler primitives and the exact Laurent coefficients of its transverse curvature on the original lattice

**已证明（本文明确陈述的中间结论），主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-the-unique-ordinary-flat-extension-of-the-four-euler-primitives-and-the-exact-laurent-coefficients-of-its-transverse-curvature-on-the-original-lattice.md)。以下保留全部证明正文。

# The unique ordinary flat extension of the four Euler primitives and the exact Laurent coefficients of its transverse curvature on the original lattice

Let $E:y^2=x^3+225$, with invariant vector field $D$ dual to $dx/(2y)$, and let $G$ denote the fixed rational elliptic function of the [fourth Euler primitive of the original curve](../notes/2026-12-14-a-fourth-euler-primitive-of-the-untranslated-source-with-its-exact-usual-primary-denominator-primes-and-an-entire-correction.md). Write $J_i=(D^iG)(O)$ and use $G(O)=0$, $J_6\ne0$. Take any sufficiently large ordinary prime $p$ of this curve, and put $a=a_p(E)\bmod p\ne0$, so $D^p=aD$. This Hasse invariant identity uses the original invariant differential. We work on the characteristic-$p$ product of the $t$-line and $E$. Along the original vector field $\delta=\partial_t+D$ one has $\delta^p=aD$.

On the rational rank-five unipotent system write $y_0=G$ and extend the derivation by
$$
               \widehat\delta y_i=y_{i-1}/t,\qquad 1\le i\le4.          \tag{1}
$$
All linear calculations may equivalently be made in the polynomial algebra on the four symbols, keeping only functions and affine-linear expressions. The system (1) admits a unique full flat extension **with zero $p$-curvature along $\delta$**. It is defined by
$$
       \widehat D=a^{-1}\widehat\delta^{\,p},\qquad
       \widehat{\partial_t}=\widehat\delta-\widehat D.                  \tag{2}
$$
Indeed $\widehat\delta^p$ is a derivation in characteristic $p$ and its restriction to the base is $aD$. The two operators commute, have the prescribed scalar parts and preserve the original affine-linear module. Their linear combinations over the function field give a flat connection. Conversely the zero-curvature requirement on $\delta$ forces (2), since $p$-curvature here means $\widehat v^{\,p}-\widehat{v^p}$. This convention acts on the function symbols themselves.

The complete remaining curvature is computable, including in the original frame at the singular divisor $t=0$. Over $t\ne0$ all dependence on $G$ can be reduced by an actual rational gauge to the single horizontal function
$$
                           G_0=G-a^{-1}D^{p-1}G.                          \tag{3}
$$
On the original lattice at $t=0$ one recovers the whole residual derivative table $J_1,\dots,J_{p-1}$ from the Laurent coefficients. A specified one of those coefficients is nonzero at $E=O$ for every sufficiently large ordinary $p$, because it equals a unit times the fixed $J_6$. The entry detecting $J_{p-1}$ occurs separately.

## Explicit horizontal decomposition

For clarity the same calculation works at any length $s<p$. Put $u^s=0$ and $Y=\sum_{i=1}^s u^{i-1}y_i$, so $t\widehat\delta Y=uY+G$. Over a finite extension of the constant field the roots $\lambda$ of $X^p-aX$ all split and are distinct. As $D$ satisfies this polynomial on the entire function field of $E$, spectral idempotents give $G=\sum_\lambda G_\lambda$, $DG_\lambda=\lambda G_\lambda$. Its zero summand is precisely (3).

For $\lambda\ne0$ form the Laurent polynomial
$$
 Q_\lambda(t,u)=\sum_{m=1}^{sp}\lambda^{-m}
          \left(\prod_{h=1}^{m-1}(u+h)\right)t^{-m},\qquad
 B=\sum_{\lambda\ne0}G_\lambda Q_\lambda(t,u).                        \tag{4}
$$
Each block of $p$ consecutive factors contains the factor $u$. Thus the missing next term after $sp$ vanishes. The coefficient of $t^0$ in $(t\partial_t+\lambda t-u)Q_\lambda$ equals $1$, and the coefficient of $t^{-m}$ cancels between the $m$th and $(m+1)$st terms. Consequently the result is exactly $1$. The sum $B$ descends under the Galois action on the constant-field extension. In the actual translated frame $V=Y-B$ the equation is
$$
                       t\widehat\delta V=uV+G_0.                         \tag{5}
$$
This change of frame uses poles at $t=0$; (4) records all of them.

Since $\delta G_0=0$, iterating (5) gives
$$
 \widehat\delta^{\,p}V=t^{-p}
   \left(\prod_{h=1}^{p-1}(u-h)\right)(uV+G_0)
                   =-t^{-p}(uV+G_0).
$$
Here $\prod_{h=1}^{p-1}(u-h)=u^{p-1}-1=-1$. By (2), $\widehat D V=-(uV+G_0)/(at^p)$, and $\widehat D^p V=0$ because $u^{p-1}=0$, $D G_0=0$ and $D(t)=0$. With $C_D=\widehat D^p-a\widehat D$ and $C_t=\widehat{\partial_t}^{\,p}$, the full answer is
$$
 t^p C_D(V)=uV+G_0,\qquad C_t=-C_D,\qquad
 t^p C_D(Y)=uY+G_0-uB.                                                  \tag{6}
$$
The second equality follows from commutation and $C_\delta=0$. Curvature kills base functions, which gives the last equality in the unchanged frame. In particular at length one, $C_D(y_1)=t^{-p}(G-a^{-1}D^{p-1}G)$ exactly. Even this first-level curvature is generically nonzero for all these $p$. At a simple original old pole with nonzero residue, the leading pole of $D^{p-1}G$ has exact order $p$ in a local parameter with $D$ nonvanishing, while the pole of $G$ has order one.

## Complete Laurent data at the original elliptic centre

For $m\ge1$ put $j(m)\in\{1,\ldots,p-1\}$ equal to $-m\bmod(p-1)$. On each nonzero summand $\lambda^{p-1}=a$, so
$$
    \sum_{\lambda\ne0}\lambda^{-m}G_\lambda
         =a^{-(m+j(m))/(p-1)}D^{j(m)}G .
$$
No idempotents or scalar extensions remain. Evaluating (6) at $E=O$ in the original symbols yields
$$
 \left.(t^p C_D(Y)-uY)\right|_{O}
    =-\frac{J_{p-1}}a
     -\sum_{m=1}^{(s-1)p}
      u\left(\prod_{h=1}^{m-1}(u+h)\right)
      a^{-(m+j(m))/(p-1)} J_{j(m)}\,t^{-m}.                            \tag{7}
$$
The extra factor $u$ removes the last block of $p$ terms in (4). At $s\ge2$, the coefficient of $u$ at $m=1,\dots,p-1$ has multiplier $-(m-1)!a^{-(m+j(m))/(p-1)}$, a unit. These slots give all $J_i\bmod p$ for $1\le i\le p-1$. All higher positive derivatives of $G$ modulo $p$ are already determined by $D^p=aD$. In particular the $m=p-7$ slot for $p>7$ has exact coefficient $-(p-8)!J_6/a$ at $u$. It survives for every sufficiently large ordinary prime. The $m=p-1$ slot at $u$ is $-J_{p-1}/a^2$ since $(p-2)!=1\bmod p$. The same original $J_{p-1}$ occurs in the constant part of (7). Thus the unit from the sixth derivative cannot be substituted for the critical derivative.

The extension (2) is a genuine characteristic-$p$ construction involving the $p$th iterate at that prime. It provides a full residual curvature calculation on a fixed geometric product with the exact dependence on the chosen lattice. It does not identify higher $p$-adic digits of $J_{p-1}$ or the original ordinary central multiplicity. The characteristic-zero monodromy of an Euler primitive is a separate constraint on attempts to lift this construction uniformly.
