# The entire arclength clock and the quarter shift test with only a half turn

**Proved.** In the physical parallel construction one may drop all the mirrors. The following formulas give the phase origin on every parallel, the full common metric test, and a registration bound requiring only a material half turn realized by one ambient half turn. The registration bound allows different orbit centers and has a finite dual certificate using at most three orbits per rigid sign.

## 1. Removing the integration constant

Use the coordinates and symbols of the [two-field criterion](R940-the-normal-speed-and-one-angular-primitive-determine-the-entire-rotational-metric-error-on-a-closed-sphere.md). Allow arbitrary $\pi$-periodic physical fields $\rho,z$ smooth away from the poles with regular pole expansions on each end
$$
 \rho=B s+s^3 U,\qquad z=H_\pm+s^2 V,\qquad s=\sin t,
$$
where $U,V$ are smooth in $s^2,\theta$, $B>0$ and $V(0,\theta)$ has only the constant, cosine-two and sine-two terms. Still require an actual embedding, for instance by the same strict central polar angle test when the two heights straddle zero. For $\pi$-periodic functions denote by $\langle\ \rangle$ the unweighted angular average and by $\mathcal I$ the mean-zero periodic primitive of the mean-subtracted input. With $R=\langle L\rangle$, put
$$
 \begin{split}
 Q&=\mathcal I(L_t-(R'/R)L)-\sigma,\qquad W=Q-\langle Q\rangle,\\
 \Theta&=\theta+\mathcal I(L/R)+\gamma(t),
 \qquad \gamma'=-\langle Q\rangle/R .
 \end{split}                                                           \tag{1}
$$
Here $L=|X_\theta|$, $\sigma=X_t\cdot X_\theta/L$. Then $R\,d\Theta=L\,d\theta+(\sigma+W)dt$. Indeed differentiation of the mean-zero primitive commutes with $\partial_t$, and the mean of $L_t-(R'/R)L$ is zero. This is the unique choice up to a global angle which normalizes $\langle W\rangle=0$. The same squared speed $A=|X_t|^2-\sigma^2$ and formula (3) of the linked result give the complete relative Gram spectrum for comparison with $b^2dt^2+R^2d\Theta^2$. In particular $A=b^2$, $W=0$ suffice for the exact metric. Conditions $b(0)=b(\pi)=B$ and smooth even polar germs on $b$ ensure regular comparison poles.

At either pole $L/s=B+O(s^2)$ and $\sigma=s^2$ times a smooth function of $s^2,\theta$ by the expansions. Thus $\gamma$ has a smooth even germ at each pole, with possibly distinct limiting rotations. The material angle differs from the world azimuth plus the limiting rotation by $s^2$ times a smooth angular remainder. This gives the $C^2$ material chart including both poles. A shift by $\pi$ in $\Theta$ is always a shift by $\pi$ in world azimuth. No matching of the origins of the two polar charts is necessary.

## 2. Four positions on one parallel

More generally take any compact marked position $X$ and an order-four label map $T$ with $X(T^2p)=J^2X(p)$ for all labels, where $J$ is ambient positive quarter rotation about the vertical axis $e$. Set $Y=J^{-1}X\circ T$. Write $x,y$ for the horizontal components of $X(p),Y(p)$, and $z,z'$ for their heights. Define
$$
 a=|x|^2+|y|^2,\quad h=x\cdot y,\quad d=(z-z')/2,\quad m=(z+z')/2.
$$
For every orbit selected as a test put
$$
 B_{\epsilon,p}(u)=a-|h|(1+\epsilon u)+2d^2(1+u),
 \qquad \epsilon=\pm1,\quad -1\le u\le1 .
$$
For a nonempty finite set $P$ of tests the squared marked distance satisfies
$$
 \boxed{\displaystyle
  \delta_{\rm mat}^2\ \ge\
   \min_{\epsilon=\pm1}\ \min_{-1\le u\le 1,\ c\in\mathbb R}
   \max_{p\in P}\{B_{\epsilon,p}(u)+2(1-u)(m_p-c)^2\}.}                  \tag{2}
$$
In this formula the marked distance compares $X$ and $X\circ T$. The same estimate holds with a compact continuum of tests. The variable $c$ may be confined to the range of the orbit means. With $v=(1-u)c$ this is a convex minimization for each rigid sign since the quadratic is $2(v-(1-u)m)^2/(1-u)$ with its continuous value zero on that restricted domain at $u=1$. The signed height test of the [alternating waist](R940-signed-height-across-the-alternating-waist-under-all-rigid-alignments.md) is recovered when the collection is reflection paired in height.

For the proof take any orthogonal alignment $O$ and translation $b$, with $u=e\cdot Oe$, $\epsilon=\det O$. In the four-label orbit the centers of both position lists equal $m e$. Half turns cancel every horizontal-vertical cross moment. The horizontal cross matrix is
$$
                 (xy^\top+J y x^\top J^\top)/2=h I_2/2 ,
$$
where $J$ here acts in the horizontal plane. This follows by expanding the two entries of each vector, since the next pair is $(Jy,Jx)$, and the following two pairs have the opposite horizontal signs. The centered vertical cross moment is $-d^2$. Therefore the mean squared residual is
$$
 a+2d^2(1+u)-h(O_{11}+O_{22})+|b+m(Oe-e)|^2 .
$$
For either sign $|O_{11}+O_{22}|\le1+\epsilon u$ by the axis-angle formula applied to $\epsilon O$. The absolute value in $B$ allows either sign of the horizontal cross moment. Finally project $b$ onto the line generated by $Oe-e$, writing its component as $-c(Oe-e)$. The squared residual from the centers is then at least $2(1-u)(m-c)^2$, also at $u=1$ where the component vanishes. Taking the maximum proves the bound.

## 3. A sparse lower certificate

For fixed $\epsilon$ the minimum in (2) equals
$$
 \max_{\lambda_p\ge0,\ \sum\lambda_p=1}
 \min\left\{ \sum_p\lambda_p B_{\epsilon,p}(1),
             \sum_p\lambda_p B_{\epsilon,p}(-1)+4\operatorname{Var}_\lambda(m)
      \right\}.                                                       \tag{3}
$$
Three nonzero weights suffice. Indeed for fixed weights the optimal $c$ is the weighted mean of $m$. The remaining expression is affine in $u$ and minimized at an endpoint. This already proves the lower certificate direction. For equality minimize the maximum of the convex functions of $(u,v)$ above but use the larger domain $-1\le u<1$, arbitrary $v$, and the single point $(1,0)$ with the indicated values. One can first restrict to $u\le1-\eta$ for $\eta>0$. At a minimizer the convex hull of the active gradients meets the negative normal cone of the strip. Otherwise strict separation gives a feasible direction lowering every active function, and hence the maximum, by differentiability and finiteness. By planar Carathéodory at most three active gradients are needed. Their weights give a convex combination minimized at this point, proving equality on the strip with $1-\eta$ in place of the upper endpoint. Let $\eta$ decrease to zero. The bounded interval of possible optimal $c$ gives convergence of the primal minima by continuity, and a subsequence of the three weights converges to weights on at most three tests. This proves (3). Compact continuous data can be handled by finite uniform approximations of the orbit coefficients, followed by compactness of the three selected tests and weights.

In particular when $h=x\cdot y\ge0$ and $u=1$ for the proper sign gives the smaller optimum in (2) with **all** labels tested, the bound is exact. The identity alignment of $X$ with $Y$ gives precisely $\max_p B_{+,p}(1)$. Neither the phase construction nor this certificate by itself supplies a change of unmarked image.
