# R2521. An exact pointwise and collar test for joining two physical Cauchy developments

Let $Y_-,Y_+$ be two actual $C^2$ position fields on a common piece of the material surface. They may have different signed errors against the prescribed metric $g>0$. A partition of unity between just these two fields gives $Y=(1-\chi)Y_-+\chi Y_+$. All matrix eigenvalues below are generalized relative to $g$, or ordinary eigenvalues in a $g$-orthonormal basis. These tests apply, for example, to the overlap between two developments from different closed circles in R2513.

**The exact price for a prescribed gate value.** Write $\Delta=Y_+-Y_-$, $\rho=|\Delta|$. Where $\rho>0$ let $n=\Delta/\rho,\ s=\rho\chi,\ a=n\cdot dY_-$ and
$$
 C_s=(I-nn^T)dY_-+s\,dn,\qquad D_s=g-C_s^TC_s.
$$
Differentiation gives $dY=C_s+n(ds+a)$. Its two summands are orthogonal in space, whence
$$
 dY^TdY-g=(ds+a)^{\otimes2}-D_s.
$$
If $\mu_1\ge\mu_2$ are the eigenvalues of $D_s$, the least possible relative operator norm over the two unrestricted components of $ds$ at a fixed gate value is **exactly $|\mu_2|$**. An optimal covector is $ds=-a\pm\sqrt{\max(0,\mu_1)}e_1^\flat$. Indeed, for $\mu_2\ge0$ the kernel of the added rank-one form gives the lower bound, and for $\mu_2<0$ its nonnegativity on $e_2$ gives the lower bound. Testing the proposed covector gives equality in both cases. At $\rho=0$ use the fixed value $\|J^TJ-g\|_g$, $J=(1-\chi)dY_-+\chi dY_+$, because changing $d\chi$ has no effect there.

A stable expression for very close surfaces uses their signed errors $E_\pm=dY_\pm^T dY_\pm-g$. Put $A=\chi(1-\chi)d\Delta^T d\Delta-[(1-\chi)E_-+\chi E_+]$, $u=J^T n$. Then $D_s=A+u u^T$, since $C_s=(I-nn^T)J$. In an orthonormal basis,
$\det D_s=\det A+u^T\operatorname{cof}(A)u$.
If $\mu_1$ is safely nonzero, compute the potentially tiny $\mu_2$ as $\det(D_s)/\mu_1$. This avoids subtracting two nearly equal order-one eigenvalues.

**A quartic compatibility test.** At a fixed material point, $P(s)=\det D_s$ has degree at most four. Indeed $C_s=C_0+s\,dn$, so its Gram entries are quadratic. The roots with $D_s\ge0$ give every pointwise candidate for a perfect join. If both developed fields induce exactly $g$, then $P(0)=P(\rho)=0$ because each endpoint is already a solution, with derivatives $ds=0,d\rho$, respectively. Thus in a nonidentically-zero polynomial, after division by $s(s-\rho)$ there are at most two additional scalar values in $0<s<\rho$. A simple interior root on an open set has derivative $ds=-d_{\rm material}P/P_s$ with the numerator differentiated at fixed $s$. Substitution into the tensor identity is a complete compatibility test for that root. If all coefficients vanish or a root is multiple the original differential identity remains the test. In particular the pointwise optimum alone does not construct an integrable field.

**Two tests for a finite collar.** Suppose a continuously differentiable gate has values zero and one on the two boundaries. For every material curve $\gamma$ joining them and $0<\theta<1$ it visits a point with $\chi=\theta$. Hence
$$
 \sup_{\rm collar}\|dY^TdY-g\|_g
 \ \ge\ \sup_{\theta,\gamma}\inf_{p\in\gamma} L_\theta(p),
 \quad L_\theta(p)=|\mu_2(D_{\theta\rho}(p))|
$$
with the fixed error prescribed above when $\rho=0$. A rigorous positive numerical lower bound requires a lower enclosure on the entire test curve. Taking the minimum over isolated sampled points alone does not give one.

There is also a circulation condition. On any curve where $\rho>0$, an actual gate with relative error at most $\eta$ satisfies
$$
 \left|s(B)-s(A)+\int_\gamma a\right|
 \le \int_\gamma\sqrt{D_s(\dot\gamma,\dot\gamma)+\eta g(\dot\gamma,\dot\gamma)}.
$$
This follows by evaluating the exact identity along the tangent and integrating its pointwise upper bound. It also applies to closed loops. Both tests use actual physical charts and cover elliptic, hyperbolic and parabolic material. They are necessary conditions for a scalar join. The construction of a particular global field still requires checking the actual signed metric of the chosen gate and, for curvature, its second derivatives.