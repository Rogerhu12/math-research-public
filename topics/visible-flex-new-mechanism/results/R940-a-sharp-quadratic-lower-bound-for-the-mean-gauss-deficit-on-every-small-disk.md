# The mean deficit from the extreme negative Gauss curvature is at least quadratic

**Proved.** Work on a compact subpatch of a conformal $C^{1,1}$ immersion in space with $G=e^{2\lambda}|dz|^2$, $\lambda$ Lipschitz, and $-kI\le S\le kI$ a.e., $k>0$. Uniformly on sufficiently small coordinate disks,
$$
             \dashint_{B_r} (K+k^2)\,dx\,dy \ \ge\ c r^2.               \tag{1}
$$
The constants can be taken from the local upper and lower metric bounds, the Lipschitz bound and $k$. Physical area gives an equivalent bound. Contained comparable coordinate disks give the same order for small intrinsic balls. This estimate needs neither equilibrium nor saturation. The power is sharp even for smooth closed surfaces with reach $1/k$.

For a [doubly saturated selection](./R940-the-selected-thick-peak-can-be-forced-to-have-both-principal-curvatures-extremal-almost-everywhere.md) one has $K+k^2=2k^2{\bf1}_{\{S=\pm kI\}}$. Consequently **every** such disk contains area at least $c' r^4$ of the two spherical values combined. This applies to the same surfaces as the pressure tests, without any new choice of the objective. The set of those values need not contain a spherical open piece by this argument.

## Weak equations at the disk scale

Take $B=GS$ and define
$$
      H=\tfrac12\operatorname{tr}S,\qquad
      q=\tfrac12(B_{11}-B_{22})-i B_{12},\qquad D=k^2+K .
$$
For the two principal curvatures in $[-k,k]$, multiplication of their two distances to the same endpoint shows that
$$
     2k|H|\le D,\qquad 0\le k-e^{-2\lambda}|q|\le D/k .
$$
Indeed $e^{-4\lambda}|q|^2=H^2-K$. With $\partial=(\partial_x-i\partial_y)/2$ and its conjugate $\bar\partial$, the equations are
$$
     \bar\partial q=e^{2\lambda}\partial H,\qquad
     \Delta\lambda=-e^{2\lambda}K.
$$
For the first, the ordinary Codazzi differences are $B_{11,y}-B_{12,x}=2e^{2\lambda}H\lambda_y$ and $B_{22,x}-B_{12,y}=2e^{2\lambda}H\lambda_x$. The equations hold distributionally. In local smooth approximations by convolution the second derivatives converge strongly in every finite $L^p$ and stay bounded. Pass first in Gauss and Codazzi in general coordinates (connection derivatives taken distributionally), then use the conformal connection for the limiting metric. Products of Lipschitz coefficients with differentiated bounded functions are taken by the product rule.

Pull $q,H,\lambda,D,K$ back as functions to the unit disk by $z=z_0+r w$, with no component scaling. The first equation stays the same, while the right side of the second acquires $r^2$. Put $m=\int_{|w|<1}D(w)\,dw$ with plane area understood. In what follows constants do not depend on the disk. We can assume $m$ is smaller than a fixed positive threshold, since otherwise (1) is immediate for $r\le1$.

## Holomorphic replacement with a linear weak error

Fix a smooth cutoff $\chi$ supported in the unit disk and equal to one on the disk of radius $3/4$. Set
$$
      F=\chi e^{2\lambda}H,\quad J=-\partial(\chi e^{2\lambda})H,
      \qquad v=\partial P*F+P*J,\qquad P(w)=1/(\pi w).
$$
Here $P$ is the fundamental solution of $\bar\partial$ (integrate on the complement of a shrinking centered disk). The functions $F,J$ have summed $L^1$ norm at most $Cm$ and are bounded by $C$, so their $L^2$ norms are at most $C\sqrt m$. Thus on the disk of radius $3/4$, $f=q-v$ is holomorphic and
$$
 \|v\|_2^2\le C m,\qquad
 \left|\int v\psi\right|\le C m\|\psi\|_{C^1}
                    \quad(\psi\in C^1_c(B_{3/4})).                     \tag{2}
$$
In detail, $\partial P*$ has Fourier multiplier of modulus one off the origin, and the other kernel can be restricted to the integrable part $|w|\le 2$ for the local $L^2$ estimate. For the second bound move the derivative onto $\psi$ and use that same integrability. Holomorphy follows by mollifying the weak equation and taking the interior limit using the local $L^2$ bound.

In particular $f$ and its first derivatives are uniformly bounded on $B_{2/3}$ by the interior holomorphic estimates. Its modulus on $B_{1/2}$ is bounded below by a fixed positive constant for small $m$. Indeed
$$
          \int_{B_{2/3}} (|f|-k e^{2\lambda})^2\le C m .
$$
A violation of the lower bound would force a fixed-size disk with discrepancy bounded below, using the derivative bound and the fixed positive lower bound on $k e^{2\lambda}$.

## Testing the logarithm

Fix any nonnegative nonzero $\eta\in C^\infty_c(B_{1/2})$. The bounded scalar $a=k e^{2\lambda}$ and $|f|$ are both separated from zero. Uniformly on this smaller disk,
$$
  \log a-\log|f|=\operatorname{Re}(v/f)+O(|v|^2+D).
$$
For example expand $\tfrac12\log(a^2/|f|^2)$ at ratio one, substitute $a^2=|f+v|^2+O(D)$ and use boundedness. No logarithm of the actual Hopf coefficient at its zeros is needed. Test against $\Delta\eta$. The term linear in $v$ costs $O(m)$ by (2) with $\psi=(\Delta\eta)/f$, and the rest costs $O(m)$ as well. Since $\log|f|$ is harmonic there, the rescaled Gauss equation gives
$$
  C m\ \ge\ \left|\int (\Delta\eta)(\log k+2\lambda)\right|
         =2r^2\left|\int\eta e^{2\lambda}(k^2-D)\right|
         \ \ge\ c_0 r^2 .
$$
The last step holds upon decreasing the fixed threshold on $m$. This proves (1). Keeping the weak bound in (2) avoids a loss from estimating a singular integral by an absolute first moment.

## Sharpness

Take the torus of revolution with generating circle of radius $R=1/k$ centered at cylindrical radius $2R$, height zero. A point off the axis with cylindrical coordinates $(s,\theta,z)$ has unique nearest point unless $(s-2R,z)=(0,0)$, by first minimizing in azimuth and then in the generating plane. The exception has distance $R$ and the axis has distance at least $R$. Thus the reach is $R$. At meridian angle $\alpha$ from the outward horizontal radius,
$$
             K+k^2=k^2\,\frac{2(1+\cos\alpha)}{2+\cos\alpha}.
$$
This vanishes quadratically at the inner equator. In smooth regular conformal coordinates the mean there is $O(r^2)$. This example fixes the exponent in the general inequality only. It is not a doubly saturated immersion or a motion.
