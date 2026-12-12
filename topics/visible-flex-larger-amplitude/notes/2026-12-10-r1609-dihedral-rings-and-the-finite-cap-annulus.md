# R1609. Physical annulus and ring tests on R1600

[Full original manifest and recovery information](https://github.com/Rogerhu12/math-research-public/blob/d3fd1185de50bde89951b91614297b90d6bd55ea/topics/visible-flex-larger-amplitude/notes/2026-12-10-r1609-dihedral-rings-and-the-finite-cap-annulus.md)

The [proof](../results/R1609-exact-angular-metric-and-transverse-energy-on-every-ring-of-a-thick-closed-motion.md) gives directed bounds only for the closed, perimeter and transverse energy construction. These separate native trials are floating point, Python 3.12, numpy 2.2.6, scipy 1.15.3, OPENBLAS_NUM_THREADS=2, OMP_NUM_THREADS=4. They concern the full physical displacement, not linear motion.

## From the waist to the actual finite disk

Use [annulus.py](../scripts/r1609/annulus.py), ANNULUS_BVP=0,1,2, and cap.zip from [R1604](../results/R1604-four-finite-isometric-polar-caps-and-a-scalar-normal-interface.md) run 48572760571 artifact 16417858903 (disk_to_normal.json, 171962 bytes, SHA-256 0944f307262a81dc0f7d37e9eea79116b2919a82f340873f5117705b08e05db0). Use the final Neumann coefficients at $X=4$. See [R1606](../results/R1606-cartesian-boundary-positions-and-frames-of-four-moving-isometric-disks.md) for the spatial interface. The measured normal is a numerical target, not the exact solution.

Let $A=\sqrt{g_{qq}}, H=g_{xq}/A, D=\sqrt{g_{xx}-H^2}$. In the horizontal frame $R,E$ at angle $q+\theta$ set $T=\cos p\,E+\sin p\,e_z$, $V=\cos p\,e_z-\sin p\,E$, $U=\sin b\,R+\cos b\,V$. The proposed columns are $A T, H T+D U$. Fit all three components of
$$
 \mathcal R=\partial_x(AT)-\partial_q(HT+DU).
$$
Enforce the planar geodesic waist with constant vertical transverse unit vector, freeing its turning. At the other end fix $T$ using the imposed height derivative $A\sin p=-2\alpha b_{\rm R1600}(4)\sin 2q$. For the target direction take $b=-\arccos(-N/\cos p)$ from the measured outward conormal height and
$$
 (q+\theta)_q=\frac{p_q\cos b+(A_x-H_q)/D}{\cos p\sin b}
$$
from the tangential equation. Integrate the correction after removing the drift and projecting onto the 48 indicated cosine modes. This prescribes the angular tangent, not an extra exact normal constraint. For the sign convention $N$ is taken directly from the disk toward the waist. The terminal fit uses only multiples of four in the angle corrections.

As in the [angular development method](../../visible-flexible-closed-surface/results/R938-a-periodic-unit-angular-frame-gives-a-true-position-and-a-uniform-Gram-bound-on-the-negative-strip.md), charge the integrated residual to the **position**. Here integrate the longitudinal column from a waist primitive of $AT$ (closed by half-turn). Thus the actual angular derivative is $AT-\int_0^x\mathcal R\,dx$. Audit by Chebyshev integration on the denser mesh with shifted angles; Gram is spectral norm in the prescribed orthonormal frame, E is peak residual norm divided by $AD$, dz is peak-to-peak height mismatch at the disk. C in the output measures the proposed frame, not a curvature certificate for the integrated position.

Words 0,1 continue from opposite ends; word 2 restarts each shape. Three (radial order, maximum half-frequency) pairs per word are (8,4),(14,7),(21,10); (9,5),(16,8),(22,11); (10,6),(15,9),(19,12). In each cell the three Gram peaks in order are separated by slashes. E and dz are from the last order.

The original table linked above gives Gram, E, dz for these alpha values in order.

- Word 0 uses 0.332, 0.331, 0.32, 0.28, 0.24, 0.16, 0.08, 0.
- Word 1 uses 0, 0.08, 0.16, 0.24, 0.28, 0.32, 0.331.
- Word 2 uses 0.28, 0.16, 0.

The true identity self-check passes, but the finite continuation has a large intermediate error even when the terminal state is easier. This does not bound the optimum over moving boundary traces or unrestricted angles.

Run 48578971840; words in increasing order.

fits.json (SHA-256):

- 0: a150d67143d4d27f3c0f28006746fea543a0eda5df26c3e46dc9e7e15c00139c
- 1: 55c8c28d55d16804630a636b50fdca9f8ed82239c23154d72ddc4a53ba8e2864
- 2: 3acd87d329e0f5da533ca6bd6f52e8ed086bd5870030b6d8197c4297749710c9

fits.npz (SHA-256):

- 0: 8bc763cd6674bd007bef46c9c3c285c3a6e571565e0a2f13c7c9119542dc1eb1
- 1: 5a62deb928fa826889de6502469993f7fb8abfcebb0597704df9ea5465fad76d
- 2: 61d1581177f17f2c9ed85ccf1e351492c8688b84a91568eb37e34e5611721243

## Moving every latitude

[screen.py](../scripts/r1609/screen.py), LONGITUDE_FIT=0,1,2 uses $x=0$ to $8$ in 1800 steps, 165 quadrant points, 32 moment nodes, finite differences, and $\alpha=ej/12,\ j=0,\ldots,12$. All use the perimeter multiplier in R1609. Words 0 and 2 use $z'$ and $\lambda z'$ respectively for the center derivative; word 1 uses the mean equation. Finite-difference extrema discard the edge stencils specified in the script. The common root column tests the mean prescription independently of the center actually used. These are reconnaissance values only; the full directed proof above concerns word 1.

The original table linked above gives normalized discriminant, curvature, weighted support for these j values in order.

- Word 0 uses 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12.
- Word 1 uses 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12.
- Word 2 uses 0, 1, 2, 3, 4, 5, 6, 7, 8, 9, 10, 11, 12.

Run 48580680218; words in increasing order.

ring.json (SHA-256):

- 0: 677ca6b525a683ef7e5d258fcf08da3b33a9f193b460ec74212caffc054d1bf8
- 1: 0cb99f35e7cac87daf8b277d625e1142f0596f636b916d4bc18eaae8fe0dd36f
- 2: 1b87f989d19e90de997c3535bd725121e5ce5650ee6034124b9eb19a2808bbe7

