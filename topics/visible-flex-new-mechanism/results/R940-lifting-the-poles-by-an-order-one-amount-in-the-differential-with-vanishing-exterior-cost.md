# Lifting the poles by an order-one amount in the differential with vanishing exterior cost

**Proved.** In the smooth static setup of the [radial approximation theorem](./R940-radial-polar-loads-alone-approximate-the-entire-mirror-even-bending-space-on-the-closed-belt.md) let the north polar matrix in Cartesian geodesic coordinates be $A=\operatorname{diag}(\lambda_1,\lambda_2)>0$. Take the convention in which the normal contribution to the full metric strain is $2uB$ for normal displacement $u$. Let $w$ be smooth with compact support in $(1,2)$. For all small $\epsilon>0$ there are global mirror-even linearized displacements, with the prescribed copies, whose only metric changes are
$$
                  \left(w(r/\epsilon)+\sum_i a_i w_i(r)\right)dr^2       \tag{1}
$$
in arbitrarily small fixed polar disks. The finitely many smooth punctured profiles $w_i$ can be fixed in advance as independent cokernel controls, and $a_i=O(\epsilon)$. In a symmetric placement the displacements tend to zero in every fixed smooth norm on compact sets away from the poles, whereas the northern normal displacement tends to
$$
                   \frac{1}{2\sqrt{\det A}}
                         \int_1^2 w(s)\,\frac{ds}{s}.                    \tag{2}
$$
The northern and southern poles on the axis are exchanged by the given symmetry, so a nonzero (2) changes the length of their joining segment. The estimate is on the first variation. No fixed range of nonlinear displacements independent of $\epsilon$ follows.

## The local rescaling

Solve the linear strain equation on a fixed small positive disk with input $k=w(r/\epsilon)dr^2$, extending by zero near the center. The bounded local right inverse used in the [observation argument](./R940-completing-the-polar-observations-from-the-spatial-inverse-alone.md) gives a tangential covector $V$ and normal component $u$ with
$$
           \nabla_i V_j+\nabla_j V_i+2uB_{ij}=k_{ij},\qquad
           \|V\|_{H^1}+\|u\|_{L^2}\le C\epsilon .                        \tag{3}
$$
Indeed $k$ has $L^2$ norm $O(\epsilon)$ and eliminating $u$ gives the small perturbation of a constant elliptic first-order system on the tangential components. Average for the two axis reflections. In particular $V$ is odd under $x\mapsto-x$ in Cartesian components. On fixed compact annuli away from zero all fixed derivatives are $O(\epsilon)$ by the homogeneous interior estimates for small $\epsilon$.

In the variables $y=x/\epsilon$ use $V_\epsilon(y)=V(\epsilon y)/\epsilon$, $u_\epsilon(y)=u(\epsilon y)$. On the expanding disks the $L^2$ norms of $\partial V_\epsilon$ and $u_\epsilon$ are bounded uniformly by (3). Oddness and Poincaré bound $V_\epsilon$ in $H^1$ on each fixed centered disk. The rescaled equation has right side $w(|y|)d|y|^2$, meaning the meridian tensor $w(|y|)\,d|y|\otimes d|y|$, and coefficients tending smoothly on compact sets to the constant ones. The connection term has the extra factor $\epsilon$. Interior elliptic estimates after the same elimination give bounds of all fixed orders on smaller compact sets. Thus along subsequences there is smooth local convergence to a solution on the plane with $u_\infty\in L^2(\mathbb R^2)$.

Apply the scalar compatibility operator
$$
                k\longmapsto \partial_{22}k_{11}
                    -2\partial_{12}k_{12}+\partial_{11}k_{22}.
$$
It kills the constant symmetric gradient. On the radial input it gives $-w'(s)/s$, $s=|y|$. To see this at $(s,0)$ the first term is $w'/s-2w/s^2$, the mixed derivative before multiplication by $-2$ is $w'/s-w/s^2$, and the last term is zero. Rotation gives the same formula everywhere. Consequently
$$
          2(\lambda_2\partial_{11}+\lambda_1\partial_{22})u_\infty
                                     =-w'(s)/s .                        \tag{4}
$$
There is at most one $L^2$ solution by the Fourier symbol. For $C=\operatorname{diag}(\lambda_2,\lambda_1)$ the fundamental solution of $\operatorname{div}(C\nabla)$ is $(2\pi\sqrt{\det C})^{-1}\log|C^{-1/2}y|$ by linear change of variables. Convolution with half the right side of (4) gives an $L^2$ function since both its mass and first moments vanish and the logarithmic potential decays as $O(|y|^{-2})$. At the origin the angular part of the logarithm integrates against $\int w'=0$. The remaining radial integral is
$$
             -\frac1{2\sqrt{\det C}}\int_1^2 \log s\, w'(s)\,ds ,
$$
which gives (2). The value is the same in every subsequential limit, hence the convergence holds for the original inputs.

## Removing all nonradial strain

Multiply the displacement in (3) by a fixed invariant cutoff equal to one near the support for all sufficiently small $\epsilon$ and vanishing before the edge of the disk. Extend with copies and by zero. Its strain is the desired first term of (1) plus an error $h_\epsilon$ supported on a fixed annulus. By (3) and the homogeneous interior estimates $h_\epsilon=O(\epsilon)$ in every fixed smooth norm. This multiplication is by a cutoff on the displacement, so the only unprescribed strain comes from the annulus of cutoff derivatives.

Choose the even radial cokernel controls as in the [actual variation theorem](./R940-finite-observations-can-be-varied-on-actual-rotational-metric-spheres-near-either-negative-waist.md), with supports before the cutoff annulus if desired, and the odd partners and the full $k$ integral gauges from the [positive collar result](./R940-a-positive-collar-detects-the-whole-unbordered-geometric-kernel-through-any-number-of-simple-turns.md). Use a terminal ellipse smaller than all these fixed supports. Apply that geometric inverse with free pole, zero gauge data and direct strain $-h_\epsilon$. There is no optical equation in this linear solve. By the uniform inverse at the fixed reference and smooth data estimates the compensating coefficients and all fixed norms of the solution, including the free polar values, are $O(\epsilon)$. The integrated displacement can be taken $O(\epsilon)$ on the whole sphere by fixing one frame and origin, then averaging for symmetry. Only even controls occur. Add it to the cut-off displacement. This gives exactly (1), preserving the limit (2) and the smallness off the poles. In comparing different $\epsilon$, the small geometric inverse has only seen the error on a fixed annulus. It was never applied directly to a source with growing derivatives at the pole.
