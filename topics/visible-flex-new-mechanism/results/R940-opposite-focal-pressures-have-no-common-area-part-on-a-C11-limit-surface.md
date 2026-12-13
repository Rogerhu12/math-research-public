# Opposite focal pressures have no common area part on a $C^{1,1}$ limit surface

**Proved.** There is a universal fourth-order deficit for the most negative Gauss curvature compatible with a given reach. We use it to separate the area parts of two opposed pressures, even if their supports are dense in the same patch. This is a local result for the [fixed-middle positive-floor question](./R940-a-positive-floor-forces-positive-area-of-double-contacts-or-opposite-saturation-in-the-limit-family.md). It does not separate singular pressures.

## An area deficit on every small disk

Let $S$ be a compact embedded $C^{1,1}$ surface of reach at least $r>0$. There are absolute constants $c,\rho_0>0$ such that, for every $p\in S$ and $0<\rho\le \rho_0 r$,
$$
         \int_{S\cap B_\rho(p)} (1+r^2 K)\,dA
                             \ \ge\ c\rho^4/r^2 .                       \tag{1}
$$
Use the a.e. Gauss curvature $K$. The integrand is nonnegative by the two principal curvature bounds. A small disk on a smooth saddle attaining $K=-1/r^2$ at a stationary point of $K$ exhibits the fourth power when the second derivatives of $K$ stay bounded.

Scale to $r=1$ and work over the tangent plane. The normal ball test gives graph disks of uniform size with bounded second derivatives, zero slope at the base and $|Df(x)|\le C|x|$. Indeed the normals satisfy $|N(p)-N(q)|\le|p-q|$ by the two opposing ball comparisons. One can continue the local graph along radial segments up to a fixed small radius by this angle control, and vertical double sites are excluded by the ball inequality. The curvature bound in these uniformly transverse charts bounds $D^2 f$ almost everywhere. A graph disk of planar radius $\eta=\rho/2$ suffices.

If (1) failed there would be such graphs, possibly on different surfaces, with $\eta\to0$ and
$$
                    \int_{|x|<\eta}(1+K)\,dx=o(\eta^4).
$$
Take $f(0)=0$, use $u(z)=f(\eta z)/\eta^2$ on the unit disk, and put
$$
       v=\nabla u,\quad A=D^2u,\quad
       G=I+\eta^2 v\otimes v,\qquad
       B=\frac{G^{-1/2}A G^{-1/2}}{\sqrt{1+\eta^2|v|^2}}.
$$
The eigenvalues of $B$ are in $[-1,1]$ and $\det B=K(\eta z)$. Write $|\cdot|$ for Frobenius norm on matrices. Since
$$
   2(1+\det B)=(2-|B|^2)+(\operatorname{tr} B)^2
$$
with both terms nonnegative, the bounds on $A,v$ and $A-B=O(\eta^2)$ give
$$
       \|\Delta u\|_{L^2}=o(\eta),\qquad
       \big\|\,|A|^2-2\,\big\|_{L^1}=O(\eta^2).                          \tag{2}
$$

We show that on a smaller fixed disk $A$ is within $o(\eta)$ in $L^2$ of a **constant** trace-free symmetric involution. Subtract a solution of the Poisson equation with source $\Delta u$ and Hessian $L^2$ norm $o(\eta)$ to get a harmonic $h$. For example extend the source by zero outside the disk, convolve with the planar logarithmic fundamental solution and use the Fourier multipliers $\xi_i\xi_j/|\xi|^2$ of its second derivatives. The complex function $w=h_{11}-i h_{12}$ is holomorphic. By (2) and Cauchy–Schwarz,
$$
                         \|\,|w|^2-1\,\|_{L^1}=o(\eta).
$$
Its modulus converges uniformly to one on the disk of radius $3/4$, by the interior derivative bounds from its bounded $L^2$ norm and the displayed integral. There $\log|w|$ is harmonic with $L^1$ norm $o(\eta)$. Thus on the disk of radius $1/2$ its value and gradient are $o(\eta)$. The Cauchy–Riemann equations for a local logarithm give $w'=o(\eta)$ there. This proves the assertion using $w(0)/|w(0)|$.

Rotate the tangent coordinates separately on each disk so this constant involution is $J=\operatorname{diag}(1,-1)$. We have $\|B-J\|_{L^2}=o(\eta)$ on the half disk. In particular
$$
   (1-B_{11})+(1+B_{22})
       =\tfrac12\big[\,|B-J|^2+2-|B|^2\,\big]
$$
has integral $o(\eta^2)$. Both summands are nonnegative. Also $v-Jz\to0$ uniformly on smaller disks by bounded Lipschitz norms, $v(0)=0$ and $Dv\to J$ in $L^2$. Expanding $A=\sqrt{1+\eta^2|v|^2}\,G^{1/2} B G^{1/2}$ on the disk of radius $1/3$ now yields, writing $z=(x,y)$,
$$
 \begin{aligned}
       u_{11}&=1+\eta^2(3x^2+y^2)/2+o_{L^1}(\eta^2),\\
       u_{22}&=-1-\eta^2(x^2+3y^2)/2+o_{L^1}(\eta^2).
 \end{aligned}
$$
Applying $\partial_{22}$ to the first and $\partial_{11}$ to the second, then dividing by $\eta^2$, gives distinct distributional limits $1$ and $-1$ for the same derivatives. This proves (1).

## What the ambient pressure equation sees

Continue with $r=1$. Let $N$ be an oriented unit normal and $F_+,F_-$ finite positive measures on the unit tangent bundle. Write $\mu_\pm$ for their projections onto $S$. Use the [ambient variation](./R940-releasing-an-entire-normal-tube-at-zero-first-order-metric-price.md)
$$
       L_s(V)=-N\cdot DV N+2u\cdot DV u-s N\cdot D^2V[u,u],
                 \qquad s=\pm1 .
$$
Suppose the pressure equation on an open patch has the following bound for all smooth compactly supported ambient fields there:
$$
   \left|\sum_s\int L_s(V)\,dF_s\right|
         \le C\big(\sup_S |V|+\sup_{p\in S,\ w\in T_pS,\ |w|=1}
                                      |w\cdot DV(p) w|\big).           \tag{3}
$$
This allows the full bounded metric and position stresses. Then the absolutely continuous parts of $\mu_+,\mu_-$ relative to $dA$ are mutually singular on the patch. The assertion holds at all radii by dilation, with the corresponding factor $r$ on $D^2V$ in $L_s$.

Here are the estimates at the scale of (1). Denote by $d$ the signed distance with $\nabla d=N$ on $S$, by $d_\eta$ its convolution with a smooth nonnegative radial probability kernel of radius $\eta$ strictly positive on the half ball, and put $m=\nabla d_\eta/|\nabla d_\eta|$ near $S$. At points of $S$,
$$
 \begin{aligned}
  d_\eta=O(\eta^2),\quad &\nabla d_\eta=N+O(\eta),
      \quad N\cdot\nabla d_\eta=1+O(\eta^2),\\
  |Dm|=O(1),\quad &|D^2m|=O(1/\eta),\quad
  N\cdot Dm=O(\eta),\quad N\cdot D^2m=O(1).
 \end{aligned}                                                        \tag{4}
$$
Use the uniform Lipschitz gradient of $d$ in a smaller tube and $|\nabla d|=1$. In the last estimate contract first with $m$, using $|m|=1$, and then with $N-m=O(\eta)$.

Test (3) with $V=\chi d_\eta m$, using a fixed nonnegative cutoff $\chi$ in this smaller tube equal to one on a relative compact subpatch. Both terms on the right are $O(\eta^2)$ by (4). In the pressure,
$$
   L_s(V)=\chi\big[-1-s D^2d_\eta[u,u]\big]
                -2s\,\partial_u\chi\,\partial_u d_\eta +O(\eta^2).      \tag{5}
$$
The cutoff derivative here can be handled without any assumed mean cancellation of $\partial_u d_\eta$. First take $\chi=1$ and no spatial localization when (3) holds on the whole surface, so this term vanishes. The localized case is treated below.

At an a.e. foot of $S$ write $B=D_SN$ in the physical tangent plane. At $y$ at signed height $t$ above that foot put $u_T$ equal to the orthogonal projection of the original $u$ to the foot tangent. The eigenvalues of $D^2d$ there in principal directions are $\kappa/(1+t\kappa)$ for $\kappa$ an eigenvalue of $B$, with zero normal eigenvalue. These a.e. formulas follow by differentiation of the normal coordinates, bi-Lipschitz on smaller patches. The identity
$$
             \frac{1}{1-st}+\frac{s\kappa}{1+t\kappa}
                     =\frac{1+s\kappa}{(1-st)(1+t\kappa)}
$$
and positivity of the extra normal contribution give
$$
  1+s D^2d_\eta[u,u]+C\eta^2
     \ \ge\ c_1\int K_\eta(y-p)
                      \langle (I+s B)u_T,u_T\rangle\,dy\ \ge0 .          \tag{6}
$$
Indeed the convolution average of $1/(1-st)$ is $1+O(\eta^2)$ since the average of $t$ is $O(\eta^2)$. Here $K_\eta$ is the smoothing kernel.

For the cutoff term in (5) take $\chi$ to be a square of a smooth cutoff. Set
$$
        E_s(p,u,\eta)=1+sD^2d_\eta[u,u]+C\eta^2,\qquad
        A(\eta)=\sum_s\int \chi E_s\,dF_s .
$$
Differentiating the scaled convolution in its scale gives
$$
 \left|\partial_\eta \partial_u d_\eta(p)\right|
    =\left|\int K_1(z)\,z\cdot(D^2 d(p+\eta z)+sI)u\,dz\right|
    \le C'\big(\sqrt{E_s(p,u,\eta)}+\eta\big).
$$
Here the added constant integrates to zero. In the tangent directions use
$(\kappa/(1+t\kappa)+s)^2\le C'(1+s\kappa+t^2)$ and (6), and in the normal direction $|u\cdot\nabla d(p+\eta z)|=O(\eta)$. The differentiation is justified by the Lipschitz gradient and the a.e. second derivative, or by smooth approximation. Since $\partial_u d(p)=0$, integrating from zero and using $|\partial_u\chi|\le C'\sqrt\chi$ yields from (3) and (5)
$$
           A(\eta)\le C'\eta^2+C'\eta\sqrt{\sup_{0<\ell\le\eta} A(\ell)}.
$$
Taking the supremum on the left at all smaller scales gives $A(\eta)=O(\eta^2)$ as well for local tests.

Let $\kappa_1\le\kappa_2$ be the two eigenvalues of $B$, and set $W_+=1+\kappa_1$, $W_-=1-\kappa_2$. By (6), on any smaller patch $U$,
$$
     \sum_s \int_{p\in U}\int_{S\cap B_\eta(p)}
                             W_s(y)\,dA_y\,d\mu_s(p)=O(\eta^4).         \tag{7}
$$
In fact apply (6) at radius $8\eta$. Each such foot has a full interval $|t|\le\eta$ where the kernel is bounded below by a constant times $\eta^{-3}$ and the Jacobian of normal coordinates is bounded below. Also $|u_T|\ge 1/2$ and $\langle(I+sB)u_T,u_T\rangle\ge W_s|u_T|^2$.

## Excluding common area

If the asserted mutual singularity failed, choose a measurable $E\subset U$ of positive area and $b>0$ with $\mu_s\ge b\,1_E dA$ for both signs. Since $1+K\le W_++W_-$ by $(1+\kappa_1)(1-\kappa_2)\ge0$, we obtain
$$
               \int_E\int_{S\cap B_\eta(p)} (1+K(y))\,dA_y\,dA_p
                                      \le C_E\eta^4 .                 \tag{8}
$$
The lower bound of order $\eta^4$ alone does not contradict (8) at this scale.

Choose a compact $E'\subset E$ of positive area on which the density of $E$ tends uniformly to one. This follows from area differentiation in the graph charts and restricting to a subset of uniform convergence, equivalently using dyadic radii and the uniform area bounds. For any fixed $0<\epsilon<1$, all sufficiently small $\eta$, and every $y\in S$ at distance below $\eta$ from $E'$, the area of $E\cap B_{\epsilon\eta}(y)$ is at least $c_2\epsilon^2\eta^2$ with an absolute $c_2>0$. Indeed this ball is in the $2\eta$ ball about a point of $E'$ and the omitted area there is $o(\eta^2)$ uniformly. Applying (8) at $\epsilon\eta$ and exchanging the integrals gives
$$
        \int_{\{y\in S:\ \operatorname{dist}(y,E')<\eta\}} (1+K(y))\,dA_y
                                  \le C'_E\epsilon^2\eta^2.
$$
On the other hand (1) integrated over $E'$ at radius $\eta$, and the upper area bound $C\eta^2$ for every ambient ball on the surface, bound the same quantity below by $c_3\operatorname{area}(E')\eta^2$. Taking $\epsilon$ small gives the contradiction.

This proves the pressure assertion. In particular, even in the absence of separated contacts, a positive-area limit set defined by approaching critical chords cannot be identified with an area set carrying both signs of pressure. The unresolved possibilities include singular common pressure and its interaction with other contacts.
