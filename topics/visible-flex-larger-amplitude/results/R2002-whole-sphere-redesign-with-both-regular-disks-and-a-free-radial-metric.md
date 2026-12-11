# R2002. One angularly averaged metric and an entire free radial sphere, from two independent bodies

**Exact reduction on the stated Cartesian space and four numerical failures.** This design uses a single spatial state through the entire polar disk. It removes both the prescribed meridian and the prescribed disk curvature. Radial stretch is free at every latitude. Time is a material phase shift. As in R1365, an unmarked solution of the static metric problem alone would not change its image. [R1994](R1994-positive-image-change-on-the-larger-certified-resonant-sphere.md) supplies a marking route when all its numerical margins hold.

## The design metric

Use horizontal coordinates $P_1,P_2$ and axial $P_3$. The angular series are cosines of odd order, sines of odd order and cosines of even order respectively. Use meridian coordinate $x$ on the shoulder, $0\le x\le X$, and $y$ on the disk with rim $y=1$. Per frequency $m$ use degree $D$ in the rescaled shoulder variable and
$$
          y^m\sum_{j=0}^{K-1}c_j P^{(0,m)}_j(2y^2-1)
$$
on the disk. At the waist set the first derivatives of the horizontal coordinates to zero and the value and second derivative of the axial one to zero. At the rim impose value agreement and the chain rule through second order for the original chart transition. Restrict to the kernel of these conditions before conditioning by a derivative-weighted QR. The disk functions are Cartesian polynomials in $(y\cos q,y\sin q)$. In the full circle the half-turn negates the two horizontal coordinates. Thus axial reflection extends the map through the waist in $C^2$ and the complete spatial image has central symmetry. Its diameter is exactly $2\max\Vert P\Vert$.

For either chart, take the angular mean of the actual tensor using the material circle action. On the disk work in $\partial_y,y^{-1}\partial_q$, with the directional limit at zero. Denote the two averaged diagonal entries by $e,g$. The mixed average vanishes by reflection and the average at zero is an isotropic tensor in regular Cartesian coordinates. The metric is positive for an immersion. It is defined across the seam by the same transition since this commutes with the action. Put
$$
                   u=E/e,\qquad f=F/\sqrt{eg},\qquad v=G/g .
$$
The two diagonal means are exact in exact arithmetic on the endpoint-half-weighted quarter-circle grid if $4(n_q-1)>2M$ for last frequency $M$. Indeed the diagonal integrands extend by even reflection and half-turn, and the extended full-circle trapezoid annihilates every nonconstant frequency present. One must still measure the mixed row **pointwise**. At fixed radius the full spectral discrepancy is
$$
              |(u+v-2)/2|+\sqrt{((u-v)/2)^2+f^2}.
$$
Differentiation of the design metric is included. For example
$$
        \delta f=\delta F/\sqrt{eg}-(f/2)(\langle\delta E\rangle/e+\langle\delta G\rangle/g).
$$
The same fixed metric is used at every phase during the check of a given returned field.

## Inputs and native calculation

Use [the direct source](../scripts/r2002/whole.py) as coupled.py with the fixed_dirichlet_cap, actual_endpoints and directed_geometry dependencies of R1966. Run 48779157388 at ea0cf8f92f4c63b180c46cf33c3539cda45f0449, SECTION 0–3, WORD 0, PART waist. Sections 0 and 1 take the actual R1365 world archive from artifact 16010605737, ZIP SHA256 de52408f43da6981307569ee23709e90d43a6617caef8931b84d31c2ddc87850, verify its inner SHA and scale the whole body by 1.223. They put the long transverse axis first. For $\lambda=\ell/(1+a)$ at the rim use $y_x=-1/\lambda$, $y_{xx}=2a/((1+a)\lambda^2)$. Sections 2 and 3 use the first R1736 oscillator with $e_{\rm bend}=.332$ **before** the physical shear, and $y=r/r(X)$ at $X=3.2$. For both starts project the positions and first radial derivatives by harmonic with weights $1,.2$ and radial sampling measure. This projection already changes the original objects, in particular the precision of R1365.

Use row residuals $b\sqrt{1+(b/\eta)^2}$ for $b=u-1,f,v-1$ with the three stage parameters below. Add the measured quarter-turn waist half-chord difference $P_1(0,0)-P_2(0,\pi/2)$ minus its target, with weight .15. The guard residuals include curvature above 2.965, radius above 1.648, weighted support for .332, and departures of the two local diagonal entries from the interval [.58,1.65] times their projected initial ring mean. Section numbers 0,2 use $(D,M,K)=(24,23,8)$ on $(59,22,51)$ shoulder, disk and quarter-angle samples. Sections 1,3 use $(32,29,10)$ on $(73,27,62)$. The scaled centered derivative checks for the gradient and quadratic form at $10^{-8}$ were below $1.14\,10^{-6}$ over the twelve stage starts.

| Section | Targets | $\eta$ | Accepted |
|---|---|---|---|
| 0 | .525, .606, .667 | .012, .002, .0006 | 36,45,95 |
| 1 | .589, .667, .667 | .009, .002, .0004 | 54,64,84 |
| 2 | .667, .667, .667 | .15, .008, .0005 | 52,72,85 |
| 3 | .582, .667, .667 | .075, .003, .00045 | 43,75,91 |

## Actual final fields

The final check uses 361 shoulder by 768 full-angle samples and 191 disk radii at the same angles. Report the absolute principal curvature maximum, the peak spectral Gram discrepancy and the quarter-turn witness divided by the sampled diameter. The ratio is a diagnostic of a particular chord comparison, not an upper bound for the Euclidean quotient.

| Section | Diameter | Half-chord difference | Ratio | Curvature | Spectral discrepancy | Disk discrepancy |
|---|---|---|---|---|---|---|
| 0 | 3.30512 | .6396371 | .193529 | 3.18867 | .00479364 | .00237553 |
| 1 | 3.30638 | .6398676 | .193525 | 3.17936 | .00486843 | .00175897 |
| 2 | 3.33379 | .6401725 | .192026 | 3.19969 | .00759701 | .00413700 |
| 3 | 3.32227 | .6317880 | .190168 | 3.27042 | .00624087 | .00325175 |

Every section fails already on the measured Gram values. All four final peak curvature times sampled diameter also exceed ten. Each had a weighted support margin above .080 at the check points and waist and seam discrepancies below $3\cdot10^{-10}$. The second stage of section 2 reached a sampled chord ratio .200680, but its spectral discrepancy was .01179 and its peak curvature was 3.11939. The first stage of section 0 reached .159921 with error .00066625 and peak curvature 2.98807. No stage is used as a substitute for a single full solution. The four returned positions and the sharply different error patterns of the two starts remain available to continue.

Uncommitted final-state archives with SHA256

- 16520079837  66263d558987b822eb69804a17b067a951462359b6bafc536bfa2996914e35fb
- 16520262041  f165cb6a8b760598dbccb2af4d8cac98d979cd7e2e9c02abbb3011996d789260
- 16519329888  5c849212d95bbbe31909c94701401221e0ef26e9a714cb3e54129f039323fc73
- 16520566093  944c8f7581de3cc8c3abdfa188cecdef2274140d372deab28d6551848d2439ea
