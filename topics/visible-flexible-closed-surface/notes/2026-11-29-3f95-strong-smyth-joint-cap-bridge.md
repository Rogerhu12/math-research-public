# A shared movable two-jet for the R350/Smyth closed boundary-value problem

The original closed experiment held the cap's entire spatial two-jet fixed. This experiment varies the cap and its joining annulus together. The parent is the literal 17/16 XYZ field `90b0881c68edaef37f174e71dbfb178bd86bc6595e3318534729863781c1763e` on the scalar bridge target `38b7991578b8027019ae545e57441936c6a437fa9a7b5a6f9190256df6b0ebac`. Throughout the joint problem, the metric on the disk is exactly \(R^2e^{2\lambda(t)}(dt^2+t^2du^2)\), the metric on the bridge is the same original scalar target, and the sleeve remains the registered R350 prefix at knot 162. Size, phase and the cap parameters are fixed.

## Regular disk fields and the common seam

Use cylindrical Fourier channels given in fixed Cartesian coordinates by
\[
 \delta(X+iY)=e^{ilu}\,\frac{t^n}{1+a^2t^2}, \quad l=1\pm3m,\quad n=|l|+2j,\qquad
 \delta Z=\cos(3mu)\,\frac{t^{3m+2j}}{1+a^2t^2},\qquad a=|\eta|/2.
\]
Use one horizontal \(l=1\) channel at \(m=0\). The vertical mean channel starts at power 2 to keep the physical pole fixed. Each is the restriction of an analytic Cartesian function on the closed material disk since \(e^{ilu}t^{|l|}\) is a power of \(z\) or \(\bar z\). All are equivariant under the required \(D_3\) action. The cap is the exact real analytic CMC immersion plus the selected finite sum of these fields.

At \(t=1\) let \(J_0,J_1,J_2\) be the field's position and its first two derivatives with respect to *outward* physical meridional arclength. With \(b=Re^{\lambda(1)}\), the last two are \(\delta X_t/b\) and \((\delta X_{tt}-\lambda'(1)\delta X_t)/b^2\). The same cap coefficient multiplies its bridge extension \(\sum_{i=0}^2H_{3+i}(w)(-L d)^iJ_i\), where \(H\) are cardinal quintic Hermite functions and \(w=(t_{\rm br}-1+d)/d\). Set it equal to zero below this last width \(d=\min(1,\max(.16,1/(.1\max(1,3m))))\). Every shared variation agrees in its full physical two-jet and vanishes in that two-jet at the R350 end. The exact baseline uses the original separate Hermite repair for the analytical CMC rim. Its interval consumer can be run directly against the original numerical rim SHA `20c6abdcf8fdd2f01c68d24394bdfe4af2e03e75438372a0c096fabda6590f87`.

On both parts all three spatial components enter one objective. On the disk the code evaluates derivatives in the inward meridional and positive angular orthonormal frame of its fixed metric. The second derivatives are the covariant Hessian in the same fixed frame. Its normal projection gives the physical second fundamental form, since its difference from raw second derivatives is tangential to the current immersion. The terms with \(1/t^2\) are combined analytically. For one scalar \(A=t^n/(1+a^2t^2)\) times an ambient Cartesian spin \(e^{ilu}\), the dangerous combination \(A'/t-l^2 A/t^2\) has leading coefficient \(n-l^2\); the possible \(t^{-1}\) term cancels identically when \(n=1\). The analogous mixed combination \(A/t^2-A'/t\) has coefficient \(1-n\). This gives a regular pole observer, including the actual pole in each grid.

## Why the disk variables include a bending direction

For the comparison sphere of radius \(S=R/|\eta|\) put \(\sigma=-\log(1+a^2t^2)\), \(\sin\theta=|\eta|t/(1+a^2t^2)\), \(\cos\theta=(1-a^2t^2)/(1+a^2t^2)\). In its conformal material disk the real vector field corresponding to \(h(z)=z^{k+1}\), with \(k=3m\), satisfies \(\mathcal L_hg=2\psi g\), where \(\psi=t^k(k+\cos\theta)\cos ku\). Moving by \(dX(h)-S\psi N\) therefore gives zero first variation of the sphere metric. Its ambient cylindrical components reduce to
\[
  S t^k\bigl(-k\sin\theta\cos ku,\ \sin\theta\sin ku,\ -(1+k\cos\theta)\cos ku\bigr).
\]
Exactly four of the displayed \(j=0,1\) disk spin coefficients represent this field. The code uses it as an explicit replacement column in the linear solve to avoid losing the cancellation through naive diagonal damping. For the actual Smyth disk, the full spatial metric and curvature are evaluated after every change. No infinitesimal equality for the sphere is used as an equality for the Smyth disk.

Run `python -u scripts/3f95_strong_smyth_joint_search.py WORK`. It reconstitutes the source and checks the previous actual seed, target and two mouth identities before solving. With these same literal files present, pass `--reuse`. The nested free spaces use (bridge radial, bridge angular, cap radial, cap angular) values (7,7,2,6), (10,9,3,9), (13,12,4,12), (16,15,5,15). Each is a new position solve on the previously frozen global metric. Every state is observed on the same 363-by-355 bridge grid and a separate complete-circle disk grid. Publication of a solver alone is not a numerical result. Any finite accepted deformed cap needs its own continuous Gram and shape control before a full closed statement.
