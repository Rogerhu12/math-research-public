# No motion of a closed sphere with simple moving poles in the material frame

**Proved.** Let $X_t$ be a continuous exact isometric motion of a closed material two-sphere by $C^2$ immersions, $X$ a reference pose. Denote the rotation carrying its differential and positive unit normal to the time-$t$ ones by $R(t,p)$. Suppose on a nontrivial time interval the entries of $R$ are rational functions of a common real parameter $t$, with simple poles. The distinct poles are finite $C^1$ functions $\lambda_j(p)$ with no collisions and nonzero matrix residues everywhere. Assume the residues and constant part are $C^1$ in space. Then **all poles are constant in space and the motion is rigid**. There is no upper bound on the number of poles in this statement. The axes of the local rotations need not be fixed. A common change of the clock is harmless.

For example, this applies to a rotation given by a product of any fixed number of affine quaternion factors with $C^1$ spatial coefficients if all factors have nonzero leading coefficient and their norm quadratics have simple nonreal roots, distinct over the whole list at each point. Indeed in the rotation numerator each other factor is invertible at the pole, and the singular factor has nonzero rank-one rotation numerator there. To check the latter, left divide its quaternion by its leading coefficient and rotate the constant imaginary vector to an axis. The action in the perpendicular plane has eigenvalues proportional to the squares of the two conjugate linear factors, just one of which vanishes. In particular such a product really has the required simple poles. Collisions or cancellations outside these hypotheses require another analysis.

The first part below works on every oriented closed surface. A moving pole forces a foliation locally by geodesics along which it is constant. It gives a whole closed leaf on which one complex continuation of the tangent field has nonzero period. On the sphere that period is impossible. Unlike a rational-position hypothesis this argument allows primitives of rational differentials to have nonrational dependence on time.

## The intrinsic residue of a simple pole

Complexify in $t$, using the bilinear Euclidean product in all identities. The rational rotation equations extend from the real interval, as do $d(R\,dX)=0$ and the Gauss and Weingarten equations. The latter are first-order equations in space. The polynomial part of $R$ is constant in $t$ since it is bounded along the real axis at infinity. Fix a pole $\lambda$, and write
$$
                  R=L/(t-\lambda)+R_0+\cdots .
$$
Since $L^T L=L L^T=0$, the nonzero $L$ has rank one. Indeed a totally isotropic subspace of $\mathbb C^3$ has dimension at most one by inclusion in its orthogonal complement. Locally write $L=x y^T$ with nonzero null vectors $x,y$ of class $C^1$.

The skew form $R^T dR$ has at most a simple pole. The order-three term vanishes by $L^T L=0$, and the order-two terms vanish because $L^T dL=0$ by $x\cdot dx=0$, and $R_0^T L=0$ by the order-one equation of orthogonality, which makes this rank-at-most-one matrix skew. In particular the second fundamental form $B(t)$ has at most a simple pole. In an oriented local orthonormal tangent frame, put $P=(dX(e_1),dX(e_2),N)$ and $P_t=RP$. Then
$$
 \partial_i P_t=P_t(\Omega_i+\mathcal B_i(B(t))),\qquad
 \mathcal B_i(B)=
 \begin{pmatrix}
 0&0&-B(\partial_i,e_1)\\
 0&0&-B(\partial_i,e_2)\\
 B(\partial_i,e_1)&B(\partial_i,e_2)&0
 \end{pmatrix},
$$
where $\Omega$ is the fixed intrinsic connection. Write $C$ for the residue of $B$. It satisfies
$$
                d\lambda\wedge C=0,\qquad d^\nabla C=0               \tag{1}
$$
by Codazzi, taking the exterior derivative in the first tensor slot. These statements hold weakly for $C^2$ immersions. For precision, $B$ is a sum of its constant part and the simple fractions with continuous coefficients by the preceding argument, including at infinity. For $t$ outside local pole ranges its distributional Codazzi equation follows by differentiating the normal and differential as in the [frame calculation](./R940-a-finite-dimensional-position-space-contains-only-finitely-many-rigid-classes-at-one-metric.md#polynomial-system-and-the-frame-equation). This argument is local in space and does not require continuation of a global primitive. Alternatively multiply the real-time weak identity by $\prod_j(t-\lambda_j)^2$, a $C^1$ spatial multiplier. It is now a polynomial identity with coefficients of distributional order at most one, so all coefficients vanish. Evaluation at $t=\lambda$ in the resulting coefficient polynomial means multiplying those coefficients by powers of the $C^1$ function $\lambda$. This gives the first identity in (1) since poles are distinct. Clearing only single factors in the remaining identity then gives the second.

Put $y^TP=(v_1,v_2,w)$, identifying $v$ with a tangent covector. Comparison of order two in the frame equation gives
$$
              w C_i=\lambda_i v,\qquad -v\cdot C_i=\lambda_i w ,
              \qquad v\cdot v+w^2=0 ,                             \tag{2}
$$
where $C_i=C(\partial_i,\cdot)$ in the chosen frame. In particular $d\lambda=0$ if $w=0$. On $w\ne0$ put $\xi=i v/w$. It has complex square norm one, and $C=-i\,d\lambda\otimes\xi$. Symmetry gives $d\lambda\wedge\xi=0$. Codazzi gives $d\lambda\wedge\nabla\xi=0$ by commutation of the weak second derivatives of $\lambda$.

## The pole has real rank at most one

Write
$$
          \xi=\cosh(s)\theta_1+i\sinh(s)\theta_2,\qquad h=\tanh(s)
$$
in the oriented orthonormal coframe in which the first member is the normalized real part of $\xi$. This is possible with $s$ real and signed by $\xi\cdot\xi=1$. In these coordinates $d\lambda=\rho(\theta_1+i h\theta_2)$. The real function $h$ extends $C^1$ through $w=0$, taking values $\pm1$ there. In fact $2h/(1+h^2)$ is twice the oriented area spanned by the real and imaginary parts of $v$ divided by its squared Hermitian norm, and
$$
                    h=\frac{2\det(\Re v,\Im v)}
                               {|v|^2+|w|^2}.
$$
This formula is unchanged by any nonzero complex scaling of the local $y$. The identity follows from $|v\cdot v|=|w|^2$.

Let $\nabla\theta_1=\alpha\otimes\theta_2$ with $\alpha$ real, and let $J\theta_1=\theta_2$, $J\theta_2=-\theta_1$. Then $\nabla\xi=(\alpha+i\,ds)\otimes J\xi$. At $d\lambda\ne0$ equation (1) yields
$$
                   \alpha_2+i s_2=i h(\alpha_1+i s_1).
$$
In particular $s_2=h\alpha_1$. Near $h=0$ we obtain $|dh\wedge d\lambda|\le C_0 |h|$, also trivially when $d\lambda=0$. This estimate is uniform by compactness since $w$ cannot vanish there, and the real frame defined by $\xi$ is $C^1$ on that region.

Apply the [signed cutoff argument](./R940-changing-the-local-rotation-axis-is-necessary-already-in-the-second-isometric-jet.md#a-signed-integral-across-tangencies) to the exterior derivative of $\sigma_\eta(h)\Re\lambda\,d\Im\lambda$, with $\sigma_\eta$ a smooth sign approximation supported in derivative on $|h|<\eta$. The term with $\sigma_\eta'$ vanishes in the limit by the preceding estimate and dominated convergence. Therefore
$$
            0=\int_M \operatorname{sign}(h)\,d\Re\lambda\wedge d\Im\lambda .
$$
On $w\ne0$ the density is $|h||\rho|^2$, while $d\lambda=0$ on $w=0$. Thus wherever the pole moves we have $h=0$ and $d\lambda=\rho\theta_1$. On that open set the leaves tangent to $e_2$ are geodesics since $s$ vanishes there and $\alpha_2=0$.

Each pole image has empty interior, in fact area zero. In any compact chart patch the differential of its $C^1$ map to the plane has real rank at most one. Each square of side $b$ has image in an $o(b)$ neighborhood of a segment of length $O(b)$ by the uniform continuity of the derivative. Summing and passing to zero proves the assertion.

## A closed level and a nonzero complex period

Suppose the pole moves. Choose a constant complex phase so that $f=\Re(e^{i\beta}\lambda)$ has nonzero differential at some point $p$. The residue $A=L\,dX$ is a nonzero vector-valued one-form at every point since $v\ne0$. The successive polar coefficients of $d(R\,dX)=0$ give $d\lambda\wedge A=0$ and $dA=0$. On the open set $df\ne0$ we have $A=b\,df$ with $b$ a nonzero complex vector, since $d\lambda$ is a multiple of $df$ there. On each connected regular level piece $b$ is constant. Indeed take a local primitive of $A$ and use $f$ as one coordinate. The primitive is constant in the other coordinate so its $f$ derivative depends only on $f$. This needs just a $C^1$ submersion.

The component through $p$ of $f=f(p)$ in this open set is compact. Any limit point satisfies $A=b\,df$ with the same finite $b$, so $df$ stays nonzero there. The implicit function theorem then puts the point on the same component. Consequently this is a closed regular curve $\gamma$ on which $\lambda=\lambda_*$ is constant. Write $T$ for its unit tangent in space at the reference pose. Along the curve,
$$
            LT=0,\qquad b\cdot b=0 .
$$
Hence $R(t)T$ has a removable pole at $\lambda_*$. Its value $U$ there has $U\cdot U=1$ and $b\cdot U=0$. The latter follows by multiplying the orthogonality identity between the image of $T$ and the image of a transverse tangent by $t-\lambda_*$ and taking the limit. Choose a real unit vector $c$ perpendicular to the fixed independent vectors $\Re b,\Im b$. In $b^\perp=\operatorname{span}_{\mathbb C}(b,c)$ a unit vector has $c$ component $+1$ or $-1$. The choice is constant by continuity along $\gamma$, so
$$
               c\cdot\int_\gamma U\,ds=\pm\operatorname{length}(\gamma).
                                                                    \tag{3}
$$

On the sphere take complex $t_n\to\lambda_*$ outside **all** pole images, possible by the zero-area result. The form $R(t_n)dX$ is globally defined and closed, hence exact on the sphere. Its integral around $\gamma$ is zero. On $\gamma$ the other poles are uniformly separated from $\lambda_*$, and the named pole has been removed on its tangent, so $R(t_n)T$ converges uniformly to $U$. This contradicts (3). The argument also shows, for higher genus, that every such closed regular leaf must be nonzero in real homology if a pole moves.

All poles on the sphere are now constant. The differential $dX_t$ lies in a fixed finite-dimensional real span by the partial fractions of $R$. After fixing one base value the same is true of $X_t$, since differentiation is injective on the based maps. The [finite position space theorem](./R940-a-finite-dimensional-position-space-contains-only-finitely-many-rigid-classes-at-one-metric.md) proves rigidity by connectedness. The argument leaves open singular pole sets, repeated poles and motions not of rational frame type.