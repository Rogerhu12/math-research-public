# R1609. Physical annulus and ring tests on R1600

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

|word|alpha|Gram|E|dz|
|---:|---:|---|---:|---:|
|0|0.332|6.678e-16/6.687e-16/6.664e-16|5.453e-16|6.439e-15|
|0|0.331|0.0002972/0.0002021/0.0001961|0.0003259|0.0001138|
|0|0.32|0.003490/0.002309/0.002314|0.003764|0.001372|
|0|0.28|0.01350/0.01143/0.01081|0.01184|0.004939|
|0|0.24|0.02329/0.01891/0.01785|0.01484|0.005379|
|0|0.16|0.03179/0.02375/0.01918|0.01471|0.003801|
|0|0.08|0.03009/0.01392/0.01381|0.01136|0.002152|
|0|0|0.02240/0.01021/0.005910|0.005622|0.0006067|
|1|0|0.02118/0.005870/0.004872|0.005995|0.0004617|
|1|0.08|0.02056/0.01401/0.01219|0.008745|0.001943|
|1|0.16|0.02607/0.01948/0.01861|0.01324|0.003754|
|1|0.24|0.02092/0.01695/0.01592|0.01491|0.005557|
|1|0.28|0.009457/0.009144/0.008696|0.01072|0.005075|
|1|0.32|0.002643/0.002212/0.002158|0.003281|0.001308|
|1|0.331|0.0002272/0.0001925/0.0001822|0.0002866|0.0001073|
|2|0.28|0.01214/0.01135/0.01202|0.01589|0.006357|
|2|0.16|0.03056/0.02423/0.02388|0.01770|0.003267|
|2|0|0.01501/0.009542/0.006733|0.005519|0.0005799|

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

|word|j|normalized discriminant|curvature|weighted support|
|---:|---:|---:|---:|---:|
|0|0|0.95895|2.4719|1.0594|
|0|1|0.95924|2.5162|1.0296|
|0|2|0.96009|2.5602|0.99904|
|0|3|0.96152|2.6036|0.96771|
|0|4|0.96351|2.6461|0.93573|
|0|5|0.96608|2.6871|0.90319|
|0|6|0.96922|2.7265|0.87019|
|0|7|0.97292|2.7638|0.83683|
|0|8|0.97720|2.7988|0.80321|
|0|9|0.98204|2.8310|0.76942|
|0|10|0.98746|2.8605|0.73557|
|0|11|0.99344|2.8868|0.70173|
|0|12|1.0000|2.9101|0.66800|
|1|0|0.95895|2.4255|1.0594|
|1|1|0.95924|2.4647|1.0296|
|1|2|0.96009|2.5046|0.99904|
|1|3|0.96152|2.5448|0.96771|
|1|4|0.96351|2.5854|0.93573|
|1|5|0.96608|2.6263|0.90319|
|1|6|0.96922|2.6674|0.87019|
|1|7|0.97292|2.7085|0.83683|
|1|8|0.97720|2.7495|0.80321|
|1|9|0.98204|2.7903|0.76942|
|1|10|0.98746|2.8308|0.73557|
|1|11|0.99344|2.8707|0.70173|
|1|12|1.0000|2.9101|0.66800|
|2|0|0.95895|2.4416|1.0594|
|2|1|0.95924|2.4846|1.0296|
|2|2|0.96009|2.5279|0.99904|
|2|3|0.96152|2.5711|0.96771|
|2|4|0.96351|2.6141|0.93573|
|2|5|0.96608|2.6564|0.90319|
|2|6|0.96922|2.6977|0.87019|
|2|7|0.97292|2.7379|0.83683|
|2|8|0.97720|2.7764|0.80321|
|2|9|0.98204|2.8131|0.76942|
|2|10|0.98746|2.8478|0.73557|
|2|11|0.99344|2.8802|0.70173|
|2|12|1.0000|2.9101|0.66800|

Run 48580680218; words in increasing order.

ring.json (SHA-256):

- 0: 677ca6b525a683ef7e5d258fcf08da3b33a9f193b460ec74212caffc054d1bf8
- 1: 0cb99f35e7cac87daf8b277d625e1142f0596f636b916d4bc18eaae8fe0dd36f
- 2: 1b87f989d19e90de997c3535bd725121e5ce5650ee6034124b9eb19a2808bbe7

