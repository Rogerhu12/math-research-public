# Cancellation of the auxiliary quintic joins in the physical projected solution

Take the actual R556 solution including the frozen external coefficient and both continuous meridional turning circles. The statement applies equally to a genuine R549 solution of the same four projected field equations. On every interior neighborhood on which the reference physical field is $C^4$, the metric is smooth and the fixed cutoff is at least $C^2$, the **total physical scalar is $C^3$ in material time**, also through the artificial nodes of the comparison quintic. All its angular derivatives have the same radial regularity there. At every such join
$$
 [z_{\tau\tau\tau}]=-[ (q_3)_{\tau\tau\tau}].
$$
If the multiplier vanishes, or where the cutoff $\chi$ vanishes on a neighborhood, the total scalar is $C^4$ in material time. The statements concern the open annulus, including its regular turning circles. The projected mouth equations alone do not identify all angular traces across a polar cut.

Indeed let $P=P_3$ be Fourier projection in the **fixed material angle** $\theta$ onto $1,\cos3\theta,\cos6\theta,\cos9\theta$. Put $U=P v$ and $Y=(I-P)v_b$. Both $q_3$ and $xd_1A$ belong to the image, so the exact field is $Y+U$; the fixed $Y$ is at least $C^4$. Projection commutes with every material time derivative. In the normalized untransformed equation the only occurrence of $U''$ is $P[CJ\,U'']$ with $J=W^{-3/2}$ and $C=(v_{\theta\theta}+u v_\tau)/w^2-1$, $u=(\log w)'$. This matrix is uniformly invertible on the actual shooting tube. Factoring it and using the remaining true $X,M,C,W$ formula writes $U''$ in terms of $\tau,U,U'$ and the external profile. The reconstruction of $Y$ does not require differentiating either numerical gauge; their rows fix two numbers and insert no meridional point masses in the primal equation.

At fixed control the outside source is $\delta\kappa\,c_{\rm ext}$ with
$$
 c_{\rm ext}=l_b b_b/l_x,\qquad l_x=(-C_x)^{-\chi},
 \qquad b_b=-w_b^2\sqrt{W_b}\,Z/(4v_b^2).
$$
Here $C_x$ is evaluated at the smooth starting input $v_b+q_3+xd_1 A$, with the starting metric at that control. Thus $c_{\rm ext}$ is $C^1$ globally across the artificial joins: $C_x$ involves $(q_3)_\tau$ only to first radial order. All the other explicit data of the ODE, in particular $Y_{\tau\tau}$, are $C^2$ there. Starting from $U\in C^2$, the ODE now gives $U\in C^3$. This is the cancellation in the first display. It also shows why taking separate absolute bounds on $q_3'''$ and $z'''$ and adding a jump at every such node overcharges the physical third derivative.

For reference the remaining jump, where one-sided fourth derivatives are taken at an artificial node with otherwise $C^4$ input, is exactly
$$
 P[CJ]P\,[U^{(4)}]=
 -\delta\kappa\,P\!\left(c_{\rm ext}\,\frac{\chi u_x}{w_x^2 C_x}[(q_3)_{\tau\tau\tau}]\right).
$$
The subscript $x$ means the base on which the auxiliary profile was frozen; $CJ$ on the left is at the actual solution. To obtain the identity, differentiate the strong equation twice on both sides and subtract. Every term other than its meridional fourth derivative and $[c_{\rm ext}'']$ is continuous, since $U$ is already $C^3$. The physical volume sign here is $+w^2FJ+\delta\kappa c_{\rm ext}$. Changing the sign convention for the entire equation changes neither assertion. [Exact nonlinear shooting equation](../results/R549-a-full-radial-nonlinear-zero-through-physical-frequency-nine.md) · [Original external column and its reanchoring](../results/R553-a-strictly-ordered-physical-foot-on-the-nonlinear-four-mode-solution-graph.md) · [Actual rotation lock](../results/R556-the-prescribed-physical-rotation-at-a-nonlinear-four-mode-radial-zero.md)
