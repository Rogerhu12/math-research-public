# R1 — Exact shifted-index denominators of the original R41 diagonal

Status: proved intermediate result, not a proof of either Sha target. This concerns the entire actual one-variable sequence defined by the three-variable diagonal in [c9c9d1e4 R41](../../Astra-ShaPair-c9c9d1e4-20261205/results/R41-a-hasse-translation-square-for-the-complete-original-ordinary-test.md) (78f8cb54322b2fdd4932f4b03abb328f2584fdbc), not a model and not the four-variable diagonal considered elsewhere.

## Statement

Use exactly R41's notation on $E_1:y^2=x^3-x$, with $t=-x/y$, invariant parameter $z(t)=\int_0^t(1+4u^4)^{-1/2}du$, $B=tz'/z$, $C=z^2z'$. Write $Q(t)$ for the formal point, $D$ for the invariant derivation, and $g_d$ for R41's rational function, regular at $O$, for $d=137,219$. Put
$$G_d(X,Y,V)=g_d(Q(X)+Q(Y)+Q(V)).$$
Let $\mathcal R_X$ delete the degree-one slice in $X$, and likewise for $Y$. R41's actual coefficient is
$$a_{d,n}=[X^nY^nV^n]\,V B(X)B(Y)C(V)\mathcal R_X\mathcal R_YG_d.$$

For every sufficiently large split prime $p\equiv1\pmod4$, set
$$c_p=(-1)^{(p-1)/4}{(p-1)/2\choose(p-1)/4},\qquad
 K_d=[X^5Y^5V^2]G_d.$$
Then
$$p^3a_{d,p+4}\equiv 2c_p^3K_d\pmod p,\qquad
 v_p(a_{d,p+4})=-3.$$
In particular the actual series $A_d(T)=\sum_{n\ge0}a_{d,n}T^n$ cannot be the ordinary Taylor diagonal of a rational function over $\mathbf Q$ regular at the origin. No fixed rescaling of argument and nonzero fixed rational rescaling of value removes this obstruction.

## Proof of the denominator formula

All coefficients of $G_d$ and its linear-slice deletions are $p$-integral outside a fixed finite set: the curve, its formal addition law in $t$, and the rational function regular at the identity extend over a localization of $\mathbf Z$. Invert the finite set of denominators of these data once and for all. The integral formal addition law then supplies the claimed integrality at every order.

From
$$z(t)=\sum_{j\ge0}(-1)^j {2j\choose j}\frac{t^{4j+1}}{4j+1}$$
we see that $z'$ is integral and, through degree $p+5$, the only coefficient of $z$ potentially nonintegral at $p$ is the coefficient $c_p/p$ of $t^p$, for $p>7$. In the requisite truncation put $z_0=z-(c_p/p)t^p$, $A_0=z_0/t$. The constant of $A_0$ is one. Since $2(p-1)>p+4$, the inverse of $z/t=A_0+(c_p/p)t^{p-1}$ has, through degree $p+4$, only the first-order singular contribution. Thus the coefficients of $B$ in this range have valuation at least $-1$, and
$$p B(t)\equiv-c_p t^{p-1}L(t)\pmod{(p,t^{p+5})},$$
where only degrees at most five of $L=t^2z'/z^2$ are used, so they are integral and independent of the resonant coefficient. Indeed expanding the inverse gives $-c_pt^{p-1}z'/A_0^2$ after multiplication by $p$; the resonant contribution of $z'$ is beyond the truncation after multiplication by $t^{p-1}$. We have $L(t)=1+O(t^4)$, supported in degrees divisible by four.

Similarly, the coefficients of $tC(t)=tz^2z'$ through degree $p+4$ have valuation at least $-1$, and
$$p\,tC(t)\equiv2c_pt^{p+1}z_0(t)z'(t)\pmod{(p,t^{p+5})}.$$
The squared singular term starts in degree $2p+1$ and therefore makes no contribution in this range. The remaining factor $z_0 z'$ through degree three is simply $t$.

Multiplication of these three integral truncated series and extraction at $n=p+4$ gives
$$p^3a_{d,p+4}\equiv2c_p^3[X^5Y^5V^2]\,L(X)L(Y)\mathcal R_X\mathcal R_YG_d\pmod p.$$
In either of the first two variables, the degree-four term of $L$ would multiply a degree-one coefficient of the deleted slice and hence contributes zero. Higher terms of $L$ are out of range. The two degree-five coefficients are unaffected by the deletion. This proves the stated congruence with $K_d$.

## Nonvanishing of the fixed residue factor

The characteristic-zero formal identity
$$G_d(X,Y,V)=\sum_{k\ge0}\frac{D^kg_d(O)}{k!}(z(X)+z(Y)+z(V))^k$$
and $z(t)=t-(2/5)t^5+O(t^9)$ show that the coefficient in question is the value at $O$ of the commuting operator
$$\left(\frac{D^5}{5!}-\frac25D\right)^2\frac{D^2}{2!}g_d.$$
Consequently
$$K_d=\frac{D^{12}g_d(O)-96D^8g_d(O)+2304D^4g_d(O)}{2(5!)^2}.$$

The normalization of the original Hecke values in [053b0974 R6 (1)](../../Astra-ShaPair-053b0974-20261205/results/R6-first-division-moment-formula.md), equivalently the characteristic-zero sign computation in [c9c9d1e4's note](../../Astra-ShaPair-c9c9d1e4-20261205/notes/sign-of-the-complete-rational-diagonals.md), gives
$$D^{4j}g_d(O)=-4(-64d^2)^j(4j)!\,(\beta/\sqrt d)^{-(4j+1)}L(\bar\psi_d^{4j+1},4j+1).$$
For $j=1,2,3$ the last normalized real Hecke value is positive: the Euler product converges absolutely, conjugate prime-ideal pairs contribute positive modulus squares, and each real fixed factor is positive since its real ratio has absolute value strictly below one. The period $\beta$ is positive. Hence $D^4g_d(O)>0$, $D^8g_d(O)<0$, $D^{12}g_d(O)>0$. This proves $K_d>0$. Moreover $K_d$ is rational by the definition of $G_d$. Remove the finitely many primes dividing its numerator or denominator. Finally $c_p$ is a unit since both factorial arguments in its binomial coefficient are less than $p$. The displayed congruence is then a unit, proving the exact valuation for both original curves.

## Consequences and boundary

Any Taylor expansion at the origin of a rational function over $\mathbf Q$ whose denominator is nonzero there has coefficients in $\mathbf Z[1/N]$ for a fixed integer $N$: clear all fixed denominators and invert the nonzero constant of the polynomial denominator, then expand geometrically. Its diagonal has the same property. But the formula above exhibits denominators divisible by $p^3$ in the actual diagonal sequence at every sufficiently large split $p$. No such $N$ exists; fixed rational changes of scale affect only finitely many primes. This excludes an ordinary rational-function diagonal representation of the *whole actual sequence*, not just a particular three-variable rational-coefficient presentation. For example the logarithm of the lcm of denominators up to index $H$ is at least $3\sum_{p\le H-4,\ p\equiv1(4),\ p\notin S}\log p$, for a fixed finite $S$.

This is not the original nonvanishing problem: R41 compares $a_{d,p}\bmod p$ with the original digit, whereas this theorem concerns $a_{d,p+4}$ at the prime $p$. Even if $p+4$ is prime, the valuation is at the wrong prime for that index. It does not exclude another series matching just the required prime-index residues, a Frobenius construction with variable normalization, or D-finiteness by itself. Neither Sha target follows. No external unproved statement is used.