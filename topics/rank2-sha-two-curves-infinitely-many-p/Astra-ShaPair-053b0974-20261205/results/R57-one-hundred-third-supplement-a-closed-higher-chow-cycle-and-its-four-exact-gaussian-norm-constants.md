# A closed higher Chow cycle at the four original elliptic boundary points

Let $d=219,\ K=\mathbf Q(i)$, and keep the original $E:y^2=x^3-d^2x$, $P=(-144,1980)$, $Q=(507,10296)$. Work on $E^2$. Write $x$ for the elliptic abscissa, $T_0=(0,0)$, $T_\pm=(\pm d,0)$, and $R_0=T_0-Q$. In the notation of R57.101 the fixed curve
$$
 X=\psi^{-1}(j(C)-D)=C'-X_*
$$
has coordinates $(z,y)$ on the two elliptic factors. Here $z,y$ are *points* of $E$, and $A_*,B_*$ are the actual halves $2A_*=P-T_0,\ 2B_*=Q-T_+$. They are defined over $\mathbf Q(\sqrt{73})$, with $X_*^\sigma-X_*=(T_0,T_+)$ a deck transformation of $C'$. Thus $X$ is defined over $\mathbf Q$. Its two projections have degree two. Their deck transformations are
$$
  (z,y)\mapsto(z,R_0-y),\qquad
  (z,y)\mapsto(T_- -P-z,y).
$$
Translation by $g_0=(T_0,T_+)$ preserves $X$. Put $j_0(T)=((1+i)T,T)$, an elliptic embedding with $j_0(T_+)=g_0$.

On $E_K^2$ the following is a specific closed higher Chow chain of codimension two and degree one:
$$
 \Xi=(X,x(z))
     -(j_0E,x(T)-d)
     -((0,R_0)+j_0E,x(T)-d).                                    \tag{1}
$$
The coordinates on the last two curves use their displayed parametrizations. The boundary of the first pair is
$$
 2[g_0]+2[g_0+(0,R_0)]-2[0]-2[(0,R_0)] .
$$
Indeed the two points with $z=O$ have second coordinates $O,R_0$, are distinct, and the points with $z=T_0$ follow by translation by $g_0$. The two subtracted functions each have divisor $2[T_+]-2[O]$; their pushforwards cancel this boundary point for point. This proves closedness in the usual curve-and-function description of $\mathrm{CH}^2(E_K^2,1)$. It does not assert that the resulting class is indecomposable.

## Whole moving fibres of elliptic homomorphisms

For Gaussian integers $u,v$, not both zero, set $h(z,y)=uz+vy$, and $\mu=(1+i)u+v$. The weights of (1) give the following rational-function identity in the output point $R$ of $E$, for $\mu\ne0$:
$$
 \mathrm{Nm}_{h|X}x(z)(R)
   =c_{u,v}\,
     \mathrm{Nm}_{[\mu]}(x-d)(R)\,
     \mathrm{Nm}_{[\mu]}(x-d)(R-vR_0).                            \tag{2}
$$
The norm on the left is over the whole finite fibre of $h|X$; this map is nonconstant since $X$ is irreducible and ample. The other two maps are precisely the restrictions of $h$ to the two explicit curves in (1). The ratio in (2) has zero divisor because the pushforward of the boundary in (1) is zero, including its multiplicities. Thus it is a constant. If $\mu=0$, the last two curves are contracted, and $\mathrm{Nm}_{h|X}x(z)$ itself is constant. The same calculation after good reduction applies to nonconstant inseparable maps when the norm and pushforward use scheme multiplicities.

Here are all four fixed constants needed for (2), with the specified choice of $i$:
$$
 \begin{split}
 c_{1,0}&=-1/(4d^2),\qquad c_{0,1}=-1/2,\\
 c_{1,1}&=c_{1,i}=-1/(32d^6),\\
 c_{u,v}&=c_{1,0}^{Nu}c_{0,1}^{Nv}
       \bigl(-1/(4d^4)\bigr)^{\Re(\bar u v)+\Im(\bar u v)} .      \tag{3}
 \end{split}
$$

We justify the passage to all $(u,v)$. For a divisor $D'$ meeting the three curves properly and avoiding the four boundary points, form the product of the functions in (1) on the intersections, with their signed intersection multiplicities. This value depends only on the linear equivalence class whenever both chosen representatives obey these properness conditions. For their difference $\operatorname{div}f$, apply ordinary Weil reciprocity to the restriction of $f$ on each of the three curves. The resulting product of its four boundary values is one by (1). Over the algebraic closure one can represent an arbitrary divisor class by a difference of two sufficiently ample general divisors meeting these finite avoidance conditions and containing none of the curves. This defines a multiplicative functional on $\operatorname{Pic}(E^2)$, compatible with extension of the ground field. A general fibre $h^{-1}(R)$ reads exactly $c_{u,v}$, also when a contracted curve is avoided. This functional kills $\operatorname{Pic}^0(E^2)$: a difference of two general parallel fibres of either coordinate projection reads 1 by the constancy already proved by pushing the closed chain. Differences of such fibres generate the two summands of the full dual abelian variety. This proves factorization through the Néron--Severi group without assigning any value at an improper intersection. For the product polarization $h^*(O)$ has Hermitian matrix with diagonal $Nu,Nv$ and upper entry $\bar u v$. The two coordinate classes, together with the mixed parts of $h_{1,1}^*(O)$ and $h_{1,i}^*(O)$, give the two diagonal and two off-diagonal directions of integral Gaussian Hermitian matrices. Multiplicativity yields the last line of (3) from the four individual constants.

For $h=z$, its numerator is $x(R)^2$. The elementary formulas
$$
 x(T+T_0)=-d^2/x(T),\qquad
 x((1+i)T)=(x(T)-d^2/x(T))/(2i)
$$
give $\mathrm{Nm}_{[1+i]}(x-d)=-2id\,x$, hence $c_{1,0}$.
For $h=y$ compare leading terms at $R=O$. The two points of the fibre have first coordinates $O$ and $T_- -P$. The tangent of $X$ at $(O,O)$ has $dz/dy=-13/5$ in the common invariant differential; this follows from the two differentials of $\phi_1,\phi_2$ at $r=13/5$. Therefore
$$
 c_{0,1}=\frac{25}{169}\frac{x(T_- -P)}{x(R_0)-d}=-\tfrac12.
$$
Indeed $x(T_- -P)=-219+2d^2/75$, and $x(R_0)=-d^2/507$.

To compute both mixed constants, take $w=1,i,\ h=z+wy$, and set $z_*=t_+(A_*)=-t_-(B_*)$, where $t_\pm(U)=y(U)/(x(U)\mp d)$. Here $y(U)$ is the Weierstrass ordinate. On a general fibre $h=R$ the defining function of the curve is
$$
 \Phi_R(y)=t_+(A_*+R-wy)+t_-(B_*+y).
$$
Its poles are the two points with $z=-A_*,T_+-A_*$ and the two with $y=-B_*,T_--B_*$. They are distinct on a general fibre. Its zeros are the full curve intersection. By Weil reciprocity with $x(R-wy)$ on that elliptic fibre,
$$
 \begin{split}
 \mathrm{Nm}_{h|X}x(z)(R)
   ={}&x(A_*)x(T_+-A_*)\,x(R+wB_*)x(R-w(T_--B_*))\\
      &\cdot\left(\frac{-d/z_*+d/v_R}{z_*+v_R}\right)^2,
 \qquad v_R=t_-(B_*+w^{-1}R).
 \end{split}
$$
Use the addition formulas $t_+(A+T_0)t_+(A)=-d$ and $t_-(B+T_0)t_-(B)=d$. With uniformizer dual to the Néron differential at $O$, the leading coefficient of order $-2$ in this expression is $-16d^4w^2/(169\cdot73)$. In detail, $x(A_*)x(T_+-A_*)=dz_*^2$, $x(B_*)x(T_--B_*)=-dz_*^2$, and the squared derivative of $t_-$ at $B_*$ is $169\cdot73\,z_*^2/4$ by $z_*^4+6dz_*^2+d^2$. Multiplication by $w^{-1}$ on the varying argument contributes $w^{-1}$ to its derivative.

For $\mu=2+i$ or $1+2i$ write $\mathrm{Nm}_{[\mu]}(x-d)=m_\mu(x-x(\mu T_+))$, as follows from its divisor. The leading coefficient at zero gives $m_\mu=\mu^2\prod_{0\ne T\in E[\mu]}(x(T)-d)$. The two nonzero abscissas up to sign of the point are opposites, and their squares are $d^2(1+2i)/5$ and $d^2(1-2i)/5$ for the respective two kernels. Indeed $x(2T)=-x(T)$ gives $5x(T)^4-2d^2x(T)^2+d^4=0$, and $y(2T)/y(T)=2x(T)^2/(x(T)^2-d^2)$ distinguishes the sign. Hence $m_{2+i}=4d^4,\ m_{1+2i}=-4d^4$. The leading coefficient of the two factors on the right of (2), before $c_{1,w}$, is $16d^8(w^{-2}x(R_0)-x(\mu T_+))$. Here $x(\mu T_+)=-d,+d$ respectively and $x(R_0)+d=96d/169$. This gives $c_{1,1}=c_{1,i}$ in (3). A degeneracy checks the normalization independently: $h=z-(1+i)y$ has degree six on $X$; its fibres pair under $g_0$ and $x(z)x(z+T_0)=-d^2$, giving the constant $-d^6$, as in (3).

## Application to proper theta intersections and the marked boundary

A general translate of a curve $(\psi\gamma\beta)^*(\Theta_R+l_s-l_h)$ on $E^2$ has numerical class $2qN\gamma\,\lambda_0$. Any such proper translate reads $(c_{1,0}c_{0,1})^{2qN\gamma}$ on (1), independently of the old mark and colour; here $\lambda_0$ is the class of the product principal polarization. The same assertion without $\gamma$ has exponent $2q$. Thus the old signed combination, whose exponents add to zero, cancels these constants. This statement concerns proper translates or differences of proper representatives. The original unshifted angular Hecke function has indeterminacies at the marked boundary; specialization can change its value between the two tangent branches. In particular (3) cannot replace the original evaluations of R57.102 by the value 1. The fixed chain (1) identifies the whole-fibre cancellations and their scalars before those actual local angular terms are restored. It supplies no assertion of nonvanishing of the original marked Hecke class.


## Exact prior constructions

The translated curve, physical half-points, two projections and marked descent are those proved in [supplement 101](R57-one-hundred-first-supplement-elliptic-and-rational-line-descent-of-the-entire-original-marked-hecke-product.md). The actual four boundary points, the common oriented reciprocity function and the original single-line evaluations are in [supplement 102](R57-one-hundred-second-supplement-the-original-marked-hecke-product-on-a-single-gaussian-elliptic-line.md). All constants in this supplement concern whole proper fibres or proper representatives of divisor classes. Applying them to the original exceptional angular evaluation requires its stated local corrections; no such correction is set to one here.
