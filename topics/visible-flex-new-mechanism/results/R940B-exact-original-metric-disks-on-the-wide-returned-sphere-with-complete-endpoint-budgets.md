# Rigid patches on the original flat B11 material with explicit whole-endpoint budgets

For the two measured absolute rational endpoint bodies [from run 46739532659](../notes/2026-12-01-r940b1-two-absolute-physical-endpoints-and-the-certified-wide-image-on-the-original-metric.md), the reference target is the original B11 metric on the marked sphere. In its upper-disk annulus $.305<r<1.13$, the native reference formula is $(r\cos\phi,r\sin\phi,\mathrm{constant})$. Thus the Cartesian material coordinates $x=(r\cos\phi,r\sin\phi)$ have $g=I_2$ exactly. The [native B11 reference](../scripts/r940b_the_eleven_update_source_and_spatio_temporal_cartesian_fields_on_the_full_sphere.py) and the [surface-sphere correspondence](../scripts/r940b_large_material_sphere_rotations_and_native_physical_two_jet_pullbacks.py) use this same material.

Let $c_1,\dots,c_N$ be distinct points in this annulus. Choose disjoint disks of radius $h>0$ about them whose closures lie inside it. Write $X_t$ for the source physical field at its actual registered labels. At each center choose a continuous orthonormal physical two-frame $Q_i(t):\mathbb R^2\to\mathbb R^3$, for example two columns of a constant proper rotation. Let $w_i$ be a $C^2$ cutoff in the disk, between zero and one, equal to one on $|x-c_i|\le h/2$. A clamped quintic step at argument $(1-|x-c_i|^2/h^2)/(1-1/4)$ has these properties. Set
$$
 Z_t(x)=X_t(x)+\sum_i w_i(x)\{X_t(c_i)+Q_i(t)(x-c_i)-X_t(x)\}.
$$
The original $g$, all labels, and the time interval stay fixed. On each entire inner disk, $dZ_t=Q_i(t)$, hence all three Gram entries equal $g$ and both principal curvatures vanish exactly at every time. The same original metric applies on the rest of the surface. The cutoffs join with both derivatives. Thus a source continuous in the material $C^2$ topology gives the same continuity for $Z$. This construction differs from taking the metric induced by a newly chosen initial triangle: its physical edge lengths are specified by the original B11 flat coordinates in advance. It makes no assertion that the transition collars remain regular or sufficiently thick.

## A genuine positive radius protecting the given large endpoint body

At an endpoint write its exact position as $F(S)=\sum_j\alpha_j(S)P_j$ on the unit material sphere with $k_j=(h_j+|S-a_j|^2)^{-3}$, $h_j>0$, $\alpha_j=k_j/\sum k_l$. Let $D_e$ be any upper bound on the diameter of this endpoint's control hull; $D_0$ refers to the initial endpoint. Put $h_*=\min_j h_j$ and $\Lambda=2(A+\mathrm{CAP}+R)+L$, the source meridian span, which satisfies $13<\Lambda<14$. The native correspondence on the annulus has spherical colatitude measured from the upper pole $\theta=\pi r/\Lambda$ and unchanged angle $\phi$. Its two principal Euclidean-to-spherical differential stretches are $\pi/\Lambda$ and $\sin(\pi r/\Lambda)/r$, both at most $\pi/\Lambda$.

For any unit vector in the sphere tangent plane,
$$
 |\partial\log k_j|\le\frac{6|S-a_j|}{h_j+|S-a_j|^2}\le\frac3{\sqrt{h_*}},\qquad
 \partial F=\sum_j\alpha_j(P_j-F)\partial\log k_j .
$$
Every $|P_j-F|\le D_e$ by positivity. Therefore in these actual flat material coordinates,
$$
 \|d_x F\|_{\rm op}\le B_e=\frac{3\pi D_e}{\Lambda\sqrt{h_*}}.
$$
At either endpoint integration along a segment inside one disk gives $|F(x)-F(c_i)|\le B_e h$. The rigid target differs from $F(c_i)$ by at most $h$. Since supports are disjoint and $0\le w_i\le1$, the uniform endpoint displacement is at most $\epsilon_e=(1+B_e)h$, independent of the number of disks. The new entire initial diameter is at most $D_0+2\epsilon_0$. Any material or unlabelled endpoint distance lower bound transfers with loss at most $\epsilon_0+\epsilon_1$: the triangle inequality applies for each rigid motion before taking its infimum, and in the image case each endpoint has Hausdorff displacement at most its uniform material displacement.

For absolute received bounds $m_{\rm abs}>.3D_0$, $b_{\rm abs}>0$, set $K_e=1+B_e$. It suffices to choose
$$
 h<\min\left\{\frac{m_{\rm abs}-.3D_0}{K_0+K_1+.6K_0},\
                  \frac{b_{\rm abs}}{K_0+K_1}\right\}
$$
as well as the geometric separation and annulus restrictions. Every cutoff patch then has a positive open exact flat core on the same $g$, and the very same new endpoint pair still satisfies $\delta_{\rm mat}>.3D_{\rm new}$ and $\delta_E>0$ on its own full initial diameter. The returned wide body gives the required strict margins from two independent whole-endpoint certificates. Positivity of the material bound alone does not supply a missing image margin on another body.

The [seven-direction matrix test](R940B-seven-material-directions-for-the-optimal-physical-stretch-and-a-smooth-whole-time-choice.md) can specify the centers directly. At the finitely many old witness labels every incoming radial tangent is replaced by an exact unit tangent. Hence their old nonzero Gram obstruction no longer applies there. Other labels, especially the transition collars and the untouched parts, can carry different obstructions. The construction repairs whole positive-area regions and retains a macroscopic physical endpoint witness; the same-family global metric, embedding and reach checks still remain.
