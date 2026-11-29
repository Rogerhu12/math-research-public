# R812. Complete infinitesimal rigidity of the R803 wide-dent torus with its negative-curvature grip fixed

Let $X$ be the initial R803 torus, with tube radius $a=.09$, true centerline arclength $s\bmod P$, normal-circle angle $v\bmod 2\pi$ and pointwise fixed open grip containing $|s|<.248$, $|v-\pi|<.10$.

**Theorem.** Any $U\in C^2(M;\mathbb R^3)$ satisfying $dX\cdot dU+dU\cdot dX=0$ and vanishing on this grip vanishes identically. No reflection, meridian planarity or other symmetry is assumed. The first and second initial time derivatives of any twice-time-differentiable exact fixed-grip path through $X$ must both vanish. The actual R803 left outer witness law has nonzero second initial time derivative and therefore excludes an exact path of that regularity, including paths with free meridians and free midline traces.

The proof starts on the strictly negative Gaussian part of the physical torus. It obtains analyticity along longitudes on the right, crosses two parabolic curves, then propagates one full zero meridian across the actual finite-smoothness dent and its centerline inflections.

## Rotation equations on the complete torus

Use $T_s=-\kappa n$, $n_s=\kappa T$, $u=\cos v$, $N=u n+\sin v\,e_Z$, $E=-\sin v\,n+u e_Z$, $A=1+a\kappa u$. Thus $X_s=A T$ and $X_v=a E$. The actual initial curvature $\kappa$ is exactly one on $|s|<2.9$, because $2.9<\pi-.18$ and the initial centerline there is the unit circle. On its complete period $\kappa(s)$ is piecewise analytic with finitely many pieces, each admitting analytic one-sided extensions through both end cuts. This follows from the trigonometric circle, the polynomial dent on its support and analytic inversion of arclength with strictly positive speed. Extensions from opposite sides need not agree.

The linearized Gram equations give the unique $C^1$ rotation field $\Omega$ with $U_i=\Omega\times X_i$, $i=s,v$. Indeed the derivative pair has zero symmetric tangential part in the orthogonal frame $(T,E,N)$, leaving the three components of the rotation. The compatibility $\Omega_s\times X_v=\Omega_v\times X_s$ gives $\Omega_s\cdot N=\Omega_v\cdot N=0$. Set $r=\Omega\cdot N$ and $q=\Omega\cdot T$. Since $N_v=E$ and $N_s=\kappa u T$ we have $r_v=\Omega\cdot E$, $r_s=\kappa u q$ and $\Omega\cdot n=u r-\sin v\,r_v$. The normal component of that same compatibility gives
$$
 r_s=\kappa u q,\qquad q_s=Lr,\qquad
 Lr=-\kappa(u r-\sin v\,r_v)-\frac{A}{a}(r+r_{vv}).                 \tag{1}
$$
Here $\Omega_v\cdot E=r+r_{vv}$ and $\Omega_s\cdot T=q_s+\kappa\,\Omega\cdot n$. Thus $(q,r,r_v)$ recover the whole rotation. These equations require no division by either $\kappa$ or $u$. The two first derivatives of $r$ above are $C^1$, so $r$ is $C^2$. Along each complete parabolic longitude $v=\pi/2,3\pi/2$, the vertical component $c=\Omega\cdot e_Z$ is constant in $s$. In particular the entire horizontal projected velocity of each parabolic loop is a single planar infinitesimal Euclidean motion, by integrating $(U_s)_{xy}=c\,e_Z\times T$. This statement holds through every centerline inflection.

## Analytic boundary data at a parabolic longitude

In the circular corridor take first the upper parabolic curve and its own constant $c$, subtract the rigid solution $c\sin v$ from $r$, and set $h=(r-c\sin v)/u$. This extends continuously through $u=0$ and has bounded continuous transverse first derivative there by $C^2$ division in that variable. Also $h_s=q$ extends continuously. Put $m=1-u^2$. Substituting (1), now with $\kappa=1$, gives
$$
 Aum h_{uu}+[A(2-3u^2)+a u m]h_u+a h_{ss}+a h=0.                  \tag{2}
$$
For the subtracted field $\Omega\cdot n=h-u\sin v\,h_v$, while $(r-c\sin v)+(r-c\sin v)_{vv}=u h_{vv}-2\sin v\,h_v$.

On the elliptic side put $u=|y|^2$, $y\in\mathbb R^4$, $H(s,y)=h(s,|y|^2)$. The identity $\Delta_yH/4=u h_{uu}+2h_u$ turns (2) into
$$
 \frac{A m}{4}\Delta_y H+\frac{a m-Au}{2}\,y\cdot\nabla_yH+
 aH_{ss}+aH=0.                                                       \tag{3}
$$
This is uniformly elliptic with analytic coefficients across the axis on a sufficiently small cylinder. It holds weakly there: excision of a radius-$\delta$ cylinder gives vanishing lateral flux because $H_\rho=O(\delta)$ and lateral area is $O(\delta^3)$. Passing to divergence form changes only smooth lower order coefficients. Interior analytic elliptic regularity gives real analytic $H$. Restriction to one $y$ axis and evenness give an analytic power series in $u$ on the elliptic side, with analytic coefficients in $s$. In particular the actual trace $h(s,0)$ is real analytic throughout the open circular corridor. This uses the elliptic regularity theorem of Morrey and Nirenberg, *On the analyticity of the solutions of linear elliptic systems of partial differential equations* (1957), [DOI](https://doi.org/10.1002/cpa.3160100204).

If the trace vanishes on a longitudinal subinterval, all its transverse Taylor coefficients there vanish: in (2) the coefficient of $u^{j-1}$ from a new term $h_j(s)u^j$ is $j(j+1)h_j(s)$, and all other contributions depend only on preceding terms. Analyticity gives zero on an open elliptic patch. We next obtain this datum from the inner grip.

## Tangential analyticity in the negative belt

On $\pi/2<v<\pi$ introduce the time
$$
 w(v)=\int_{\pi/2}^v\sqrt{\frac a{-A(\eta)\cos\eta}}\,d\eta,\qquad
 W=w(\pi)<\frac{.3\pi}{\sqrt{.91}}<.989.                           \tag{4}
$$
Use $A\ge.91$ and $\sin x\ge2x/\pi$ on $0\le x\le\pi/2$. The lower parabolic edge has the identical bound towards $\pi$ by symmetry of the initial coefficients. Equation (2) becomes
$$
 h_{ww}-h_{ss}+b(w)h_w-h=0,\qquad b(w)=3/w+O(w)\quad(w\downarrow0). \tag{5}
$$
Indeed $w_u=-\sqrt{a/(-Aum)}$, $w=2\sqrt{a(-u)}(1+O(u))$; substitution of its first two derivatives gives (5). The coefficient $b$ is bounded below on any time interval ending at $v<\pi$. Bounded $h_u$ gives $h_w=O(w)$ at zero.

On any strictly smaller closed interval $I\subset(-2.9,2.9)$ the analytic initial trace satisfies factorial bounds on its derivatives. Let $I_w$ shrink by $w$ at each end. For each solution $z$ of (5) the wave energy
$$
 {\cal E}(w)=\tfrac12\int_{I_w}(z_w^2+z_s^2+z^2)\,ds
$$
satisfies $\mathcal E(w)\le e^{Cw}\mathcal E(0)$. Indeed the two moving boundary fluxes are nonpositive and the remaining derivative is the integral of $-b z_w^2+2z z_w$. Integrate first from positive time and take its initial limit. All coefficients are independent of $s$, so this estimate applies to the $n$th divided forward difference of $h$ for every fixed step keeping the requisite labels inside a slightly larger compact initial interval. The initial velocity of the divided difference vanishes. Its initial position and first spatial derivative are bounded by $C_0 R^{-n-1}(n+1)!$ by integrating the derivatives of the analytic initial trace. Passing to zero difference step gives the same factorial bound in $H^1$ for the weak $n$th $s$ derivative of $h(\cdot,w)$ on compact interior intervals. One-dimensional Sobolev embedding gives analyticity in $s$. In particular, at any fixed $w<W$, $r(\cdot,v)$ is real analytic throughout $|s|<2.9-w$. No initial analytic regularity of the bending field was assumed.

On the grip $\Omega=0$. For every $v$ in $(\pi-.08,\pi-.04)$, the analytic function $r(\cdot,v)$ consequently vanishes on $|s|<2.9-W$. At one such time section both $r$ and $r_w$ vanish on that enlarged interval. On any compact strip $w>0$, $r$ solves a smooth homogeneous hyperbolic equation with characteristic speed one, by the smooth substitution $r=c\sin v+u h$ in (5), since $c\sin v$ solves the original homogeneous equation. Ordinary backward domain of dependence from this section down to any $w=\delta>0$ costs less than $W$ in either $s$ direction. Thus $r=0$ all the way to the upper parabolic line on the fixed interval $|s|<2.9-2W$. Continuity gives the upper $c=0$, and the trace of $h$ there vanishes by the one-sided open zero strip. The Taylor argument following (3) gives an open elliptic zero patch.

Interior elliptic analyticity continues this zero through the connected outer rectangle $|s|<2.9$, $-\pi/2<v<\pi/2$. The upper and lower parabolic constants and both $h$ traces then vanish by continuity (for the lower edge use its own constant). From each edge apply the forward energy of (5) with zero data to cover the full negative half for $|s|<2.9-W$, including the common inner equator by continuity. Now (1) gives $q=0$ where $u\ne0$ and thus at all remaining labels by continuity. The whole rotation vanishes on a two-sided neighborhood of a complete material meridian.

## Extending the full meridian across every centerline inflection and analytic cut

Return to the true $\kappa(s)$. Differentiating (1) in $s$ puts the pair into the square system
$$
 r_{ss}=\kappa' u q+\kappa u q_s,\qquad
 q_{ss}=L_s r+L(\kappa u q),                                        \tag{6}
$$
where $L_s$ differentiates coefficients only. It holds distributionally with the stated $C^1$ regularity of $q$. It has order two, and its principal symbol at the covector $ds$ is the identity matrix. Every $s=\mathrm{constant}$ is therefore noncharacteristic, even when $\kappa=0$, $u=0$, or their zero curves intersect.

On each analytic arclength interval Holmgren uniqueness for a square linear system applies across every such meridian. At a proposed first nonzero meridian the compact $v$ circle gives a finite subcover upgrading the local extensions of zero to a full strip. At an analytic cut extend the next interval's coefficients analytically backwards through the interface. Extend the zero solution from the preceding interval. The values and first $s$ derivatives of $r,q$ vanish at the cut, so (6) holds weakly without any distributional interface source for the extended coefficients. The same noncharacteristic uniqueness gives a whole strip into the next interval. Iterating over the finitely many pieces proves $r=q=0$ on the complete torus. Reconstructing $\Omega$ and integrating $dU=0$, with the given grip, proves the theorem. For the analytic-coefficient uniqueness theorem see L. Hörmander, *Remarks on Holmgren's uniqueness theorem*, [Annales de l'Institut Fourier](https://doi.org/10.5802/aif.1371).

## The second-order witness obstruction and its scope

Let $F(0)=X$ with the grip fixed and the complete metric equal to $g_0$ throughout the path. Suppose the path has two time derivatives at zero with values in $C^2(M)$. The first derivative $F'_0$ is a fixed-grip infinitesimal isometry, hence zero. Differentiating the Gram equation twice, the quadratic first-velocity term is now zero, so $F''_0$ satisfies precisely the same fixed-grip homogeneous linearized system and also vanishes. The actual world $X$ coordinate at the true R803 left outer point $(P/2,0)$ equals its initial value minus $d\sin^2t$, with $d>.4785$ by R803 section 3. Its second derivative is $-2d$, a contradiction. This conclusion applies independently of the chosen global coordinates or ansatz.

More generally all available higher time Taylor coefficients vanish by induction, and a time-analytic exact fixed-grip path through this initial torus is constant on its connected analytic interval. For a regular exact branch with a nonzero leading time coefficient, the initial surface or grip mechanism must change. This excludes directly the smooth exact interpretation of the stated witness law. The theorem supplies neither a quantitative lower bound on attainable approximate Gram error nor a uniform inverse estimate at arbitrary nearby $C^2$ immersions. It leaves open solely continuous-in-time paths and paths flat at the initial time. In particular it does not settle the original topic or convert a finite threshold failure or success into a certified continuum result.
