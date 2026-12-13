# R3087. A full family of thick implicit surfaces with a two-jet metric test

Use any of the thick movies of R3006, R3010 or R3046, including their material reparametrizations of R3030 where applicable. Write $F_t$ for the starting movie, $g$ for its fixed initial metric, $n$ for the outward normal, and $\rho_t$ for signed distance, positive outside. Let
$$
 \eta_t(y)=10^{-9}\sum_{i+j+k\le4} a_{ijk}(t)
 \cos(1.45i y_1)\cos(1.45j y_2)\cos(1.45k y_3)
$$
with nonnegative integer indices, continuous coefficients and $\sum |a_{ijk}(t)|\le450$. Take all coefficients zero at the initial and final times and wherever the original marked positions or meshes are required. Then the **entire** family of moving surfaces
$$
                 \rho_t(y)=\eta_t(y)
$$
has reach $>.330696>.1D_0$. It has material parametrizations continuous into spatial $C^2$ retaining the original maps at every zero of the coefficient vector, hence the same initial metric and endpoint displacement witnesses. A formula involving only the first two jets of $F_t$ and values and first derivatives of $\eta_t$ at $F_t$ predicts the directional squared lengths of such a parametrization to **less than $.000001$ ppb**, uniformly. This gives a class to optimize under a single coefficient bound. The metric tolerance itself requires a successful choice of coefficients.

**Two tangent balls.** More generally suppose $F$ is a compact connected embedded $C^2$ surface of reach at least $R$, and $|\eta|\le d<R$, $|\nabla\eta|\le b<1$, $\|D^2\eta\|\le c$ in the ambient space. Each old unit normal ray with signed parameter in $[-d,d]$ has a unique new point, by strict monotonicity of $h-\eta(F+h n)$. Every new point is obtained this way. The zero set is a regular $C^2$ surface since $\rho$ is $C^2$ in the tube (R3030) and $|\nabla(\rho-\eta)|\ge1-b$ there. Its reach is at least
$$
                   \frac{1-b}{(R-d)^{-1}+c}.
$$
Indeed write $x=p+u n_p$, $y=q+v n_q$ for any two of its points over old surface points $p,q$. At $p\pm R n_p$ the signed distance is $\pm R$ by continuity from the open tube. Signed distance is globally 1-Lipschitz, using intersection of the joining segment with the old surface for opposite sides. Consequently
$$
 |y-(p\pm R n_p)|^2\ge(R\mp v)^2.
$$
Expanding both inequalities gives
$$
 |n_p\cdot(y-x)-(v-u)|\le
 \frac{|y-x|^2-(v-u)^2}{2(R-d)}.
$$
Now $v-u=\eta(y)-\eta(x)$. Subtract its linear term at $x$ and divide by $|n_p-\nabla\eta(x)|$. The absolute normal component of every new chord is at most its squared length divided by twice the asserted radius. This excludes two nearest points at any smaller distance by expanding their equal squared distances. No derivative of the old curvature enters.

For the trigonometric sum each product is an average of plane cosines of frequency norm at most $5.8$. Use
$$
 R=.3307,\qquad d=450\cdot10^{-9},\quad b=5.8d,\quad c=5.8^2d .
$$
The displayed reach bound exceeds $.330696$. The same conclusion holds for any other starting movie with this tube and $D_0<3.30696$, including a five-position reference once its starting movie has these bounds.

**Material labels.** The normal ray labels above give a $C^1$ embedding $Y=F+h n$. In physical tangent directions $v=dF\xi$ put $S=-dn$, viewed on the tangent plane, $B=v-hSv$, $a=\nabla\eta(Y)$. Implicit differentiation gives
$$
             |dY\xi|^2=|B|^2+\left(\frac{a\cdot B}{1-a\cdot n}\right)^2.
$$
To obtain spatial $C^2$ maps, replace $n$ in the parametrization by the normalized vector $N_\epsilon$ of six centered distance differences of R3058 at $F$, now using $\rho_t$. Solve
$$
       (\rho_t-\eta_t)(F+zN_\epsilon)=0,\qquad |z|\le2d .
$$
On the compact smaller tube the signed distance derivatives through order two are jointly continuous by the normal coordinate argument of R3030. Thus $N_\epsilon\to n$ uniformly in spatial $C^1$ by writing the differences and their derivatives as averages. The scalar derivative in $z$ converges uniformly on this search interval to $1-\nabla\eta_t(F+zn)\cdot n\ge1-b$. The root therefore exists uniquely for small enough $\epsilon$, and converges in spatial $C^1$ to $h$, uniformly in time. Each new parametrization is spatially $C^2$ with continuous dependence in that topology. It is an embedding by openness of compact $C^1$ embeddings and compactness of the original time family of ray labels. It covers the whole connected zero set by openness and compactness. At $\eta_t=0$ the exact root is zero. Reach belongs to this common image, so even large second derivatives of $N_\epsilon$ do not incur any tube cost.

**Test at the old labels.** Put $f=\eta(F)$, $a_0=\nabla\eta(F)$ and $h_1=f/(1-a_0\cdot n)$. For each $g$-unit $\xi$ use
$$
      |v|^2-2h_1\langle v,Sv\rangle + f^2|Sv|^2+(a_0\cdot v)^2 .
$$
In fact $|h-h_1|\le cd^2/[2(1-b)]$, $|h-f|\le bd$, $|a-a_0|\le cd$ by Taylor's formula. With $K=1/R$, the difference of the exact ray formula and this test in absolute value divided by $|v|^2$ is bounded by
$$
 \frac{Kcd^2}{1-b}+2K^2bd^2+
 \left(b+\frac{b(1+Kd)}{1-b}\right)
 \frac{cd+bKd+b^2}{1-b}< 3\cdot10^{-16}.
$$
For the last term subtract the two scalar normal components before factoring the difference of squares. Here $|v|^2<1.001$ by the starting bounds. Taking the additional uniform squared length error of the six-difference labels below $5\cdot10^{-16}$ proves the claim. A strictly successful test with this reserve would suffice without evaluating signed distance at the metric test points. An explicit implementation still needs to select a sufficiently small difference step, or certify convergence of those labels. This construction uses functions of the moving world point. A fit using functions of the initial material point alone does not certify these surfaces.
