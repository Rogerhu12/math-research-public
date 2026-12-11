# R1694. Two clamped rings prevent a twenty-percent stroke at finite metric accuracy

**Theorem.** Normalize by the actual full initial diameter $D_0=1$. Suppose a material annulus in the initial surface is a graph of revolution in arclength coordinates
$$
 X(s,u)=r(s)e(u)+z(s)h,\quad e(u)=(\cos u,\sin u,0),\quad
 h=(0,0,1),\quad 0\le s\le S .
$$
Here $p=r_s$ is nondecreasing, $q=z_s=\sqrt{1-p^2}$, $r\ge 1/10$ and the full angular circle has period $2\pi$. The profile can have flat pieces, horizontal tangencies or arbitrary curvature variation subject to the stated conditions. Translation and one common orthogonal change of coordinates are harmless.

Let $F$ be **any** $C^1$ map on this annulus agreeing with the material positions of $X$ on both boundary circles and satisfying only
$$
            |F_s|^2\le1+\epsilon,\qquad
            |F_u|^2\le(1+\epsilon)r^2,\qquad
            \epsilon\le 2.1\cdot10^{-6}.                              \tag{1}
$$
Then $\sup |F-X|<.198$. No control on the mixed row, lower metric bounds, immersion hypothesis on $F$ or final normal tube is needed. In particular (1) follows if each of the two directional squared lengths, both initially and at the time of interest, is within one part per million of the corresponding common value in relative error, since $(1+10^{-6})/(1-10^{-6})<1+2.1\cdot10^{-6}$.

For example, take the inside arc of the thick convex-profile reference torus of [R1688](R1688-a-support-plane-and-a-sharp-height-defect-on-both-parts-of-a-closed-torus.md), between the extreme heights. At its minimum radius the angular principal curvature has magnitude $1/r_{\min}$, so the initial reach gives the required radius bound. On this annulus arbitrary changes of all physical coordinates satisfying (1) fail to provide the stroke if the outside is rigid. More generally, if all the moving parts are such annuli with a single common rigid registration on the remaining surface, the same estimate applies to the full $E(3)$ material test. The argument is pointwise in time. It requires the registered traces and does not impose them on unrelated closed designs.

## Available meridian length

Write $H=z(S)-z(0)$, $x=r(0)+r(S)$. The two opposite points of each parallel give $r\le1/2$. Opposite endpoint azimuths give $H^2+x^2\le1$. Since the total variation of the convex radius is $x-2\min r$, including a monotone profile, we have
$$
  S\le H+x-.2\le\sqrt2-.2<1.215,\qquad
  S+x\le\sqrt5-.2<2.037.                                             \tag{2}
$$

## A weighted derivative bound for the actual vector map

Use $\langle\cdot\rangle$ for normalized angular integration and $\|\cdot\|$ for its vector $L^2$ norm. Take
$$
 \eta=.002,\quad c=\sqrt{1-\eta^2},\quad
 b=\max(-c,\min(c,p)),\quad d=\sqrt{1-b^2},\quad
 w=b/d,\qquad V=b e+d h.
$$
Thus $d\ge\eta$, $w$ is nondecreasing and $V$ has pointwise length one. Set $a=\langle e\cdot F\rangle$ and $Z=\langle h\cdot F\rangle$. Integration by parts in $u$ yields
$$
             a=\langle e_u\cdot F_u\rangle\le(1+\epsilon/2)r.
$$
With $a=r$ at the endpoints, integration by parts in $s$ gives
$$
\begin{split}
 E&=\int_0^S\|F_s-V\|^2\,ds/d\\
  &\le\epsilon\int_0^S ds/d+
       2\int_0^S\left(\frac{1-bp}{d}-q\right)ds+
       2\int_0^S(a-r)\,dw .                                           \tag{3}
\end{split}
$$
Indeed the cross term uses $w a_s+Z_s$, with $\int Z_s=H$. These formulas also hold using Stieltjes integration for a continuous monotone $p$.

The middle integrand is zero off the clipped sets. For $c\le |p|\le1$ the function $(1-c|p|)/\eta-\sqrt{1-p^2}$ is nondecreasing in $|p|$, so the integrand is at most $\eta/(1+c)$. Moreover
$$
     \int_0^S r\,dw=[rw]_0^S-\int_0^S wp\,ds\le x/\eta.
$$
Consequently
$$
    E\le\frac{\epsilon(S+x)}{\eta}+\frac{2S\eta}{1+c}<.00458,\qquad
    J=\int_0^S d\,ds\le H+\eta S<1.003 .                                \tag{4}
$$
All inequalities in (4) follow from (2), $c>.999997$ and $H\le1$.

## The full angular mean square at each latitude

Put $\tau(s)=J^{-1}\int_0^s d\,d\sigma$, with $d$ evaluated at $\sigma$ in this integral. Using both endpoint registrations,
$$
 F(s,\cdot)-X(s,\cdot)=
    \int_0^S (\mathbf 1_{\sigma\le s}-\tau(s))(F_\sigma-X_\sigma)\,d\sigma .
$$
Insert $V$ in the difference. Weighted Cauchy-Schwarz on $F_\sigma-V$ gives
$\sqrt{E J\tau(1-\tau)}$. The remaining term has norm at most $S\sqrt{2(1-c)}$ because the largest angular distance between $(p,q)$ and $(b,d)$ occurs at $|p|=1$. Thus at **every** latitude
$$
           \|F-X\|\le\sqrt{E J}/2+S\sqrt{2(1-c)}<.0365 .                 \tag{5}
$$
For the last term use $\sqrt{2(1-c)}=\eta\sqrt{2/(1+c)}$. This argument accounts for the difference between the clipped test direction and the actual initial meridian tangent all the way to the two ends.

## From the angular mean to the largest material error

If the displacement reaches $D=.198$ at angle $u_0$ on one ring, let $v$ be a unit vector in the direction of displacement there, and set $f(t)=v\cdot(F-X)(s,u_0+t)$. The exact first harmonic of $X$ cancels its linear drift in the two opposite angular increments. For $0\le t\le D/.6=.33$,
$$
 \frac{f(t)+f(-t)}2
   \ge D-r\sqrt{1+\epsilon}\,t-r(1-\cos t)
   \ge D-.6t .
$$
Indeed $r\le.5$, $\sqrt{1+\epsilon}\le1+\epsilon/2$, and $1-\cos t\le t^2/2$. Pair the two arcs in the integral, square their nonnegative average and obtain
$$
       \|F-X\|^2\ \ge\ \frac1\pi\int_0^{D/.6}(D-.6t)^2dt
                    =\frac{D^3}{1.8\pi}>.0365^2
$$
using $\pi<22/7$. This contradicts (5). The same argument applies if the original displacement exceeds $D$.

A useful feature of (3) is that one can explicitly charge a loss of mean axial separation by twice that loss on its right, and put the radial boundary mismatch into the integration by parts term. The use of both fixed boundary maps in (5) must then also be adjusted. The present numerical exclusion assumes both maps coincide with their initial registrations after one common ambient isometry.
