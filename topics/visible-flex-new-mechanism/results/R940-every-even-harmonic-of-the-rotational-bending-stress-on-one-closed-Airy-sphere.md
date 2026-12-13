# Every even harmonic of the rotational bending stress can be activated on one closed Airy sphere

**Proved.** The [exact nonrotational Airy sphere](./R940-an-exact-nonrotational-embedding-of-a-thick-rotational-sphere-and-a-continuous-material-motion.md) can be chosen so that on a fixed positive-curvature band the angular second entry $L=I\!I_{\theta\theta}$ has the following property at each sufficiently small **fixed** nonzero amplitude. For every positive even integer $m$ its cosine coefficient $L_m$ is not identically zero on **any** open radial subinterval of the band. All these assertions hold on one and the same sphere. The marked displacement, diameter and reach bounds of the linked result persist.

In particular, let $Z=\partial_\theta$ and on the band set
$$
                 S=\operatorname{cof}_g(\mathcal L_Z I\!I)
$$
using the metric to raise both indices of the cofactor. This is a divergence-free stress annihilating the second form. For $S_\phi$ its angular shift by $\phi$, the map from one static symmetric tensor $P$ to the function
$$
                  \phi\longmapsto\int S_\phi:P\,dA_g                    \tag{1}
$$
has in its range **every** zero-mean $\pi$-periodic trigonometric polynomial. The tensor can be supported in any subband and use the meridian-meridian component alone. One can choose a different disjoint open radial interval for each frequency in any finite list. On reflecting the tensor to the opposite half the same assertion holds. This supplies scalar compatibility controls for the full phase circle. No size bound uniform in $m$ or sufficiency of this one compatibility test for the nonlinear problem is asserted.

## One fixed profile

Use $\sigma=8/5$, $l,T$, $b_\pm$, the scalar source and all other choices of the [approximate inverse](./R940-an-approximate-differential-inverse-for-the-actual-Airy-sphere-with-a-scalar-residual.md). Take a nonempty open interval $I$ with closure inside $(T/3,T/2)$, and replace the strip profile by
$$
            k_{\rm mat}(r)=r+\beta b_-(r)+\alpha b_+(r)+c\,b(r).
$$
Here $c$ is a sufficiently small nonzero constant and $b$ is supported compactly in $(T/3,T/2)$, of class $C^N$, $N=20000$, and not in $H^{N+1}$ on any open subinterval of $I$. To make such a $b$ take distinct dense points $d_j$ of $I$, form the continuous increasing function
$$
                \sum_{j\ge1}2^{-j}(r-d_j)_+^{1/4},
$$
integrate $N$ times and multiply by a smooth cutoff equal to one near $\overline I$. The series converges uniformly on the compact strip. At $d_j$ its right increments are at least $2^{-j}h^{1/4}$, whereas any one-dimensional $H^1$ function has increments bounded by its derivative norm times $\sqrt h$.

We explain the use of this finite high regularity in the existence argument. The new term is in the region of identity material assignment on the positive side, disjoint from both the second-mode scalar source and the old profile controls. Near zero and on the entire negative part the prescribed $k_{\rm mat}$ is unchanged. The scalar equation $f''=k_{\rm mat}f$ and the formulas for $A,G$ of the approximate inverse give convergence to the old coefficients in the finite norms needed there as $c\to0$. The ratio $k_{\rm mat}/t$ on the changed support has denominator bounded away from zero. The new zero-amplitude solution still has $U_{\rm rot}=(1-\sqrt{k_{\rm mat}/t})/(Af)$ on the positive side and the other entries as before. The new part of $U_{\rm rot}$ is small, supported away from zero, and the positive-side small-coefficient bounds of the coupled inverse persist. The terminal disk only sees the small change in $f(T),f'(T)$ and the unchanged tail constant.

More explicitly the smoothing proof takes $M=10000$ and only uses the inverse at orders $201,M-100$, with the estimates at those orders costing at most 50 extra derivatives. Its residual estimates through $M-50$, first and second low variations, and the prescribed initial approximation through $M$ use fewer than $N$ derivatives of the profile. The profile is never smoothed as an unknown. The extension across zero of the negative assignment is unchanged. The linear estimates through the stated finite orders hold also for these data by smoothing the fixed $b$ in $C^{N-1}$, keeping the approximations supported in the same positive interval. The estimates use only the indicated lower norms, the scalar profile ODE and the inversions by contractions and bounded transports there. Equivalently work first with those smooth approximations throughout. Their initial variation bounds and the opposite signs at $\alpha=\pm\alpha_0$ in (14) persist uniformly by the scalar ODE and the strict unperturbed slopes, first fixing $\alpha_0$ and then making $|c|$ small enough. The iteration thresholds can be chosen uniformly. At fixed $e$ take a subsequence of the final parameters and states, using the uniform $C^{200}$ bound to converge in $C^{199}$ on the compact strip. The terminal trace passes to the limit by the convergent disk contraction (the lower angular sequence norms converge by the higher derivative bounds). This gives an exact solution for the stated profile, including the two polar disks. The high-order remainder estimate (6) of the exact sphere proof holds at least in $C^{199}$ by this passage. The strict geometric margins and the marked bound follow by the identical low-norm proof as there.

In the resulting material coordinates on $\overline I$, for small $e$,
$$
        L=\frac1{Af}
            +e\,\frac{A}{f\sqrt{\sigma}}Y_2(r)\cos(2\theta)
            +O(|e|^{3/2})                                               \tag{2}
$$
in particular in two angular derivatives. Here one may use the zero-amplitude profile at the chosen $\alpha$ and $c$ in the order-one factor. Indeed at zero input the unit waist variation in the approximate inverse has $\delta\beta=0$, $p_*=\sqrt\sigma\,\delta u$, $u=(AfL-1)/A^2$. Its second mode solves $Y_2''=4 k_{\rm mat}Y_2$, $Y_2(l)=1$, $Y_2'(l)=0$, up to $T/2$ since the auxiliary scalar source is beyond this interval. The amplitude error in $\beta$ is $O(|e|^{3/2})$. The unperturbed $Y_2$ is nonzero throughout the positive interval: the regular terminal condition is $Y_2'(T)=-2\sqrt T\,Y_2(T)$, with nonzero terminal value by uniqueness. Propagating backwards preserves the sign and increases the absolute value by $Y_2''=4rY_2$ there. This lower bound persists on $\overline I$ by continuous dependence. That suffices for (2), without differentiating a chosen nonlinear root $\alpha(e)$.

Now $L$ is positive, even and $\pi$-periodic. By (2) it is strictly monotone between $0$ and $\pi/2$ for each $r\in I$. To check the endpoints, the error in the first derivative is bounded by $C_1|e|^{3/2}$ times the distance to the nearer endpoint since it vanishes at both endpoints. The main term has magnitude at least a positive constant times $|e|$ times the same distance.

## Regularity needed for taking moments

On $I$ write $dv=A\,dr/(\sigma f^2)$, $R=1/f$, $a=R_v$. Then
$$
            a=-\sigma f'/A,\qquad a_v=-\sigma^2 k_{\rm mat} f^3/A^4 .
$$
The slope $a$ is nonzero on the chosen compact interval, moving $I$ strictly inside the indicated range to avoid any isolated zero of the reference $f'$ if needed. This choice is made before the small profile change. The reference $f''=rf$ is positive on that range. The coordinate change and nonzero scalar multiplier in $a_v$ show that $a_v$ is not $H^{N+1}$ on any open subinterval. Indeed $f$ is $C^{N+2}$, $A$ is $C^{N+1}$, and multiplication and composition in the asserted integer Sobolev order preserve that space on smaller compact intervals by the product and chain rules and change of variables.

We need enough regularity of the other factors to distinguish this one rough coefficient. Set $U=(L,M)$ with $M=I\!I_{\theta v}$. In this region the [radial equations](./R940-dense-simultaneous-control-of-an-entire-exit-circle-for-all-times-on-a-large-moving-belt.md) are elliptic, since $-R a_v>0$. Explicitly
$$
 \begin{aligned}
     L_v&=M_\theta+(a/R)L+Ra(M^2-Ra_v)/L,\\
     M_v&=\partial_\theta\big((M^2-Ra_v)/L\big)-(a/R)M .
 \end{aligned}                                                          \tag{3}
$$
We have locally $U,\partial_\theta U\in H^{N+1}$ in the two variables. Here are details of this finite regularity gain, which does not follow from the low norm of the smoothing limit alone.

Write (3) as $DU=F$ where $D=\partial_v-B\partial_\theta$ and the rows of $B$ are $(0,1)$ and $(-(M^2-Ra_v)/L^2,2M/L)$. The discriminant of $B$ is $4Ra_v/L^2<0$. On smaller patches the estimate
$$
                \|W\|_{H^1}\le C_2(\|DW\|_{L^2}+\|W\|_{L^2})
$$
holds for fields supported in a sufficiently small neighborhood. In fact for frozen coefficients Fourier transformation gives the gradient estimate by invertibility on the real unit cotangent circle. Absorb the small oscillation of $B$ on the patch. For $L^2$ fields with $DW\in L^2$ the same conclusion follows by convolution after localization. The commutator of the differentiated convolution with a Lipschitz coefficient is bounded on $L^2$ uniformly in the scale by integration by parts, using $\int |x||\nabla\chi_\epsilon(x)|dx=O(1)$ and the coefficient derivative bound. Weak compactness gives the estimate. Cutoffs introduce only undifferentiated lower terms.

Starting well above order four from the actual strip solution, if $U\in H^j_{\rm loc}$ for $j\le N$, then $B,F$ are locally $H^j$ by (3) and $a_v\in C^N$. Apply the estimate to derivatives of $U$ of order $j$. In their commutators at least one derivative hits $B$, and the products are in $L^2$ by the two-dimensional Sobolev product bound, or by placing the lower derivative factor in $L^\infty$ since $j>4$. This gives $H^{j+1}_{\rm loc}$. Having reached $N+1$, the angular derivative solves
$$
                 D U_\theta=F_\theta+B_\theta U_\theta .
$$
There are no angular derivatives of the rough profile. Therefore the right side is locally $H^N$ since $U_\theta\in H^N_{\rm loc}$. The same estimate through order $N$ gives $U_\theta\in H^{N+1}_{\rm loc}$. Only finitely many nested localizations are needed on any prescribed compact subband.

## No missing frequency

Fix $m>0$ even and any subinterval. Suppose the $m$th cosine coefficient of $L$ vanishes there. Denote the cosine projection by $[\ ]_m$. For an odd integer $p$ the first equation in (3) gives
$$
 \frac1p\partial_v[L^p]_m
       =[L^{p-1}M_\theta+(a/R)L^p+Ra M^2 L^{p-2}]_m
                    -R^2 a a_v [L^{p-2}]_m .                            \tag{4}
$$
The first bracket, $R^2a$ and the final bracket all belong locally to $H^{N+1}$ in $v$ by the preceding regularity and integration in angle. If the left side vanishes then $[L^{p-2}]_m$ must vanish throughout. Otherwise one could divide on some smaller subinterval and obtain $a_v\in H^{N+1}$ there. Starting at $p=1$ shows
$$
                   [L(L^{-2})^j]_m=0\qquad(j\ge0).
$$
At any fixed latitude the map $\theta\mapsto L^{-2}$ is a homeomorphism of the closed quadrant onto a compact interval. Hence continuous functions of the angle on that quadrant are uniformly approximated by polynomials in $L^{-2}$. Use one approximating $\cos(m\theta)$ and the two reflections. The identities would imply $\int_0^{\pi/2} L\cos^2(m\theta)\,d\theta=0$, impossible. This proves the all-mode assertion simultaneously at each such fixed amplitude.

## The phase response

The angular pullbacks of $I\!I$ satisfy Codazzi and Gauss for the same $g$. Their derivative is therefore Codazzi and has contraction zero with $\operatorname{cof}_g I\!I$. The cofactor in two dimensions is linear and self-adjoint on symmetric forms. Taking the contracted Codazzi equation gives $\operatorname{div}S=0$, and $S:I\!I=0$ follows from the contraction. In particular the stress pairs to zero with compactly supported symmetric first variations of the form $\operatorname{sym}(dX^T dV)$ by integration by parts. In the $(v,\theta)$ chart,
$$
                     S^{vv}=\partial_\theta L/R^2 .
$$
For $P=p(v)\cos(m\theta)\,dv^2$ supported on the selected subband, (1) equals
$$
              -m\pi\sin(m\phi)\int p(v)L_m(v)\,dv/R(v),
$$
where $L_m$ is the actual cosine amplitude. Replacing cosine by sine gives the same formula with $\cos(m\phi)$. Choose a smooth bump with nonzero integral against $L_m/R$, possible on every subinterval by (4). Reflection doubles the answer, taking the normal convention continued by reflection. Summation proves the stated range result with no spill into other frequencies. The angular average in (1) is always zero. On the space of smooth targets of zero mean this gives density by trigonometric approximation, with no assumption on a growth rate for the inverse moments. This addresses one scalar stress for all phase harmonics. A nonlinear family changing the images at fixed metric still requires additional work.
