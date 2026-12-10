# A cofactor equation for the angular quotient and a test on every open superlevel

Use the [polar scalar and moving frame](R940-the-polar-translation-zero-is-a-critical-point-of-one-angular-scalar-and-negative-index-locates-a-real-saddle.md) on a $C^3$ regular radial cap. Write $B=dN$ for the outward shape operator, $K=\det B$, $A=\operatorname{cof} B$ in orthonormal coordinates, and $Z=e\cdot X$. Let $P$ be a fixed point with
$$
 R=X-P,\quad d=-R\cdot e>0,\quad \sigma=R\cdot N>0,\qquad
 v=-R\cdot X_\phi/d .
$$
Both strict inequalities may be required just on the punctured surface when $P$ is the regular strictly convex pole with normal $e$. Assume $C^2$ regularity of the immersion and of the polar action through that pole and the outer edge, with the polar coordinates coming from geodesic normal coordinates. Then
$$
 \operatorname{div}_g\!\left({d^2\over\sigma^2}A\nabla v\right)=0 . \tag{1}
$$
The identity includes changes of sign of $K$. It uses the angular Killing field. The same identity holds if one adds any ambient infinitesimal rigid motion to $X_\phi$ on the part with $d,\sigma>0$.

Write $Y=X_\phi$, $b=Y-\omega\times R$, $w=b-ve$. We have $w\cdot R=0$, $w_\mathrm{tan}=-d\nabla v$ in the physical tangent plane, and $w\cdot N=d\,R\cdot\nabla v/\sigma$. All three hold also after adding an infinitesimal rigid field to $Y$ and its rotation vector to $\omega$. Differentiate $dv=-w\cdot dX/d$ using $db=R\times d\omega$. Frame differentiation gives
$$
 \nabla^2v={\sigma\over d}
 \begin{pmatrix}c_\phi&m_\phi\\m_\phi&a_\phi\end{pmatrix}
 +{R\cdot\nabla v\over\sigma}B+
 {dZ\otimes dv+dv\otimes dZ\over d}.
$$
Indeed $d\omega(T)=-m_\phi T+c_\phi V$ and $d\omega(V)=-a_\phi T+m_\phi V$. The term with $B$ uses the normal component $-B_{ij}N$ of the second derivative. The first matrix contracts with $A$ to $K_\phi=0$. Codazzi gives $\operatorname{div} A=0$, while $\nabla\sigma=B R_{\rm tan}$ and $AB=KI$. Consequently
$$
 \operatorname{div}(A\nabla v)
 =2\langle A\nabla\log(\sigma/d),\nabla v\rangle .
$$
This proves (1) without any division by curvature.

For the polar case with the original field, the puncture contributes no flux. In a normal coordinate chart at distance $r$, $|R|=O(r)$ and $|Y|=O(r)$. For the original field, $Y=e\times R+O(r^2)$. The angular generator is linear in normal coordinates, and the derivative of the immersion differs from its first jet by $O(r)$. Also $\omega=e+O(r)$ by the $C^2$ bound and the formula for the first derivative of $Y$. Thus $b=O(r^2)$. Since $R\cdot Y=R\cdot b$, $v=O(r)$ and $\nabla v=O(1/r)$ would follow directly. In fact $e_\mathrm{tan}=O(r)$ gives $w_\mathrm{tan}=O(r^2)$ and hence $\nabla v=O(1)$. Here both $d$ and $\sigma$ are comparable to $r^2$ by strict polar convexity. The integral over the inner circle is therefore $O(r)$.

## The entrance test

At the outer rim define the density relative to material angle
$$
 j=C\,{d^2\over\sigma^2}\left(m{v_\phi\over C}-c v_s\right).
$$
The outward conormal is $-V$. Both derivatives are [known algebraically from the rim](R940-the-upper-pole-projection-has-three-turns-when-the-single-quarter-peak-of-a-position-scalar-is-already-decreasing.md). For every smooth increasing $\chi$,
$$
 \int\chi(v)j\,d\phi=
 \int \chi'(v){d^2\over\sigma^2}\langle A\nabla v,\nabla v\rangle\,dA_g . \tag{2}
$$
This follows by integration on the trimmed disk and passage to the boundary. The same holds on the material quarter with the two mirrors for axial $P,e$ if $\chi(0)=0$, since $v$ vanishes on the mirror legs. In particular the integral of $v j$ must be positive if $B$ is strictly positive inside and $v$ is nonconstant. For each regular positive level $l$, the integral of $j$ on the rim portion $v>l$ must be nonnegative. For a negative level it must be nonpositive on $v<l$. Approximate the corresponding signed step by increasing functions. On the entire disk the flux has total zero and the superlevel test works for either sign.

If the shape operator has norm at most $1/r_0$, a negative left hand side $-b_0$ in (2) forces
$$
 \int_{\{\lambda_{\min}(B)<0\}}\!
 \chi'(v){d^2\over\sigma^2}|\nabla v|^2\,dA_g\ \ge r_0 b_0 .
$$
When $c>0$ this support lies entirely in $K<0$. At a planar convex waist, $V=e$, $m=q=0$, $v_s=v/d$, so $j=-Cdcv/\sigma^2$. Thus $v j$ is strictly negative wherever $v\ne0$. A nonround true waist has to reverse its integrated sign before a purely positive finish. The same comparison applies to each of the superlevel integrals. For an entire shoulder one can compute the difference of the two section integrals with (2), reversing the sign of the upper section because its outward conormal is $V$.

No quantitative conclusion at a nonzero Gram tolerance is deduced by differentiating that tolerance. This is a condition on the exact continuation and an objective for choosing the actual entrance.
