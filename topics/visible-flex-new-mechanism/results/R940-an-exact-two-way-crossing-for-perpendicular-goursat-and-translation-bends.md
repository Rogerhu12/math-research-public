# Filling the crossing of two perpendicular bending profiles by one exact metric

**Proved.** A translation patch and two adjacent variable-angle Goursat strips can be joined through the fourth, genuinely doubly curved corner, all in one exact bend. There is no cut in the material rectangle. Two functions on the sides switch between the translation and angular rules independently. The construction below is smooth, with an explicit square of side $.32$, all parameter values $-1\le t\le1/2$, a two-sided normal-chord radius $.14$ and distinct profiles at the ends. The result is local. The other edges of these corners must still be matched on a closed embedded surface with the required global measurements.

The classical type of one-sided strip is described in Etienne Couturier, *Folded isometric deformations and banana-shaped seedpod*, Proc. R. Soc. A **472** (2016), 20150760, [§2, formulas (2.1)–(2.3)](https://pmc.ncbi.nlm.nih.gov/articles/PMC5014095/). Our crossing uses a common conjugate net. No fold or crease is used. All equations and existence bounds for the crossing are given below.

## Two planar edges

Take coordinates $(u,v)\in[-.16,.16]^2$. On each coordinate axis independently prescribe smooth functions $\kappa,\gamma$ with
$$
                    |\kappa|\le1,\qquad 0\le\gamma\le1 .
$$
For that axis, with variable $s$, solve
$$
 A'=\gamma+\kappa B,\qquad B'=-\kappa A,\qquad A(0)=0,\quad B(0)=1.
                                                               \tag{1}
$$
Write $(A,B,\kappa,\gamma)$ on the $u$ axis and $(C,H,\nu,\xi)$ on the $v$ axis. Put $\lambda=\sqrt{1-t}$. In the plane spanned by $e_x,e_y$ let a unit tangent $T_t$ starting at $e_y$ turn toward $e_x$ with signed curvature
$$
 \kappa_t=\kappa B/B_t,\qquad B_t=\sqrt{B^2-t}.
$$
Let $n_t$ be the plane normal to the tangent, initially $e_x$, so $T_t'=\kappa_t n_t$. Define
$$
    I_t(u)=\int_0^u T_t,\qquad r_t=A T_t+B_t n_t .
$$
Then $r_t'=\gamma T_t$ and $r_t(0)=\lambda e_x$. In the $x,z$ plane the corresponding definitions give $J_t(v)$ starting with derivative $e_z$, and a field $s_t$ starting at $\lambda^{-1}e_x$, using
$$
                   H_t=\sqrt{H^2+t/(1-t)},\qquad \nu_t=\nu H/H_t .
$$
In particular $s_t'=\xi J_t'$. Our surface $X_t$ has precisely $I_t$ and $J_t$ as its two coordinate axes, simultaneously for every $t$.

For a concrete choice set $\kappa=\nu=1$. Let both $\gamma,\xi$ be one for $s\le-.08$, zero for $s\ge-.04$, with a smooth transition in between. For example on that interval use $h(-.04-s)/(h(-.04-s)+h(s+.08))$ with $h(x)=\exp(-1/x)$ for $x>0$ and zero otherwise. When $\xi=0$ from 0 to $v$, the formula is explicitly
$$
  X_t(u,v)=I_t(u)+g(v)r_t(u)+Z_t(v)e_z,\qquad
  g' = C,\quad Z_t'=\sqrt{1-\lambda^2 C^2},\quad g(0)=Z_t(0)=0 .
                                                               \tag{2}
$$
There is a transposed formula if $\gamma=0$ from 0 to $u$. Thus the entire positive quadrant is a translation patch, the two mixed quadrants include angular strips, and the square $[-.16,-.08]^2$ needs a true two-family solution. The principal input to the construction is that on that square **both** $r_t$ and $s_t$ can turn, without freezing the other profile.

## Three scalar fields across the corner

Use the following functions on the rectangle:
$$
 \begin{gathered}
 a=-1/B^2,\quad b=-1+1/H^2,\quad d=b-a,\quad
 \phi=\kappa/B,\quad \psi=\nu/H,\quad
 P=-A/B^2,\quad Q=C/H^2,\\
                  a'=2P\phi,\qquad b'=2Q\psi.
 \end{gathered}
$$
Only the first profile occurs in $a,P,\phi$ and only the second in $b,Q,\psi$. For a scalar angle $\theta$ and two positive functions $m,n$ set
$$
 U=\frac{m Q\phi\sin\theta}{n d},\qquad
 V=\frac{n P\psi\sin\theta}{m d},\qquad
 S=\frac{mn\phi\psi\sin\theta}{d}.
$$
Use **the same** solution for every parameter $t$:
$$
 \begin{split}
 \theta(u,v)=\frac\pi2
 &+\int_0^u\int_0^v S(x,y)\,dy\,dx\\
 &+\int_0^v V(u,y)\,dy-\int_0^u U(x,v)\,dx .                    \tag{3}
 \end{split}
$$
Use this integral equation together with
$$
 m_v=-nP\psi\cos\theta/d,\qquad n_u=mQ\phi\cos\theta/d,\qquad
 m(u,0)=n(0,v)=1 .                                               \tag{3a}
$$
The angle equals $\pi/2$ on both axes. The multipliers account for the variation of the oblique tangent frame. In particular dropping both multipliers from the curvature formulas generally fails the normal compatibility tests. Put $\alpha=V-\theta_v$, $\beta=U+\theta_u$, and solve
$$
 p_v=(p\alpha\cos\theta-q\beta)/\sin\theta,\quad
 q_u=(p\alpha-q\beta\cos\theta)/\sin\theta,\qquad
 p(u,0)=q(0,v)=1.                                                \tag{4}
$$
The fixed metric is
$$
                  p^2du^2+2pq\cos\theta\,du\,dv+q^2dv^2 .
$$
The angular rates for the normal are
$$
 k=\frac{m\phi\sin\theta}{\sqrt d}\sqrt{\frac{1+t b}{1+t a}},\qquad
 l=\frac{n\psi\sin\theta}{\sqrt d}\sqrt{\frac{1+t a}{1+t b}} .              \tag{5}
$$
All square roots are positive apart from the signed prefactors in (5). Differentiating gives
$$
       k_v=-U l/\sin\theta-\alpha k\cot\theta,\quad l_u=V k/\sin\theta+\beta l\cot\theta,\quad
       U_v-\alpha_u=S=kl/\sin\theta.
$$
Indeed the last equality on the left is (3) differentiated. The first two use $(m\sin\theta)_v=-\alpha m\cos\theta$, $(n\sin\theta)_u=\beta n\cos\theta$ and follow from (1) even at zeros of the curvatures, by retaining the signed factors $\phi,\psi$.

For clarity write $E,F$ for unit tangent vectors making oriented angle $\theta$, $N$ for their unit normal and $J$ for positive right-angle rotation in their plane. Integrate
$$
 \begin{array}{ll}
 E_u=U JE+kN,& E_v=\alpha JE,\\
 F_u=\beta JF,& F_v=V JF+lN .
 \end{array}                                                     \tag{6}
$$
Start at $(E,F,N)=(e_y,e_z,e_x)$. In the orthonormal frame $(E,JE,N)$ the remaining equations are
$$
  (JE)_u=-U E-k\cot\theta\,N,\qquad
  (JE)_v=-\alpha E+(l/\sin\theta)N,\qquad
  N_u=-kE+k\cot\theta\,JE,\quad N_v=-(l/\sin\theta)JE.
$$
The three identities following (5) are precisely the three entries of the skew compatibility condition for these two linear systems, as is seen by differentiating $E,JE$ in both orders. Thus integration on the rectangle is path independent. For example one can integrate first on $v=0$, then in $v$, and the discrepancy in the $u$ equation satisfies a homogeneous linear equation with zero initial data. Orthogonality is preserved. With $F=E\cos\theta+JE\sin\theta$ its two equations follow. Formula (4) is exactly $(pE)_v=(qF)_u$, so integration of $X_u=pE$, $X_v=qF$ from the origin gives the asserted surface. The second form with entries $X_{ij}\cdot N$ is
$$
                        pk\,du^2+ql\,dv^2 .
$$
In particular the corner in the example has positive Gauss curvature, even when both planar edge laws vary with time. Along $v=0$, $U=0$ and $\beta=0$, so $F=e_z$ and $k=\kappa B/B_t$. The other axis has $E=e_y$ and $l=\nu H/H_t$. This verifies the two edge maps and their full tangent planes.

## Solving and controlling the square

Here are explicit margins, independent of the derivatives of the prescribed rates. The inhomogeneous rotation (1) gives $|A|,|C|\le2|s|$ on the respective axes (the homogeneous first component is bounded by $|s|$). Thus $|B-1|,|H-1|\le s^2$. Consequently
$$
 d>.9,\qquad |\phi|,|\psi|<1.027,\quad |P|,|Q|<.338,\quad
 |P'|,|Q'|<2.36,\quad |a'|,|b'|<.695 .
$$
For example $|P'|\le2.0256/.9744^2+2(.32)^2/.9744^3$. In (3),(3a) use the sup norm box
$$
         |\theta-\pi/2|\le.17,\qquad |m-1|,|n-1|\le.013 .
$$
There $|U|,|V|<.397$, $|S|<1.205$, and each rate in (3a) has absolute value below $.067$. Thus the integral map preserves the box. It contracts in the maximum of the three uniform norms. Indeed the pointwise sums of the absolute partial derivatives in $(\theta,m,n)$ are below $.88$ for $U,V$, $2.66$ for $S$ and $.47$ for the two rates in (3a). The largest integrated bound is below $.36$. The fixed point is smooth. To see the regularity directly, differentiate the successive integral approximations. At each positive derivative order the terms with a derivative of that full order on an unknown have the same Lipschitz bounds under the undifferentiated integrals. Terms from differentiating a variable integration limit have only lower-order derivatives. Inductively these lower-order terms converge uniformly, while the top linear iteration has converging coefficients and uniform contraction. This proves convergence of the derivatives, starting the iterations at the constant center of the box.

For first derivatives let $D=\max(\|\theta_u\|_\infty,\|\theta_v\|_\infty)$. We have
$$
 \left|\partial_u(P\psi/d)\right|,\ 
 \left|\partial_v(Q\phi/d)\right|\le3,\qquad
 |m_u|,|n_v|\le .086+.064D .
$$
The latter follows from differentiating the integrals of (3a), using $|m_v|,|n_u|\le .067$ and $|P\psi/d|,|Q\phi/d|<.386$. Differentiating the two single integrals in (3) now gives
$$
 |V_u|,|U_v|\le 3.16+.095D,\qquad
 D\le .397+.16(1.205+3.16+.095D)<1.12
$$
where the last bound follows by solving the preceding inequality. Since the local $U,V$ terms cancel in $\alpha,\beta$, both latter rates have magnitude less than $.72$. The two integral equations (4) are then a contraction by $.16\cdot.72(1+.17)/.985<.137$. They give $.83<p,q<1.17$, with smoothness by the same argument.

The positive ratios in (5) and their inverses are bounded by $2.18$ before taking square roots, using $.9744\le B,H\le1.0256$ at $t=-1,1/2$ and monotonicity. Thus $|k|,|l|\le1.625$. From (6), $|E(u,v)-e_y|,|F(u,v)-e_z|\le .16(1.625+.72)<.376$ by integrating first on the respective axis and then across. Also $|E\cdot e_z|,|F\cdot e_y|\le.16\cdot.72$. The projection of $X$ onto the $y,z$ plane has differential whose symmetric part is at least
$$
 \left[.83(1-.376^2/2)-1.17\cdot.16\cdot.72\right]I>.63 I.
$$
Integration on straight segments proves embedding, with chord at least $.63$ times the parameter chord. Further,
$$
 \|DX\|\le1.17\sqrt{1+.17}<1.27,\qquad
 \|DN\|\le 1.625/\sqrt{1-.17}<1.79 ,
$$
the latter by expressing $dN$ in the basis dual to $E,F$. For any parameter segment of length $r$ subtract the normal along the segment from the initial normal inside the integral of $dX$. The absolute normal component of its chord is at most $1.79\cdot1.27\,r^2/2$. Since $.63^2/(1.79\cdot1.27)>.14$, both signs of the normal-chord inequality hold with radius $.14$ on the whole patch. This tests all pairs of its points. It gives no clearance against a future exterior piece. The solutions depend smoothly on $t$ by the frame equations.

## Matching the known strips exactly

Assume $\xi=0$ on the relevant interval from zero. Then $C^2+H^2=1$, $C'=\nu H$, $H>0$. The derivative of $J_t$ is $\lambda C e_x+\sqrt{1-\lambda^2 C^2}\, e_z$ by its signed curvature and initial tangent. In (2) the unit $u$ tangent is $T_t$, independent of $v$, and
$$
 p=1+\gamma g,\quad
 q^2=1+(A^2+B^2-1)C^2,\quad
 \cos\theta=AC/q,\quad
 W=q\sin\theta=\sqrt{H^2+B^2 C^2}.
$$
Indeed the second tangent before normalization is $C r_t+Z_t'e_z$. These metric expressions are independent of $t$. Put $m=1/\sin\theta$ and $n=1/W$. Then (3a) holds. For example $(W^2)_u=2BB'C^2$ and $(AC/q)_v=A\nu H/q^3$. A direct frame computation gives
$$
 U=\kappa B C/W,\qquad V=-A\nu H/(q^2 W),\qquad
 k=\frac{\kappa B Z_t'}{B_t W},\qquad
 l=\frac{\nu B_t}{H_t q}\frac{H}{W}\,\lambda^{-1}.
$$
For the last expression use $Z_t'=\lambda H_t$ and differentiate the second tangent. These agree with the defining rates because $d=W^2/(B^2H^2)$. Compatibility recovers (3) by integration with the right-angle axis data. The formulas are in the uniqueness box: $|W^2-1|\le.052(.32)^2$, $|\cos\theta|\le .32^2/.99$, and the displayed $m,n$ have deviations less than $.013$. This proves (2) by uniqueness. Interchanging the axes, exchanging the two horizontal and vertical profile laws and using the reciprocal scale proves the other formula. Equivalently in (3) the swap interchanges $m,n$ and replaces $(U,V)$ by $(-V,-U)$ in swapped coordinates. When both switch functions vanish the two formulas reduce to
$$
                 X_t=I_t(u)+J_t(v).
$$
In the example these regions and the fourth quadrant are parts of one smooth surface, with no choice of time-dependent relabeling at a seam. At the origin the two signed normal curvatures are $\lambda^{-1},\lambda$ respectively. Thus the same material patch has distinct second forms even modulo an overall sign, and the roles of the stronger and weaker bends switch during the motion.

A failed shortcut is worth noting. In an oblique frame setting the factors $m\sin\theta,n\sin\theta$ both equal to one would give $l=\nu B/W$ at $t=0$ on the first mixed strip. Its actual value is $\nu B/(qW)$. The missing factor already matters on ordinary angular profiles. Equations (3a) fix this mismatch. The local result still requires actual closure of the frame and positions around any proposed cycles, as well as the full tube and displacement checks.
