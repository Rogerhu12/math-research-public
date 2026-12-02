# R228. A nonaxisymmetric core crossing all thirteen former transition cells

**Proved.** Keep the one fixed marked metric $g_*$ of R212, the genuine flat cuff, all 1,152 original deep stages and 59 logarithmic windows, and the analytic-end disk of R225. A new nonaxisymmetric core crosses the thirteen former R209 transition cells and joins the existing cap across the following six original macro cells. Its complete relative metric bounds are

| Fixed physical region | New relative metric bound |
| --- | ---: |
| Genuine cuff through the original first macro endpoint $r_0$ | $4.994960137583959\,10^{-12}$ |
| $r_0\le r\le r_{13}$ | $3.1563246458580835\,10^{-17}$ |
| Genuine cuff through $r_{19}$, including all six joining cells | $7.885056598796038\,10^{-11}$ |

The former R225 disk has a true point in the thirteen-cell region whose metric error is at least $1.9785300965159299\,10^{-10}$. Thus the new supremum on the same complete inner region is strictly smaller. The exterior is unchanged, so the entire cap and its exact outgoing cone retain the R225 bound $1.4362569530197869\,10^{-8}$. This is a genuine inner spatial improvement on the same prescribed metric. The outer cap still controls the whole-disk bound; connection to the remaining inner shoulder is not asserted here.

## Fixed data and the new map

Use the original cap radius $R$, the original physical meridian slope $w$, its leading macro coefficient $\kappa$, and the actual cuff radius $r_f$ in R220. The indices $r_0,r_{13},r_{16},r_{19}$ refer to the original macro grid of the R225 cap, without moving, omitting, or rescaling any original window.

Write
$$
 u=r\cos\theta,\quad v=r\sin\theta,\qquad
 H(r)=S_5\!\left(\frac{\log(r/r_f)}6\right),
 \qquad S_5(t)=10t^3-15t^4+6t^5,
$$
where $S_5$ is clipped to zero before zero and to one after one. Set
$$
 \lambda_x=\frac{841}{1000},\qquad \lambda_y=\lambda_x^{-1},\qquad
 \beta_j=\frac{\kappa(1-\lambda_j)}2,\qquad
 a_j=\frac{\kappa^2(1-\lambda_j^2)}6 .
$$
The inner map, up to $r_{13}$, is
$$
 A(r,\theta)=
 \left(
 u+H(r)a_xu^3,\
 v+H(r)a_yv^3,\
 p+d+\int_r^{r_0}w(q)\,dq+
 H(r)(\beta_xu^2+\beta_yv^2)
 \right).
$$
Here $p$ is the original polar height convention. The constant $d$ is fixed once: at the original node $r_{16}$, the angular mean of $A_z$ equals the binary zero Fourier coefficient of the actual R225 cap $B_z$. The integral of the original macro polynomial is evaluated exactly as a rational integral. The resulting enclosure is
$$
 -4.733411442563729\,10^{-13}
 \le d\le
 -4.733411442563728\,10^{-13}.
$$
No spatial jet is held at the old first fourteen nodes. The whole genuine flat cuff is retained: $H$ and its first two derivatives vanish at its inner endpoint. A constant polar height shift does not change the marked metric. The same original marking graph is installed on that true flat cuff.

On the six original cells from $r_{13}$ through $r_{19}$ define
$$
 X=A+
 S_5\!\left(\frac{r-r_{13}}{r_{19}-r_{13}}\right)(B-A),
$$
using the same displayed expression for $A$ continued through the six cells. For $r\ge r_{19}$ set $X=B$. The cutoff has zero first and second derivatives at both endpoints. The radial, angular and mixed derivatives through order two therefore agree at both seams. The original deep pieces retain their original $C^2$ interfaces. This gives one $C^2$ cap, and its unchanged exterior still has the exact common analytic two-jet and outgoing cone of R224–R225.

For $r_f<r\le r_{13}$ the height has a nonzero angular second mode, since $\lambda_x\ne\lambda_y$. This construction actually removes the extra rotational-open-core constraint considered in R227.

## Cancellation on all thirteen macro cells

On these cells $H=1$. The unmodified rotational map has horizontal part $(u,v)$ and slope $-\omega(u,v)$, where $\omega=w/r$. The leading modified height derivatives have coefficients $-\kappa+2\beta_x$ and $-\kappa+2\beta_y$. The exact identities
$$
 (-\kappa+2\beta_x)(-\kappa+2\beta_y)=\kappa^2,\qquad
 6a_j+(-\kappa+2\beta_j)^2=\kappa^2
$$
cancel all quadratic terms of the three Cartesian Gram errors, including the mixed term. The remaining relative spectral norm is bounded by
$$
 4\max_j|\beta_j|\,|\omega-\kappa|\,r^2
       +9\max_j|a_j|^2r^4.
$$
The original first macro atom, before its first added window, satisfies
$$
 |\omega-\kappa|
 \le \kappa\left[
       \frac23\left(\frac rR\right)^2+
       \frac15\left(\frac rR\right)^4
       \right].
$$
Outward evaluation over the complete fixed interval $[r_0,r_{13}]$ gives $3.1563246458580835\,10^{-17}$. This estimate covers the whole angular circle and every radial point, including the former thirteen joins.

## The genuine deep domain

The R220 proof covers the original physical meridian and every true deep/logarithmic piece using the same clipped logarithmic $H$. Its estimates are sums of nonnegative monomials of degree at most two in the absolute amplitudes
$$
 a_{\max}=\max(|a_x|,|a_y|),\qquad
 \beta_{\max}=\max(|\beta_x|,|\beta_y|).
$$
Let $a_{\max}^{\rm old},\beta_{\max}^{\rm old}$ be their values in the original R220 seed. Replace the old coefficients by the displayed new ones and multiply each old amplitude-dependent bound by at most
$$
 m^2,\qquad
 m=\max\left(1,\frac{a_{\max}}{a_{\max}^{\rm old}},
                  \frac{\beta_{\max}}{\beta_{\max}^{\rm old}}\right).
$$
The amplitude-independent rotational terms are retained. Applying the actual seed bounds, including derivatives of $H$ and the original 1,152 stages and 59 log windows, gives
$4.994960137583959\,10^{-12}$ over the whole cuff-to-$r_0$ region. This is a coefficient comparison on the original proof, not a substitution of the macro formula for the deep meridian.

The four original marked supports remain inside the true cuff. There the spatial change is a common translation of the unmarked flat disk and the same fixed marking graph. The R212 identity therefore transfers these unmarked relative errors to the same fixed $g_*$ for every member of the marked phase family.

## All six joining cells

On each of the six cells expand the Cartesian Fourier functions and the original macro meridian in their exact radial power bases. Remove the common constant height before evaluating the differences. Form the three **signed** Gram numerators
$$
 E_0=|X_r|^2-(1+w^2),\quad
 F_0=X_r\cdot X_\theta,\quad
 G_0=|X_\theta|^2-r^2.
$$
The subtraction is performed at coefficient level, before taking absolute values. Convert the resulting radial coefficients to Bernstein form with outward rounding and bisect three times. For each resulting interval, sum the absolute complex Fourier coefficient hulls to obtain $A_0,B_0,C_0$ for $E_0,F_0,G_0$ respectively.

Since $1+w^2\ge1$, the relative metric operator norm is bounded by
$$
 \max\left(
       A_0+\frac{B_0}{r_{\min}},
       \frac{B_0}{r_{\min}}+\frac{C_0}{r_{\min}^2}
      \right).
$$
All six cells are below the first original added macro window; the original baseline polynomial is nevertheless kept in the signed Gram subtraction. The maximum over the full cover is $7.885056598796038\,10^{-11}$. The displayed deep and thirteen-cell bounds are smaller, giving the claimed whole inner-domain bound.

## Strict comparison with the previous actual cap

The old comparison evaluates the actual R225 cap, including the R220 anisotropic seed and the actual R209 scalar quintic splice. At the same fixed material point
$$
 r=\frac{3513}{10^8},\qquad\theta=0,
$$
the outward interval for the relative metric error is
$$
 [1.9785300965159299,\ 1.9785300965159304]\,10^{-10}.
$$
It is wholly above the new complete cuff-to-$r_{19}$ bound. The strict comparison uses a true point of the preceding field and the full domain of the new one; it does not compare training samples or validation grids.

## Geometry and unchanged exterior

On the changed region the unmarked geometric bounds are
$$
 \|S\|\le3.1672552031479055,\qquad
 X\cdot\nu\ge1.2312482752820921,\qquad
 |X|\le1.231248392013443 .
$$
In the deep region use the original slope/derivative bounds with the differentiated polynomial perturbation. On the macro cells use the three physical polar Hessian components after subtracting the Euclidean polar-plane connection terms. The norm of the horizontal gradient perturbation is less than one, so the horizontal Jacobian is positive. The radial degree argument of R224, together with the unchanged R225 exterior, gives the embedded disk through the original cone endpoint. The same fixed marked-graph construction applies on the true cuff. This local result does not supply the still missing inner-shoulder connection.

## Reproduction and source identities

The calculation uses the actual R225 cap (SHA prefix c88), its continuous certificate (93fb2e80), the fixed field (7e6ea4c0), the original macro geometry (80c24803), the R220 seed
64a7963fc865c61be43706f10785778fa9cc943f3be0e9ae2d1c10de0ea5efb1,
and the R209 core definition (7d1dd456). Those inputs are the ones already bound by R220 and R225; no new fitted parameter table is introduced. The new choice is $\lambda=841/1000$ and the three original indices 13, 16, 19.

The complete proof and actual calculation were finished before the execution host became unavailable at 19:18 UTC on 2026-12-02. The two source files remain in the persistent working tree and will be synchronized byte for byte when the host is readable:

- open_core_fit.py — SHA-256 97356b7844ec50c44d139fba865aba87cba24ec0910d157b6981847e9f3bf372.
- old_join_point.py — SHA-256 449d35e96819b740f3cdf5eb272aba90d96831a6a7d2ac8f85edd89a09164fb2.

The first uses the cap, certificate, field, geometry, seed and core above, with its fixed default lambda and indices. The second uses the same cap/field/geometry/seed/core and the arguments --radius .00003513 --angle-pi 0. Their actual generated reports have SHA-256
0da35c0c4ff6a8911d79a99277a342298099edbad502102e0e2829754170fd4e
and
aafd4526e7a26e32fc399b0414fdb3ce46037dd031e9dafdbea6eca191203218,
respectively. Generated reports and arrays are not stored in git. Source synchronization is outstanding at the time of this interface publication; it is not represented as completed.
