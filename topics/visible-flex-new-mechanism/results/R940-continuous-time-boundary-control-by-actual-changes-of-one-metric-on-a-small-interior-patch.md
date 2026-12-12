# Continuous-time boundary control by actual changes of one metric on a small interior patch

**Proved.** Consider a smooth closed disk $D$ and a compact real time interval $I$. Let $F_t=(Y_t,w_t)$ be embedded disks in three-space, continuous in time with all spatial derivatives up to the boundary, with **one** smooth first form $g$. Suppose the horizontal projections are regular and the second forms $b_t$ are definite. Choose the normals so that $b_t$ is positive, using $b_{ij}=n\cdot F_{ij}$. In just one open coordinate patch $U\Subset D^\circ$ suppose for each $x\in U$ the function
$$
          t\longmapsto z_t(x)=
            \frac{(b_t)_{12}+\mathrm i\sqrt{\det b_t}}{(b_t)_{11}}
$$
is continuous and injective with image of planar measure zero. A piecewise smooth simple arc suffices. No such hypothesis is needed on the rest of the disk.

Fix an auxiliary unit boundary normal $\nu$ transverse to the circle, independent of the changing immersion. Take $j\ge 2$. Let $f\in C(I;C^j(\partial D))$ satisfy the three linearized projected holonomy conditions at every time, defined below. Then for **every** $\eta>0$ and all sufficiently small $s>0$ there are a real metric $g_s$ equal to $g$ off a compact subset of $U$ and an entire continuous motion of exact isometric disks $F_{s,t}=(Y_{s,t},w_{s,t})$ for this one $g_s$, such that
$$
 \begin{aligned}
 w_{s,t}|_{\partial D}&=w_t|_{\partial D},\\
 \sup_{t\in I}\left\|\partial_\nu (w_{s,t}-w_t)-s f_t\right\|_{C^j(\partial D)}
                       &\le \eta s .
 \end{aligned}                                                     \tag{1}
$$
One may require convergence of the metrics and motions in any fixed finite spatial norm, uniformly in time, by taking the scales accordingly. In particular strict embedding and focal margins persist. The support can be required to lie in any smaller nonempty open part of $U$.

The metric perturbation is static, with the full exterior jet unchanged. This gives the entire tangent space of boundary changes in a **one-sided approximation by true solutions**, allowing metric perturbations larger than $s$. It does not give a bounded right inverse, exact prescribed Neumann traces for a fixed positive $s$, or an iteration with summable costs. Unlike a finite Hermite theorem, the output residual is priced on the continuum with no modulus of the input in time beyond continuity.

## Boundary conditions and the ordinary local solution

For the given height trace and prescribed normal derivative use the planar metric $\gamma=g-dw^2$. Transport a coframe once around the boundary by $dS=S\Gamma(\gamma)$, starting at the positive square root at a chosen point. Record the rotation defect of the final frame relative to the starting frame, in a local angle at identity, and the two components of $\oint S\,dx$. Use a fixed global disk chart, with the usual coordinate transformation if necessary. These three quantities depend only on the boundary metric one-jet and height one-jet by the [tangential connection formula](./R940-simultaneous-positive-disks-with-full-height-and-all-but-finitely-many-normal-data.md). They vanish on the actual disks. Let $\mathcal H_t f$ be their derivative when the metric jet and height trace stay fixed and the transverse derivative varies by $f$. Condition (1) uses $\mathcal H_t f_t=0$. Any motion of actual compatible exterior collars with this first-order boundary variation necessarily satisfies the condition. A change of starting frame or base point does not change the zero-kernel at the closed data.

For metrics $g+h$ near $g$ solve, with the original height trace,
$$
 \det_{g+h}\nabla^2_{g+h}w=K(g+h)(1-|dw|_{g+h}^2).
$$
The derivative in height is uniformly definite in its second-order coefficients, up to sign, since the covariant height Hessian is $n_3 b$. It has no zero-order term. Dirichlet Schauder theory and the implicit function theorem give a unique nearby solution and smooth dependence on the metric in $C^{m,\alpha}$ at each sufficiently large fixed $m$, $0<\alpha<1$. The constants are uniform over this compact family, using continuity in a higher spatial norm. The [flat development](./R940-actual-isometric-polar-disks-with-a-prescribed-boundary-curve-of-the-Gauss-image.md) of the planar metric gives actual nearby immersions with continuous placements, chosen near the original ones via the frame and position at one base point. One can use a higher $m$ to control any requested finite number of derivatives. The derivatives of position of the planar development determine it by integration. The usual embedding openness on a compact disk gives the claimed embeddings.

Write $\mathcal B_t(h)$ for the resulting **change** of the Neumann trace and $R_t=D\mathcal B_t(0)$. For inputs compactly supported in a fixed interior compact set, $R_t$ is integration against a smooth tensor kernel in the input and boundary variables, with bounded spatial derivatives of every fixed order uniformly in $t$. Indeed differentiate the Dirichlet equation. Its right side is a linear differential operator of order at most two on $h$. Use the normal derivative of the Dirichlet Green function away from its diagonal and integrate by parts on the support. Equivalently these bounds follow by interior and boundary elliptic regularity on separated sets. In particular on these supports $R_t$ takes the spatial uniform norm boundedly into $C^j(\partial D)$, and oscillatory smooth inputs of fixed compact support with nonzero linear phases have output smaller than every inverse power of their frequency. The same estimates hold for uniformly smooth time-dependent amplitudes.

## Individual linear response from any interior open set

For each fixed $t$ and nonempty open $O\Subset D^\circ$,
$$
      \overline{ R_t(C_c^\infty(O;\operatorname{Sym}^2))}
                           ^{\,C^j(\partial D)}=\ker\mathcal H_t .       \tag{2}
$$
The inclusion from left to right follows by development. First allow support anywhere in the disk interior and take a smooth $f$ in the kernel. Give the linearized height $u$ zero trace, transverse derivative $f$ and choose successive normal derivatives along the boundary so its homogeneous linearized height equation at fixed $g$ vanishes there to arbitrarily high finite order. This is the ordinary noncharacteristic recursion since the normal-normal coefficient is definite. Extend the finite jets by a Taylor polynomial with collar cutoff.

Here are details that convert these scalar jets to position jets. The planar metric variation $k=-dw\otimes du-du\otimes dw$ is infinitesimally flat to the prescribed order along the boundary by the graph curvature identity. We seek a variation of the coframe of $Y$ with this metric variation. Write the old coframe as $S$ and the variation as $B$. Use
$$
                     dB=B\Gamma+S\dot\Gamma[k].
$$
Solve first along the circle with initial derivative of a compatible frame, so $B^tS+S^tB=k$. This equality propagates by metric compatibility. The zero linearized rotation defect makes $B$ periodic. The zero linearized translation defect permits integration of $B\,dx$ to a periodic boundary position variation. Extend $B$ along the transverse coordinate using the transverse equation. The tangential equation holds to the corresponding high jet order since its defect solves the transverse linear equation with forcing the linearized curvature, with zero initial value. This follows by commuting the two first-order equations, using flatness of the base. The position equation has the same jet consistency since the connections and their variations are torsion free. Integrating in the transverse direction supplies a position variation $(V,u)$ with induced metric variation $h_0$ vanishing to any chosen finite order on the boundary. Cut it off smoothly toward the disk interior, away from the prescribed jets.

The path $F+\epsilon(V,u)$ has fixed height trace and metric $g+\epsilon h_0+O(\epsilon^2)$, so Dirichlet uniqueness gives $R_t(h_0)=f$. Cut off $h_0$ itself near the boundary. By taking sufficiently many zero jets, these compactly supported tensors converge to $h_0$ in the required $C^{m,\alpha}$ norm. This proves the density with unrestricted interior support. Smooth members of the kernel are dense in the $C^j$ kernel by smooth approximation and subtraction of a fixed finite list with images forming a basis of the range of $\mathcal H_t$.

To restrict support, a continuous functional on $C^j(\partial D)$ annihilating the responses from $O$ gives by the smooth interior kernel a smooth contravariant tensor density $S^{ij}$ on $D^\circ$ vanishing on $O$. It has
$$
                     \operatorname{div}_g S=0,\qquad S:b_t=0.
$$
Indeed the responses to $\mathcal L_V g$ and to $-2u b_t$ for compactly supported $V,u$ vanish, as seen from the corresponding interior tangential and normal position variations. In local isothermal coordinates of the positive form $b_t$ we have $S^{22}=-S^{11}$. The two divergence equations for the density say for $v=S^{11}-\mathrm i S^{12}$ that $\partial_{\bar z}v=A v+B\bar v$ with smooth lower-order coefficients. To see unique continuation directly, set $a=(Av+B\bar v)/v$ away from the zeros and zero at the zeros. Locally solve $\partial_{\bar z}p=a$ by the Cauchy integral with a cutoff on a slightly larger chart. For bounded $a$ this gives a continuous $p$ with local $W^{1,q}$ regularity for finite $1<q<\infty$. Thus $e^{-p}v$ is distributionally holomorphic and is holomorphic. Vanishing on any open part propagates. Connectedness gives $S=0$ everywhere inside. By Hahn–Banach this proves (2).

For a continuous family $f_t$ as in (1), apply (2) separately and use a finite continuous partition of unity in time. For any error allowance this gives a tensor $h_t$ continuous in time with all spatial derivatives, supported on a common compact subset of $U$, such that $R_t(h_t)$ approximates $f_t$ uniformly. This intermediate tensor is allowed to vary in time. The rest of the proof removes that dependence from the metric itself.

## Replacing the time-dependent tensor by positive combinations

At each $x$ identify the quotient of symmetric covariant tensors by $\mathbb R b_t$ with two real components, for instance by subtracting a multiple of $b_t$ to make the $11$ entry zero. This identification varies smoothly in the positive form. A tensor in the discarded direction has zero $R_t$ when supported in the interior. Put
$$
 \ell_t(\xi)=b_t(\xi^\perp,\xi^\perp),
 \qquad \xi^\perp=(-\xi_2,\xi_1),\qquad |\xi|=1
$$
in the chosen coordinates. In the quotient, the positive cone of the following functions of $t$ is dense in all continuous pairs,
$$
                 -\frac{\xi\otimes\xi}{2\ell_t(\xi)^2}.               \tag{3}
$$
This is the [continuous positive symbol calculation](./R940-continuous-positive-cap-symbols-have-no-separating-measure-while-an-exact-moving-elliptic-kernel-cannot-be-compactly-supported.md#variable-coefficients-and-rotating-elliptic-axes). For clarity, a separating functional gives a symmetric matrix of finite real measures $S$ with $S:b_t=0$. Up to a common positive scalar depending on the direction, its pairing has the form
$$
                \Re\int_I (s-z_t)^{-2}\,d\mu(t),\qquad s\in\mathbb R ,
$$
using $\xi$ proportional to $(1,s)$. The change of the two measure components is invertible. Indeed $\ell_t(1,s)=b_{11}|s-z_t|^2$ and the trace condition leaves the two numerators $(s-\Re z_t)^2-(\Im z_t)^2$ and $2(s-\Re z_t)\Im z_t$. Integration over the real line gives zero. One sign forces identical vanishing. Push the complex measure onto the simple arc and add its reflected conjugate on the lower arc. The derivative of the Cauchy transform vanishes on the real axis and hence on the connected complement of the two disjoint simple arcs. The transform decays at infinity, so is zero there. It is locally integrable, and the arcs have area zero. Taking its distributional $\bar\partial$ shows the measure is zero. The arcs are disjoint and the time parametrization injective, so the original functional vanishes.

Approximate the quotient of $h_t(x)$ at each fixed $x$ by finitely many such directions with nonnegative real coefficients. The approximation persists locally by continuity. Use a finite spatial partition on a compact neighborhood of the support, with smooth squared weights summing to one there. One may take ordinary smooth cutoffs divided by the square root of their sum of squares and then multiply by a common cutoff equal to one on the support, taking the covering also over the transition where the target is zero. Directions may be perturbed slightly so none agree up to sign. Consequently $R_t(h_t)$ is approximated uniformly in the desired trace norm by $R_t(K_t)$ where
$$
 K_t=-\sum_\rho \frac{\chi_\rho(x)^2}{2\ell_t(\xi_\rho)^2}
                                  \xi_\rho\otimes\xi_\rho ,
$$
with **time-independent**, smooth, compactly supported real $\chi_\rho$. Coefficient square roots are included in these amplitudes. This uses the interior uniform-to-trace estimate and the exact annihilation of the discarded multiples of $b_t$. Select both approximation errors with sum below $\eta/2$.

## A single physical perturbation and the exact nonlinear response

Fix all amplitudes and directions just selected. For a large frequency $\lambda$ use the common metric increment
$$
 H_s=\frac{\sqrt s}{\lambda}\sum_\rho 2\chi_\rho(x)\,I_2
                               \cos(\lambda \xi_\rho\cdot x) .
$$
Here $I_2$ denotes the coordinate tensor, not the background metric. We claim
$$
                  \mathcal B_t(H_s)=s R_t(K_t)+o(s)
                        \quad\text{uniformly in }t .                   \tag{4}
$$

Construct auxiliary compactly supported physical variations $V_t=dF_t(v_t)+u_t n_t$. Their linearized metric is
$$
        P_t(v,u)_{ij}=\nabla_i v_j+\nabla_j v_i-2u(b_t)_{ij}
$$
with $v$ written covariantly on the right. For each packet take the real part of its complex phase times $\sqrt s/\lambda$ times series
$$
           u=\sum_{k=0}^{M}\lambda^{-k}u_k,\qquad
           v_j=\lambda^{-1}\sum_{k=0}^{M}\lambda^{-k}v_{jk}.
$$
At each order the same square linear map on the three amplitudes is used,
$$
       (v,u)\longmapsto \mathrm i(\xi_i v_j+\xi_j v_i)-2u(b_t)_{ij}.
$$
It is invertible by contraction against $\xi^\perp$ twice, followed by the injectivity of the symmetrized product with $\xi$. At leading order the right side is $2\chi I_2$, so $u_0=-\chi/\ell_t(\xi)$. At each later order use minus the symmetrized covariant derivative of the preceding $v$ amplitude. All amplitudes are smooth, compactly supported, uniformly bounded with all fixed derivatives and continuous in time. The summed linearized metric differs from $H_s$ by $E_t$ of size at most $C\sqrt s\,\lambda^{m+1-M}$ in $C^{m,\alpha}$, a deliberately loose bound including all differentiated phases.

Use sufficiently large fixed $m$ for the trace and desired convergence norms, put $\lambda=s^{-1/(8m+16)}$, and then take $M$ so large that the bound on $E_t$ is $o(s)$. The exact auxiliary first form is
$$
         (F_t+V_t)^*e=g+H_s+E_t+Q_t,\qquad Q_t=dV_t^t dV_t .
$$
The bounds $\|H_s\|_{m,\alpha}\le C\sqrt{s}\lambda^{m+1}$ and $\|Q_t\|_{m,\alpha}\le Cs\lambda^{m+1}$ give
$$
       (\|H_s\|_{m,\alpha}+\|E_t+Q_t\|_{m,\alpha})
                       \|E_t+Q_t\|_{m,\alpha}=o(s).
$$
The auxiliary immersions agree with the originals near the boundary, and converge in the needed norms. Dirichlet uniqueness gives $\mathcal B_t(H_s+E_t+Q_t)=0$. Apply the mean value formula between these **two** arguments and use bounded second derivatives of $\mathcal B_t$. The preceding product bound yields
$$
                     \mathcal B_t(H_s)=-R_t(Q_t)+o(s).
$$
In particular a possibly much larger quadratic error estimate in $\|H_s\|_{m,\alpha}$ alone is not needed.

Finally, in the spatial uniform norm,
$$
 dV_t=\sqrt s\sum_\rho
    \frac{\chi_\rho}{\ell_t(\xi_\rho)}
       \sin(\lambda\xi_\rho\cdot x)\,n_t\otimes\xi_\rho
                       +O(\sqrt s/\lambda).
$$
In $R_t(Q_t/s)$ the crossed products tend to zero by the separated smooth kernel since each sum and difference of distinct wave covectors is nonzero. The sine squares give their constant part $1/2$. This proves (4). Taking $g_s=g+H_s$ and its actual Dirichlet developments proves (1). All remainders here are uniform for the chosen finite amplitudes, not for arbitrarily varying demands on the trace error.

## Scope for the closed motion

This argument prices the **whole boundary function and every time**. It needs an exact common positive disk family with a simple symbol path somewhere inside it. Model examples of such families follow by the quadratic disk construction, using a regular injective anisotropy arc and sufficiently small radius with time-derivative control. The [real off-axis calculation](./R940-continuous-positive-cap-symbols-have-no-separating-measure-while-an-exact-moving-elliptic-kernel-cannot-be-compactly-supported.md#a-simple-elliptic-shape-curve-throughout-the-complete-118-interval-sphere-motion) motivates the symbol hypothesis, but those approximate closed immersions do not by themselves give this exact background. A uniform estimate on the allowed step versus the required trace accuracy and the actual exterior response is still needed to close a prescribed global gap.