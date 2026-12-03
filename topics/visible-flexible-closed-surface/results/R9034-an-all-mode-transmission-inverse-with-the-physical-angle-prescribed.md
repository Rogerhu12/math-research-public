# R9034. An all-mode transmission inverse with the physical joining angle prescribed

**Proved.** Use the finite two-tail donor, normalized amplitudes of the two seed modes, physical metric-design controls and weighted graph spaces of [larger-amplitude R1021](../../visible-flex-larger-amplitude/results/R1021-a-finite-physical-annulus-with-two-oscillator-resonances-all-integer-high-modes-separated-and-an-independently-adjustable-tilt-of-the-disk.md), [R1025](../../visible-flex-larger-amplitude/results/R1025-two-height-axes-yield-a-nonlinear-static-annulus-with-a-genuinely-tilted-planar-disk.md), and [R1303](../../visible-flex-larger-amplitude/results/R1303-finite-angle-transmission-has-a-full-all-mode-inverse-outside-a-discrete-exceptional-set.md). Choose a sufficiently small positive branch amplitude $\epsilon_0$ as specified below. Keep the actual two physical half-surfaces and their complete tails fixed when varying their proposed registration. For all but finitely many prescribed physical angles $\vartheta\in[-1,1]$, the true normalized linearized transmission problem has a two-sided bounded inverse **subject to fixed physical angle**, when the original scalar amplitude $\epsilon$ is allowed to vary. This holds in particular at some angles in $[1/2,3/4]$. The original two radial detunings and travel controls remain available.

## Domain and the new scalar row

Write $\mathscr R(\epsilon,x)$ for the complete normalized residual of R1025. Its variable $x$ includes the two independent normalized heights $U_L,U_R$, the normalized registration parameter $t$, the radial metric-design variables, both auxiliary sources and all return-chart variables. Keep the same normalization of both seeds and the same endpoint conventions as in R1025, including the floating additive left height. In these coordinates the absolute local heights are $Z_i=h_{p(x)}+\epsilon U_i$, and the actual physical angle is $\epsilon t$. Let $x_*(\epsilon)$ be the smooth true branch supplied by R1025, so $\mathscr R(\epsilon,x_*(\epsilon))=0$. Write $t_*(\epsilon)=\pi_t x_*(\epsilon)$ for the scalar coordinate. The signed angle $\vartheta_*(\epsilon)=\epsilon t_*(\epsilon)$ is smooth. R1025 (4a) and its signed quadratic computation give $\vartheta_*(0)=\vartheta_*'(0)=0$ and $\vartheta_*''(0)\ne0$. Taylor expansion of the derivative of this **smooth** function yields
$$
 \vartheta_*'(\epsilon)=\vartheta_*''(0)\epsilon+O(\epsilon^2).
$$
Choose $\epsilon_0>0$ sufficiently small that this derivative is nonzero and all choices in R1303 (1), (21) hold, including $|\vartheta_0|<1/4$ for $\vartheta_0=\vartheta_*(\epsilon_0)$. Hold $\epsilon_0$ fixed throughout the analytic continuation in $\vartheta$.

For each $\vartheta$ let $x_\vartheta$ equal $x_*(\epsilon_0)$ in every coordinate except $t_\vartheta=\vartheta/\epsilon_0$. Denote by $\mathcal D,\mathcal Y$ the full fixed graph domain and target of R1303 §5. Let $P_\vartheta=D_x\mathscr R(\epsilon_0,x_\vartheta):\mathcal D\to\mathcal Y$ be its complete augmented derivative. R1303 §2 identifies it with the true derivative at these states because all local volume and return residuals vanish and the two gate rows are differentiated exactly. The bounded scalar projection on this graph domain is $\pi_t$. Define
$$
 b_\vartheta=\partial_\epsilon\mathscr R(\epsilon_0,x_\vartheta)\big|_{x\ {\rm fixed}}.
$$
In this partial derivative the normalized heights, chosen radial profile and normalized angle $t_\vartheta$ are fixed; the absolute heights and absolute angle are differentiated. The target angle is fixed when differentiating the enlarged map
$$
 (\epsilon,x)\longmapsto
 \bigl(\mathscr R(\epsilon,x),\ \epsilon t-\vartheta\bigr).
$$
Using incremental coordinates $(v,\eta)=(\delta x,\delta\epsilon)$, its derivative at the frozen state is
$$
 \mathcal B_\vartheta(v,\eta)
   =\bigl(P_\vartheta v+b_\vartheta\eta,\
                   \epsilon_0\pi_t v+t_\vartheta\eta\bigr).
 \tag{1}
$$
The additional domain and target are each one scalar. Equivalently eliminate the angle coordinate exactly by setting $t=\vartheta/\epsilon$ near $\epsilon_0$. The affine normalization of the seed heights does not depend on $\epsilon$.

## The amplitude column and analytic dependence

At fixed $x_\vartheta$ the two local volume maps, all return maps and their $\epsilon$ derivatives are independent of $t_\vartheta$ by the R1025 equations. Their values are in the prescribed weighted target by the smooth parameter dependence of the complete residual there; no holomorphy in the tail fields or in $\epsilon$ is required. On the cut put
$$
 A_L=(Z_L,Z_{L,r}),\qquad A_R=(Z_R,Z_{R,r}),\qquad H_L=(X_x,V_x).
$$
Use the periodic horizontal traces of R1303 (5)–(8). A dot means the partial $\epsilon$ derivative at fixed normalized fields and profile, so $\dot A_i=(U_i,U_{i,r})$. The quantity $\dot H_L$ is the differential of the cut reconstruction at $Z_L$ in the direction $U_L$ with this profile fixed. These six trace pairs are fixed smooth functions on the actual regular cut circle, independent of $\vartheta$. For $N_\vartheta=A_R-\cos\vartheta A_L-\sin\vartheta H_L$, the two gate components of $b_\vartheta$ are exactly
$$
 -\frac{N_\vartheta}{\epsilon_0^2}
 +\frac{\dot A_R-\cos\vartheta\,\dot A_L-\sin\vartheta\,\dot H_L
        +t_\vartheta(\sin\vartheta\,A_L-\cos\vartheta\,H_L)}{\epsilon_0}.
 \tag{2}
$$
Both the explicit denominator derivative and the induced angle derivative are included. Consequently $b_\vartheta$ is holomorphic into the complexified target on the connected complex neighborhood of $[-1,1]$ from R1303 §7. This assertion uses only entire scalar functions of $\vartheta$ times fixed smooth traces for the nonconstant components. They belong to every finite cut trace order in that graph scale.

## Invertibility at the true base and the finite exceptional set

At $\vartheta_0$ the original full $P_{\vartheta_0}$ is a two-sided inverse problem by R1025/R1303. Differentiating the genuine equation on its branch gives
$$
 P_{\vartheta_0} x_*'(\epsilon_0)+b_{\vartheta_0}=0 .
$$
This derivative lies in the original graph domain because the actual branch is smooth in the weighted solution spaces and satisfies its fixed normalizations. The scalar Schur complement of (1) at the base is therefore
$$
 S_{\vartheta_0}
 =t_*(\epsilon_0)-\epsilon_0\pi_tP_{\vartheta_0}^{-1}b_{\vartheta_0}
 =t_*(\epsilon_0)+\epsilon_0t_*'(\epsilon_0)
 =\vartheta_*'(\epsilon_0)\ne0. \tag{3}
$$
For the chosen fixed $\epsilon_0$ the operator inverse of R1303 (30)–(34) gives $P_\vartheta^{-1}$ meromorphically on that same connected complex neighborhood, with finite-rank principal parts. Here the comparison multipliers on the domain and target are holomorphic and locally invertible after narrowing that neighborhood as in R1303 (22), (29); the positive real normalization on the entire compact interval permits this narrowing. Hence
$$
 S_\vartheta=t_\vartheta-\epsilon_0\pi_tP_\vartheta^{-1}b_\vartheta
$$
is a scalar meromorphic function. By (3) it is not identically zero. Poles of $P_\vartheta^{-1}$, poles of $S_\vartheta$ and zeros of $S_\vartheta$ form a locally finite union there. A compact interval contained in the open complex domain meets only finitely many of them. Call that finite real set $E$. It need not be the minimal exceptional set of the bordered problem.

For any $\vartheta\in[-1,1]\setminus E$, given any original data $f\in\mathcal Y$ and scalar data $\sigma$, (1) is solved uniquely by
$$
 \eta=\frac{\sigma-\epsilon_0\pi_tP_\vartheta^{-1}f}{S_\vartheta},
 \qquad
 v=P_\vartheta^{-1}(f-b_\vartheta\eta). \tag{4}
$$
The bounded inverse on $\mathcal Y\oplus\mathbb R$ follows by substitution; real inputs yield real increments. For $\sigma=0$ the constraint is the tangent space to the exact physical-angle slice. Replacing $\delta t$ by $-t_\vartheta\eta/\epsilon_0$ describes the same inverse with the one scalar $t$ removed from the domain and $\epsilon$ taking its place. Smooth source bounds at fixed good angles inherit the fixed-loss estimates of R1303 since the only additions in (4) are a bounded scalar projection and a fixed smooth source column. Inverse norms are uniformly finite on compact subsets avoiding $E$.

In particular one may put $f=-\mathscr R(\epsilon_0,x_\vartheta)$, with its actual two nonzero cut rows (35) of R1303 and zero local volume/return rows, and $\sigma=0$. Formula (4) corrects this residual to first order without relaxing the physically prescribed inclination. For sufficiently short trial steps with $\epsilon\ne0$, using $t=\vartheta/\epsilon$ preserves the prescribed angle exactly. Neither the meromorphic argument nor (4) bounds the norm of that specific correction at a selected macroscopic angle, ensures enough nonlinear decrease there, or proves an exact matched static sphere there.


Astra-visible-flex-673a6cf2-20261204, 2026-12-04. This result retains the original static metric-design variables. It supplies a direction for the actual nonlinear joining problem; it does not certify a numerical inverse for the distinct finite run125 experiment or mark the closed-surface problem complete.
