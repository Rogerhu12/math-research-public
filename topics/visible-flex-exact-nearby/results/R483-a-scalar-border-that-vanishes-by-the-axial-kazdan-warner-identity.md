# R483. A scalar border which vanishes at every true closed solution

Let a smooth rotational material sphere have two marked poles and let $v$ be a threefold centered scalar trial, with $r=\sqrt{2v}>0$, $W=2v-|\nabla_gv|^2>0$, and $s=W/r^2$. Write
$$
 \bar g=r^{-2}(g-dr^2),\qquad F=\det_g(\nabla_g^2v-g)-K_gW .
$$
Then $K_{\bar g}-1=-F/s^2$ by [R482](R482-the-northern-scalar-mean-row-follows-from-threefold-spherical-holonomy.md). This identity holds off the solution set.

**Proved.** There is a canonical threefold-invariant real vector field $X$ on $\bar g$ determined by its conformal structure and the two ordered poles. For $\mu=\operatorname{div}_{\bar g}X$, any solution of the augmented whole-sphere equation $F=-\lambda s^2\mu$ has $\lambda=0$. There is a second choice of the border using the values of one harmonic coordinate, without differentiating $\mu$. It has the same vanishing property. At a genuine threefold star-shaped sphere either normalized border has absolute pairing exactly $8\pi/3$ with the axial-center Jacobi vector in the self-adjoint equation of [R476](R476-a-globally-self-adjoint-centered-potential-jacobi-operator-with-fixed-turning-circles.md).

## A conformal identity on the punctured sphere

Choose an oriented conformal coordinate $\zeta$ on the Riemann sphere of $\bar g$ which sends the southern pole to $0$ and the northern pole to $\infty$. Existence follows from genus-zero uniformization. The freedom in the choice is multiplication by a nonzero complex constant. Thus
$$
 H=\log|\zeta|,\qquad \phi=\arg\zeta,\qquad X=\partial_H
$$
define $H$ up to one additive constant and $X$ intrinsically. The angle $\phi$ has period $2\pi$. The field extends smoothly over the two poles and is invariant under the material dihedral action. Reflections conjugate $\zeta$ and multiply it by a constant, which also preserves $X$. Equivalently, $H$ is the solution up to a constant of the linear Green equation with masses $+2\pi$ and $-2\pi$ at the respective poles for the Laplacian $\Delta=\operatorname{div}\nabla$. In volume-form notation this means $\Delta_{\bar g}H\,dA_{\bar g}=2\pi(\delta_S-\delta_N)$. Its gradient does not vanish on the punctured sphere. There
$$
 X=\nabla_{\bar g}H/|\nabla_{\bar g}H|^2 .
$$

Write $\bar g=e^{2f}(dH^2+d\phi^2)$. Then $\mu=2f_H$ and $K_{\bar g}=-e^{-2f}(f_{HH}+f_{\phi\phi})$. Integration in the cylinder yields
$$
 \int K_{\bar g}\mu\,dA_{\bar g}
 =-\left[\int_0^{2\pi}(f_H^2-f_\phi^2)\,d\phi\right]_{H=-\infty}^{H=+\infty}
 =0.
$$
Indeed smoothness in $\zeta$ and $\zeta^{-1}$ gives $f_H\to+1,-1$ at the respective ends and $f_\phi\to0$. Also $\int\mu\,dA_{\bar g}=0$ by divergence. This is the axial form of the Kazdan–Warner identity. The cylinder computation gives it directly in the centered coordinates. See [Kazdan and Warner, *Curvature functions for compact 2-manifolds*, Annals of Mathematics 99 (1974), §8, Theorem 8.8](https://annals.math.princeton.edu/1974/99-1/p02) and the [authors’ PDF, equation (8.10)](https://www2.math.upenn.edu/~kazdan/642S16/KW-Gauss1-Annals1974.pdf#page=21). In particular $\mu$ cannot vanish identically.

For any trial write $K_{\bar g}=1+\lambda\eta+E$. One always has
$$
  \lambda\int\eta\mu\,dA_{\bar g}=-\int E\mu\,dA_{\bar g}.
$$
With $\eta=\mu$, the homogeneous error case forces $\lambda=0$, while in general $|\lambda|\le\|E\|_{L^2(dA_{\bar g})}/\|\mu\|_{L^2(dA_{\bar g})}$. These are complete-sphere statements. A projection of $E$ to a finite set of Fourier modes cannot be substituted for $E$.

## A weight needing only one harmonic scalar

Let $H_0$ be determined by $\int\tanh(H-H_0)\,dA_{\bar g}=0$. Existence and uniqueness follow from strict monotonicity and the limits at $H_0=\pm\infty$. Set $\eta=-2\tanh(H-H_0)$. This is smooth over the poles and independent of the additive freedom in $H$. Since $XH=1$, integration by parts gives
$$
 \int\eta\mu\,dA_{\bar g}
 =2\int\operatorname{sech}^2(H-H_0)\,dA_{\bar g}>0 .
$$
Thus $F=-\lambda s^2\eta$ again forces $\lambda=0$. The derivative of this moving weight with respect to the scalar trial is multiplied by $\lambda$ in the augmented equation, so that term vanishes at a true zero.

One can instead freeze a weight $\eta_*=-2\tanh(H_*-c)$ for a known two-pole trial coordinate $H_*$ and a fixed real $c$. The precise requirement on a neighbourhood is a positive lower bound for $\int\eta_*\mu(v)\,dA_{\bar g(v)}$. For example, if both gradients in the actual metric satisfy $|\nabla(H-H_*)|\le a|\nabla H_*|$ on the punctured sphere for $a<1$, then
$$
 \int\eta_*\mu\,dA_{\bar g}\ \ge\
 {2(1-a)\over(1+a)^2}\int\operatorname{sech}^2(H_*-c)\,dA_{\bar g}.
$$
Indeed the integrand after integration by parts is $2\operatorname{sech}^2(H_*-c)\langle\nabla H_*,\nabla H\rangle/|\nabla H|^2$. In contrast, closeness of metric tensors in $C^0$ alone does not bound $\mu$ in $L^2$. Multiplying a round metric by $e^{2f}$ with small-amplitude $f$ supported in a finite cylinder preserves $X$ and changes its divergence by $2Xf$, which can have arbitrarily large $L^2$ norm.

## Exact pairing with the physical axial gauge

At a genuine centered solution the radial development $Y=(X_{\rm surf}-O)/r$ is the degree-one spherical development of $\bar g$. Choose the sign of the vertical coordinate $y=Y_z$ so that it increases from the southern to the northern pole. The two poles go to the two different fixed points of the threefold target rotation. In the round metric $H=\operatorname{arctanh}y+\mathrm{constant}$. The above area normalization therefore gives $\tanh(H-H_0)=y$, $X=\nabla_{\bar g}y$ and $\mu=\Delta_{\bar g}y=-2y$. Both choices of $\eta$ coincide.

The change of axial center gives the Jacobi vector $U=ry$ up to orientation. Since $dA_{\bar g}=\sqrt W\,r^{-3}dA_g$, the border column $-s^2\eta$ in $F$ has pairing in the normalized linearized equation
$$
 \int U\,{-s^2\eta\over W^{3/2}}\,dA_g
 =-\int y\eta\,dA_{\bar g}
 =2\int_{\mathbb S^2}y^2\,dA_{\rm round}
 ={8\pi\over3}.
$$
This removes the axial cokernel direction provided the underlying linearized sphere has only that obstruction in the symmetry class. It does not establish this last kernel count. In the conformal direct-scalar evolution with $T=2w^2v-p^2-v_\theta^2$, the added term in the numerator of $p_\tau$ is $-\lambda T^2\eta/(4v^2)$. Any border confined to a smaller band or chosen as an unrelated fixed radial function needs its own nonzero pairing. The lemma supplies a continuum scalar equation in which an auxiliary Newton parameter cannot persist at a true solution. A complete regular solution, all-frequency invertibility and the geometric bounds of the topic remain to be proved.
