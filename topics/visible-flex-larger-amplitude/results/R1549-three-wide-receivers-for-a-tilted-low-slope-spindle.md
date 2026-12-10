# R1549. Three wide receivers for the same steeply tilted, low-slope spindle cap

Status: proved on the specified hard pieces. Each of the three inputs has an entire nonumbilic positive-curvature cap, an open circular receiver seat, a stationary asymmetric convex backing, a macroscopic material witness, and a signed normal tube on the prescribed pieces. The annulus between the spindle and the seat remains unconstructed.

## Physical inputs and material labels

Use the spherical material disk of geodesic angle $e=1.2$ and scale $d=1/\sin e$. Its metric is $d^2(d\ell^2+\sin^2\ell\,dq^2)$. Its boundary circle has material radius one and outward derivative $p=\cos e$. Here and in the checker, each nonintegral scalar literal is its specified binary64 value interpreted as an exact real number; trigonometric functions and the ensuing formulas are real. The same cap and its placement serve all three words. Set $b=.965$, $s_c=1.6757963267948965$, $H=3.1904333670668286$, $d_x=-.43641289372105174$, and $\theta=1.349999999999997$.

Write $c_0=\sin s_c$, $y_0=\cos s_c$. At material $(\ell,q)$ put

$$
x=\cos\ell\,c_0+\sin\ell\cos q\,y_0,\quad y_h=\sin\ell\sin q,\quad
y=\cos\ell\,y_0-\sin\ell\cos q\,c_0,\quad \phi=\arg(x+i y_h).
$$

In latitude $s=\arccos y$, the spindle is the surface of revolution with parallel radius $d b\sin s$, azimuth $\phi/b$, and height $d\int_{s_c}^s\sqrt{1-b^2\cos^2 v}\,dv$. Translate its pole to zero, use the physical pole frame and the horizontal-axis tilt $\theta$ specified in the literal checker, then translate by $(d_x,0,H)$. Its outward normal before the pole-frame change is $(v\cos(\phi/b),v\sin(\phi/b),-by)$, where $v=\sqrt{1-b^2y^2}$. The first form is the stated spherical metric. The principal radii are $d b\sin s/v$ and $d v/(b\sin s)$; the former is smaller. The curvature is everywhere positive and equals $1/d^2$ intrinsically. For this $s_c$ the cap includes ordinary nonumbilic points, including its material pole.

The backing and the rounded side are the exact R1525/R1547 bodies. The side scale is $.6439345073993352$, the lower meridional scale $.6219334705871346$, and its support displacement $.004021491770689597$ at angle $.6252019681369996$. In particular $2\Delta<b_l$. Change only the upper flat-seat radius $R_c$ as listed below. The side equator has radius $w=R_c+b_s(1+\pi/40)$, the flat seat is at height $w-R_c$, and the lower flat-disk center is $(\Delta\cos\psi,\Delta\sin\psi,-b_l(1+\pi/20))$. Phase $h$ acts on the cap by the material change $q\mapsto q+h$ and the world rotation about the vertical axis by $-h$. The fixed portion remains stationary. Both pieces have fixed material first form for every phase. A future radial-metric annulus would extend precisely this material action.

## All-angle enclosure and material witness

Let $D_*$ be the explicit diameter allocation and $\tau_*=D_*/10$. For each word $W$ is an upper bound for the initial diameter of the union of the hard pieces and all their required inward rolling balls; $L$ is a lower bound on the material displacement at phase $\pi$, minimized over all orthogonal maps and translations. All inequalities below are conservative outward roundings.

| $R_c$ | $D_*$ | $L$ greater than | $W$ less than | minimum principal radius minus $\tau_*$ greater than | vertical gap minus $2\tau_*$ greater than |
|---:|---:|---:|---:|---:|---:|
|1.75|5.9|1.34560355|5.56350975|.08608382|.17029313|
|1.98|6.05|1.34581227|5.70268463|.07108382|.14029313|
|2.18|6.24|1.34598883|5.83343505|.05208382|.10229313|

The $17$ marks consist of the eight equal-angle material points on the upper rim, the eight equal-angle side-equator points, and the center of the lower flat disk. Allocate weight $a=.9323046203335812$ equally over the upper eight, $(1-a)(1-t)$ equally over the side eight, and $(1-a)t$ to the bottom center, where $t=.9057951928940765$. At phase $\pi$ the upper material indices shift by four and their world positions rotate by $\pi$. For the two centered point sets $P_i,Q_i$ and weights $w_i$, the square of the optimal weighted RMS distance is

$$
\sum_i w_i (|P_i|^2+|Q_i|^2)-2\left\|\sum_i w_iP_iQ_i^T\right\|_* .
$$

This minimizes over the full orthogonal group. The supremum distance dominates the RMS for every rigid motion. The directed positive-definite dual bound from R1547 encloses the nuclear norm from above. Thus every eventual completion with $D_0\le D_*$ and the same labels retains $\delta_{\rm mat}>.2D_*$.

Here $x>0$ on the complete disk, so $|\phi|<\pi/2$. Throughout $|t|\le\tau_*$, the signed spindle parallel has positive cylindrical radius and positive axial height derivative in $s$: their factors are respectively $1+t k_2$ and $1+t k_1$ in the convention $dN=dX S_{\rm out}$. Equal-angle comparisons therefore reduce to the signed parallels of a strictly convex meridional graph. To see their separation directly, at fixed offset height $z$ the radial coordinate has derivative $1/v>0$ with respect to $t$ (the unit outward normal has radial component $v$). This computation also holds on the full latitude strip $y\in[\cos(e)y_0-\sin(e)c_0,\cos(e)y_0+\sin(e)c_0]$ used by the checker. For any two offset heights admitted at both $t_1,t_2$, all intermediate offsets admit the same height: each of the two endpoint height functions is affine in $t$. Thus the complete signed tube is one-to-one. Distinct material azimuths have distinct physical azimuths since $b>.5$. The R1525 stationary-body construction supplies its own full signed tube by convex support addition. The vertical separation bound holds for every phase, and exceeds $2\tau_*$, so the two tubes are mutually disjoint. Artificial closing disks are used only to expose the receiver collar.

The width estimate uses a signed 112-bit fixed-point enclosure. The latitude integral is anchored at the interval for the actual $y_0$, then integrated down and up in steps of .001 with outward square-root bounds. The longitude half-range is partitioned into 112 intervals and the latitude index runs from $-965$ to $889$ in groups of four millisteps. A cell is skipped only when its forward spherical-cap dot product lies strictly below $\cos e$. Reflections cover negative longitudes. For each word 36134 cells survive and 15834 are skipped. The checker bounds $X-\tau_*N$ on every retained box and adds the inward-ball radius in support space. It uses the global support upper bounds of the fixed convex side and backing as in R1547 (the side and backing together with their flat closing seat contain their interior rolling balls). It computes both opposite supports in 4706 integer cube-face directions, max coordinate 14. For each true diameter chord normalize its direction to a cube face and round the other two coordinates to the nearest grid point. Cauchy-Schwarz, or normalization on the cube face, gives cosine at least $1-14^{-2}$ with a checked direction. Division by this positive coefficient gives $W$. The computation also verifies the lower flat disk has positive radius and the cap's least principal curvature exceeds $.63040808$.

For image motion in a completed installation, apply R1525's fixed positive-curvature component argument under its stated isolation hypotheses. The off-axis cap pole has positive $K$ and a nonzero intrinsic mean-curvature gradient because $b\ne1$, $s_c\ne\pi/2$. A completion still owes the hypotheses that force the fixed backing to be identifiable and the moving disk to have finite axial stabilizer; strict tube and width for the unknown shoulder also remain due. An inferred change of mounting or a larger initial diameter would require a new certificate.

## Original computations

The strict three-word check ran to its natural end in Actions run 48467590098, job 148883448890, after the actual pull at 03:52:00.845529396 UTC, head ae81fa3f72d0e522681169f26bece820a6da91cb. The root, topic and sister instructions matched the recorded three complete versions. The source package 94c0fa1aa984f0bf17cb963849c68bf5c3662208 contains the checker, whose only local dependency is the existing directed cylindrical arithmetic kernel. Its original full output is Actions artifact 16363922761, zip SHA256 51710e93ced8d754c59c8e605c7d95b45c40ca7ec82294699b1483822008ab72. Compact original returns from this run and the independent annulus fits are preserved in 23e4e3b5fd2661dea473dfcadd22ff08c1423afe.

The separate 12 glancing-exit fits (two caps, three true radial profiles, two discretizations and budgets) used radial Gauss by construction and priced both Codazzi rows, actual positions and six cap jets. Original run 48467029444 stopped before any candidate at a mismatched differentiation-helper argument. The corrected source 04b6af372be09d08381fc0c0799ae711da4e1572 ran the complete unchanged budgets in 48467312581/148882515255, pull 03:49:48.374011657 UTC at b0d985f1ebe8a5fe4ebf29c790a3f4f8203173c1, all three rules unchanged. Artifact 16364880461 has zip SHA256 f9405db6bca38356a34c4cfbd953556e791d61009cb2ad10dd17363214ba18ad. Among the three verified hard inputs the least independent $|G_{qq}/r^2-1|$ was .0325045206 on $R_c=1.75$, with $|G_{sq}|/r=.00398915$, sampled $C=2.183109$ and position-seam error .0360638 even after a free proper pose fit. The smaller .016447512 concerned a different, unverified cap with $e=1.11$. All twelve missed the metric or the rigid installation, and their inferred poses do not extend the registered hard geometry.
