# Reusing the existing meridian inverse after radius loss and computing mixed fifth work from physical two-jets

The [two principal-phase tests](R935-two-radial-fifth-order-tests-for-all-phases-of-each-mixed-octic-ray.md) use the normalized true first fields and full regular second and third fields on one octic. The following two formulas apply to their directed evaluation. They establish estimates and exact reductions; the scalar signs still require computation.

## An inverse on a smaller analytic ellipse from its known norm on a larger one

Let $X_r$ be the equator-even Chebyshev space with norm $\sum_n|u_n|r^n$, $1<r<R$, and write $A=I-T_k V+B$ for the meridian operator. Here $T_k$ is the normalized positive Green matrix, $V$ is multiplication by the regular potential including $k^2-1$, and $B$ is zero or the constant equatorial border $B u=u(0)1$. Suppose $A$ is known invertible on $X_R$ with norm bound $M_R$ for its inverse. Write $P_N$ for projection onto indices at most $N$, $Q_N=I-P_N$. Each Green column indexed by $j$ has support in $0,\ldots,j$. Thus $Q_N T_k=Q_N T_k Q_N$. The column-tail norm estimate of the [validated Green inverse](../scripts/r935_validated_chebyshev_inverse_of_the_regular_polar_meridian_equation.py) gives
$$
 \|Q_N T_k V Q_N\|_{X_r}\le \tau_k(N+1,r)\|V\|_{X_r}=\kappa .
$$
Take any even $N\ge2$ with $\kappa<1$. Given $h\in X_r$, solve $w-Q_N T_k VQ_N w=Q_Nh$ in the high subspace by a Neumann series. Then $\|w\|_r\le\|h\|_r/(1-\kappa)$ and $h-Aw$ is a polynomial of degree at most $N$, since the border lies in the low subspace. More precisely $h-Aw=P_N h+P_N T_k Vw-Bw$. Therefore with $K=\|T_k\|_{X_r}\|V\|_{X_r}+\|B\|_{X_r}$,
$$
 u=w+A_R^{-1}(h-Aw),\qquad
 \|u\|_r\le \left[\frac1{1-\kappa}
      +M_R(R/r)^N\left(1+\frac K{1-\kappa}\right)\right]\|h\|_r .
$$
Here we used the finite polynomial inequality $\|p\|_R\le(R/r)^N\|p\|_r$. This gives a bounded right inverse. The Green operator is compact on $X_r$, since its high-input column norms tend to zero; $V$ is bounded and the border has finite rank. Hence $A$ has index zero, surjectivity implies injectivity, and the displayed bound is for the actual inverse. The argument permits a common bound over a parameter rectangle and costs no new finite-section inverse proof on the smaller ellipse. The border norm is one in the stated constant convention. The same bound with $\|B\|$ and $N$ covering its image works for a fixed polynomial border.

## The fifth functional uses only two-jets and one scalar angular denominator

In an oriented material chart let $F_i=\partial_i F$, $N=F_1\times F_2$, $J_{ij}=N\cdot F_{ij}$. With the positive choice for the second fundamental form,
$$
 C=(H G^{-1}-G^{-1}II G^{-1})\sqrt{\det G}=\frac{\operatorname{adj}J}{\det G}.
$$
Indeed in two dimensions $H G^{-1}-G^{-1}II G^{-1}=(\operatorname{adj}II)/\det G$ and $II=J/\sqrt{\det G}$. Use any positively oriented round-orthonormal frame $e_1,e_2$ on the unit material sphere, denoting by $F_i,d^2F_{ij}$ its first derivatives and sphere covariant Hessians. The same formula then gives the density relative to round area. Connection terms in $d^2F$ are tangent to $F$ and vanish after dotting with $N$. The formula is intrinsic under rotation of the material frame.

On the true cubic-compatible jet let $F(t)=F_0+tF^{(1)}+t^2F^{(2)}+t^3F^{(3)}$ and use $F^{(0)}=F_0$. Then $\det G(t)=\det g+O(t^4)$. Because the $2$ by $2$ adjugate is linear, the two stress coefficients $S_1,S_2$ of $\partial_t C$ are exactly
$$
 S_1=\frac{2\operatorname{adj}J^{(2)}}{\det g},\qquad
 S_2=\frac{3\operatorname{adj}J^{(3)}}{\det g},\qquad
 J^{(d)}_{ij}=\sum_{a+b+c=d}
 (F^{(a)}_1\times F^{(b)}_2)\cdot d^2 F^{(c)}_{ij}.
$$
Consequently the radial fifth work is the round-area integral of
$$
 \frac{2\operatorname{adj}J^{(2)}:Q(F^{(2)})
       +3\operatorname{adj}J^{(3)}:\mathcal B(F^{(1)},F^{(2)})}{\det g}.
$$
This formula only needs second spatial derivatives of the three known displacement fields and of the reference position. It uses no fourth-order field. For a smooth ambient extension $f$ of any Cartesian component on the material sphere, evaluate its round Hessian directly as
$d^2_{S^2}f(e_i,e_j)=D^2 f(e_i,e_j)-\delta_{ij}\, n\cdot D f$.
This avoids division by the circular orbit radius on each cap.

Take polar angle $\theta$, $z=\cos\theta$, $\phi$ azimuth, $S=1-z^2$, $R^2=U(z^2)$, $T=-zR+S R_z$. In the unit meridian and parallel frames, the derivatives of $X=(a_x R\sqrt S\cos\phi,a_y R\sqrt S\sin\phi,a_z z)$ are $(-a_x T\cos\phi,-a_y T\sin\phi,-a_z\sqrt S)$ and $(-a_x R\sin\phi,a_y R\cos\phi,0)$. Thus
$$
 \det g=R^2\big[a_x^2a_y^2T^2+Sa_z^2(a_y^2\cos^2\phi+a_x^2\sin^2\phi)\big]
       =A(z)+B(z)\cos(2\phi)>0 .
$$
At either pole the value follows by the limit in this frame, and the strictly positive octic profile gives immersion everywhere. On each fixed latitude the numerator is a trigonometric polynomial of degree at most 89. Indeed the Cartesian component frequencies of $F^{(0)},F^{(1)},F^{(2)},F^{(3)}$ are at most $1,14,29,44$. Derivatives in this frame preserve the angular frequency of each scalar component: in the open cylinder their coefficients in $\partial_\theta,\partial_\phi$ and in second derivatives depend only on $\theta$, and the polar limit preserves the same bound. Hence $J^{(2)},J^{(3)}$ have degrees at most $31,46$, and $Q(F^{(2)}),\mathcal B(F^{(1)},F^{(2)})$ at most $58,43$.

Set $D_0=\sqrt{A^2-B^2}>0$ and $h=-B/(A+D_0)$. The usual geometric series gives the exact angular averages
$$
 \frac1{2\pi}\int_0^{2\pi}\frac{e^{im\phi}}{A+B\cos(2\phi)}\,d\phi
 =\begin{cases}h^{|m|/2}/D_0,&m\text{ even},\\0,&m\text{ odd}.\end{cases}
$$
In particular for $M>178$, $\phi_j=2\pi j/M$, and a numerator $N$ of degree at most 89 its exact weighted average is
$$
  \frac1{M D_0}\sum_{j=0}^{M-1}N(\phi_j)
         \left[1+2\sum_{d=1}^{44}h^d\cos(2d\phi_j)\right].
$$
This follows from finite discrete Fourier orthogonality; $89+88<M$ prevents wraparound. No truncation of the denominator's infinite Fourier expansion has been made. The remaining one-dimensional integral uses $dz$ on $[-1,1]$ since $d\Omega=\sin\theta\,d\theta\,d\phi$. The identity gives a direct way to control angular error for the full projected functional, including the coordinate-swapped second phase. A claimed sign still needs uniform radial enclosures or rigorous radial quadrature and accurate solves on the actual certified input.

