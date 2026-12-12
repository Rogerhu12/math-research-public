# Strict decrease of a small whole-time Cauchy mismatch with the exterior held fixed

**Proved.** Use the hypotheses and notation of [actual continuous-time boundary control](./R940-continuous-time-boundary-control-by-actual-changes-of-one-metric-on-a-small-interior-patch.md). Suppose a second family of boundary data has exactly the same Dirichlet heights and metric boundary jets, with transverse derivatives differing from the disk by $e\in C(I;C^j(\partial D))$. Suppose the second data are compatible with actual exterior collars in the sense of vanishing projected rotation and translation defects. Set $r=\|e\|_{C(I;C^j)}$. If $0<r<r_0$ for a sufficiently small fixed $r_0$, then **every neighborhood** in any prescribed finite spatial norm of the disk metric and its exact isometric family contains a new single metric and exact disk motion for which the full trace error is strictly less than $r$. The metric change can have support in any chosen nonempty open part of the simple-symbol patch. The exterior and the Dirichlet heights stay fixed. There is no assumption of attainment of an extremum in a finite basis. The reduction is for a true norm of the entire moving trace.

## Three explicit weighted affine tests

At a time $t$ use the original horizontal development $Y=Y_t$ as local plane coordinates $y=(y_1,y_2)$. All plane formulas below also hold for a regular projection with more than one sheet, by pullback of the coframe to the disk. Write $w=w_t$, $\Gamma=Y(\partial D)$ as a parametrized curve, $n$ for its outward unit normal in the planar disk chart, and $A=\operatorname{cof}D^2_y w$. These data are well defined sheet by sheet. The definite graph Hessian makes $n^t A n$ nowhere zero with a fixed sign.

Take the chosen transverse vector $\nu$ outward. For a variation $u$ of the height with zero boundary value and $\partial_\nu u=f$, its outward planar derivative is $f/(n\cdot dY(\nu))$. The kernel of the three linearized holonomy tests is exactly
$$
      \oint_\Gamma (1,y_1,y_2)^t\,\rho\,f\,ds=0,\qquad
                   \rho=\frac{n^t A n}{n\cdot dY(\nu)} .             \tag{1}
$$
Indeed the planar metric variation at fixed $g$ is $k=-dw\otimes du-du\otimes dw$. In the flat base coframe the first variations of rotation and translation are an invertible combination of the affine moments of $\mathcal R k$, by the [linearized frame computation](./R940-exact-hermite-contact-on-an-off-axis-positive-patch-using-the-complete-planar-holonomy.md#the-three-affine-constraints-at-each-time). The same computation uses only integration by parts of global coordinate functions $y_i$ and their differentials. As $\mathcal R k=-A:D_y^2 u$, the divergence-free cofactor and the affine test functions give (1) by two integrations by parts. The overall sign does not affect the kernel.

The functions $1,y_1,y_2$ are independent on the circle because a closed regular planar curve cannot lie in a line. The weighted Gram matrix using $|\rho|$ is therefore positive definite. This proves surjectivity of the linearized three-row test, with an explicit right inverse in the span of these three functions. All matrices, their inverses and the changes of rows between (1) and the actual holonomy derivative are continuous with uniform bounds over the compact time interval.

## True descent

By smoothness of the three boundary defects in $C^j$, the original and second data have identical zero defects only if $\|\mathcal H_t e_t\|\le C r^2$ uniformly. Apply the preceding continuous right inverses and subtract the resulting three-function correction. This gives $f_t\in\ker\mathcal H_t$ with $\|e-f\|\le C' r^2$. Require $C'r_0<1/4$. Apply the continuous boundary theorem to $f/r$ at relative tolerance $1/4$. For all sufficiently small $s>0$ there is a new exact disk, with change $b$ of the transverse derivative satisfying $\|b-(s/r)f\|\le s/4$. For $0<s<r$,
$$
          \|e-b\|\le r-s+(s/r)\|e-f\|+s/4\le r-s/2.
$$
The neighborhood requirement follows by taking $s$ sufficiently small. The same proof works on simultaneous separate disks by using disjoint interior controls. Any open geometric constraints on a continuous gluing procedure persist on sufficiently small steps.

In particular, if such a problem has an attained local minimum in this neighborhood with all indicated perturbations allowed and the simple-symbol property at that minimum, the disk must match exactly. The size of the descent step can depend on the normalized discrepancy. A sequence normalized by $r$ need not be compact in the trace norm. This argument does not itself ensure convergence to a prescribed exterior.
