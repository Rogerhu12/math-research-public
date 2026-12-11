# Developing the balanced nonplanar waist toward the outer collar

**Status: numerical.** The exact balanced-pair and local equatorial-belt theorem is [R1759](R1759-an-affine-balanced-thick-pair-and-its-exact-moving-equatorial-belt.md). The two new searches locate numerical representatives of its balancing angle and develop the actual nonplanar waist curves with all three moving-frame equations. Both runs reach an elliptic latitude in the middle poses. Neither integrates through the complete outer collar and polar caps.

## The balancing angle and material frame

It is convenient to rotate the ambient frame back by $\psi$ and shift the material label by $\psi$. Then $T=T_0$ is constant, the second harmonic has phase $2\psi$, and the eighth has phase $10\psi$. Write the two positions $A\pm B$ in this convention. For their common $E,F,G$, and
$$
 C_0=A_q\times A_y+B_q\times B_y,\qquad C_1=A_q\times B_y+B_q\times A_y,
$$
the signed total-mean-curvature difference is the integral of
$$
 [G d_{yy}-2F d_{yq}+E d_{qq}]/(EG-F^2),\qquad
 d_{ij}=A_{ij}\cdot C_1+B_{ij}\cdot C_0 .
$$
Indeed $C_0\pm C_1$ are the respective normal area vectors and the shared determinant cancels the two identical denominators. The double numerator cancels the half-trace factor. Central symmetry permits integration on positive meridians with a factor two. Three spatial grids give the following roots on $[0,\pi/2]$. The lookup material angles in the original convention are recovered by undoing the material shift. The finite quadratures give numerical roots, whereas existence of an exact balancing root was proved independently by endpoint interchange.

| Distortion | $101\times96$ | $193\times144$ | $385\times240$ | Finite-grid differences at interval ends |
|---|---:|---:|---:|---:|
| .001 | .785921669177911 | .785921669177052 | .785921669176776 | $\pm .0002208984715$ |
| .00025 | .785535697833081 | .785535697836011 | .785535697836662 | $\pm .00005262568305$ |

## Actual positions from the two-field system

Use the projected convex ovals, shared material height and constant Cartesian transversal from R1759. Their full initial positions, tangents and normals are integrated, with $m=\mathrm{II}_{yq}=0$, $b=\mathrm{II}_{qq}$ from the projected curvature, and $a=(K\det g+m^2)/b$. The two Codazzi right-hand sides are
$$
 m_y=a_q+\Gamma^y_{yy}m+\Gamma^q_{yy}b-\Gamma^y_{yq}a-\Gamma^q_{yq}m,\qquad
 b_y=m_q+\Gamma^y_{yq}m+\Gamma^q_{yq}b-\Gamma^y_{qq}a-\Gamma^q_{qq}m .
$$
The program develops $P,U=P_y,V=P_q,N$ simultaneously in $y$. It checks all three Gram rows using $U$ and the independent spectral derivative of actual $P$, and records the discrepancy from the evolved $V$. For the endpoint poses it also measures the distance from the known Cartesian solution. The three angular resolutions are $48,80,112$, with meridian steps $.0025,.00125,.0008$ and corresponding exponential derivative filters $5,3,1$ at order $16$. Nine poses were evaluated on every stage for both distortions. Each trial either reaches $y=4$ or terminates at a stated coefficient, mixed-curvature or full-position guard.

| Distortion | Angles | Last $y$ at $\beta=1$ | Last $y$ at $\beta=0$ | Range of last $y$ for all seven interior poses |
|---|---:|---:|---:|---|
| .001 | 48 | 1.7925 | 1.0225 | .8525–1.0225 |
| .001 | 80 | 1.605 | 1.02125 | .8625–1.02125 |
| .001 | 112 | 1.412 | .9952 | .9144–.9952 |
| .00025 | 48 | 1.795 | 1.0225 | .85–1.0225 |
| .00025 | 80 | 1.6075 | 1.02125 | .86125–1.02125 |
| .00025 | 112 | 1.4112 | .9952 | .9136–.9952 |

For the larger distortion at $\beta=0$, the final printed fine-grid checkpoint is $y=.992$, with $K$ ranging from $.6695$ to $.8980$ and actual relative Gram errors $(8.13\,10^{-9},2.65\,10^{-5},6.65\,10^{-5})$. The next guard stops the march. In the larger positive endpoint case the last printed checkpoint is $y=1.3888$, with known-position discrepancy $.000162$ and positive $K$ throughout the latitude. The true endpoint itself extends over the entire sphere by R1759. The loss in this initial-value scheme therefore cannot be used to exclude an exact extension. The missing connection includes a full elliptic annulus as well as the singular polar behavior.

Reproduce with [balanced_nonplanar_waist.py](../scripts/r1763/balanced_nonplanar_waist.py) and the common [deformed_two_eight_geometry.py](../scripts/r1739/deformed_two_eight_geometry.py) on the import path. Model(eps).jets(y,q,psi) returns the Cartesian midpoint and field jets, each in the order position, $y,q,yy,yq,qq$. The material meridian in this note is $y$. The original run is 48708527927. Each BALANCED_WAIST word writes balanced_waist.json with its three root evaluations, all 27 developments, checkpoint rows and termination reasons.

| Word | Job | SHA-256 of balanced_waist.json |
|---|---:|---|
| large | 149725706515 | 22e176db57814a60f80699534448a41260750af8554d74f8a526169a962f109e |
| small | 149725706279 | ab13bb3ad27a1ae434a3675d771ec21f371e483b949bc139f15ea31d07cc206d |
