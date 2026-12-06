# The higher pure critical values retain the full residual Selmer divisibility

**Proved intermediate result.** The infinitude target remains open.

**Proved.** Fix $d=137$ or $219$, and let $p\equiv3\pmod4$ be sufficiently large and prime to all fixed old data. Put $m=p^2-1$ and
$$
r_p=\dim_{\mathbf F_p}\operatorname{Sel}_p(E_d/\mathbf Q).
$$
Use the exact coefficient normalization $V_{a,n}$ of [the common half-period and critical-value calculation](R102-supplement-the-common-half-period-germ-and-five-critical-values.md), including the full Euler factors and $\Omega_d^+=\Omega/\sqrt d$. Then
$$
v_p(V_{0,p+sm-1})\ \ge\ r_p-s,\qquad s=0,1,2.                    \tag{1}
$$
This concerns the original usual Selmer group. It does not assert horizontal nonvanishing of any of these values.

## The actual global column and finite local row

We use the registered original supersingular determinant theorem
[for 137](../../../rank2-sha-infinitely-many-p/results/R1082-one-highest-critical-value-bounds-the-whole-residual-selmer-group-at-a-supersingular-gaussian-prime.md)
and its full usual comparison
[for 219](../../Astra-ShaPair-4ec5e805-20261203/results/R3-e219-weight-p-highest-critical-value-bounds-usual-selmer.md).
The precise column statement is in the mother
[true finite-local-row theorem](../../../rank2-sha-infinitely-many-p/results/R1082-the-true-finite-local-row-forces-both-low-coefficients-of-the-original-mixed-critical-series-to-vanish.md)
(blob 39ec050d935f31f8a10d61f3182cdf4aea177ca1), with the same R2/R3 usual comparison at the old primes for 219.

Write $\mathcal O=W(\mathbf F_{p^2})$, $\Gamma=1+p\mathcal O$, and $\Lambda=\mathcal O[[\Gamma]]$, with maximal ideal $\mathfrak m$. In the original $\omega^p$ branch of the minimal global complex let $G$ be the number of degree-one columns. The reduced differential is zero and there is no incoming differential. The actual localized complete elliptic-unit column has the form
$$
                     \sum_{j=1}^G b_j u_j,\qquad b_j\in\mathfrak m^{G-1},    \tag{2}
$$
where the $b_j$ are the signed maximal minors, up to the already proved Iwasawa unit, and the $u_j$ are actual localized local-unit columns. The single usual finite local row gives
$$
                           G=r_p\quad\hbox{or}\quad G=r_p+1.                \tag{3}
$$
In the first case every $u_j$ lies in the residual kernel of the weight-$p$ row. Its reduction is the physical logarithmic-derivative coefficient of degree $p-1$. Thus this vanishing holds on each column, not merely their sum.

## Three weights on the same integral local module

For an arbitrary column, let $z$ be the invariant formal logarithm and let $Y$ be the fixed strict Honda parameter. Its logarithm is
$$
             z=L(Y)=Y-Y^{p^2}/p+O(Y^{p^4}).
$$
Write $\ell_n=[z^{n-1}]d\log U/dz$ and
$a_n=[Y^{n-1}]d\log U/dY$. The $a_n$ are integral on the actual local-unit module. A strict integral change to this Honda parameter preserves that statement. Direct substitution gives
$$
\begin{aligned}
a_{p+m}&=\ell_{p+m}-\frac{p+m}{p}\ell_p,\\
a_{p+2m}&=\ell_{p+2m}-\frac{p+2m}{p}\ell_{p+m}
             +\frac{(p+2m)(p-1)}{2p^2}\ell_p .
\end{aligned}                                                            \tag{4}
$$
No further term of $L$ reaches either displayed degree. Consequently
$$
\lambda_s:=p^s\ell_{p+sm}
$$
is an integral functional for $s=0,1,2$, and its reduction on every column is respectively $\ell_p,-\ell_p,\ell_p$. For the last assertion, solving the two equations in (4) gives the coefficient
$(p+2m)((p+m)-(p-1)/2)$ of $\ell_p$ in $p^2\ell_{p+2m}$ modulo $p$; it is $1$.

In the invariant logarithm coordinate $\ell_n$ transforms by the genuine weight-$n$ CM character. All three weights $p+sm$ lie in the same residual tame branch. Evaluation of this character sends every element of $\mathfrak m$ into $p\mathcal O$. Applying $\lambda_s$ to (2), if $G=r_p+1$ its signed-minor factors already give $r_p$ powers of $p$. If $G=r_p$, they give $r_p-1$ powers and the individually vanished residual $\ell_p$ row supplies one more, by (4). In either case
$$
           v_p\!\left(\ell_{p+sm}(U_d)\right)\ge r_p-s,                     \tag{5}
$$
for the genuine complete original elliptic unit $U_d$.

Finally the smoothed Robert derivative and $V_{0,n-1}$ have the same full primitive Hecke value in the exact coefficient normalization of the linked source theorem. Their ratio consists of a fixed old period/conductor unit raised to the indicated weight, the odd factor, and the smoothing factor $u_0^2-u_0^n$. For $n=p+sm$ the last factor reduces to $u_0(u_0-1)$, a unit outside the fixed finite exceptional set. A different primitive invariant differential scales every weight by a unit and does not change (5). This proves (1). No comparison at an auxiliary prime is used.

## The remaining mixed carry in the original positive row

Since the original rational rank is two, $r_p\ge3$ whenever the usual $\Sha(E_d/\mathbf Q)[p^\infty]$ is infinite. In that case (1) gives
$$
v_p(V_{0,p-1})\ge3,\qquad
v_p(V_{0,m+p-1})\ge2,\qquad
v_p(V_{0,2m+p-1})\ge1.
$$
The three pure terms in equation (8) of the linked common-germ calculation therefore vanish after the divisions displayed there and reduction modulo $p$. With its canonical $c_*=(p\Gamma_p)^{-1}$, the original positive normalized row satisfies
$$
 X_d^{1/p}\equiv
 2c_*V_{1,m+2p-1}+c_*^2V_{2,3p-1}
       -\frac{2c_*(m+p-1)}pV_{1,2p-1}\pmod p.                             \tag{6}
$$
This is reduction of the whole integral combination. Also
$R_1^{\rm raw}\equiv c_*V_{1,2p-1}\pmod{p^2}$ under these bounds.
The known first divisibility of this mixed value does not give divisibility by $p^2$. Neither (6) nor the characteristic-zero nonvanishing of each Hecke value proves the required nonzero original signed coefficient at infinitely many study primes.
