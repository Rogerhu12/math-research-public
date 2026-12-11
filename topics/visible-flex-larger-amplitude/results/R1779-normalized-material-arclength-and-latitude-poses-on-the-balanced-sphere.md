# Normalized material arclength and latitude poses on the balanced sphere

**Status.** The reduction below is exact for smooth regular curves and a positive metric. Four physical calculations use the actual two-jet of the Cartesian polar disk. On the fine position grids the angular Gram row reaches approximately one to eleven parts per million. The radial and mixed rows prevent the reconstructed bands from meeting the target.

## Reduction for a family of closed curves

Use material coordinates $(y,q)$ on a band and let $E,F,G$ be the three entries of its target metric. Write $v=\sqrt G$, $H=(2\pi)^{-1}\int_0^{2\pi}v\,dq$, and
$$
s(y,q)=H^{-1}\int_0^q v(y,\xi)\,d\xi .
$$
This angular coordinate increases by $2\pi$ on each circuit. Take a smooth family $P(y,u)$ of centered closed curves having $|P_u|=H$, and set $T=P_u/H$. Centering here means zero mean at uniform $u$. A positive reparametrization with the required material speed can only change $u$ by a shift relative to $s$. Free proper poses and material shifts therefore have the representation
$$
X(y,q)=R(y)P(y,s(y,q)+\theta(y))+a(y).
$$
Conversely any regular band with this metric has this representation with the centered actual latitude shape. This conclusion is for an orientation fixed continuously on the band. No closed-surface embedding conclusion follows from a single band.

Let $R^TR'=[w]_\times$, $b=R^Ta'$ and $A=P_y+w\times P+b$, where $P_y$ holds $u$ fixed. Direct differentiation gives $X_q=vRT$ and
$$
R^TX_y=A+H(s_y+\theta')T .
$$
At $u=s+\theta$, the two remaining metric conditions are exactly
$$
T\cdot P_y+(P\times T)\cdot w+T\cdot b+H\theta'
          =F/v-Hs_y,\qquad
|A-(A\cdot T)T|^2=E-F^2/G.
$$
The mixed row is linear in seven real velocities at fixed $y,\theta$ and shape. The second row measures the remaining normal component of the radial speed. If both equations hold smoothly, integrating $R'=R[w]_\times$ and $a'=Rb$ produces the desired three metric rows. This sufficiency also requires the chosen clock $\theta$ to have the derivative used in the first equation. Matching particular end poses or higher end jets imposes the corresponding conditions on the integrated solution.

## Allowing the shapes to vary

For a direction field $V(y,u)$ choose $c(y)$ such that $\langle (V-c)/|V-c|\rangle=0$, with mean over uniform $u$. At regular noncollinear data separated from $c$, set $T=(V-c)/|V-c|$. This is the stationarity condition for the geometric median. Its derivative matrix in $-c$ is the positive definite mean of $A_0=(I-TT^T)/|V-c|$. In particular
$$
c_y=\langle A_0\rangle^{-1}\langle A_0 V_y\rangle,\qquad
T_y=A_0(V_y-c_y).
$$
The zero-mean periodic primitive gives $P=H\partial_u^{-1}T$. It has the prescribed speed and closes for every $y$. The calculation varies direction modes one through four in Cartesian coordinates, differentiates this median and its radial derivative, and fits the two remaining rows together with the pose. The radial shape and clock corrections vanish through second order on both rims. The pose velocity corrections vanish through first order there. The motion of the centered reference curve is retained in $b$.

The input polar traces come from run 48711041092, job 149734123102, at $y=2$ for case 2 of the balanced sphere. Its original 511950-byte Cartesian disk archive has SHA-256 `e1936364fef869a0ed52d713ff0c8ef7510d3520f6bf4e5828d51e4988c983ee`. The stored trace contains all six actual Cartesian position derivatives through order two at 176 angles. The middle starts with the first two completed spline stages of the [R1775 annulus](../scripts/r1775/join_real_polar_artifact.py); the other phases use a linear oval seed with the actual polar trace. The angularly sampled polar inputs are used as boundary interpolants. A theorem asserting an exact continuous polar disk across all phases would need additional control.

## Physical returns

Each stage uses independent doubled angular and radial checks. The fit grids are $(27,48),(39,72),(53,96)$ with 12, 17, 19 iterations. The independent check integrates the angular and translational pose velocities, reconstructs positions at uniform material angles, differentiates in angle by FFT and uses a cubic meridional derivative of the positions. At the final grid the resulting whole-strip maxima are:

| Input | $t$ | $yy$ | $yq$ | $qq$ | Smallest area ratio |
|---|---:|---:|---:|---:|---:|
| middle pose only | .5 | .111092 | .088613 | .000011248 | .94422 |
| middle with shape | .5 | .178686 | .079253 | .000010912 | .90608 |
| early with shape | .25 | .270574 | .147682 | .000001085 | .85456 |
| late with shape | .75 | .273756 | .147940 | .000000991 | .85225 |

For example the late word's independent angular-row maxima were $7.692\,10^{-6}$, $2.063\,10^{-6}$ and $9.909\,10^{-7}$. Its other rows exceed .14 even on the final grid. The analytic angular-speed identity applies to the continuously normalized construction; interpolation and Cartesian differentiation enter these sampled returns. At the final grids the local analytic Jacobian differed from a centered directional finite difference by less than $2\,10^{-9}$ in all four cases. The mixed-row reduction and finite direction variations are insufficient here for an accurate physical annulus in the same entire metric.

## Reproduction

Use [latitude_pose_arclength.py](../scripts/r1779/latitude_pose_arclength.py) with Python 3.12, NumPy 2.2.6, SciPy 1.15.3, single-thread BLAS and `ARC_POSE` as below. It imports the R1739, R1747, R1763 and R1775 producers. The `WORLD_CAP`, `JOIN_SEED` and `CAP_ARCHIVE` directories hold, respectively, the completed case 2 Cartesian disk, the R1775 linear-middle fit, and the original case 2 polar-height disk used exclusively to register the earlier middle pose. These original inputs are byte-checked by the producers. Each NPZ contains all three sets of fitted coefficients and reconstructed positions. Run 48712351901 completed all four words.

| Word | Job | JSON bytes | JSON SHA-256 | NPZ bytes | NPZ SHA-256 |
|---|---:|---:|---|---:|---|
| late_shape | 149738523186 | 5242 | `e2ede91bfcf6bcd1e5d671ae0a448e28d41e425fc04a0386e308bd8494e2bdc9` | 834676 | `f213521c55b9c85e66d3457c9bf2a40c35d9d2d6c14594edf3f96e3d8ff5fc4f` |
| middle_shape | 149738523640 | 5292 | `bfc808969015f6c9299f0009064b1ce259deb446ecd8c1a116978b3b096c529b` | 820461 | `17b50128d5b58374d5a62a50fc3af3968b35ea87b8616416401b98d37a551b92` |
| middle_pose | 149738523663 | 4974 | `afde7b2c9b3ebf2c3f66154fffd8a528c19d2e13c3b9cabbd6710d0de8977cd0` | 812769 | `92df85daf702431dd6256093e1abb7fdde1d86dd8b37b68b9f0408e5d9b5d9d4` |
| early_shape | 149738523735 | 5249 | `bcf8fa493cb6c9b0311967c998d3711d0167ec3f1b1c699aa7cc3d165d073eb6` | 834037 | `894ad3b35236d74f13841c06a69948c7b03b3790d0f03b2610f2ff59cf303ae7` |
