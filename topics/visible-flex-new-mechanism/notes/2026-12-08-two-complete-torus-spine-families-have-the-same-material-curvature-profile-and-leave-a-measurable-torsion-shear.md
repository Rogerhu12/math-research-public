# Fixed material curvature on two complete changing spines

**Time-continuation correction (2026-12-08).** The saved positive sixfold states at 13/24 and 14/24 force a tangent cusp between them when the stated positive material curvature is held fixed. The sampled states and their finite measurements are retained. A different continuous clock has now been constructed and evaluated. [Signed proof and new closed spines](../results/R940-a-tangent-cusp-separates-two-saved-fixed-curvature-states-and-a-smooth-unwinding-torus-clock-crosses-the-same-time-window.md).

Starting from the [spherical-space-curve torus](../results/R940-unwinding-a-spherical-space-curve-gives-a-complete-thick-torus-motion-with-large-image-and-material-displacement-and-exactly-constant-area-and-volume.md), hold the entire function $\kappa_0(s)$ of initial longitudinal arclength. At a phase $h$ take a spherical tangent field by normalizing
\[
(-\sin t-3a\sin3t,\ \cos t-3a\cos3t,\
4\sqrt{.3}(1-h)\cos 2t+b\cos mt),\qquad a=.3(1-h),\quad m=6\ \hbox{or }10.
\]
Choose $b$ to match the total length of the initial tangent indicatrix $C$. Traverse the resulting indicatrix at the original accumulated turning $\int_0^s\kappa_0(v)\,dv$. Its unit length and the arclength correspondence give $|\Gamma'_h(s)|=1$ and $|\Gamma''_h(s)|=\kappa_0(s)$. The quarter turn with vertical reflection $Q(x,y,z)=(-y,x,-z)$ satisfies $I+Q+Q^2+Q^3=0$, so the integral of the transported tangent over one period closes in space. These identities apply whenever the required regular root and spherical arclength inverse exist. The finite experiment solves each scalar root at 25 phases and takes two independent material resolutions. A continuous interval proof for the selected amplitude branches is still open.

In material Frenet coordinates both tubes have $G_{uu}=1$, $G_{su}=\tau_h$, and $G_{ss}=(1-\kappa_0\cos u)^2+\tau_h^2$. Thus they have the same area density and Gaussian curvature at every material point, and the same integrals of every function of $K$. The normalized relative Gram log radius is
\[
2\operatorname{arsinh}\frac{|\tau_h-\tau_0|}{2(1-\kappa_0\cos u)}.
\]
The remaining shear is large on this registration.

| Frequency | Final axis-scale parameter $b$ | Final surface diameter | Two-material lower bound | Largest final relative eigenvalue | Smallest sampled surface reach over the 25 phases |
|---|---:|---:|---:|---:|---:|
| 6 | .49495379 | 13.97246 | 5.87806 | 128.14 | .97812 |
| 10 | −.27966377 | 14.31283 | 6.05432 | 361.61 | .98643 |

In the last column only the large material layout is reported. The coarser layout yielded .86136 and .88057, with substantial near-diagonal sensitivity. These samples cannot certify the continuous normal tube; an independent remote-pair check must separate arcs of total curvature below $\pi$, which cannot contain a doubly critical pair by closing the arc with its chord. The final image-displacement lower bounds from the sampled far pairs were 2.08623 and 2.25641 against the analytic initial diameter 9.8. The original $S(.3)=3$ used in the computation gives $L=38.6267217088$ and $C=12.9489437728$. Its true intrinsic-distance lower bound for antipodal longitudinal material levels is $L/2-C/2=12.838889$, including arbitrary paths and winding. The largest terminal chord in the table can exceed this sufficient lower bound, so the table does not certify that the corresponding pair passes the full distance inequality.

[Driver](../scripts/r940_keep_the_entire_spine_curvature_profile_while_unwinding_a_thick_closed_torus_and_measure_the_only_remaining_shear.py), source cbca3f858e1260647a9408dde85b16392804e1a1, [run 47965363201](https://github.com/Rogerhu12/math-research-public/actions/runs/47965363201), job 147137760464. Artifact 16123954773 contains 827,044 bytes, SHA256 7a968428052cb1e71c66f6278adadd3feebfbff98831a47b3334ddc39fc62a53. It includes every selected scalar root, phase-wise diagnostics, registered frames, curvature, torsion and arclength.
