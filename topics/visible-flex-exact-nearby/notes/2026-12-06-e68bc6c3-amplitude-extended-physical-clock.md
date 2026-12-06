# Reusing the whole physical parameter comparison on the R511 constant interval

Use the degree-96, 7232-node field with state SHA256 `27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203` and clock SHA256 `86e3bde8b157aaa1be27f021e18d3a25f28f727af06b24e7333bfbc6b779b8b8`. The normalized angular variable has period $2\pi$. The compact southern metric column of R507 vanishes on a neighborhood of the whole negative band. The two genuine complete weak projections of R511 therefore select $\nu(c),\kappa(c)$ without changing either physical foot of this band at the same $c$. Here $c$ adds a real constant to the physical potential. The following estimate reuses the three integrals of a **completed** comparison. Partial lists of radial subcells do not satisfy its premise.

## Taylor domain of the material column

Write $W=2v-|\nabla v|^2$, and use the previously proved $\Re W>.5689$ lower bound on the full material strip. For $|c|\le10^{-7}$ the principal branch has
$$
 |(W+2c)^{-1/2}|<1.34,\qquad
 \left|\sqrt{W+2c}-\sqrt W-\frac c{\sqrt W}\right|
 \le \frac{|c|^2}{2(.5689-2\cdot10^{-7})^{3/2}}<1.18|c|^2.
$$
Neither $C$ nor $M$ in the physical characteristic equation changes. On a verified subcell the quadratic residual for the finite trial $Y+cZ$ was bounded, with $d=10^{-8}$, by the integral of
$$
 L\{1.34 A+1.18(B+dA)\},\quad A=\|Z_y\|,\quad B=\|Y_y\|,\quad L\ge0.
$$
Replacing $d$ by $d'=10^{-7}$ increases this price by at most the factor $1+(1.18/1.34)(d'-d)<1.00000008$. On the leftover dyadic cut gaps its price has the form $L'(A+B+dA)$, which increases by a factor at most $1+d'-d$. Thus **$1.000000091$ times the original quadratic integral** covers every subcell and gap. The base integral, first material-column integral and the Fourier tail of the incoming Möbius clock keep the same prices. The R505 twist lower bound holds on this entire range.

## A postprocessor on the two same-field receipts

Let $a$ be the finite fitted physical constant and assume $|a|\le10^{-8}$. Its real mismatch bound and the original R505 strict ordering give a radius $D$ about $a$. This step uses the original integrals only at $a$. If the independently verified real-only comparison gives $|c_*|\le d_r$, it also gives $|c_*-a|\le d_r+|a|$. Take the smaller radius. When $|a|+D\le10^{-7}$ the full real interval supplies an intermediate root of the rotation equation, unique for the selected irrational target. This comparison can be used without the real-only receipt when the first radius suffices. The source retains the actual complete-field and physical-clock identity checks.

To price the complex clock write $b$ for the certified material strip width, $m$ and $M$ for the lower real part and upper modulus of the approximate material derivative, and $Z_0,Z_1$ for the certified suprema of the first parameter column and its angular derivative. At the new endpoints use $m-(|a|+D)Z_1$ and $M+(|a|+D)Z_1$. The finite output label is $H(x)=x+3\sum h_j\sin(jx)$. At material height $b$ the original label derivative bounds used the height $b(M+10^{-8}Z_1)+10^{-7}$. Set $N$ equal to the degree of $H$, $s=b\max(0,|a|+D-10^{-8})Z_1$. In the linear centered coefficient one can keep the old value and add
$$
  (e^{Ns}-1)\,\|H'-1\|_{\rm new}\,Z_0.
$$
Indeed every nonnegative term in the absolute cosine norm increases by at most $e^{Ns}$; the real slope price has no height change. The quadratic term can be priced directly by $\|H''\|_{\rm new}Z_0^2/2$. Taylor's formula and the certified material residual then give the full centered and direct prices at the **same** true physical constant. The finite input clock on that strip differs from the true one by at most $\|H'\|(D Z_0+\mathrm{residual})$. Strip inversion, Cauchy's inequality with a chosen positive loss, and the four finite R509 startup steps apply with the actual lower clock boundary and these outward real and complex prices.

The accompanying `extendedPhysicalClock(weighted,real)` only evaluates these inequalities. Existence of analytic labels requires a returned positive strip and `analyticLabels.admissible`. The proof of full weak matching still requires the complement of the two R511 projections.


## Outward decimal lower endpoints

The original full-contour observer printed some lower endpoints with the negative of its upper reporter at a negative argument. That reporter multiplied by a factor above one, as appropriate for nonnegative magnitudes. Its previous positive lower displays may therefore be slightly too high. The raw Q128 comparisons and all nonnegative upper residuals remain available. The corrected `lowerPhysicalQ128` subtracts an absolute conversion allowance of $2^{-46}|x|+10^{-32}$. For prior completed whole-clock receipts the postprocessor independently subtracts $2\cdot10^{-14}|x|+10^{-30}$ from the reported finite clock slope to cover both old conversions. It derives all other lower endpoints anew. No positive phase or analytic-strip conclusion is taken from a rounded old display.


## Real derivatives of the final material clock

Let $b$ be the verified material strip and let $T_0(y)$ be the odd part of the entire finite map $H(Y(y))$ at its fitted physical constant. The Fourier orientation observer forms a real slope lower bound $a$ and subtracts $b^2A_3/2$, where $A_3$ is an upper bound for $\|T_0'''\|_b$ obtained by differentiating the entire finite composition. The returned (outward corrected) lower bound is denoted by $l$. One has $a\le1$. Indeed, the grid in the observer has more points than the degree of $Y'-1$, so its discrete average is zero after subtracting one. Its smallest lower endpoint is at most one even before the nonnegative grid loss and output-label slope loss are taken. It follows, using $l\le a-b^2 A_3/2$, that
$$
 \|T_0'''\|_{\mathbb R}\le 2(1-l)/b^2 .
$$
This step recovers an actual third-derivative bound from the previously certified circle slope without the finite endpoint packet. With $M$ the previously certified strip upper bound for $|T_0'|$, put $D_3=\min(2M/b^2,2(1-l)/b^2)$. The real function $f=T_0'$ takes values in $[l,M]$. Integrating $f'$ on $[x-h,x+h]$ yields $2h|f'(x)|\le M-l+h^2D_3$ for every $h>0$, so $D_2=\min(M/b,\sqrt{(M-l)D_3})$ bounds $\|T_0''\|_{\mathbb R}$.

At the genuine locked constant let $m_c,M_c$ denote the lower real part and upper modulus of the approximate material derivative on the full original strip of width $b$, and let $E_c$ include the integrated defect and both endpoint errors. Set $b_{\mathrm{in}}=.999(m_cb-E_c)/\max(1,M_c)$. An exact characteristic starting at the endpoint with $|\Im y|\le b_{\mathrm{in}}$ stays in the original material strip. Indeed the initial imaginary part of the finite material clock is at most $M_c b_{\mathrm{in}}$ by integration up the vertical segment from the real axis. Along the exact characteristic its variation is at most $E_c$ before the first possible exit. At either boundary of the original strip the clock has imaginary part of magnitude at least $m_cb$ by the lower real derivative bound. This contradicts a first exit, and preserves the analytic determination of the positive optical square root. At such a starting point the full comparison bounds the true-minus-finite odd clock by $\Delta$. Cauchy's formula therefore adds at most $j!\Delta/b_{\mathrm{in}}^j$ to each of the three finite material derivative bounds $M,D_2,D_3$. In particular the first derivative is at least $l-\Delta/b_{\mathrm{in}}$. Composing these bounds with the angular Möbius automorphism and the two R509 correction maps gives the actual first three derivatives in physical radians, with the factors $3$ and $9$ in the second and third derivatives. The code reports the finite contribution and the physical-constant correction separately. Its geometry and derivative conclusion requires a completed whole material comparison and a passing R509 label test.
