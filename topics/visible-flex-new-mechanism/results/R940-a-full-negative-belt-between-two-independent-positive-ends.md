# A full negative belt between two independent positive ends

**Proved.** There is a Fredholm construction for a negative annulus with a simple turn to positive curvature at **each** boundary. The two halves need not be related by a symmetry or have equal lower-order coefficients. Each absolute angular frequency now involves both of the two arithmetic phases. The means can be chosen to terminate on an elliptic waist at one end and a polar disk at the other. This is useful when two axial marks in a bent polar region supply the large displacement and the central waist need not have negative Gaussian curvature.

## Statement

Use two copies $j=1,2$ of the system (1) in the [shifted Airy calculation](./R940-the-large-coefficient-Airy-system-has-only-a-finite-obstruction-off-one-shifted-arithmetic-set.md), each with coordinate increasing **out** from an interior cut $l=-A$ through its own turn $0$ to $T>0$. Use its notation $p,q,a,b,F,H,V,W,J,E,I,c,d$. Give either copy independent real coefficients as in the [arbitrary positive strip](./R940-the-positive-strip-can-have-arbitrary-elliptic-coefficients.md), with $t-E-I^2/4>0$ for $t>0$. Retain the absolute Fourier norms and weights of the shifted calculation, with copies added. Assume angular period $\pi$ and signed Fourier indices $k$ even. Impose
$$
       p_1(l)=p_2(l),\qquad q_1(l)+q_2(l)=0 .                           \tag{1}
$$
These are the conditions for a common angular second-form variation and opposite mixed entries at an equal-scale interior cut. At each $T$ impose an incoming condition on nonzero frequencies as in the arbitrary positive strip: writing $Q_k=i\operatorname{sgn}(k)q_k$ for $k\ne0$, prescribe $Q+\sqrt T p$ from $Q-\sqrt T p$ by a return whose multiplier on each sign has modulus at most one, modulo compact maps. Here the occurrences of $p$ in those two expressions are projected off the mean. Allow compact cross returns and finite rows. In particular take $q_1(T)=0$ at a reflected positive waist and the usual disk return on side 2 including the $p_2$ mean and omitting the mixed mean. For the mean equations take one scalar terminal condition per side. A linear change of the four mean endpoint conditions by bounded trace functionals is allowed, with consistency tested by the final kernel.

Use subscript $0$ for angular mean. Put
$$
 \gamma=2A^{3/2}/3,\quad x=\gamma/\pi,\quad
 C=\frac14\int_l^0\frac{V_{1,0}+V_{2,0}}{\sqrt{-t}}\,dt,\qquad
 D=C+\frac{a_{1,0}(l)+a_{2,0}(l)}{2\sqrt A}.
$$
For a quadratic irrational $x$ with integral quadratic $f(x)=0$ assume
$$
   D-\frac7{72\gamma},\quad C+\frac5{72\gamma}
               \ \notin\ \left\{-\frac{\pi n}{16 f'(x)}:n\in\mathbb Z\right\}.
                                                                         \tag{2}
$$
The conclusion is a bounded integral formulation of index zero, equivalent to the system in the regularity class of the shifted calculation. In the case of trivial kernel one has the corresponding bounds on each fixed algebraic Fourier weight where the tests hold, with smooth inhomogeneities and prescribed incoming data. Finite borders of equal size are permitted. No large operator norm bound on the difference of the two sets of coefficients is necessary.

## Two shifted propagators on each mode

Let $(u_+,u_-)=((u_1+u_2)/2,(u_1-u_2)/2)$. We use this transform only for the principal scalar solution and the analysis of the interior cut. On each original copy use (7) of the shifted proof to recover $q_{\ne0}$ from $p,q_0$ and the independent trial scaled derivative $r_k$ of $p_k$ for $k\ne0$, with $m=|k|$. Thus
$$
                Q_k=r_k-(ap+bq+F)_k/m .
$$
The algebraic solves have the same bounds as before. Use both transformed scalar equations with source obtained by transforming the two expressions
$$
              Vp+Wq+F_t+aF+(\partial_z+b)(H+J)
$$
and projecting off the mean. In the $+$ equation use the shifted left derivative $P'_+(l)-s_m P_+(l)$, $s_m=\sqrt A D$ at large $m$. Give it the trial value
$$
                  (ap+bq+F)_{+,k}(l)-s_m p_{+,k}(l).
$$
In the $-$ equation use $P_-(l)+\sigma_m P'_-(l)/m^2$, $\sigma_m=C/\sqrt A$ at large $m$, with trial value $\sigma_m r_{-,k}(l)/m$. At $T$ use the two transformed right data of (9) of the shifted calculation, with the prescribed returns evaluated in the original copies. The outputs are $P,P'/m$. Low nonzero modes may use the usual finite changes of the two shifts avoiding singular scalar Green functions. At a fixed point the minus equation gives exactly $p_{-,k}(l)=0$. The plus equation and the recovered first equation give $\partial_z q_+(l)=0$ directly. This is why the **whole** trial product $bq$ was kept in the first boundary datum.

Keep four trial mean constants at $l$ for $p_j,q_j$ and form the four new mean functions by forward integration of the mean first-order equations with these initial constants, using trial functions in the integrands. Update the constants by subtracting the four mean endpoint residuals from the old constants in any fixed order. These rows can use the trial endpoint traces. At a fixed point all four equations hold, including $q_{+,0}(l)=0$ and $p_{-,0}(l)=0$ for (1). The mean outputs are compact by the same equicontinuity estimate as in the single-strip proof, and all constant operations have finite rank. The interior equivalence follows in each original copy by applying $\partial_z+b$ to the second equation defect and using its mean, exactly as in the shifted proof.

The scalar bounds (4)–(6) of that proof and (3) of the [second-phase calculation](./R940-a-second-family-of-Airy-phases-for-a-waist-interchanging-the-two-sides.md) hold under (2). Neither determinant proof requires a particular congruence class of the absolute index beyond the common even period. In particular the two reflected terms use the *same* right solution $R_m$ and have coefficients bounded by constant multiples of
$$
    (1+m|\cos(m\gamma+\pi/4)|)^{-1},
    \qquad (1+m|\sin(m\gamma+\pi/4)|)^{-1}                              \tag{3}
$$
respectively. The reflected terms at the left boundary act by $R_m(l)$ times the trial derivative datum and $-\sigma_m R'_m(l) r_{-,k}(l)/m$ respectively, before the reflected scalar factors. All source estimates in the two proofs are unchanged under the fixed transform.

## Compact products and independent positive ends

First take $J=0$. Modulo compact operators write the feedback as $S+U$ as in the shifted proof. The range of $S$ on a frequency has a pair of amplitudes times $(R_m,R'_m/m)$. In the bulk and cut functionals one may replace $q_k$ by $-i\operatorname{sgn}(k)r_k$, with compact errors after propagation. For the extra trial $bq$ on the cut this uses only multiplication of traces followed by the compact diagonal $1/m$ and frequency truncation, in the order given by the recovery identity.

Consider the square of $S$. On either diagonal block in copy parity the coefficient of $V$ is $(V_1+V_2)/2$, and similarly for $W$ and $a,b$ at the cut. This follows by conjugating a diagonal two by two multiplication by the fixed transform. The diagonal angular bulk matrix element on that block tends to $C$ by the oscillatory integral estimate for (12) of the shifted proof and integration by parts on the $W$ term. On a sequence with $m|\cos(m\gamma+\pi/4)|$ bounded, $R_m(l)^2\to A^{-1/2}$ and $R'_m(l)/m\to0$. Thus the additional $bq$ term has vanishing diagonal there and the plus boundary element tends to
$$
             A^{-1/2}\left((a_{1,0}(l)+a_{2,0}(l))/2-\sqrt A D\right)=-C .
$$
For bounded $m|\sin(m\gamma+\pi/4)|$, the minus boundary element is $-\sigma_m(R'_m(l)/m)^2\to-C$. Consequently the diagonal of each squared block tends to zero after including the two factors (3), whether or not there is a resonant subsequence.

On any fixed nonzero angular difference simultaneous near-resonance requires that difference times $\gamma$ be an integer multiple of $\pi/2$. Irrationality rules this out. At zero difference **between different copy parities**, even though both propagators are used on the very same index, the two factors in (3) have product $O(1/m)$ since at least one trigonometric factor is bounded away from zero. Thus every diagonal between the two reflected amplitudes tends to zero. Arbitrarily accurate angular bandwidth truncations in the trace norm follow from the convolution and weight estimates of the shifted proof. This proves compactness of $S^2$ without any smallness of the off-diagonal copy coefficients.

For $U$ the scaled solutions $Z_m$ of (11) there have the same estimates for both left conditions. Their scaled outgoing discrepancy at $T$ tends to zero. These conclusions hold after transforming the inputs and outputs by the two constant matrices, so $U^2$ is compact for bounded returns. In $US$ the terminal trace of each large reflected mode is exponentially small. In $SU$ the product estimates against $R_m$ apply separately to either of the two $Z_m$'s at bounded angular differences, including their exponentially small cut traces. These are compact by the same bandwidth argument. This proves index zero in the absence of $J$.

For nonzero positive coefficients use the cutoff of the arbitrary positive strip proof. With cutoff fixed away from zero, the part of the positive response using the **difference** of the two scalar propagators is compact. Indeed their direct Green terms coincide and the reflected product contains $R_m(u)$ at a positive distance from zero, or $R_m(T)$ for the terminal response, with at most polynomial prefactors. Any fixed output frequency is compact by the scalar integral formula. Thus for the positive coefficients and principal terminal terms one can use the plus propagator for both copies modulo compact operators. Undoing the copy transform leaves two independent frozen positive operators, each exactly (2)–(3) of the arbitrary positive strip proof. Each is Fredholm after subtraction from the identity, of index zero, with uniformly bounded high-frequency inverse as the cutoff approaches zero. In the two mixed products with $S$ use the same exponential separation from the negative part for each propagator. For the norm limit to the true coefficients the $O(t^3)$ estimates hold for both scalar kernels. The uniform inverse modulo compact operators in the positive proof gives the same Fredholm conclusion for their direct sum. Since $I-S$ has index zero and the mixed products are compact, the whole system also has index zero. Equal finite borders preserve it.

This is a geometric differential result. In particular the elliptic mirror condition is allowed by its return multiplier $-1$. The angular assignment on the negative annulus and the existence of a macroscopic background are separate issues.
