# R1984. The physical angular differential and two exact shoulder metric residuals

On the R1808 fixed balanced metric write $g_{qq}=v^2$, $a=g_{xq}/v$, $b=(g_{xx}-a^2)^{1/2}$, $s=\sqrt{a^2+b^2}$. The radial development in run 48844842561 constructs a periodic position $X$ with $X_x=bT+aV$ and orthonormal frame $(T,V,N)$ along each meridian. The independently differentiated $X_q$ is the derivative of its actual positions. Put
$$A=(bT+aV)/s,\qquad B={s\over b}{X_q\over v}-{a\over b}A.$$
These are the images of a fixed material orthonormal basis, so the Gram error in that basis is exactly
$$\begin{pmatrix}0&u\\u&2w\end{pmatrix},\qquad
u=A\cdot B,\quad w=(|B|^2-1)/2,\qquad
\|X^*e-g\|_g=|w|+\sqrt{w^2+u^2}.$$
In particular, for $\epsilon>0$ the tolerance test is exactly $u^2+2\epsilon|w|\le\epsilon^2$. The angular compatibility defect in the old frame can have a finite normal component even at a point of exact metric. With $B_0=(bV-aT)/s$, the exact permitted transverse vectors form the whole circle $B=B_0\cos\phi+N\sin\phi$. The angular-frame condition $X_q/v=V$ picks only $\phi=0$. This pointwise freedom holds for the developed position even if its proposed second form differs from the physical one. Global realizability still requires the same physical map at neighboring labels.

For a control increment of this physical ray development the material coefficients stay fixed. The two exact directional derivatives are
$$\dot A=(b\dot T+a\dot V)/s,\quad
\dot B=s\dot X_q/(bv)-a\dot A/b,\qquad
\dot u=\dot A\cdot B+A\cdot\dot B,\quad \dot w=B\cdot\dot B.$$
These rows give a two-scalar least-squares objective at every material point with the full metric zero set. Angular spline controls enter $\dot X_q$ through both the spline and its angular derivative.

### Saved shoulder fits and independent time checks

The two sections of [run 48844842561](https://github.com/Rogerhu12/math-research-public/actions/runs/48844842561) used the differentiated physical positions. The full original 17 or 20 steps at each interior cosine node minimized the three components $X_q/v-V$ together with the inherited cap and shoulder rows. It did report the independent physical spectral errors. At half time the fitted operator peaks were .21217326 and .34255219 on the 9 and 13 time-node runs, respectively. On the independent doubled spatial grids at 17 or 25 phases, the maximum operator errors were .75639642 at $t=.99039264$ and .50277011 at $t=.62940952$ (rounded outward). Endpoint operator errors at the finer independent spatial resolution were below $4.1\,10^{-9}$ at both ends. The full time path fails the tolerance by a large margin. The two finite interior readbacks are not a proof of obstruction to a different physical development.

Use `.github/workflows/larger-6b811939-osc-frozen-metric.yml` at `a3dab26c9891ae18190a63431f483ad55e7f6389`. Sections 0 and 1 used 50/66 radial steps and 151/203 angular labels for fitting. Independent evaluations used 100/132 steps and 303/407 labels. The two out-of-tree state ZIP SHA256 values are `9a9592ca24a56aad3349aeb0d61a60ad5a8a0316a09aff51a22d4005e8be449f` and `67686d54a8304f682f0b4854994fae17fafe537a49b3b09c246e940a5cb0366b`. Closed embedding, complete cap matching, and all-time reach of a replacement fit remain open.
