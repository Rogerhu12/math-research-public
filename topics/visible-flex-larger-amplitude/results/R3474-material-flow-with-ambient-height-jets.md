# R3474. A joint material and normal test without third derivatives

Use R3491 on $W_4$ with its metric fixed and outward normal. At each time seek a material $V$ satisfying R3491's bounds, and at each image point $x$ numbers $|h_x|\le4$, vectors $|q_x|\le290$. Require
$$
 \|E_t-\mathcal L_V g-h K_t\|\le .0098.
$$
For all ordered pairs, $v=x-y,\ A=46000$, impose
$$
 h_x-h_y\le (q_x+q_y)\cdot v/2+A|v|^2/4-|q_x-q_y|^2/(4A).
$$
These convex tests suffice for a full motion below $.01$ ppb preserving the geometric tests. They need no uniform time regularity of the choices. Equivalently for fixed $V,q$, use the remaining pointwise intervals $[l,u]$ for heights. Require nonempty intervals and $l_x-u_y$ no greater than the summed right sides on **every finite chain** from $x$ to $y$. Necessity follows by summation. Taking the infimum of $u_y$ plus chain cost, including the trivial chain, gives feasible heights by concatenation.

Indeed tangent affine functions with these jets minus and plus $A|z-x|^2/2$ give ordered lower and upper obstacles everywhere by completing squares. Apply R3088's convex envelope argument without clipping to the supremum of lowers and infimum of uppers. The sandwich realizes the jets. The resulting gradient is $A$-Lipschitz by mollifying the second difference inequalities and passing to the limit (the gradients are locally bounded by unit differences and the Hessian bound). These pair inequalities are thus exact for extension with this Hessian bound. Unlike the zero-slope test they admit nonconstant affine data even on singleton intervals along curves.

Smooth in ambient space and select fields $H_t,V_t$ by R3088's finite partition, zero near time zero. Retain Hessian bound $A$, and on the old surface $|H|<4.001, |DH|<290.1$, residual $<.009801$. Use R3087's level $\rho=\lambda H$, $\lambda=10^{-9}$. Within $4.01\lambda$ the gradient stays below 291, hence contraction on each old normal gives a unique graph $p$. Its reach is at least
$$
 (1-291\lambda)/((.3307-4.01\lambda)^{-1}+A\lambda)>.330694
$$
by the two-ball argument (the Taylor bound is global). On $g$-unit vectors $|dp|<292\lambda$ by implicit differentiation, $|p/\lambda-H(x)|<1.17\cdot10^{-6}$. Thus the squared-speed correction in ppb differs from $-H K_t$ by less than
$$
 6.2(1.17\cdot10^{-6})+\lambda(292^2+13^2)<.000094.
$$
Use R3088's smooth transverse labels at extra cost below $.000001$ then R3491's inverse flow. The final price is below $c(.009896+c\lambda\,70000)<.01$ with $c=\exp(200\lambda)$. Changes below $10^{-8}$ in marked positions preserve R3491's displacements. Feasibility on the whole movie remains open.
