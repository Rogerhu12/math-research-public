# Prescribing all resonant waist harmonics at once on genuine closed spheres

**Proved.** Use the reference hypotheses of the [positive-waist construction](./R940-genuine-thick-spheres-with-positive-physical-waist-and-a-separated-negative-belt.md), with its simple turns, two arithmetic gaps, regularity and geometric margins. Replace its single-mode condition by the following. The finite nonempty set of even positive resonances with Neumann data $Y_l(0)=1,\ Y_l'(0)=0$ for $Y_l''=l^2 B Y_l$ is $\mathcal R$, with $2\in\mathcal R$. Here $B=f''/f$ is the meridian coefficient. Take **any** real vector $(a_l:l\in\mathcal R)$ with all entries nonzero. For each sufficiently small nonzero real $e$ one can choose a nearby rotational metric with exactly the same computational optical width and construct an honest nonrotational closed $C^2$ embedding $X_e$ with planar equatorial reflection and meridian mirrors, retaining the strict geometry margins. Its physical waist cosines in the field $U$ of the [reciprocity calculation](./R940-exact-reciprocity-for-a-resonant-frequency-and-its-double.md) are exactly $e a_l$ for all $l\in\mathcal R$. In material coordinates the physical fields have first terms
$$
  U=e\sum_{\mathcal R} a_l Y_l\cos(l\theta)+O(e^2),\qquad
  V=e\sum_{\mathcal R} a_l (Y_l'/l)\sin(l\theta)+O(e^2).                 \tag{1}
$$
The terms are in any needed fixed orders on compact meridian intervals after taking sufficient initial orders. The two polar eigenvalues separate. The metric adjustment can have a first-order term supported in the **coefficient** $B$ on a fixed compact interval far out on the positive side. In general $f$ and hence the metric also change beyond this interval. The word prescribed refers to the indicated Fourier entries, with the remaining harmonics solved for.

## The extra borders

Take the geometric differential with fixed assignment in the cosine sector exactly as in the single-mode proof. On the second positive strip take scalar forcing terms $\lambda_l S_l\sin(l\theta)$ supported on a fixed positive interval beyond the extension, normalized by $\int Y_l S_l=1$. Normalize the solved second equation to use these units, in physical variables, on their support. Prescribe the waist coefficient of $U$ for each resonant $l$. These are equal finite rows and columns. The full-annulus inverse still has index zero. At the rotational reference the fixed-assignment geometric problem splits by frequency. In the homogeneous problem pairing at each resonance with the corresponding decaying solution annihilates its forcing by the two vanishing boundary Wronskians. The amplitude row then kills that homogeneous solution. Nonresonant modes and means are exactly those of the single-mode proof. Thus the inverse exists at order zero. The signed version follows by adding the corresponding sine amplitudes and cosine forcings with the signs of (4) of the reciprocity calculation, retaining the initial zero mixed mean and omitting that terminal mean.

Use a separate multiplier $1+\beta$ of $B$ over the negative interval and small collars, with smooth cutoff before the waist and before the forcing supports. Its reference column is rotational with no forcing change, no change of the nonconstant waist entries and optical change $-\gamma$. This gives the full inverse including the optical mean. The two-angle reconstruction, estimates and smoothing projections in the positive-waist construction are unchanged by the new finite border. Each new row is a fixed smooth trace on the unchanged waist collar and each new column a compactly supported finite harmonic, so the order-zero perturbation and the higher-order one-high-factor estimates there hold for their finite sum. The assignment and the analytic metric dependence on the moving regions are identical to that proof.

## Removing the forcings

Before the final ellipse, on a compact interval of the constant positive region, add to $B$ the combination $\sum_{m\in\mathcal R}\alpha_m h_m$. The ellipse can be taken as small as necessary. These real smooth profiles can be chosen to satisfy
$$
                 l\int Y_l^2 h_m=\delta_{lm}.                           \tag{2}
$$
Indeed the decaying solutions are nonzero multiples of $\exp(-l qx)$ there. Take the dual basis in their squared functions with a positive smooth bump weight on a smaller interval, using the positive definite Gram matrix by polynomial independence. Recompute $f$ from its waist values. The terminal rate $q$ does not change. The changes can be supported outside the forcing supports.

With external parameters $\alpha,e$ the resulting augmented equations have solutions analytic in these parameters in the lower fixed chart norms. This is the analytic smoothing argument of the single-mode proof with exactly the above inverse, and all inputs remain in the same analytic class. For $e=0$ the rotational solution works at every small $\alpha$ with $\beta=\lambda_l=0$ by the unchanged negative coefficient. The induction may start at that parameter-dependent rotational solution, so gives it identically on this slice. Thus the solved vector $\lambda/e$ extends analytically. At $\alpha=0,e=0$ its value is zero by resonance, and $\beta_e=0$ because every first-order shape term is nonconstant. This uses the same linearization at the exact rotational solution as in the single-mode argument. To spell out the parameter differentiation of a smoothed solve, its residual tends uniformly to zero on a complex neighborhood in the fixed norms, hence its parameter derivatives converge on a smaller neighborhood. At the exact base the omitted terms of the differential vanish. Its derivative is consequently fixed by the normalized linear solve.

Differentiate the unit $e$ solve at the rotational family in $\alpha_m$. The Wronskian of each physical harmonic against $Y_l$ has zero endpoints. The optical multiplier has no linear change in the nonconstant solve, and (4) of the reciprocity calculation applies mode by mode. Consequently
$$
       \partial_{\alpha_m}(\lambda_l/e)(0,0)
                     =-l a_l \int h_m Y_l^2=-a_l\delta_{lm}.
$$
The matrix is invertible. The ordinary implicit function theorem gives $\alpha(e)=O(e)$, with all forcings zero. The optical multiplier has $\beta(e)=O(e^2)$ since $\beta(\alpha,0)=0$ and $\beta_e(0,0)=0$. Formula (1) now follows from the physical linear solve, as the rotational change alone has zero $U,V$.

As in the single-mode proof the developed cap and strip are a disk, periods close and the waist is a planar geodesic with constant conormal. Reflection gives the full $C^2$ sphere. The only frequency contributing to the first variation of the trace-free pole tensor is two, by the decay $Y_l=O(e^{-l qx})$ on the tail and the $O(f^2)$ angular-curvature conversion. Its coefficient is nonzero since $a_2\ne0$. Rotational changes cannot cancel it. This proves the assertions including the retained geometry by openness on the compact surface.

## Specialization to the actual double resonance

Apply this result to the [joint second and fourth reference](./R940-two-independent-resonances-of-a-single-thick-rotational-reference-and-a-nonzero-quadratic-coupling.md), taking any $a_2=a\ne0$, $a_4=b\ne0$. Use $y=Y_2,z=Y_4$, and write $B_e=B+e h+O(e^2)$. The two profile derivatives are then fixed by
$$
          2\int h y^2=-I_2 b,\qquad 4\int h z^2=-I_4 a^2/b .             \tag{3}
$$
Indeed these are (5) of the reciprocity calculation with vanishing forcings. All signs refer to the cosines of $U$ in material angle. In normal angle the waist curvature radius has first variation $-a\cos(2\eta)-b\cos(4\eta)$ since these are nonconstant first-order changes of a constant density. Thus a favorable fourth harmonic may be prescribed at **linear** order. For each fixed choice of the two nonzero leading amplitudes the actual static embeddings have diameter below $2.01$ and reach above $.230$ for sufficiently small $e$. The pure angular motion has a constant image. We address the optical and stress tests for genuine image change separately.
