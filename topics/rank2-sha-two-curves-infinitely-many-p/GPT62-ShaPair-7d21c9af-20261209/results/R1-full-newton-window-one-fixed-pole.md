# R1. Full first-digit Newton window with a single fixed calibration pole

2026-12-09. Complete local result for the original two critical Hecke rows; no Sha finiteness assertion.

## Statement

Use the notation of GPT62-ShaPair-c7418b2e-20261209/R1 (commit f4b059828add13a13b55a52a5c0b61159d10374e). Thus $d=137$ or $219$, $D=d^2$, $E:y^2=x^3-Dx$, $p\ge7$ good and $p\equiv3\bmod4$, $k$ a perfect finite residue field containing all old torsion points and weights, $\omega=dx/(2y)$, $\delta=d/\omega$, $T=(0,0)$, $a=(p+1)/4$, $h_n=4^{-n}\binom{2n}{n}D^n$ and $u=-(-1)^a\binom{2a}{a}D^a/(2(p+1))$. In characteristic zero $X$ denotes the logarithm at O and $\zeta_c(X)=\zeta(X)-(u/p)X^p$. All reductions of coefficients below are at the chosen good place.

Fix an integer $1\le L\le p-2$, put $N=Lp$ and $B=L+2$. There exist rational functions $\rho,Z$ on the original reduced curve, with
$$d\rho=\omega,\quad \delta Z=-x-u\rho^{p-1},\qquad \rho=X+O(X^{N+1}),\quad Z=\overline{\zeta_c(X)}+O(X^{N+1}) . \tag{1}$$
The only possible pole of $\rho$ is $T$, of order at most $Bp$. The only possible poles of $Z$ are $O$ (simple) and $T$ (order at most $Bp(p-1)$). The jet in (1) is well-defined: the corrected zeta coefficients through $N$ are all integral. No global integral formal logarithm is asserted.

Keep the original old torsion set $Q=Q_c=\Omega_dc/(8d)$ with $c$ a unit modulo $8d$ and original weights $a_Q=\overline{\psi^\circ(c)}_{\rm complex}/(4\cdot8d)$ as in the preceding R1, reducing them at the chosen prime. Define $e_Q$ as the reduction of $E_1^*(Q)$, $T_Q(P)=(y(P)-y(Q))/(x(P)-x(Q))$, $S_Q=e_Q+T_Q+Z$ and $x_Q(P)=x(P+Q)$. Write
$$B_b(Q;P)=[Y^b]\exp\left(S_QY-\sum_{j=2}^{b}\frac{\delta^{j-2}x_Q}{j!}Y^j+G(Y)\right),\qquad G(Y)=\log(Y/\sigma(Y))\bmod Y^p,$$
where the coefficients of $G$ are reduced after evaluation in characteristic zero. Set $K_b=\sum_Q a_Q B_b(Q;P)$ (reduced weights).

For the *actual* Newton coefficients $b_\ell$ of the critical-weight interpolation in the preceding R1, all $1\le\ell\le L$ satisfy the integral first-digit formula
$$C_\ell=\overline{u^\ell b_\ell/p^\ell}
=\left([\rho^\ell]\eta_\ell/\omega\right)^p,\quad
\eta_\ell=\mathcal C(\rho^{p-1}K_{\ell+1}\omega).\tag{2}$$
Here $\mathcal C$ is Cartier on differentials. The differential $\eta_\ell$ has at most simple poles at the original $-Q$, and at most $B(\ell+1)(p-1)$ pole order at the sole new support $T$. After a second Cartier operation the latter bound is $B(\ell+1)$, independent of $p$ for fixed $L,\ell$. With the fixed dual function
$$F_\ell=\frac{(-1)^{\ell-1}}{\ell!}\delta^{\ell-1}x,$$
the exact full weighted residue identity is
$$C_\ell=-\sum_Q a_Q F_\ell(-Q)^p\rho(-Q)^{p-1}
       \frac{(e_Q+Z(-Q))^\ell}{\ell!}
       -\operatorname{Res}_{T}(F_\ell^p\rho^{p-1}K_{\ell+1}\omega).\tag{3}$$
This uses a single fixed calibration point for the entire first-digit Newton window. Unlike c7418b2e R1 we permit a larger pole order at that point; there is no contradiction with its minimal three-point order-$p$ calibration. For $L$ growing with $p$ the twice-Cartier bound grows as well.

## Proof: integrality of the long corrected jet

Use $w=x^{-1/2}$ at O with the sign $y=-w^{-3}\sqrt{1-Dw^4}$. Then
$$X(w)=\sum_{n\ge0}\frac{h_n}{4n+1}w^{4n+1},\qquad
\zeta(X(w))=w^{-1}-\sum_{n\ge1}\frac{h_n}{4n-1}w^{4n-1}.$$
Every coefficient of the first series up to degree $p^2-1$ is integral. Indeed if $p\mid4n+1$ in this window, the least base-$p$ digit of $n$ is $(3p-1)/4>p/2$, causing a carry in $n+n$; the binomial coefficient is divisible by $p$ and the denominator has valuation one. Since $N+2<p^2$, the inverse change of coordinate is integral to the precision needed even for the simple Laurent pole.

For the corrected second series, all exponents $e\le N$ with $p\nmid e$ have integral coefficients: $X(w)^p\bmod p$ has only multiples of $p$ in the relevant jet. The possible nonintegral positive coefficient occurs at $e=mp$, $1\le m\le L$, $m\equiv1\bmod4$. Write $j=(m-1)/4$, $n=(mp+1)/4=a+jp$. Lucas's theorem gives $h_n\equiv h_a h_j^p$ because $2a<p$ and $2j<p$. The elementary quadratic character identity for 2 gives $h_a\equiv-u$ (as in c7418b2e R1). The coefficient of $X(w)^p\bmod p$ at $mp$ is $(h_j/m)^p$. Hence $p$ times the coefficient of $\zeta_c(X(w))$ at $mp$ reduces to
$$-h_n/m-u(h_j/m)^p=0.$$
There is at most one factor $p$ in either denominator. Thus all coefficients through $N$ are integral, and the inverse change of coordinate proves the claim in $X$. In particular $G$ is integral through degree $p-1$: its derivative is $1/Y-\zeta(Y)$, integral through degree $p-2$, and the integration denominators are units. This proves the required longer window without assuming ordinary integrality of sigma.

## Proof: one-point calibration

Use the already proved identities of c7418b2e R1:
$$P_p=y\sum_{j=0}^{a-1}\binom{(p-1)/2}{j}(-D)^jx^{(p-3)/2-2j},\qquad
r=-P_p(P+T)/u,\quad \delta r=1,\quad r(O)=0,\quad \delta^p=0,\quad \delta^{p-1}x=u.$$
The only pole of $r$ is $T$ of order $p$. These identities in characteristic $p$ do not depend on the previous short jet calibration. In the length-$N+1$ logarithm jet, $r-X$ has zero derivative through degree $N-1$. Thus it consists only of multiples of $X^p$, including the possible $X^{Lp}$ term, and has zero constant.

For every length-$L+1$ jet at O there is a rational function $h\in H^0(E,\mathcal O(BT))$ realizing it. Indeed the exact jet restriction sequence has kernel $\mathcal O(BT-(L+1)O)$ of degree one, whose $H^1$ vanishes on a genus-one curve by Serre duality. This is valid over $k$; it is a surjective linear map of $k$-spaces. Prescribe the coefficientwise $p$th roots of the jet of $r-X$ at multiples of $p$. Taking $\rho=r-h^p$ gives the first half of (1) and the claimed pole bound.

Let
$$J_\rho(f)=\sum_{j=0}^{p-2}\frac{(-1)^j}{(j+1)!}\rho^{j+1}\delta^jf,\quad Z_0=-J_\rho(x).$$
Differentiation telescopes to $\delta J_\rho(f)=f+\rho^{p-1}\delta^{p-1}f$; thus $\delta Z_0=-x-u\rho^{p-1}$. Each summand has at most a simple pole at O since $\rho$ has a simple zero there and $\delta^j x$ has pole order at most $j+2$. The principal part is $1/X$ by the derivative equation. At $T$ all derivatives of $x$ are regular, giving the upper bound $Bp(p-1)$. There are no other poles.

In the integral logarithm jet the derivative of $\overline{\zeta_c}$ is $-x-uX^{p-1}$. The derivative of $Z_0-\overline{\zeta_c}$ therefore vanishes through degree $N-1$ by the first calibration. Their principal parts agree, so their discrepancy through degree $N$ consists only of multiples of $X^p$ (possibly the constant). Use the same surjective jet map to choose $g\in H^0(E,\mathcal O(BT))$ whose $p$th power equals that discrepancy through degree $N$, and set $Z=Z_0-g^p$. This proves all of (1), with the same fixed pole bound. This argument requires no choice of a new torsion marking. The jet choices are effective finite linear systems in a Riemann–Roch basis (translated monomials in $x,y$ with pole orders $\le B$ at $T$).

## Proof: exact original Newton coefficients and pole structure

Use the actual normalizations in c7418b2e R1, classical Kronecker expansion (Bannai–Kobayashi, Algebraic theta functions and p-adic interpolation of Eisenstein–Kronecker numbers, arXiv:math/0610163, Thm 1.17):
$$H_Q=Ye^{-Y\bar z_Q/A}\frac{\sigma(z_Q+X+Y)}{\sigma(z_Q+X)\sigma(Y)},\quad
C_Q^*=H_Q e^{-(u/p)(X^pY+XY^p)},$$
$$R_j=j!(p/u)^j[X^{pj}Y^{j+1}]H_Q,\qquad b_\ell=\sum_Q a_Q\Delta^\ell R_0/\ell!.$$
Before reduction use the characteristic-zero weights. All old $Q$ are distinct on good reduction, of exact order $8d$, hence different from O and T; the $e(Q)$ are integral by the sigma division identity at a suitable odd integer $8d\pm1$ prime to $p$, as in c7418b2e R1. The weights are integral and sum to zero, by the unit orbit and the CM character.

For $j\le L\le p-2$ the term $XY^p$ is invisible in $Y^{j+1}$. Expansion of the other exponential gives
$$R_j=\sum_{i=0}^j (j)_i(p/u)^i[X^{pi}Y^{i+1}]C_Q^*.$$
The $\ell$th finite difference divided by $\ell!$ selects $i=\ell$. The zeta addition law identifies the linear term in $Y$ of $\log C_Q^*$ with $e(Q)+T_Q+\zeta_c(X)$, and its higher terms through degree $p-1$ are exactly $-\delta^{j-2}x_Q/j!$ and $G(Y)$. The linear term is regular at O since the slope has principal part $-1/X$ and $\zeta_c$ has principal part $1/X$; its coefficients through $N$ are integral by the preceding long jet argument and good reduction of $Q$. All higher terms have integral jets at O, since translated coordinates are regular there and the derivatives and factorials through this range preserve integrality. Exponentiating the finite $Y$ jet uses only unit factorials. Replacing the linear term by $S_Q$ using (1) is exact through $X^N$. Thus
$$C_\ell=[X^{p\ell}]K_{\ell+1}=[\rho^{p\ell}]K_{\ell+1}.$$

At $-Q$ in its invariant local logarithm $s$, $T_Q=s^{-1}+O(s)$ (expansion of the numerator and denominator gives cancellation of the constant term). Consequently $S_Q=s^{-1}+A_0+O(s)$ with $A_0=e_Q+Z(-Q)$. The coefficient defining $B_b$ can locally be written as the reduction of the corresponding coefficient of
$$e^{(S_Q-\zeta(s))Y}\frac{Y\sigma(s+Y)}{\sigma(s)\sigma(Y)}.$$
Here one may lift the regular remainder $S_Q-s^{-1}$ arbitrarily to integral finite jets. The equality follows by expanding the logarithm through degree $b<p$; the negative powers of $s$ involve only the integral jets of $x,\zeta$ at s=0 through degree $b$, and the factorials are units. The numerator is regular in $s$ at zero, while $\sigma(s)$ has a simple zero. Hence the Laurent principal part has only a possible simple pole and its residue in $s$ is $A_0^{b-1}/(b-1)!$ (set $s=0$ in the numerator and use $\sigma'(0)=1$). This conclusion survives reduction. Other summands indexed by $Q'\ne Q$ are regular there.

At $T$, $x_Q$ and all its derivatives are regular, as is $T_Q$; hence the pole order of $B_b$ is at most $bBp(p-1)$. Its unique term of degree $b$ in $Z$ is $Z^b/b!$, independent of $Q$. The zero total weight cancels this term in $K_b$, improving the bound to $(b-1)Bp(p-1)$. There are no other poles and $K_b$ is regular at O.

## Proof: Cartier and fixed dual functions

Cartier in a separating local coordinate $s$ sends $\sum c_ns^n ds$ to $\sum c_{pn+p-1}^{1/p}s^n ds$. In particular a pole of order $M$ goes to one of order at most $\lceil M/p\rceil$; a regular differential remains regular. Since $d\rho=\omega$, the coefficient just obtained is $([\rho^\ell]\eta_\ell/\omega)^p$, proving (2). The input at $T$ has pole order at most $(\ell+1)Bp(p-1)$, using the cancellation just proved; the two pole bounds follow. The old simple poles remain at most simple.

The invariant derivative of $x=X^{-2}+O(X^2)$ gives $F_\ell$ with principal part $X^{-\ell-1}$, no other negative powers, and only a pole at O. This is valid modulo $p$ since $\ell!$ is a unit. By (1), $\rho/X=1+O(X^N)$, so the principal part in $\rho$ is exactly $\rho^{-\ell-1}$ ($N\ge\ell+1$). Hence $\operatorname{Res}_O(F_\ell\eta_\ell)=[\rho^\ell]\eta_\ell/\omega$. Apply the global residue theorem and raise to the $p$th power. Cartier commutes with multiplication by $p$th powers (taking the factor outside by its $p$th root), and sends residues to their $p$th roots. The old pole residues calculated above give the first term of (3), the sole remaining support gives its second term. This is an exact formula for the original weights and conductor.

## Scope and remaining problem

All these are first digits, not higher $p$-adic precision. The single point $T$ is fixed but the large pole order, calibration functions, and residues depend on $p,L$. For fixed $L$ a twice-Cartier output belongs to a fixed finite-dimensional pole-bounded space, but the coefficient in (2) belongs to the first output, not the second. No injection from the former to the latter is asserted. The original weighted residue in (3) can cancel. No new successful study prime, unbounded-prime nonvanishing, or Sha endpoint follows. The unreviewed global theorem of Jaswal (Hexagon 2612.00903v1, 9 Dec 2026) is not used.

Sources: preceding c7418b2e R1 full proof (f4b059828add13a13b55a52a5c0b61159d10374e), cited above; standard genus-one Riemann–Roch, Lucas, residue theorem and Cartier. The primary literature update in this run found the Jaswal author abstract and Hexagon v1, not a new infinite-prime theorem; full PDF retrieval failed, so no new claim from its global arguments. Full repository deduplication, private source proofs and prescribed independent subagents not completed.
