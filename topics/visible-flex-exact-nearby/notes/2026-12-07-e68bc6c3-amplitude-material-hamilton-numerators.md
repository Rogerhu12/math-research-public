# Three polynomial residuals for central material wave trials

In the R523 dual estimate write $J=w^2$ and use the true material angular derivative, denoted below by a subscript $x$. Here $x$ denotes the original angle $\theta$; it is not the angle $3\theta$ used to index the harmonics. Take the trial unknowns to be height $h$ and $P=JW^{3/2}p$, where $p$ is the material momentum. Use the actual scalar $v$ including its physical additive lock and put
$$
C=v_{xx}+u v_\tau-J,\quad M=v_{\tau x}-u v_x,\quad B=v_{\tau\tau}-u v_\tau-J,\quad
T=2Jv-v_\tau^2-v_x^2,\quad f=BC-M^2-kT .
$$
Thus $C=J B_{22}$, $T=JW$, $f=J^2 F$. Write $\kappa=-k$, $G=\kappa T h_x-MP$. The complete polynomials are
$$
 E_1=C h_\tau-M h_x+P,\qquad E_3=C(E_1)_x-C_xE_1,
$$
$$
 E_2=2C^2T(P_\tau+uP)-3C^2T_\tau P+
 2CTG_x-2TC_xG-3CT_xG+2JC^2(3f-2\kappa T)h .
$$
Their exact meanings in the signed physical equations are $E_1=Cs$, $E_3=C^2s_x$ and $E_2=2C^2TJW^{3/2}r$, for the two defects $s,r$ of the preceding note. To see the last equality, the physical momentum flux is $G/(CJW^{3/2})$. Its angular derivative produces the two derivatives of the denominator and $G_x$. The radial exponent gives $-(JW^{3/2})_\tau/(JW^{3/2})=u-3T_\tau/(2T)$. This calculation applies to an arbitrary trial, including a trial with nonzero displacement defect. On the complete locked negative band use $w>.9987$, $|B_{22}|>.388$, $W>.63$ to obtain
$$
 B_i^2\le\sup_\tau\big[2.084^2\|E_1\|_2^2+
      12.048^2\|E_3\|_2^2+12.094^2\|E_2\|_2^2\big].
$$
The norms are physical material means; the coefficient for $E_2$ is bounded by $1/(2|C|^{5/2}T w W^{3/4})$. Each bound uses the entire real circle.

For the actual 96-mode scalar in its Möbius coordinate $y$ we have $\partial_x=3(1+a^2+2a\cos y)\partial_y/(1-a^2)$, $a=.43$. Consequently $C,M,T$ have degrees at most $98,97,194$. For finite $h,P$ of degree $m$, the three polynomial degrees are at most $m+98,m+488,m+197$ respectively for $E_1,E_2,E_3$. They can be evaluated without angular truncation. The exact squared physical norm of an angular polynomial $e=\sum c_j e^{ijy}$ equals $\sum_{j,k}c_j\bar c_k(-a)^{|j-k|}$, by the Poisson kernel for the physical material measure. For a fast upper bound the flat $L^2(dy/(2\pi))$ norm can be multiplied by $\sqrt{(1+a)/(1-a)}$. Sufficiently oversampled exact Fourier summation of $|e|^2$ gives this flat norm with no sampling tail when the coefficients and evaluation errors are directed. A supremum in radial time remains part of every continuous certificate.

The independent algebra test differentiates the original first-order Hamilton equation on 19 manufactured mixed angular and time jets over the prime field of characteristic 65537. Both the zero-order and differentiated displacement residual and the independent physical momentum equation agree exactly in all 57 cases. The algebra test concerns the code's signs and coefficients. The formulas above follow over the reals by differentiation.

Separately, run 47738554239 tested order ten on the original physical angle, using the reference line and clocks of the preceding design. A cubic Hermite extension of $(h,p)$ gives sampled Hamilton defects on both sides of the **whole** band. At angular cutoffs 244 and 404 the maximum joint residual on all radial midpoints was respectively $.000047789/.000082530$ and $2.767\,10^{-8}/4.610\,10^{-8}$ (south/north input). These observations do not bound a full radial element; a cubic Hermite derivative may be more accurate at its midpoint. The polynomial formulation uses $(h,P)$ and the actual Möbius chart and leaves its trial free.

[Full dual propagation bound](2026-12-07-e68bc6c3-amplitude-material-dual-wronskian.md) · [Polynomial operator](r508_physical_material_integral/material_residual_polynomials.mjs) · [Independent algebra test](r508_physical_material_integral/material_residual_polynomials_test.mjs) · [Numerical defect observation](2026-12-07-e68bc6c3-amplitude-material-middle-defects-receipt.json)
