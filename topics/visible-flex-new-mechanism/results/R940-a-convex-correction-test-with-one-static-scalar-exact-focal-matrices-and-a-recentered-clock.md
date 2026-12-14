# A convex correction test with one static scalar, exact focal matrices and a recentered clock

**Proved sufficient criterion.** Use the actual 142 pieces and the [reverse Jacobi registration](./R940-a-local-quadratic-metric-test-and-a-Jacobi-clock-on-the-original-142-piece-motion.md), retaining the unscaled middle metric $g$. Allow one more unknown, a **single time-independent function** $a$ on the material sphere. The new target will be $g'=(1+a)g$. The following conditions are convex in the physical correction $H_t$, the material velocity $v_t$ and the shared scalar $a$. For each material point and time they use only vectors, operator norms and positive semidefiniteness of matrices of orders at most five. In particular the two-sided bound on normal curvature in every tangent direction is enforced by two fourth-order matrices, without a net of directions. All **points and times** must still be covered.

As before use the three mirror actions, equivariance of $H,v$, invariance of $a$, and continuity in time in spatial $C^2,C^1$ respectively for $H,v$. Write $Y=X_t+H$ for the physical candidate and $\Psi=\exp^g v$ for the change of labels in the direction from $Y$ to the material target. Use orthonormal frames of $g$ in the matrix formulas. For the one-ppm test take
$$
 \begin{gathered}
   |H|\le .000107,\quad |v|\le s=.00004,\quad
        \|D\|\le\eta=.0002,\qquad D=\nabla^g v,\\
   |a|\le\kappa=.00012,\qquad {\rm Lip}_g(a)\le L=.004 .
                                                                    \tag{1}
 \end{gathered}
$$
At each point put $U=dY$, $A=I+D$. Choose **any** center matrices $U_0,A_0$ of the same sizes before solving. Use
$$
        L_Q(Z)=Q^\top Z+Z^\top Q-Q^\top Q ,
        \qquad \tau=.773\cdot10^{-6}.
$$
Require
$$
 \begin{pmatrix}
    \tau I+aI+L_{A_0}(A)& U^\top\\ U&I_3
 \end{pmatrix}\succeq0,\qquad
 \begin{pmatrix}
    \tau I-aI+L_{U_0}(U)& A^\top\\ A&I_2
 \end{pmatrix}\succeq0 .                                                  \tag{2}
$$
The additional focal tests are (5) below with $m=.99973$, $b=.2986651$.

If (1), (2), (5) hold, there are $C^2$ embeddings of the same physical images, continuous in spatial $C^2$, with **this one** $g'$ to strictly better than one ppm in relative Gram spectrum. They have $D_0<2.986650$, reach at least $b>.1 D_0$, and at a common time $\delta_{\rm mat}>.30008 D_0$, $\delta_{\rm E}>0$. The target here is continuous and positive definite. If a smooth target is desired, a single smooth approximation retains the strict spectral test. The last section gives tests at higher accuracy on the already chosen target. The result is a correction criterion. Feasibility for the given movie is open.

## The local spectral allowance

The Schur complements in (2) and the identity
$$
              Z^\top Z-L_Q(Z)=(Z-Q)^\top(Z-Q)
$$
give
$$
                    \|U^\top U-A^\top A-aI\|\le \tau .                    \tag{3}
$$
The extra requirements in (2) compared to (3) are exactly two squares of increments. In the upper comparison it is the increment of $A$, in the lower that of $U$. In particular the two relaxations become exact at the center.

Put $k=11.21$, $z=\sqrt{k}\,s$, $C=\cosh z$, $S=\sinh(z)/z$ with the continuous value at zero, and
$$
             d=C-1+\eta(S-1),\qquad p=1+\eta .
$$
In the Jacobi calculation the derivative of $\Psi$, parallel translated back to the site, is $B=A+E$ where $\|E\|\le d$. In particular it is nonsingular. Write $\omega=a(\Psi(x))$. The true comparison tensor is $(1+\omega)B^\top B$. Its difference from $A^\top A+a(x) I$ is
$$
 (1+\omega)(B^\top B-A^\top A)
       +\omega(A^\top A-I)+(\omega-a(x))I.
$$
The last term has norm at most $Ls$ since the geodesic has length $|v|$. Consequently, for tolerance $\epsilon$ it suffices that
$$
 \begin{aligned}
 \tau+\chi &<\epsilon(1-\kappa)(1-\eta-d)^2,\\
 \chi&=(1+\kappa)(2pd+d^2)+\kappa(2\eta+\eta^2)+Ls .
 \end{aligned}                                                           \tag{4}
$$
Here $d<8.969\cdot10^{-9}$ by the power series with ratio bound $z^2/12$ after the first nonconstant term. We have $\chi<.226\cdot10^{-6}$ and $(1-\kappa)(1-\eta-d)^2>.99947$, so (4) holds for $\epsilon=10^{-6}$. Also $\sqrt{(1-\epsilon)(1-\kappa)}(1-\eta-d)>.99973$. This is a lower bound $m$ for the smallest singular value of $U$. In these formulas $\eta+d<1$. The registration is a diffeomorphism of class $C^1$ by the Jacobi result, compactness and simple connectivity.

## The focal matrices

Take any fixed $C^2$ immersed center $\widehat Y$ and let $\widehat G,\widehat n$ be its induced metric and unit normal. Define
$$
     V=Y-\widehat Y,\quad C_0=d\widehat Y,\quad
     B_0=\widehat n\cdot\nabla_{\widehat G}^2Y,\quad
     B_i=e_i\cdot\nabla_{\widehat G}^2 V\quad (i=1,2)
$$
where $e_1,e_2$ are any orthonormal basis of the tangent plane of $\widehat Y$ in space. The connection acts componentwise and is fixed in all three expressions. Matrices have material entries in the $g$ frame. Pick a nonnegative bound $\lambda$, allowed to vary with site and time, before imposing these tests. Write
$$
                  J=\begin{pmatrix}0&1\\-1&0\end{pmatrix},\qquad
                  Q_\sigma=L_{C_0}(U)-\sigma b B_0.
$$
Require
$$
 \boxed{\quad
 \begin{gathered}
  \|\widehat n\cdot dV\|\le m\lambda,\\
  \text{for }\sigma=\pm1\text{ there exists }c_\sigma\in\mathbb R
     \text{ with}\\
  \begin{pmatrix}
    Q_\sigma-b\lambda B_1 & -b\lambda B_2+c_\sigma J\\
    -b\lambda B_2-c_\sigma J & Q_\sigma+b\lambda B_1
  \end{pmatrix}\succeq0 .
 \end{gathered}\quad}                                                     \tag{5}
$$
The scalar witnesses need no regularity. As all centers are fixed, this is convex. In particular one can use $\widehat Y=X_t$, or choose the center separately at each later refinement.

The matrix condition in (5) is **equivalent** to
$$
       Q_\sigma[w,w]\ge b\lambda
              \sqrt{B_1[w,w]^2+B_2[w,w]^2}\qquad\text{for every }w\in\mathbb R^2.
                                                                         \tag{6}
$$
To prove it, omit the skew blocks first, denoting the resulting four-dimensional quadratic form by $q$. Test on pairs $(\cos\theta\,w,\sin\theta\,w)$. This eliminates the skew blocks and gives the support inequality (6) as $2\theta$ covers the circle. Conversely (6) gives $q\ge0$ on all pairs $u,v$ with determinant $d_0(u,v)=u^\top Jv=0$. For a proof that one multiplier suffices, choose two vectors $x,y$ in the four-dimensional space with $d_0(x)=1$, $d_0(y)=-1$. Rotate this pair until the first new vector has zero $d_0$, possible by continuity. The other new vector also has zero $d_0$ since the sum is invariant. Hence $q(x)+q(y)\ge0$ by the analogous invariance. Rescaling gives
$$
      \sup_{d_0<0}q/d_0\ \le\ \inf_{d_0>0}q/d_0 .
$$
Both sides are finite by choosing one fixed vector of each sign. A number between them gives $q-\alpha d_0\ge0$ everywhere. Take $c_\sigma=-\alpha/2$.

If $n$ is the new unit normal, the length of the projection of $n$ onto the old plane equals the length of the projection of $\widehat n$ onto the new plane. The latter is at most $\lambda$ by testing on $Uw/|Uw|$ and using $|Uw|\ge m|w|$. The tangential part of $\nabla^2_{\widehat G}\widehat Y$ vanishes, whereas $n\cdot\nabla_{\widehat G}^2Y$ is the actual signed second form of $Y$, regardless of the chosen connection. Therefore (6) for the two signs gives
$$
  b\, |II_Y[w,w]|
   \le b\, |B_0[w,w]|+b\lambda \sqrt{B_1[w,w]^2+B_2[w,w]^2}
   \le L_{C_0}(U)[w,w]\le |Uw|^2 .
$$
This is the required curvature bound. At $\widehat Y=Y$ the two-sided condition is exact.

The [displacement theorem](./R940-a-normal-displacement-window-of-107-millionths-on-the-full-142-piece-motion.md) now applies. As in the Jacobi theorem use a smooth equivariant approximation to the clock in defining the final registration, retaining strict slack with the actual $g'$. This is valid also for Lipschitz $a$ since the change to its composed values is uniformly small. The resulting embeddings have all the asserted properties.

## Recenter the clock at any fixed nonzero displacement

The allowance $\chi$ in (4) is a first test. It can be replaced to give arbitrary accuracy in the **evaluation of the clock**, without making its amplitude, the static correction, or the range of times shrink. Let $v_*$ be a fixed trial field satisfying the same bounds, $D_*=\nabla v_*$, $A_*=I+D_*$, $\Psi_*=\exp^g v_*$, and $B_*$ the corresponding exact transported derivative. For convex constraints $\|D-D_*\|\le\nu$, $|v-v_*|\le l$ define
$$
    T=(1+a(\Psi_*(x))) B_*^\top B_*-A_*^\top A_* .
$$
This matrix is affine in the **same** scalar function $a$. Replace $aI$ by $T$ in both matrices of (2). In place of $\chi$ use
$$
 \begin{aligned}
     h&=2ksl+s^2\omega_K(S l),\qquad
     d_1=(S-1)\nu+\frac{C-1}{z^2}\, h(C+\eta S),\\
     \chi_*&=2\kappa p\nu
            +(1+\kappa)\big(2\nu d+2(p+d)d_1\big)+LS l(p+d)^2 .               \tag{7}
 \end{aligned}
$$
Here $\omega_K$ is any upper continuity modulus of $K_g$ in intrinsic distance and the quotient has value $1/2$ at zero. In particular $\chi_*\to0$ as $l,\nu\to0$, and one may also impose $a$ fixed.

Indeed $\gamma_v(t),\gamma_{v_*}(t)$ have distance at most $S l$ for $0\le t\le1$, by varying the initial velocity along the segment and using the bound for the Jacobi solution with zero initial position. In the parallel frames identified by the initial tangent plane, the matrix equation is
$$
       B_v''(t)+K(\gamma_v(t)) (Jv)(Jv)^\top B_v(t)=0,\qquad
              B_v(0)=I,\quad B_v'(0)=D .
$$
The same applies to the center field. The coefficient matrices differ by at most $h$ and have norm at most $z^2$. The center solution has norm at most $C+\eta S$ throughout. The difference of the two solutions at time one minus $D-D_*$ has norm at most $d_1$. In fact the homogeneous part with initial derivative difference contributes at most $(S-1)\nu$ after the subtraction. The forced part is bounded by integrating $h(C+\eta S)$ against $\sinh(z(1-t))/z$, the majorant for the zero-data kernel by iteration. This gives the second summand. These estimates pass to the original metric by the smooth approximation argument of the Jacobi theorem.

Thus $\|E-E_*\|\le d_1$. The difference of $B^\top B-A^\top A$ from its centered counterpart is at most $2\nu d+2(p+d)d_1$ by expanding in $E,E_*$. The difference of $A^\top A$ from $A_*^\top A_*$ is at most $2p\nu$. Finally $|a(\Psi)-a(\Psi_*)|\le LS l$. Together these estimates give precisely $\chi_*$ for the error of $A^\top A+T$ against the actual target pullback. The exact center quantities may themselves be enclosed to smaller errors using the Jacobi propagation test. These are local sufficient constraints applicable to successive full-domain fits. They do not give convergence of any optimization algorithm or feasibility at any amplitude.
