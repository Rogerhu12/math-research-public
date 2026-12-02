# R230. A genuine anisotropy interval below the fixed inner-disk tolerance

**Proved.** On the one fixed marked metric $g_*$ of R212, every parameter
$$
 \frac45\le\lambda\le\frac{19}{20}
$$
has an explicit nonrotational $C^2$ realization of the complete original polar disk through $b=9/500$. The entire original true cuff, all 1,152 deep stages, all 59 logarithmic windows and the four stationary marking graphs are retained. Uniformly in this parameter and throughout the fixed disk,
$$
 \left\|g_*^{-1/2}\bigl((dX_\lambda)^TdX_\lambda-g_*\bigr)
                         g_*^{-1/2}\right\|_{\rm op}
 <9.244\,10^{-12}<10^{-11}.
$$
The horizontal projection is injective. On the unmarked deep region the absolute principal curvatures are below $3.218$; on the macro region they are below $.867$. The original marked supports keep their already verified marking geometry.

The dependence on $\lambda$ is continuous in $C^2$. The parameter changes the actual spatial two-jet at $r=b$, so it supplies a genuine interior endpoint freedom for the remaining cap problem. The prescribed metric, domain, cutoffs, material labels and tolerance do not vary. No extension from $b$ to the outer cap or inner shoulder is asserted in this result.

## Definition and exact homogeneous cancellation

Keep the exact $R,W,\kappa,r_0$ and original meridian of [R229](R229-four-cartesian-levels-on-the-original-fixed-polar-disk-through-018.md):
$$
 R=\frac{5314247560297185}{18014398509481984},\quad
 \kappa=\frac{2304076008151647}{5668530730983664},\quad
 r_0=\frac{2951479051793529}{295147905179352825856}.
$$
For $r_0\le r\le b$ all added macro windows vanish, and
$$
 \omega=\kappa\left(1-\frac{2(x^2+y^2)}{3R^2}
                         +\frac{(x^2+y^2)^2}{5R^4}\right),\qquad
 g=I+\omega^2(x,y)^T(x,y).
$$
Set $k_x=\kappa\lambda$, $k_y=\kappa/\lambda$ and
$a_j=(\kappa^2-k_j^2)/6$. Start from
$$
 (x+a_xx^3,\ y+a_yy^3,\ -(k_xx^2+k_yy^2)/2).
$$
Apply the exact R229 homogeneous recurrence through $m=5$, allowing $\lambda$ to vary. If $F$ is the degree-$2m$ part of $g-(dX)^TdX$, solve for the even homogeneous height $z_{2m}$:
$$
 k_y(z_{2m})_{xx}+k_x(z_{2m})_{yy}
 =\frac{F_{xx,yy}-2F_{xy,xy}+F_{yy,xx}}2.
$$
Prescribe its $x^{2m}$ coefficient as $\lambda\kappa/(6R^2)$ for $m=2$,
$-\lambda\kappa/(30R^4)$ for $m=3$, and zero for $m=4,5$. The successive $y$-coefficients divide only by
$k_x(2j+1)(2j+2)>0$. Add the two horizontal terms
$$
 u_{2m+1}=\int_0^x\left(F_{xx}/2+k_xx(z_{2m})_x\right)\,dx,\qquad
 v_{2m+1}=\int_0^y\left(F_{yy}/2+k_yy(z_{2m})_y\right)\,dy.
$$
In each integral the integration variable replaces its occurrences in the integrand. Denote the resulting degree-$(11,11,10)$ map by $T_\lambda$.

These formulas cancel each homogeneous Gram error through degree ten for **every** positive $\lambda$, not just at selected parameter values. The diagonal errors cancel by the integration formulas. The mixed error has zero mixed derivative by the displayed elliptic equation; its odd parity in each variable forces it to vanish. All lower degrees are unchanged. Initially the degree-two identities are $k_xk_y=\kappa^2$ and $6a_j+k_j^2=\kappa^2$.

The coefficient of $x^2$ in the height equals $-\kappa\lambda/2$. Thus this interval changes actual geometry; it is not a change of numerical representation or an ambient rigid motion.

## Uniform rational enclosure on the whole macro region

The verifier uses arbitrary-size integers and normalized rational fractions for every endpoint. Rational interval addition, multiplication and division enclose the recurrence coefficient by coefficient. No rounded transcendental function is used. Partition the parameter interval at
$$
 \frac45,\quad\frac{67}{80},\quad\frac78,\quad\frac{73}{80},
 \quad\frac{19}{20}.
$$
For a polynomial $P=\sum c_{ij}x^iy^j$, use
$\sum\max(|\underline c_{ij}|,|\overline c_{ij}|)b^{i+j}$.
Form the actual three Gram polynomials from the enclosed Cartesian coordinates. Their terms of degree at most ten are zero by the preceding algebraic identity; bound every term of degree at least twelve without further cancellation. Since $g\ge I$, the two matrix row sums bound the relative operator norm. Exact integer cross-multiplication proves the following strict upper bounds.

| Parameter interval | Entire macro-disk Gram bound |
| --- | ---: |
| $[4/5,67/80]$ | $4.428\,10^{-12}$ |
| $[67/80,7/8]$ | $3.201\,10^{-12}$ |
| $[7/8,73/80]$ | $2.358\,10^{-12}$ |
| $[73/80,19/20]$ | $1.767\,10^{-12}$ |

The same coefficient sums after differentiation give, uniformly,
$$
 \|D(T_{\lambda,h}-{\rm id})\|<2.503\,10^{-5},\qquad
 \frac{\|D^2T_\lambda\|}
      {(1-\|D(T_{\lambda,h}-{\rm id})\|)^2}<.867 .
$$
As a point check of the independent implementation, setting the interval to the exact singleton $841/1000$ checks every low-order coefficient is exactly zero and yields the R229 macro bound
$3.3065528708531475\ldots\,10^{-16}$.

## The true deep region on the same domain

In the R228 formula replace only its anisotropy by the selected $\lambda$. Keep the actual meridian, actual clipped logarithmic cutoff $H$, genuine cuff and common vertical placement. Call this complete deep field $A_\lambda$. Its two amplitudes satisfy
$$
 \beta_{\max}(\lambda)=\frac{\kappa(\lambda^{-1}-1)}2,\qquad
 a_{\max}(\lambda)=\frac{\kappa^2(\lambda^{-2}-1)}6.
$$
All R228 amplitude estimates are sums of nonnegative monomials of degree at most two. Relative to $\lambda_0=841/1000$, one uniform multiplier is
$$
 m=\frac{(4/5)^{-2}-1}{(841/1000)^{-2}-1}
   <1.359139.
$$
It dominates one and the corresponding ratio for $\beta_{\max}$. Consequently the complete R228 deep relative-error bound is at most
$$
 B=(4.99496014\,10^{-12})m^2
   <9.226972750\,10^{-12}.
$$
The slightly increased decimal seed is a strict rational upper bound for R228's published directed value.

Let $A_{\lambda,\rm poly}$ be the same formula with $H=1$ and the zero-centered original macro primitive. Put
$P_\lambda=T_\lambda-A_{\lambda,\rm poly}$ and use
$$
 X_\lambda=A_\lambda+HP_\lambda
$$
on the entire true deep region. On the macro disk use $T_\lambda$ with the common vertical translation required at $r_0$. The horizontal components of $P_\lambda$ begin at degree five and its height begins at degree four. The original slope and its derivative agree with the macro expressions at $r_0$, so the two formulas agree through order two. All perturbation jets vanish at the true cuff. The construction is $C^2$ at every original interface.

For $d=15/48$ and $e=15/36$ we have
$|H_{\log r}|\le d$ and $|H_{\log r,\log r}|\le e$.
The same four rational parameter boxes give
$$
 \|HP_\lambda\|<9.280\,10^{-21},\quad
 D:=\|D(HP_\lambda)\|<4.002\,10^{-15},\quad
 \|D^2(HP_\lambda)\|<1.414\,10^{-9}.
$$
For each coefficient $c$ of total degree $n$, the respective summands are
$$
 |c|r_0^n,\qquad |c|(n+d)r_0^{n-1},\qquad
 |c|\{n(n-1)+2nd+e+d\}r_0^{n-2}.
$$
These use the actual fixed $r_0$ and the original cutoff, with no shrinking domain.

The original deep slope satisfies $|w'|<3.015$ and $w(0)=0$, so
$|w|\le3.015r_0$. The verifier checks
$(1+B)(1+(3.015r_0)^2)<4$, hence $\|DA_\lambda\|<2$.
The new relative Gram error is therefore at most
$$
 B+(4+D)D<9.242980750\,10^{-12}<9.244\,10^{-12}.
$$
The metric dominates the Cartesian identity. On the original four marked supports $H=0$ and the spatial graph and prescribed marked metric are unchanged. R212 transfers the same bounds to the fixed $g_*$ over the full marked disk.

## Deep geometry and injectivity

Let
$$
 B_\beta=\kappa/8,\qquad
 A_\alpha=\frac{\kappa^2((4/5)^{-2}-(4/5)^2)}6 .
$$
These bound $\max|\beta_j|$ and $|a_x|+|a_y|$ over the whole parameter interval. The complete horizontal derivative perturbation in the deep region is at most
$$
 A_\alpha(3+d)r_0^2+D<8.42\,10^{-12}.
$$
For $Q=\beta_xx^2+\beta_yy^2$,
$\|D^2(HQ)\|\le B_\beta(2+5d+e)$ by the product rule:
$\|D^2Q\|\le2B_\beta$, $\|DQ\|\le2B_\beta r$ and
$\|D^2H\|\le(e+d)/r^2$.
The horizontal Hessian perturbation is at most
$A_\alpha(6+7d+e)r_0$.
Thus the full unmarked deep Hessian is bounded by
$$
 3.015+B_\beta(2+5d+e)
       +A_\alpha(6+7d+e)r_0+1.414\,10^{-9}.
$$
Dividing by the square of the lower horizontal singular-value bound gives an absolute principal-curvature bound below $3.218$. The exact rational calculation obtains a value below $3.217177647$.

The deep and macro horizontal derivative perturbations are uniformly below one on the entire convex material disk. Integration along material line segments proves injectivity of the horizontal map, hence the spatial map is an embedding. Adding the unchanged vertical marking graphs preserves this projection. The coefficients are rational analytic functions of $\lambda$ with nonzero denominators, and all cutoffs and interfaces are fixed; the family consequently depends continuously on $\lambda$ in $C^2$.

## Reproduction and scope

Run the self-contained source
[keep_macro_variable_anisotropy.cjs](../scripts/resume_980f70e5/keep_macro_variable_anisotropy.cjs)
with a current Node.js runtime:

~~~sh
node topics/visible-flex-held-10pct/scripts/resume_980f70e5/keep_macro_variable_anisotropy.cjs --out /tmp/held10-r230.json
~~~

All constants, coefficient recurrences, four rational boxes and strict integer inequalities are in the source. The rational core and every claimed inequality were actually evaluated in the available V8 host before publication. Decimal diagnostics are not used for acceptance. The generated report is not a repository artifact.

This result makes the inner endpoint movable while keeping its entire original disk below the preassigned tolerance. A later cap solve must match its actual two-jet and pay the remaining whole-surface bounds. Additional independent fourth- or sixth-degree controls are not included in this uniform parameter theorem.
