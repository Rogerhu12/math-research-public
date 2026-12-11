# Two free height derivatives and variable Gaussian curvature on a complete rotated pair

Using the [script](../scripts/r940_two_higher_waist_harmonics_and_signed_gaussian_curvature_in_the_rotary_reflection_cap.py) and [parameters](../computations/20261211-release-the-transverse-and-longitudinal-height-jets-on-the-geodesic.json) for run 48702811652, continue the last [one-disk fit](./2026-12-11-both-opposing-feet-on-the-entire-rotary-reflection-geodesic-cap.md) with SHA-256 b09e8c2a59895fca4ae53a0f5ad8191e3a299d4b5e7878ca3e4d06664c4259e2. The waist is now a different physical geodesic at each accepted shape step. The signed height difference between the two axes stays $.65$. Write $t=\cos(2u)$, $s=\sin(2u)$, $v=t^2$, $b=.65-r/3$, $a=\sqrt{1-b^2}$ and set
$$
 X_z=-t(b+rv/3)/2,\quad B=s(b+rv),\quad h=\sqrt{1-B^2},
 \quad P=c+dv+ev^2,\quad A=a-vP.
$$
Use
$$
 q^2=b^2-2br+(2br-r^2)v+r^2 v^2+(2a-vP)P
$$
so $A^2+vq^2=h^2$. The frame is the one in the [height construction](../results/R940-a-sinusoidal-closed-geodesic-with-a-thick-analytic-belt-carries-the-full-amplitude-by-height-alone.md) with these new data. Direct differentiation gives
$$
 k=2(b+r(3v-2))/q,\qquad m=4s(c+2dv+3ev^2)/q,
 \qquad \phi'=kA/h^2,\qquad l=(K+m^2)/k .
$$
Close the full horizontal turn in $c$, then change $(r,d,e,K)$ together with the true polar field and radial target. The common axis radius may vary. Both angular derivatives of $l$ are obtained by differentiating this expression with second jets.

Assign one fixed contact row per sampled first foot and center sign. Scatter the contribution for the active opposing foot to this row even when the horizontal sign or the opposing cap changes. The relative directional residual errors in the two disk solves are $1.055\cdot10^{-7}$ and $5.443\cdot10^{-7}$. The two additional shape blocks used 9 and 10 accepted steps.

|stage|axis radius|seam focal|whole spectral peak|whole focal|cross chord|cross tangent-ball ratio|
|---:|---:|---:|---:|---:|---:|---:|
|0|0.8721504|1.0166312|0.4041800|1.1703677|2.1455467|1.0497182|
|1|0.8656210|0.9653767|0.3994965|1.1525157|2.1559495|1.0318857|

The last $(r,d,e,K,c)$ is $(.08119649,.21517662,-.29733629,1.37054515,.35478006)$. The seam is below unit focal ratio on the sample. On the independent grid of 94994 sites the focal maximum is at radial variable $.25843$, angular coordinate $4u/\pi=.5654296875$. The spectral maximum is at $.22448,1.0849609375$. The same-disk sampled radius drops to $.19276837$. This misses the thickness and strain conditions even after releasing the Gaussian curvature and both height derivatives. These different stages do not form a temporal path.

Output SHA-256 for rich-geodesic-0.npz and rich-geodesic-1.npz

- 02178e809b6ff17dd9d902456d94e8af972bda14d98331e7e56616c9d4a98e01
- 498f8f7cbe0489032fff2afa759cdb28fea860b1c80b41377987c8ea6d9cb06f
