# Normal velocities after removing the two shear components on a material sphere

Let $X$ be an oriented smooth immersion of the closed material sphere, $h=X^*e$, $n$ a unit normal, and $S$ the shape operator with $dn=-dX\,S$. Write $b=h(S\,\cdot,\cdot)$ and $H=\operatorname{tr}_h b/2$. A velocity $W=dX(V)+fn$ has
$$
 \tfrac12\dot h=\operatorname{sym}\nabla V^\flat-fb .
$$
The whole-sphere conformal transport result supplies an inverse of $P_hV=(\operatorname{sym}\nabla V^\flat)^0$ perpendicular to its six-dimensional kernel. Its proof and flow construction are in [R940B11 on conformal transport](R940B11-whole-sphere-material-registration-by-conformal-transport-and-area-centering.md). Thus the remaining first-order strain after cancelling shear is
$$
 \tfrac12\dot h=\tfrac12 (\operatorname{div}V-2Hf)h,\qquad
 V=P_h^{-1}(fb^0).
$$
Adding a conformal Killing field changes the trace by its divergence. For an exact first-order bending, the scalar equation therefore also allows this six-dimensional freedom.

There is an explicit physical direction requiring only one material chart. Choose smooth real functions $a,\theta$ with $a$ compactly supported where $d\theta\ne0$, put $e=\nabla\theta/|d\theta|$, and let $j$ be the unit direction perpendicular to $e$. Set
$$
 B=2(S-HI)\frac{\nabla\theta}{|d\theta|^2},\qquad
 W_k=a\cos(k\theta)n+\frac{\sin(k\theta)}k\,dX(aB),\qquad k>0.
$$
In the orthonormal frame $(e,j)$, the first row of $b$ is $(b_{ee}, b_{ej})$. The diagonal entries of $\operatorname{sym}(d\theta\otimes B^\flat)$ are $2(b_{ee}-H)$ and zero, and its mixed entry is $b_{ej}$. Subtracting $b$ gives $-b(j,j)h$. The exact result, for every finite $k$, is
$$
 \tfrac12\dot h_k
 =-a\cos(k\theta)b(j,j)h+
       \frac{\sin(k\theta)}k\operatorname{sym}\nabla(aB)^\flat.       \tag{1}
$$
In particular, the order-zero principal symbol of $f\mapsto\operatorname{div}P_h^{-1}(fb^0)-2Hf$ at a nonzero covector $\xi$ is $-2b(j,j)$, with $j\perp\xi^\sharp$. This also follows directly by solving the principal two shear equations in the orthonormal frame along $\xi$. Projecting away the conformal Killing fields changes no principal symbol. At a negative-curvature point there are two choices of transverse $j$ for which $b(j,j)=0$. If only the central direction is asymptotic, the full $b(j,j)$ term on the rest of the support remains in (1).

For a fixed material point choose $\theta$ as a linear function of its actual ambient position, divided by a spatial width, and choose the linear functional so that its tangential projection at that point is perpendicular to one of these two asymptotic directions. A compact cutoff in that coordinate neighborhood gives a genuine finite-width request. The exact metric of a finite Cartesian step is
$$
 (X+sW_k)^*e=h+s\dot h_k+s^2(dW_k)^T dW_k .
$$
Consequently a small first-order residual alone controls neither a large finite step nor its curvature. For a source with only $C^2$ regularity, $W_k$ in this formula need not be twice differentiable. One can use its values, evaluated from the genuine two spatial derivatives of $X$, as requests for a separately smooth Cartesian position field. The metric, two principal curvatures, both orders of signed normal balls, and material displacement then use the position and derivatives of the fitted field. In particular (1) does not give its fitting error.

One such full time-dependent position change takes the coefficient matrices fitted at several ordered positive times, appends the zero matrix at time zero, and uses the quintic $10u^3-15u^4+6u^5$ on every intervening time interval. The position and both time derivatives match at every knot. For endpoint coefficient difference $\Delta$ on an interval of length $l$, the coefficient derivatives there have Frobenius norms bounded by $15\|\Delta\|/(8l)$ and $6\|\Delta\|/l^2$. These bounds enter a time-secant estimate with the actual spatial tangent rows. This change can be added to other velocities whose first derivative at time zero is free. The fitted fields can change the physical Dirichlet energy, and their finite observations make no assertion of continuous isometry or positive reach.
