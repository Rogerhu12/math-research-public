# R150. The genuine waist mean measures the full odd trace by a signed quadratic form at every angular frequency

2026-11-29, Astra-exact-e6d12941-20261129.

**Proved.** At the actual fourfold negative-core waist with its original reflection, $a=a(0)$, $\xi(0)=0$, $m=\Pi_\phi v<0$. Write $u(\phi)=\sum_{j\ge1}a_j\sin(4j\phi)$ in the original moving angle, $U=\|u\|_\infty$, and
$$
 L=\pi/2,\qquad \lambda=-a/m,\qquad
 \mathcal Q(u)=\frac14\sum_{j\ge1}\frac{a_j^2}{16j^2-1}.
$$
Every genuine solution with quarter frame of rotation angle $L$, $U\le.02$, $.99\le\lambda\le1.01$ satisfies
$$
 .970\,\mathcal Q(u)\le\lambda-1\le1.059\,\mathcal Q(u),
 \qquad |\lambda-1-\mathcal Q(u)|<2.2 U^4\ \ (U>0).                 \tag{1}
$$
The first estimate is relative, including on arbitrary high-mode tails. The waist is planar with the required $u\equiv0$ if and only if the single **exact physical scalar** $m=-a$ holds in this class. In particular $m\ge-a$, with strict inequality at every nonzero odd trace. The selected mean graph of every such periodic branch has differential zero at $u=0$, genuine Hessian twice $\mathcal Q$ in the $\lambda$ coordinate, and positive quadratic coefficients at every mode. One does not obtain an invertible linear odd row by linearizing this scalar equation. The actual analytic waist family of [AC](R150-nonlinear-analytic-waist-crosses-the-true-turning-circle.md) is in this class, and so are close reflected actual branches continued from its same exterior such as [NPTRUE](R150-nonlinear-true-off-constraint-phase-pivot-with-fixed-outer-core.md) in their genuine parameter neighbourhood.

## The moving-angle angular equation and exact quarter condition

Use the physical frame $X,Y,N$ of [HM.4](R150-nonlinear-turning-root-curvature-mean-from-quarter-holonomy.md) at the waist, where $\xi=0$. The normalized angle has $\Theta_\phi=v/m>0$. Since $B=(u/v)\circ\Theta^{-1}$ and $C=(1/v)\circ\Theta^{-1}$, the exact equations in $\phi$ are
$$
       X'=-\lambda uN,\quad Y'=-\lambda N,\quad
                          N'=\lambda (uX+Y).                         \tag{2}
$$
The material position differential is $F'=a(v/m)Y$. Thus the frame in (2) depends on the even profile only through its genuine scalar mean. Rigidly identify the initial frame with the ordered coordinate axes for the proof of this body-invariant statement. No independent spatial motion is applied to a glued piece.

Let $E=(X,Y,N)$ with $E(0)=I$, $M=E(L)$ and $K=\mathrm{diag}(-1,1,-1)$. Its body skew vector in (2) is $\Omega=(-\lambda,\lambda u,0)$, so $K\Omega(\phi)=-\Omega(-\phi)$. Direct differentiation gives $E(-\phi)=K E(\phi)K$ and periodic coefficients give $E(-L)=M^{-1}$. Hence $KMK=M^{-1}$. On the specified neighbourhood the angle of $M$ lies strictly between zero and $\pi$: at $u=0$ it is within $.01L$ of $L$, and the rotation distance moves by at most $\lambda L U<.032$ by variation of the skew generator. Its unit axis $n$ obeys $Kn=-n$, and therefore $n\perp Y(0)$. Rodrigues' identity then gives
$$
           f(\lambda,u):=Y(0)\cdot Y(L)=\cos(\mathrm{angle}(M)).
$$
A true quarter turn is exactly $f=0$. The resulting angular frame closes after four quarters. Position also closes for **every** reflected $v$ with the corresponding ordinary mean and $v/m>0$. Indeed $n\cdot Y(-\phi)=-n\cdot Y(\phi)$, while $v$ is even. Thus $n\cdot F'$ is an odd $L$-periodic function, and its integral over a quarter vanishes. The four quarter translations sum to zero by the quarter rotation on the perpendicular plane. This is the original spatial period, without a cellwise resetting of any frame or position.

## Unique physical mean and its equality case

Write $Y_0=Y(0)$. Equation (2) gives $Y''=-\lambda^2(Y+uX)$, hence variation of constants yields
$$
 f(\lambda,u)=\cos(\lambda L)-\lambda\int_0^L
             \sin(\lambda(L-s)) u(s)\,Y_0\cdot X(s)\,ds.                \tag{3}
$$
Here $|Y_0\cdot X(s)|\le\lambda Us$. For a change of $\lambda$ with fixed $u$, orthogonality of the propagators gives $\|\partial_\lambda E(s)\|\le s\sqrt{1+U^2}$. Differentiating the first equation in (2) improves this on the required column to $|Y_0\cdot\partial_\lambda X(s)|\le U[s+\lambda\sqrt{1+U^2}\,s^2/2]$. In (3) this proves, throughout $[.99,1.01]$,
$$
 |f_\lambda+L\sin(\lambda L)|
     \le U^2[\lambda L^2+\lambda^2(1+\sqrt{1+U^2})L^3/6]<3.9 U^2
                    \quad(U>0).
$$
In particular $f_\lambda<-1.56$. Also $|f(1,u)|\le L^2U^2/2$, so the endpoint signs on $[.99,1.01]$ are opposite and there is exactly one zero $\lambda(u)$. The Volterra ODE with bounded real coefficient depends analytically on $\lambda,u\in L^\infty_{\rm odd}$ (its norm-convergent chronological series on the compact angular interval gives this directly). The scalar implicit function theorem gives the analytic mean graph. The zero satisfies $|\lambda-1|\le L^2 U^2/(2(1.56))<.792U^2$ for $U>0$.

At this zero the spherical unit tangent $Y$ goes from $Y(0)$ to its orthogonal $Y(L)$ with constant speed $\lambda$. The shortest spherical distance is $L$. Thus $\lambda\ge1$, and equality forces the unique shortest great-circle arc with its unit-speed parametrization. In that case $Y''=-Y$, and (2) gives $u\equiv0$. Conversely $u=0$ gives the planar waist and $\lambda=1$ by (3). A planar regular waist here also forces $u=0$: its everywhere nonzero curvature vector is proportional to $N$, so the fixed plane contains $Y$ and $N$ and has constant normal $X$. Then (2) forces $u=0$. As $m=-a/\lambda$, this proves the asserted sign and equality for the physical mean.

## All-frequency comparison without an absolute remainder

Set $Y_g(s)=\cos s\,Y_0+\sin s\,Y(L)$ and $Z=Y-Y_g$. The endpoint values of $Z$ vanish. The energy for $A=-\partial_s^2-1$ with Dirichlet endpoints is $\|z\|_A^2=\int_0^L(|z'|^2-|z|^2)$. Its smallest eigenvalue is $3$, so this is a Hilbert norm on $H^1_0$ for scalar and vector functions. With the unnormalized $ds$ inner product denote the dual norm by $\|\cdot\|_{A^*}$. Integration by parts using $Y_g''=-Y_g$ and $2Y_g\cdot Z=-|Z|^2$ gives the exact identities
$$
 L(\lambda^2-1)=\|Z\|_A^2,\qquad
 AZ=(\lambda^2-1)Y+\lambda^2 uX,\qquad
                          \|AZ\|_{A^*}=\|Z\|_A .                         \tag{4}
$$
Writing $e=\lambda^2-1$ and using $\|Y\|_{A^*}\le\sqrt{L/3}$ yields
$$
       \sqrt{Le}\,(1-\sqrt{e/3})\le\lambda^2\|uX\|_{A^*}
                              \le\sqrt{Le}\,(1+\sqrt{e/3}).               \tag{5}
$$

The moving unit multiplier is close to an isometry for these duals. Put $p=\lambda U$. For lower comparison use the vector test $X\psi$ for scalar $\psi$ with zero endpoints. Because $X'\cdot X=0$,
$\|X\psi\|_A^2\le(1+p^2/3)\|\psi\|_A^2$. For upper comparison transport a rotation $P$ with first column $X$ by the minimal skew generator $X'X^t-XX'^t$, initially the identity in the chosen axes. Then $\|P'\|\le p$. For each vector test $\Phi$,
$$
 \|P^t\Phi\|_A^2\le
 \|\Phi\|_A^2+2p\|\Phi'\|_2\|\Phi\|_2+p^2\|\Phi\|_2^2
 \le(1+4p/3+p^2/3)\|\Phi\|_A^2 .
$$
We used $\|\Phi\|_2\le\|\Phi\|_A/\sqrt3$ and $\|\Phi'\|_2\le2\|\Phi\|_A/\sqrt3$. Projection onto its constant first coordinate has norm one in this Hilbert space. Dualizing the two tests proves
$$
  {\|u\|_{A^*}\over\sqrt{1+p^2/3}}\le\|uX\|_{A^*}
                       \le\sqrt{1+4p/3+p^2/3}\,\|u\|_{A^*}.
$$
For the genuine $L$-periodic odd trace, each $\sin(4js)$ is a Dirichlet eigenfunction with eigenvalue $16j^2-1$ and squared norm $L/2$. Thus $\|u\|_{A^*}^2/(2L)=\mathcal Q(u)$, including the entire angular tail. Combine with (5): for nonzero $u$ the ratio $(\lambda-1)/\mathcal Q(u)$ has lower bound
$$
 \frac{2\lambda^4}{(\lambda+1)(1+p^2/3)(1+\sqrt{e/3})^2}
$$
and upper bound
$$
 \frac{2\lambda^4(1+4p/3+p^2/3)}{(\lambda+1)(1-\sqrt{e/3})^2}.
$$
Insert $1\le\lambda\le1+.8(.02)^2$, $p\le(1+.8(.02)^2)(.02)$ and $e\le(1+.8(.02)^2)^2-1$. Outward bounds on the ratios are $.97112$ and $1.05884$, which prove the first assertion of (1). No frequency is absorbed into a uniform error term.

## Exact signed Hessian and finite remainder

For $\lambda=1$ and $u=0$, $Y(s)=\cos s\,Y_0-\sin s\,N_0$ and $N(s)=\sin s\,Y_0+\cos s\,N_0$. The first variation of $Y_0\cdot X(s)$ with respect to $u$ is $-\int_0^s u(t)\sin t\,dt$. Hence from (3) the homogeneous degree-two term of $f(1,u)$ is
$$
 f_2=\int_0^L\cos s\,u(s)\int_0^s \sin t\,u(t)\,dt\,ds
                       =\frac12\|u\|_{A^*}^2=L\mathcal Q(u).
$$
Indeed $\sin(\min(s,t))\cos(\max(s,t))$ is the exact Dirichlet Green kernel of $-\partial_s^2-1$ on $[0,\pi/2]$, with derivative jump $-1$. The entire scalar $f(1,u)$ is even under $u\mapsto-u$: conjugation of the body skew system by $\mathrm{diag}(1,-1,-1)$ changes precisely that sign and fixes $Y_0\cdot M Y_0$. The remaining chronological series terms after the quadratic one have absolute sum $\le e^{LU}(LU)^4/24<.263 U^4$ for $0<U\le.02$. This follows by expanding around the unperturbed *orthogonal* rotation and inserting the norm-$|u|$ skew change at each of the ordered times.

Between $1$ and the actual $\lambda(u)$, the derivative estimate following (3) gives $|f_\rho+L|\le3.9U^2+L(\rho-1)^2L^2/2<3.91U^2$. Integrating it from $1$ to $\lambda(u)$ and using $|\lambda-1|<.792 U^2$ proves $|\lambda-1-\mathcal Q(u)|\le[.263+3.91(.792)]U^4/L<2.2U^4$. This identifies the entire signed Hessian also on the smooth actual solutions. In particular, along a genuine twice differentiable periodic waist path through a planar member, with the same $a$, $\dot m(0)=0$ and $\ddot m(0)=2a\,\mathcal Q(\dot u(0))$. Replacing $u$ by its full Fourier coefficient vector commutes with no unspecified observation inverse: this is a scalar geometric relation for genuine periodic states.

The argument supplies a nonlinear receiver and an exact criterion for the required waist boundary. The receipt $\Pi v=-a$ still has to be imposed jointly with the phase, outer positive data and common fixed metric. Equality of a tiny computed mean to a rounded tolerance alone does not establish exact planarity.
