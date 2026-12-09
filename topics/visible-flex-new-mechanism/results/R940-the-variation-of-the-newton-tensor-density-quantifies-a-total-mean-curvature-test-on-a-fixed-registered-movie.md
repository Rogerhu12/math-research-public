# A total mean-curvature difference bounds fixed-metric accuracy along a specified material movie

Let $F_t$ be a coherently oriented closed immersion and let $G_t$ and $B_t$ be its first and second fundamental forms in fixed material coordinates, with $B_{ij}=N\cdot F_{ij}$. Assume the movie is piecewise continuously differentiable in time with values in spatial $C^2$, including one-sided limits at the finitely many breaks. Define
$$
J_t=\sqrt{\det G_t},\qquad H_t=\tfrac12\operatorname{tr}(G_t^{-1}B_t),\qquad W_t=\int H_tJ_t\,dx.
$$
On a periodic torus the following formulas use one global material chart. On a general closed surface they hold in charts with the contravariant tensor density
$$
P_t=J_t\bigl(2H_tG_t^{-1}-G_t^{-1}B_tG_t^{-1}\bigr)=\frac{\operatorname{cof}B_t}{J_t}.
$$
Here the last equality is the two-dimensional adjugate identity, including the off-diagonal entries in the symmetric contraction. One has the exact Schläfli first variation
$$
4\dot W_t=\int P_t:\dot G_t\,dx.
$$
Indeed both sides are linear in the velocity. A normal velocity $fN$ gives $\dot G=-2fB$ and $\dot W=-\int fK\,dA$ after integrating the surface Laplacian. A tangential velocity acts by a material diffeomorphism and integrates to zero on both sides, the latter by the Codazzi identity $\operatorname{div}(2H I-S)=0$. This argument holds first for spatially smooth immersions. On a compact parameter interval spatial convolution in charts approximates the immersion and its time velocity in $C^2$ while preserving rank, and all displayed integral terms pass to the limit. The integrated form suffices across the finite time breakpoints.

Suppose one time-independent metric $g$ satisfies $(1-\epsilon)g\preceq G_t\preceq(1+\epsilon)g$ for $0\le\epsilon<1$. For a symmetric contravariant density $A$, put $|A|_0=\|G_0^{1/2} A G_0^{1/2}\|_*$, the nuclear norm. Integrate the first variation by parts against $G_t-g$. The pointwise pairing is bounded by $\epsilon |A|_0/(1-\epsilon)$, since $g\preceq G_0/(1-\epsilon)$ and the symmetric matrix interval is dual to the nuclear norm. Hence with
$$
B_0=\int(|P_1|_0+|P_0|_0)\,dx+
       \int_0^1\int |\dot P_t|_0\,dx\,dt,\qquad D=4|W_1-W_0|,
$$
every such metric must satisfy
$$\epsilon\ge\frac{D}{B_0+D}.$$
Equivalently one may integrate against $G_t-G_0$, eliminating the initial boundary term but replacing the numerator estimate $\epsilon$ by $2\epsilon$. Either bound needs an actual upper estimate on the density variation of this same registered movie, not a lower estimate from time samples. The tensor density includes both the variation of the area factor and the two raised indices. Spatial curvature convergence does not follow from a uniform pointwise Gram tolerance.

The exact variation also gives a physical desired correction to a closed shape without a spatial derivative of the trial normal speed. Under $F\mapsto F+\delta V$, $\delta W=-\int K(N\cdot V)\,dA$. At a dilation this equals $W$. Two independent periodic material quadratures and the residual of that dilation identity can test the physical discretization. None of these numerical checks ensures a continuous $g$ or a global tube.
