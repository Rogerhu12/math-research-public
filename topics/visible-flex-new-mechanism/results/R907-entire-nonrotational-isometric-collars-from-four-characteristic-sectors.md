# R907. An entire nonrotational isometric collar from four characteristic sectors

## 1. Two exact marked inputs and the radii attained

Retain the hard Enneper disk of conformal radius $T=3/4$ and the marked stationary closure of R901. There are two separate constructions.

* On the original R889 material of R901, the isometry below extends the disk across a **complete circle** to arclength $s=1001/200000=.005005$ beyond its hard edge. This crosses the positive-length transition that starts at $s=1/200$. On the open interval after $1/200$ this metric already differs from the Enneper continuation.
* A specified new material has a complete isometric collar through $s=3/25=.12$, including the full true conformal circle $\rho=.82$. It uses the same original speed, every original outer design coordinate, the same Enneper hard disk and the same R901 stationary surface. In $0\le s\le.12$ replace the original protection coefficient $c_0=2/5$ by $c_*=2^{-18}$. In the entire original coordinate let $s$ denote the arclength of the zero-design reference speed. Write $D_0$ for the full R889 target with its actual design. The new target is
\[
 D_* =D_0+(c_0-c_*)J(s)\,[1-S_5((s-.12)/.23)]
 \quad (s<.35),\qquad D_*=D_0\quad(s\ge.35).
\]
Here $S_5$ is the clipped quintic and $J''=S_5((s-.005)/.005)$, $J(0)=J'(0)=0$. All constants in this change are the indicated exact rationals. The true R889 speed is preserved. Its speed and radius design multipliers are identically inactive through $s=.35$, so this $s$ is genuine physical meridian arclength on all the changed material. The nonnegative correction retains positivity of $D$, vanishes with its first two derivatives at the right-hand join, and vanishes on the original open collar of the hard disk. The complete exterior, the two hard ends and every individual original design beyond $.35$ are available under the new material identity. Through $.12$ one has $D=D_E-c_*J$, $D_{ss}>.679$. In particular the negative-curvature band used in the R889 two-arc budget still has its entire physical length $.12$. No R889 matrix involving the changed radius is an unchanged material matrix on this input.

In either case determine the true radius from $\rho_s=\rho/D$, $\rho(0)=T$, and write $g=e^{2u}|d\zeta|^2$, $e^u=D/\rho$. The auxiliary Enneper radius $r$ of R899 solves $r+r^3/3=T+T^3/3+s$ and $D_E=r(1+r^2)$. The exact curvature factor is $k=e^{2u}\sqrt{D_{ss}/D}$ on the changed interval and $k=2$ on the hard disk. The endpoint radii $R_o=\rho(.005005)$ for the first input and $R_*=\rho(.12)$ for the second satisfy $T<R_o<.754$ and $.82<R_*<.828$. In fact $1\le\rho/r<e^{.00026}$ as in R899, $r(.12)<.827$, and $s_E(.82)<.12$. The same inequalities, or directly $r-T\le s/(1+T^2)$, yield the short upper bound. In both disks $e^u<1.685$ and $0\le u_\rho<1.12$. The functions $u,k$ have the material regularity used in R903 through these endpoints; for the new material the left limits at $.12$ suffice.

The uniform smallness needed here is a derivative bound on each of these two actual disks. The exact identity is
\[
 2DD_{ss}(\log k)_s
 =-c\{J D_E'''+D S'+(3D_E'-4)S+3J'D''\}.
\]
The comparison in R899 shows the right side is nonpositive. For the short original collar $\xi=(s-.005)/.005$ is at most $.001$ wherever $S$ is nonzero, $S\le10^{-8}$ and $0\le S'\le.006$. For the longer new collar use $S\le1$, $S'\le375$ and the small actual $c_*$. In both ranges $1.16<D<1.4$, $.679<D''<1$, $|D_E'''|<2$, $0<3D_E'-4<2$, $J'\le.12S$, $J\le(.12)^2S/2$. Since $s_\rho=e^u$, substitution yields
\[
 k_\rho\le0,\qquad |\nabla\log k|<.004 .
\]
For the first numerator bound before multiplication by $c e^u$, one can take $1.4(.006)+2.375\cdot10^{-8}$. For the second it is below $528$. The common denominator exceeds $2(1.16)(.679)$. The hard disk contributes zero. These estimates refer to full intervals, including both ends of the relevant quintic pieces.

## 2. A characteristic initial-value problem through the missing diagonal angles

Use the sector $|x|\le y$ of the conformal plane, with its vertex at the disk center. With $P,Q,H=P+Q$ and the two sources $f,g$ defined by R903 (1), their sum has the exact factorization $f+g=H\mathcal J$; in this section only we denote its quotient by $\mathcal J$ so as to distinguish it from the material primitive $J(s)$:
\[
 \mathcal J=-u_y(1-PQ)+\frac{2k_y+k_x(Q-P)}{2k}.
\]
Introduce two increasing characteristic labels $a,b$. The right edge is $(x,y)=(a,a)$ at $b=0$ and the left edge is $(-b,b)$ at $a=0$. The following semilinear system avoids taking a derivative of either unknown second form:
\[
 \begin{array}{lll}
 (x_a,y_a)=(QA,A),&P_a=fA,&B_a=-\mathcal J AB,\\
 Q_b=gB,&A_b=-\mathcal J AB.&
 \end{array} \tag{1}
\]
Give $x(0,b)=-b$, $y(0,b)=b$, $P(0,b)=1$, $B(0,b)=1$ and $Q(a,0)=1$, $A(a,0)=1$. Integrating the first line from $a=0$ and the second from $b=0$ gives a rectangular Volterra initial-value problem. On bounded sets with $k>0$ its right side is locally Lipschitz. Successive substitution on a sufficiently small rectangle is a contraction in the supremum norm. Integrating on successive rectangles with the already determined incoming traces gives the same solution on their overlaps by uniqueness. If needed to construct whole horizontal slices, continue $u(\rho)$ and $\log k(\rho)$ beyond the chosen $R$ by their endpoint tangent lines. These auxiliary functions are $C^{1,1}$, keep their radial derivative bounds and signs, and coincide with the physical functions throughout the disk at issue. No Gauss relation for this auxiliary extension beyond $R$ is required.

The remaining coordinate equations are identities, $y_b=B$ and $x_b=-PB$. Differentiate the $a$-integrals in $b$, using $Q_b$ and $A_b$ from (1). The initial values agree and $(QA)_b=(g-Q\mathcal J)AB=(-f+P\mathcal J)AB=(-PB)_a$. The same calculation with first difference quotients applies at the $C^{1,1}$ joins of the auxiliary radial coefficients. Both $A$ and $B$ are positive since their transport equations have the respective unknowns as factors. On $b=0$ the equations with $Q=1$ have the solution $x=y=a$, $P=1$: here $k_y-k_x=0$ and $1-PQ=0$. On $a=0$ one obtains $Q=1$ by $k_y+k_x=0$. These facts follow from one-dimensional uniqueness. The two specified material rays are therefore actual characteristics. On both the entire Cartesian second form defined by R903 (2) is $(L,M,N)=(k,0,-k)$.

Here are uniform continuation bounds in the entire sector up to $y=.83$. On a provisional domain with $P,Q>1/2$ one has $x\le x(a,0)=a$ from $x_b<0$, and $x\ge x(0,b)=-b$ from $x_a>0$. Positivity of $A,B$ gives $y\ge\max(a,b)$. In particular $|x|\le y$. The signs $u_x+u_y\ge0$, $u_x-u_y\le0$, $k_y-k_x\le0$, $k_y+k_x\le0$ follow. As in R903, the upper faces $P=1$ and $Q=1$ have inward pointing sources whenever the other unknown is at most one and still positive. Equivalently, along the two actual characteristic labels, the positive excesses above one are bounded by a constant times the integral of their supremum at earlier $y$. Thus $P,Q\le1$.

If $m(y)$ bounds the two deficits $1-P,1-Q$ through that time, then $|1-PQ|\le2m$. On both families the source absolute value per unit $y$ is at most $3.2 m+\sqrt2(.004)$, since $|\nabla u|<1.12$ and $H/2\le1$. Integration gives
\[
 m(y)\le {\sqrt2(.004)\over3.2}(e^{3.2 y}-1)<.024\qquad(0\le y\le.83).
\]
For example $e^{2.656}<14.3$ gives the strict last bound. This closes the provisional lower condition with $P,Q>.976$. Each earlier point of a characteristic path lies at an earlier $y$. This justifies the integral comparison both near the original vertex and on a continued domain.

On the compact range just obtained $|\mathcal J|$ is bounded, say by $2$. Along the curves of constant $a$ or $b$, respectively,
\[
 e^{-2y}\le A,B\le e^{2y}
\]
follows from $\partial_b\log A=-\mathcal J y_b$ and $\partial_a\log B=-\mathcal J y_a$. The remaining right sides of (1) are bounded and locally Lipschitz on a fixed neighborhood of these values. A solution cannot terminate at an interior point with $y<.83$. More explicitly the solution domain below such a level is downward closed in both labels; on each compact smaller level all incoming values are bounded. The equations propagate a common Lipschitz bound in the transverse label as well, by taking differences in the integral equations and applying Grönwall on successive rectangles. Contraction with uniform rectangle size on this bounded range extends the solution across each putative finite frontier. Equivalently one can first truncate the right sides smoothly outside the bounded ranges to obtain globally Lipschitz Volterra equations on $[0,.83]^2$, and then use the strict estimates along the first exit below the chosen level to remove the truncation there.

The determinant $x_a y_b-x_b y_a=HAB$ is strictly positive. A horizontal $y$-slice in the label quadrant has endpoints on the two named rays: $y(a,0)=a$, $y(0,b)=b$, and $y_a,y_b$ have positive lower bounds on the slice. Along this slice $x$ increases at rate $HA$ with respect to $a$, from $-y$ to $y$. Thus the projection covers the entire physical sector one-to-one. Along its two forward families $\rho$ is nondecreasing, since $y+xQ\ge0$, $y-xP\ge0$. No outer auxiliary value can influence the solution at radius at most $R$. The same observation and uniqueness show $P=Q=1$ on the original hard disk: all of its backward data and its material there are those of the Enneper disk. In the true sector interior the coefficients are differentiable and differentiating the Volterra system gives the classical equations of R903, with $L>0$. Alternatively its locally Lipschitz solution satisfies them almost everywhere. The Gauss and Codazzi identities follow in either interpretation.

## 3. One physical world, including full two-jets on the named material circles

Integrate the Gauss–Weingarten connection and then the closed position form as in R903 §3. This gives the actual immersion in the sector, locked to the given hard disk. At characteristic edges the second form has the continuous trace $(k,0,-k)$. The two sector boundaries are regular parameter lines and the coefficient fields have one-sided continuous values there. Three rotated copies use $(U,z)\mapsto(iU,-z)$ under $\zeta\mapsto i\zeta$. Referred to the same global hard-disk normal, the second form of the next sector is the negative of the rotated second form. Since $-\operatorname{Rot}_{\pi/2}\operatorname{diag}(k,-k)\operatorname{Rot}_{\pi/2}^{T}=\operatorname{diag}(k,-k)$, the two Cartesian second forms coincide exactly at every point of each shared ray. The common first form and its connection already agree. The oriented frame and the position solve identical tangential ordinary equations along that ray from the same hard-disk point. This gives identical values of the direction, orientation and translation on both sides. All first and second physical partial derivatives then coincide by the Gauss equations. The resulting world is globally $C^2$ on the entire conformal disk of radius $R$, including the four formerly missing angular sectors. At the center it is the given analytic Enneper disk on an open neighborhood. No continuity of the transverse third derivative across a characteristic ray is needed.

This construction determines a *whole periodic boundary function*, not only its four marked axes. Write $d=(\cos\phi,\sin\phi)$, $w=(-\sin\phi,\cos\phi)$, and use subscripts $d,w$ for Cartesian directional derivatives. At each boundary label or interior circle of positive radius its physical six-jet in $(s,\phi)$ is
\[
 \big(F,\ e^{-u}F_d,\ \rho F_w,\ 
 e^{-2u}(F_{dd}-u_\rho F_d),\
 e^{-u}(F_w+\rho F_{dw}),\
 \rho^2 F_{ww}-\rho F_d\big).
\]
Here $F_{ij}=\Gamma^\ell_{ij}F_\ell+II_{ij}\nu$, with $II$ from the same sector solution, and the frame determines $F_x,F_y,\nu$. In particular every position and every angular and radial trace comes from one isometric world. Other registered radial labels transform by the ordinary two-jet chain rule using their genuine positive speed. The phase law rotates this same disk and relabels $\phi-\alpha$; the traces remain periodic and the target is fixed throughout the phase. A finite collocation or interpolated table would require its own accuracy estimate before serving as an exact boundary trace.

## 4. All ordered ball pairs in the constructed disk and with the stationary closure

On the disk $k\le2$, $P,Q>.976$ and $P,Q\le1$. Thus $|L|<2/.976$, $|M|\le2(.024)/1.952$, $|N|\le2$ and the operator norm of the coordinate second form is below $2.08$. Since $e^u\ge1$, the absolute principal curvatures are below $2.08$. A planar straight coordinate line has intrinsic geodesic curvature at most $|\nabla u|e^{-u}<1.12$. Its spatial curvature is consequently bounded by $2.4$, including across the sector seams. If $|\zeta_1-\zeta_2|\le.75$, its length is at most $1.685(.75)<\pi/2.4$. The chord and normal estimates of R903 §3 applied to this actual straight material segment give distinct physical points and $2|\nu\cdot d_*|\le2.4|d_*|^2$ in either order.

Otherwise radially project both material points to the *filled* hard disk, leaving points inside it fixed. Each projection moves the material point by less than $.078$ in the conformal plane and the physical point by at most $.12$ along its genuine unit-speed meridian. The two hard feet have conformal separation greater than $.75-2(.078)=.594$. The physical hard chord is at least $.8125$ times this separation by the exact cubic midpoint identity. Hence the two original points are separated by more than $.8125(.594)-.24>.24>2(.068)$. This proves injectivity and both ordered normal-ball signs for the entire disk, including every angular transition. All pairs with the R901 static material and all stationary pairs retain the R901 proof because each active point is within actual arclength $.12$ of its registered hard foot. The joint diameter upper bound is still $2.246$. These conclusions apply continuously at every phase.

What remains is the radial bridge from the appropriate entire new boundary circle to the prescribed outer moving collar and stationary seam. Its first form, six traces at both ends, ordered self and mixed pairs and full-image displacement must hold on a single closed family. The original R901 material has here been constructed only through its shorter $R_o$ at every angle. Its four exact longer R903 patches remain valid. The altered material has been constructed through all of $R_*$, with no angular gaps; all target-dependent calculations on the altered part belong to this new identity.
