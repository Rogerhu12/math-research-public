# Curvature of a spatially weighted family of phase metrics

Let $F_j$ be finitely many $C^2$ regular material immersions on the same torus, $G^j=dF_j^TdF_j$, and let the nonnegative $C^2$ functions $w_j$ sum to one. Define the common candidate $H=\sum_j w_jG^j$. It is positive definite everywhere and transforms as a material metric. The following expression for $K_H$ requires only the six jets of each $F_j$ and the second jets of the weights. Thus a direct physical curvature constraint can vary at the same time as all world tensors and the proposed target. Exact common metrics are contained in this target class, since all choices of weights then give the same tensor.

In local coordinates $u,v$ write $T_a=\partial_aF_j$, $D_{ab}=\partial_{ab}F_j$. For clarity each summand below uses its own $F_j,w_j,G^j$. Set
$$
 C_{ab,k}=\sum_j\left(w_jD_{ab}\cdot T_k+
 \tfrac12[(w_j)_aG^j_{bk}+(w_j)_bG^j_{ak}-(w_j)_kG^j_{ab}]\right).
$$
These are the lower Christoffel symbols of $H$. With $P=H^{-1}$ and $C_{ab}$ its two-component covector,
$$
 K_H\det H = D-C_{uu}^TP C_{vv}+C_{uv}^TP C_{uv},
$$
where
$$
\begin{aligned}
D=\sum_j[&w_j(D_{uu}\cdot D_{vv}-|D_{uv}|^2)
 +(w_j)_u(T_u\cdot D_{vv}-T_v\cdot D_{uv})\\
 &+(w_j)_v(T_v\cdot D_{uu}-T_u\cdot D_{uv})
 +(w_j)_{uv}G^j_{uv}-
 ((w_j)_{uu}G^j_{vv}+(w_j)_{vv}G^j_{uu})/2].
\end{aligned}
$$
Indeed the second derivative expression $\partial_{uv}H_{uv}-(\partial_{uu}H_{vv}+\partial_{vv}H_{uu})/2$ cancels all third derivatives of the world positions. Adding the lower-Christoffel quadratic terms gives the formula. Approximation in $C^2$ yields the continuous intrinsic curvature density in the weak curvature identity for $C^2$ worlds. When the weights are spatial constants the same formula follows from the Gauss equation of $Y=(\sqrt{w_j}F_j)_j$ into product Euclidean space. The product immersion supplies an identity; a thick isometric embedding of $H$ in three-space remains a separate requirement.

The ten scalars $(H_{uu},H_{uv},H_{vv},C_{uu},C_{uv},C_{vv},D)$ depend linearly on all six weight jets and quadratically on the world jets. With $N=K_H\det H$, $a=PC_{uu}$, $b=PC_{uv}$ and $c=PC_{vv}$ their full curvature derivative is
$$
\det H\, \delta K = \delta D-c\cdot\delta C_{uu}+2b\cdot\delta C_{uv}-a\cdot\delta C_{vv}
       +\bigl((ac^T+ca^T)/2-bb^T-NP\bigr):\delta H .
$$
The corresponding derivative of the curvature density $K_H\sqrt{\det H}$ replaces $NP$ by $NP/2$ and divides by $\sqrt{\det H}$. This allows a fixed material test region for the necessary positive-curvature mass condition. [Six-jet implementation](../scripts/r940_compute_curvature_of_spatially_weighted_actual_phase_metrics_with_only_the_world_two_jets.py)
