# Paired physical first-correction equations on the whole support exterior

**Proved.** The original genuine exterior ordinary numerator on every smooth piece of $0\le r\le r_a=r_- -1/5000$ has the regular-moment representation below. In particular no inverse power of $r_*-r$ occurs in evaluating either leading forcing or its first material derivative from the indicated moments. The corrected two-row wave has an explicit cancellation of four original transport coefficients. The formulas use the same two true rays, both input signs, both reference columns and the original nonzero exterior potential translation as GXW. An independent consequence of the already measured original source and the newer receivers is a projected natural-operator upper bound $3,781,691,000$ for this entire ordinary summand. This bound is large. The paired representation has no numerical smallness claim.

## The leading forcing before angular subdivision

Use the notation and inward orientation of [GFW](../results/R149-supplement-signed-free-first-wave-and-correlated-genuine-potential.md). Put $\rho=r_*-r$, $L=\partial_\rho+d\partial_\phi$, $x=X_\phi$, $t=\omega_\phi$, $s=(3\omega/2)^{1/3}$ and $W=L^2-b^2\partial_\phi^2$. Retain $k=-K/\rho$, $B=b/\sqrt\rho=\eta\sqrt{k}$, $A=3\omega/(2\rho^{3/2})$, $G=E A^{1/6}k^{-1/4}$, $L\log E=2\beta\Pi(u^2+Kv^2)$, with the constant factor in $E$ as in GFW. Then
\[
 t=\tfrac23\rho^{3/2}A_\phi,\quad s=\rho^{1/2}A^{1/3},\quad
 Lx=\tfrac23\rho^2 B A_{\phi\phi}-d_\phi x .
\]
The last identity follows by differentiating the original phase equation $Lx=bt_\phi-d_\phi x$. The two real leading amplitudes of $w_0=(a,i\epsilon w)^t$ and their complete leading scalar forcings are
\[
\begin{split}
 a&=G(x^2+4\rho^3 A_\phi^2/9),&
 w&=(4/3)\rho G x A_\phi A^{-1/3},\\
 f_a&=(L^2-\rho B^2\partial_\phi^2+T_0L+V_0)a
                      +\vartheta\rho B A^{1/3}w,&
 f_b&=(L^2-\rho B^2\partial_\phi^2+T_0L+V_0)w
                      +\vartheta B A^{-1/3}a .
\end{split}                                                    \tag{1}
\]
This follows from $w=2Gxt/s$, $T=-s^2$, $Q=b/s$ and the signed GFW forcing. To evaluate $f_a,f_b,Lf_a,Lf_b$ use ordinary product rules, $L\rho=1$, the displayed equation for $Lx$, $A_j=L^jA$ for $j\le3$, and $L\partial_\phi z=\partial_\phi Lz-d_\phi\partial_\phi z$. All explicit powers of $\rho$ in (1) are nonnegative integers, including those remaining after three material differentiations. The only inverse powers in the leading fields are powers of the positive $A,k$ and the original coefficient denominators. Do not recover their derivative inputs by differencing two independent boxes of size $1/\rho^j$. The original [positive moment equation](../results/R149-supplement-regularized-action-moments-and-full-circle-phase-residual.md) with the third order and the one-sided jumps in GFW.3 supplies the actual $A_j$ as weighted moments. The positive $k$ and its first three derivatives have the analogous intrinsic equation of GFW.3. On an exterior interval the corresponding original one-sided chart can always supply the entries at its endpoints. Formula (1) is an identity for regular columns and their derivatives. It makes no assertion that their entire exterior suprema are small.

## The two corrected rays before differentiating

Let $p_\sigma=x-\sigma t$, $\Delta=p_+p_-=x^2-t^2>0$, $\ell=\log G$, $a_* = L\ell-2d_\phi$, $M_\sigma=G p_\sigma^2/2$. For the original scalar $\lambda_j$ let
\[
 v_\sigma=M_\sigma(r_\sigma+\sigma\lambda_j),\qquad
 \alpha=v_++v_-,\qquad \chi=v_+-v_-,\qquad Y=\chi/\sqrt\rho .
\]
The two physical amplitudes are $i\epsilon\alpha,\zeta$, with $\zeta=A^{-1/3} Y$. For the free part set $\lambda_j=0$. For the independent unit translation set $r_\sigma=0$, $\lambda_j=1$ and set both forcing components on the right of (2) to zero. These two choices split the same operator before taking norms. The complete translation has the true signed range $[4.664883387833184,4.665329214437577]$ from [AGXM](../results/R149-supplement-actual-signed-exterior-potential-translation-on-all-inputs.md).

Set
\[
 h=\frac{-\tfrac23\rho A_\phi f_a+A^{1/3}xf_b}{2B\Delta},
 \qquad h_*=
 \frac{-xf_a+\tfrac23\rho^2 A^{1/3}A_\phi f_b}{2B\Delta}.
\]
Then the full first corrections solve
\[
\begin{split}
 L\alpha&=-\rho B\partial_\phi Y+a_*\alpha
                        +\rho B\ell_\phi Y+h=:F,\\
 \rho LY+\tfrac12Y&=-\rho B\partial_\phi\alpha
            +\rho a_*Y+\rho B\ell_\phi\alpha+h_*=:H .
\end{split}                                                       \tag{2}
\]
Indeed $L_\sigma p_\sigma=-d_\phi p_\sigma$ and $L_\sigma r_\sigma=(-\sigma f_a+sf_b)/(2bGp_\sigma^3)$. Since $\lambda_j$ is independent of the physical angle and radius it has zero derivative. With $S=\left(\begin{smallmatrix}0&1\\1&0\end{smallmatrix}\right)$ and $U=(\alpha,\chi)^t$ the sum and difference give
\[
 LU=-bS U_\phi+D U+q,\quad
 D=a_* I+b\ell_\phi S,\quad
 q=\frac1{2b\Delta}
       \binom{-tf_a+sxf_b}{-xf_a+stf_b}.                         \tag{3}
\]
Here $(1/p_+\pm1/p_-)/2=x/\Delta,t/\Delta$ respectively. Inserting $\chi=\sqrt\rho Y$ into (3) gives (2), with $q_1=h$ and $\sqrt\rho q_2=h_*$. Both right sides have coefficient formulas free of explicit inverse powers of $\rho$. In particular $\ell_\phi=A_\phi/(6A)$ and $a_*=2\beta\Pi(u^2+Kv^2)+A_1/(6A)-k_\rho/(4k)-2d_\phi$.

A signed enclosure may take $\alpha$ and $Y$ from the two true physical amplitude columns of GRQ, with their geometric drift, rather than independently subtracting two enclosures of $L_{-\sigma}F_\sigma$. The original genuine homogeneous term must be added, or treated as a separate input diagonal. On a one-sided open piece, direct substitution of
\[
 L^2\alpha=LF,\qquad \rho L^2Y=LH-\tfrac32 LY
\]
into $W\alpha$ and $W(A^{-1/3}Y)$ uses only the source jets in (1), through $Lf_a,Lf_b$. All divisions in these last two recovery relations are on the exterior, $\rho\ge1/5000$. A positive-moment reception of the second derivative can instead use $\rho L(L^jY)+(j+1/2)L^jY=L^jH$. For $j=2$ that option requires the extra $L^2H$ data. It does not follow from a first-derivative input bound. At a true seam the two values and all angular derivatives are inherited from the same continuous first corrections, with one-sided material derivatives and the original GJS jumps. This does not assert root regularity of the homogeneous translation artificially extended outside its original support-exterior domain.

## Cancellation in the two-receiver wave

Differentiate (3) once, using $[L,\partial_\phi]=-d_\phi\partial_\phi$ and $b_\phi=0$. With $\mathscr W=W+T_0L+V_0$ this yields
\[
 \mathscr W U=
  \{(bd_\phi-b_\rho-bT_0)S-2bSD\}U_\phi
 +(LD+D^2-bS D_\phi+T_0D+V_0 I)U
 +(L+D+T_0-bS\partial_\phi)q .                                  \tag{4}
\]
Here $V_0$ is the scalar coefficient, not the supported genuine potential, and $S$ commutes with $D$. Use the original
$T_0=\eta_r/\eta-4\beta\Pi(u^2+Kv^2)+5d_\phi$,
$b_\rho/b=\eta_\rho/\eta+(\rho^{-1}+k_\rho/k)/2$,
$\eta_r=-\eta_\rho$. The entire first bracket of (4) reduces to
\[
       -b(L\log s) S-b^2(\log s)_\phi I .                        \tag{5}
\]
Indeed $d_\phi-b_\rho/b-T_0-2a_*=-1/(2\rho)-A_1/(3A)=-L\log s$ and $2\ell_\phi=(\log s)_\phi$. Thus the $d_\phi,\beta\Pi(u^2+Kv^2),\eta_\rho/\eta,k_\rho/k$ contributions cancel in this coefficient before interval evaluation. The complete scalar residual acting on the corrected amplitudes is
\[
 (i\epsilon[\mathscr W\alpha+\vartheta QT\zeta],\;
          \mathscr W\zeta-\vartheta Q\alpha)^t .
\]
In particular one must use $\mathscr W(A^{-1/3}Y)$ in its second row, or apply the full product rule to $s^{-1}\chi$ in (4). Equation (5) does not set the singular derivatives of the isolated exterior translation to zero. Its second physical component is genuinely $G(x^2+t^2)/s$ for unit translation.

## Numerical consequence for the existing complete exterior summand

The old [GXW.2](../results/R149-supplement-whole-genuine-ordinary-wave-outside-the-potential-support.md) strict fee is a positive sum of source costs multiplied by $.719(192)$ after its original local $J:H^{-2}\to H^{-1}$. At the same circles the [strict physical receiver](../results/R149-supplement-true-strict-source-row-and-complete-negative-interface-fee.md) costs $3.828$ after that same $J$. The mixed fee is a positive sum of pre-$J$ $H^{-5/3}$ bounds multiplied by $.719(2039)2$. On this exact interval the projected true receiver in [R230](../results/R230-positive-width-negative-propagation-and-local-terminal-reception.md) costs $.571(4.394308)$ including its full $J$. Both source terms $f+cg$ and $g\operatorname{diag}(\lambda_j-c)$, their integral and all their original finite/infinite labels are the [complete AGXW result](../results/R149-supplement-actual-complete-ordinary-exterior-wave-and-wide-directed-bound.md). Direct replacement in these two positive formulas gives projected natural bounds respectively $7,039,372$ and $3,774,651,627$. The natural sum is below $3,781,691,000$. Keeping the unrounded original binary endpoints, the $12.4$ common supplier costs less than $46,892,968,380$, and the already-right-normalized action less than $3,849,719,584$ by GSW. These bounds are for the local ordinary exterior operator only. The new paired coefficient formulas and their genuine cut data require separate numerical evaluation for a sharper result.
