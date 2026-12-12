# R2281 — The actual integral Heegner orbit at exact depth and the minimal periodic moment order

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-the-actual-integral-heegner-orbit-at-exact-depth-and-the-minimal-periodic-moment-order.md)。以下保留全部证明正文。

# The actual integral Heegner orbit at exact depth and the minimal periodic moment order

Use $E:y^2=x^3+225$, $F=\mathbf Q(\sqrt{-71})$ or $\mathbf Q(\sqrt{-239})$ and sufficiently large $p$ split in $F,\mathbf Q(\sqrt{-3})$. Write $d=\dim_{\mathbf F_p}\operatorname{Sel}_p(E/\mathbf Q)$, $r=d-1$. Keep all the fields of the [exact bicyclic construction](../notes/2026-12-12-every-positive-layer-at-exact-bicyclic-depth-with-the-full-restriction-kernel-and-both-point-norms.md), with the $d$ individual rows. In particular $r\le p-2$.

**Theorem.** At every depth $m$ of that construction and for every $x\in\operatorname{Sel}_{p^m}(E/\mathbf Q)$ there is an actual integral group ring element $U$ such that
$$
                 \operatorname{res}_{D_m/\mathbf Q}x
                            =\kappa_m(U P_{D_m}).                    \tag{1}
$$
No division of a point is required. We can use a sum of traces to the individual cyclic fields, followed by periodic binomial moments of orders at most $r+2(m-1)$. Equivalently on the whole group the integer coefficient function modulo $p^m$ can be taken to be a periodic binomial polynomial of total degree at most this bound. The degree of $D_m/F$ is $p^{2m}$, with the exact Weil–Châtelet kernel in the cited construction.

Here are sharper, individually optimal orders. In coordinate $i$ at its own depth $k=\min(m,b_i)$ use the cyclic group of order $q=p^k$ with generator $\sigma$. A periodic moment of order at most $L$ is an operator
$$
      \sum_{j=0}^{q-1} w(j)\sigma^{-j},\qquad
        w(j)=\sum_{\ell=0}^L c_\ell\binom j\ell,
          \qquad w(j+q)\equiv w(j)\pmod q\quad(j\in\mathbf Z).
$$
Use integral lifts for the coefficients. Write $H_i$ for the list of original finite Smith pair lengths if $i$ is free, and delete its own pair from that list if $i$ is finite. If $H_i$ is empty, the least order representing the prescribed $e_i$ modulo $q$ on this cyclic trace is $r$. Otherwise let $a=\min H_i$, $b$ its multiplicity and $J=\lfloor(k-1)/a\rfloor$. The least order $L_i(k)$ satisfies
$$
           r+2\max(0,J-b+1)\ \le L_i(k)\le\ r+2J .                \tag{2}
$$
For a unique minimum these are equal. For multiple minima an exact formula is (5) below. In particular a fixed pair can force an unbounded order even though there is no denominator. Optimality here concerns the specified cyclic trace and periodic moments on it.

## The one-coordinate group ring problem

Let $z=(\sigma-\sigma^{-1})/2$, $t=z^2$, and let $\nu$ be the symmetric norm of length $q$ expressed using $\sigma=z+\sqrt{1+z^2}$. Then the integral cyclic group ring is $\mathbf Z_p[[z]]/(z\nu)$. In the adapted coordinates of the exact construction, the integral parameter of the actual cyclic trace has the form
$$
                 g=P(z)y(z),\qquad y(0)=e_i,\qquad y_i=1,\qquad
                 P(z)=\varepsilon(z)\,z\operatorname{Pf}(A+tC(t)).
                                                                    \tag{3}
$$
Here $\varepsilon$ is a unit, $A$ is the constant block away from the free pivot and the chosen coordinate, and $C(0)$ is invertible. For precision about the coordinates, take the constant pivot-corrected basis at zero, and use the full corrected column restored to this basis. Corrections by the pivot do not change the chosen component. Splitting the mixed pivot pair by simultaneous row and column operations shows that the Pfaffian deleting coordinate $i$ is the displayed expression up to a unit. Alternatively in the deleted matrix one can correct all remaining positive vectors by the pivot to remove their mixed entries, then expand on the last row. The equality of the entire column with its chosen component times $y$ holds over the order modulo $\nu$ by rank one and the cyclic column of the construction. Both sides have zero augmentation, so it holds over the full group ring: a scalar multiple of the group sum with zero augmentation vanishes. The point parameter unit and any conductor factors are absorbed in $\varepsilon$. Choose any formal unit lifting that unit.

For a weight $w$ let $\phi$ be the additive functional on $(\mathbf Z/q)[\langle\sigma\rangle]$ taking $\sigma^j$ to $w(j)$. Its order is at most $L$ precisely if it kills $(z^{L+1})$. Indeed $\sigma-1$ differs from $z$ by a unit, and testing translates of $(\sigma-1)^{L+1}$ tests the forward differences of the periodic sequence. Conversely expanding $\sigma^j$ gives the binomial expression for every integer $j$, with coefficients $\phi((\sigma-1)^\ell)$. The coefficient of the identity in $U h$ is $\phi(h)$ for the displayed operator $U$. Thus
$$
    U g=\nu e_i\bmod q\quad\Longleftrightarrow\quad
            \phi(P h)=h(0)\bmod q\quad(h\in\mathbf Z_p[[z]]) .       \tag{4}
$$
Necessity uses component $i$ and every translate. Sufficiency uses (3) for all components and every translate. Equality on the left is exactly the finite Kummer parameter identity.

## Laurent inversion and the group relation

Work in $(\mathbf Z/q)((z))$. Modulo $p$, $P(z)$ has order $r$ by invertibility of $C(0)$, so $P$ is invertible as a Laurent series modulo $q$. For a nonzero Laurent series write $\operatorname{ord}_z$ for the least exponent with nonzero coefficient in this ring. We claim
$$
                   L_i(k)=-\operatorname{ord}_z(P^{-1}).            \tag{5}
$$
The order of the inverse is independent of the unit in (3), since multiplication by a power series with unit constant preserves the least term even with zero divisors.

First ignore the group relation. A functional killing $(z^{L+1})$ is constant-term extraction after multiplication by $W=\sum_{j=0}^L\phi(z^j)z^{-j}$. Equation (4) requires $WP\in1+z(\mathbf Z/q)[[z]]$. This forces $\operatorname{ord}_z W=\operatorname{ord}_z P^{-1}$. Conversely use
$$
                          \phi(h)=[z^0](P^{-1}h).
$$
Discarding all strictly positive powers in $P^{-1}$ has no effect. It remains to show this functional kills the formal ideal $(z\nu)$ even for large $k$.

Put $l=(d-2)/2$. By expansion using the constant pairs,
$$
  z^{-1}\varepsilon^{-1}P
       = t^l\left(U_0(t)+\sum_{j=1}^{|H_i|}p^{aj}t^{-j}U_j(t)\right)
                                                                    \tag{6}
$$
with $U_j$ integral, $U_0(0)$ a unit and the sum empty if $H_i$ is empty. The nonzero pairs of $A$ are exactly $H_i$ because the pivot is free, and removing one member of a pair leaves its partner in the radical. Inverting the parentheses by a finite geometric series modulo $q$ gives
$$
 v_p([z^{-s}]P^{-1})\ge
                      \max\{0,\lceil(s-r)/2\rceil\}\quad(s\ge0),
$$
with valuations truncated at $k$ on both sides. More precisely each step of two extra negative degrees costs at least $a$ if there is any pair. The coefficient of $z^j$ in $z\nu$ for $j\ge1$ has valuation at least $k-\lfloor\log_p j\rfloor$ by the ordinary geometric sum and integral change of parameter. For $j<p$ there is nothing to check. For $j\ge p$ we have
$$
            \lfloor\log_p j\rfloor\le\lceil(j-r)/2\rceil
$$
since $r\le p-2$ and $p^e-(p-2)\ge2e$ for $e\ge1$. Thus for every $s\ge j$ the two coefficients in degrees $-s,j$ have product zero modulo $q$. This proves $\phi((z\nu)h)=0$ for all integral series $h$. The functional is periodic, proving (5) and the upper bounds.

## The least-cost coefficients cannot all cancel

Remove the unit $\varepsilon$ before computing (5). In the nonempty case put
$$
                    D(X)=\sum_{j=0}^{b}\overline{U_j(0)}X^j
                       \quad\text{over }\mathbf F_p .
$$
Here $U_j$ is obtained by grouping exactly $j$ constant pairs in (6). Its constant modulo $p$ is zero for $j>b$. In degree $b$ there is a unique choice of constant pairs of cost $ab$, namely all the shortest pairs. The residual coefficient is a unit. Indeed the complementary Pfaffian is that of the corrected quadratic form on $U_i$ with those pairs removed. The pivot is free and remains available. Before correction the positive Pfaffian on this smaller list deleting $i$ is, up to sign, the product of the nonvanishing diagonal factors in (3) of the exact bicyclic construction. It is a unit at $\rho_i$. Expanding on the pivot after correction gives the asserted unit, since the additional wedge vanishes on the mixed kernel. Thus $D$ has degree $b$ and nonzero constant.

For $0\le j\le J$ the coefficient of $t^{-j}$ in the inverse parentheses in (6), divided by $p^{aj}$ and reduced modulo $p$, equals $[X^j]D(X)^{-1}$. In the geometric expansion any additional negative index canceled by a positive $t$ power would cost another factor $p^a$. The series $D^{-1}$ cannot have $b$ consecutive zero coefficients following its nonzero constant, since the recurrence would then terminate and a nonconstant polynomial would have a polynomial inverse. Among the last $\min(b,J+1)$ indices through $J$ at least one coefficient is therefore nonzero. Since $aj<k$ this proves the lower bound in (2). The empty case of (6) gives exactly order $r$.

## Returning to the common orbit

Apply these operators to the cyclic traces of $P_{D_m}$. For coordinate $i$ of depth $k$, multiply the resulting point by $p^{m-k}$, as required by coefficient inclusion, and restrict to $D_m$. Its coefficient function on the full group is $p^{m-k}$ times the pullback of the cyclic weight by its quotient row. It is periodic modulo $p^m$, and substitution of an integral linear form in a binomial polynomial of degree $L$ gives an integer-valued polynomial of total degree at most $L$. Its binomial coefficients in the two variables are integral by successive finite differences. The weight therefore has the stated two-variable form even when the rows have different depths. Summing with the given coordinates gives (1).

This improves the [bounded denominator expression](../notes/2026-12-12-all-positive-finite-marks-in-one-bicyclic-heegner-orbit-by-the-smith-filtration.md) to integral coefficients at the exact depth. It does not yet bound the number of different study primes for which the original positive directions all come from rational points up to finite error.
