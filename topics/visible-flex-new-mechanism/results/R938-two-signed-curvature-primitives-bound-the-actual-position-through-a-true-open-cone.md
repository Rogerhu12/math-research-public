# Two signed curvature integrals bound the physical position across a negative shoulder and an open flat cone

Take the entire marked waist and the continuous meridian $p>0$ of the [frozen-potential position](R938-one-frozen-Codazzi-potential-bounds-the-full-physical-shoulder-Gram-and-recovers-its-six-jets.md). All quantities in the following estimates refer to that single meridian, a single frozen $F$ and its radial position $X$. Write $v=p'$, $m=F_u/p^2$, $n=F_t/p$, and $L=\kappa+H_{uu}+J_0$, where $H_t=F/p^2$, $(J_0)_t=vF_t/p$, and both integrals start at zero on the physical waist. The signed scalar Gauss residual is
$$
 w=Ln-pm^2+p''.
$$
It is well defined even when $p''=0$ or $L=0$. Let $T=X_t$ and choose the orthonormal frame $e,T,N=T\times e$. The known waist data satisfy $X_u(0,u)=p(0)e(0,u)$ and both angular connection equations. The fundamental identity for the frame and position reads
$$
 a_t=-wN,\qquad \Delta_t=a\times T,\qquad
 \Delta=X_u-pe,\qquad a(0,u)=\Delta(0,u)=0 .
$$
The frame equations give $e_t=mN$ and $N_t=-me-nT$. Assume $p$ is $C^2$ and $F$ is $C^1$ in $t$ with continuous angular derivatives through those used in the frame equations. The piecewise cubic Hermite positions in this application meet these hypotheses. All the following integrations can be performed separately on the native intervals and added. The common $F,F_t,p,p',p''$ traces give the same endpoint terms from both sides.

## An estimate that retains radial cancellation

Fix one physical angle and set $I(t)=\int_0^t w(s)\,ds$, $J(t)=\int_0^t I(s)\,ds$. Direct integration by parts yields
$$
 a(t)=-I(t)N(t)+\int_0^t I(s)N_t(s)\,ds .
$$
The orientation gives $N\times T=e$. A second integration by parts gives the identity
$$
 \Delta(t)=-J(t)e(t)+\int_0^t J(s)m(s)N(s)\,ds
  +\int_0^t\left(\int_0^\tau I(s)N_t(s)\,ds\right)\times T(\tau)\,d\tau.
$$
In particular, with $c=(m^2+n^2)^{1/2}$, let
$$
 R(t)=\int_0^t(t-s)|I(s)|c(s)\,ds .
$$
Each of the following three functions bounds $|\Delta(t,u)|$ at that same angle:
$$
 \int_0^t(t-s)|w(s)|\,ds,\quad
 \int_0^t |I(s)|\,ds+R(t),\quad
 |J(t)|+\int_0^t|J(s)m(s)|\,ds+R(t).
$$
The first follows directly from the two differential identities. The second uses the formula for $a$, and the third uses the formula for $\Delta$. Taking the pointwise minimum preserves an upper bound. If $d$ bounds this minimum divided by $p(t)$ for every $t,u$, then the operator norm of the error of the physical first fundamental form relative to $dt^2+p^2du^2$ is at most $2d+d^2$. Indeed the two normalized columns of $dX$ are $(T,e+\Delta/p)$, an orthonormal pair plus an operator of norm at most $d$. If $d<1$ these columns have smallest singular value at least $1-d$. The bounds apply to the whole strip; embedding and its normal injectivity radius require geometric evidence beyond the Gram estimate.

To implement the cancellations with outward intervals, let a radial cell have duration $h$, enclosed residual $W$ and incoming intervals $I_0,J_0$. During that cell use
$$
 I\in I_0+[0,h]W,\qquad
 J\in J_0+[0,h]I_0+[0,h^2/2]W .
$$
At its right endpoint update $I_1=I_0+hW$, $J_1=J_0+hI_0+(h^2/2)W$ as interval inclusions. For example the exact second endpoint remainder equals $\int_0^h(h-s)w(s)\,ds$, so the factor $h^2/2$ is valid without any assumed correlation of $w(s)$ with $s$. Apply the same positive-kernel update to $R$, using the upper bound for $|I|c$. Accumulate the minimum of the three upper bounds on each closed cell and take a maximum over the resulting cover. No sign is assigned from a sampled residual. Bounds for $w$ come from the nontruncated waist and the continuous polynomial $F$ on the same space-time cell.

## Matching the actual meridian at the saved circle

Write $T_0$ for the archived material time scale, $A=91T_0/100$, $d_0=1/128$, $B=A+d_0$. Use the original meridian through $A$. On $A<t<B$ prescribe
$$
 p''(A+d_0 r)=p''(A)(1-10r^3+15r^4-6r^5)^2,\quad 0\le r\le1,
$$
and match $p(A),p'(A)$ by actual integration. On the next $1/64$ of radial arclength set $p(t)=p(B)+(t-B)p'(B)$. The two true joins are $C^2$. A jump of $p'''$ is permitted at $A$. The meridian after $A$ is a new fixed design for both spatial refinements.

For the exact velocity on this transition, write $\varphi_A$ for the old cumulative profile angle at $91/100$ and $s_0$ for its physical meridian derivative there. The angle gate is one and its derivative vanishes there. Thus $p'(A)=(21/100)\sin\varphi_A$, $p''(A)=(21/100)s_0\cos\varphi_A$. The integrated degree-ten polynomial for $p'$ has nonnegative derivative on $[0,1]$. The polynomial for $p''$ decreases there. Rational endpoint evaluations, followed by outward sine and cosine enclosures, bound both on each cell. The partition includes both true material join times and all dyadic Hermite knots, even when their real values differ slightly. The two preceding curvature integrals, $H$ and $J_0$ start at the original waist. Copying the earlier state as a numerical seed does not zero any earlier residual.

The proof gives an a posteriori sufficient Gram bound for the chosen position, which must be evaluated from its actual stored coefficients. It does not conclude that either selected continuation has small curvature error, or that its entire boundary extends to a closed cap.
