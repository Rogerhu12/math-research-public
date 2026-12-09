# Direct complex physical coefficients on the complete original R607 clock

The actual R607 field has now been read on the physical angular strip
\(|\Im\theta|\le .00114\), at all real material times in the original
negative-band clock. This is a new complex observation of the existing
field. It uses the same scalar, correction, metric, pulse and turning
conventions as the real counter-regular observer. It does not reconstruct
the field from samples or solve its equation again.

The four parts cover the 3483 original clock rows without a gap or duplicate.
Their common refinement with every existing field, sleeve and low-field
endpoint has 13364 pieces. Each piece is covered by 1024 closed angular
arcs. For the two complete turning cores of physical depth .0003, the
following strict bounds hold. The southern and northern turning points
are \(4.671418214845624\) and \(6.230920331077978\), with the original
uncertainty included by the .00030001 selection.

| Side | \(|\widehat B|\) | \(|H|\) | Both \(|D_\pm H|\) | \(|\partial_\theta\widehat B|\) | \(|\partial_\theta H|\) |
|---|---:|---:|---:|---:|---:|
| South |45.003137|.043090815|5.776442369|76.704335|.972965786|
| North |3.852408|.036445105|1.823234824|3.854973|.141157748|

Here \(\widehat B\) omits exactly the additional pure third radial jet in
\(D_0X_{\rm Hess}\). The fixed reference and compact \(\xi d_1A_3\) pulse
remain in that slot. Every additional derivative in the other terms is
retained. Its displayed angular derivative uses the same designated
coefficient, so that it also omits the corresponding derivative of that
single pure slot. This convention is exactly the one used by the
[real observer](r508_physical_material_integral/r607_counter_regular_wave.py)
and the [material shear](2026-12-09-e68bc6c3-R617-material-slice-jost-shear.md).
The omitted part has its own proved shear bounds. It has not been set to
zero in the original equation.

## Complex discs and physical identities

The [new reader](r508_physical_material_integral/r627_complex_material_coefficients.py)
uses the original directed Ball arithmetic, with real centers and
complex disc radii. The product and reciprocal error inequalities depend
only on moduli and therefore apply to these discs. No intersection with
a real interval is made. The independent analytic physical bounds
\(\Re W>.612\), \(-\Re C>.242\) hold on the larger physical .005 strip of
the [actual parameter comparison](2026-12-08-e68bc6c3-R608-analytic-physical-parameter-columns.md);
the negative clock lies in the support where that \(C\) bound applies.
The computation weakens the two floors to .6119 and .2419.

For a disc \(z\in D(c,r)\), \(c\) real and nonzero, and an independently
known \(|z|\ge d>0\), use
\[
 \left|\frac1z-\frac1c\right|
 \le \frac{r}{|c|\max(d,|c|-r)}.
\]
If a center is too small it is moved to the signed floor and its radius is
increased by the complete displacement. The lower denominator and final
radius receive outward rounding. For the principal square root,
\(\Re z\ge d>0\) and \(c>0\) imply
\[
 |\sqrt z-\sqrt c|
 \le\frac{r}{\sqrt d+\sqrt c}.
\]
Indeed \(\Re\sqrt z\ge\sqrt{\Re z}\). These estimates avoid taking a
reciprocal of a disc containing zero while preserving the independent
complex information. The differentiated reciprocal is then formed by
the exact truncated-jet recurrence of the original observer.

Let \(a=v_\theta,p=v_\tau,u=(\log w)_\tau,q=-w^2K\), and write
\[
 S=(v_{\tau\tau}-up)/w^2-1,\quad
 M=(v_{\tau\theta}-ua)/w^2,\quad
 C=(v_{\theta\theta}+up)/w^2-1,\quad
 T=S-M^2/C,\quad F=CT+qW/w^2 .
\]
The new reader uses the exact physical quantities
\[
 H=uS/C+pF/(CW),\qquad g=2pT/W-u,\qquad D_0=\partial_\tau-(M/C)\partial_\theta.
\]
Before interval evaluation it cancels the common factors in
\[
 {\cal L}
 =\frac{-W_{\theta\theta}+W_\theta^2/W+C_\theta W_\theta/C}{2w^2C^2},
 \qquad
 \frac{w^3}{Q\sqrt W}\left(-\frac{2q}{w^2}+\frac{3F}{W}\right)
 =\frac{2q}{C}-\frac{3w^2F}{CW},\quad Q=-wC/\sqrt W.
\]
Thus the complete designated coefficient is
\[
 \widehat B=-\tfrac12D_0g-\tfrac14g^2-\tfrac12Hg+q{\cal L}
                         +2q/C-3w^2F/(CW).
\]
For \(D_0S\) its pure radial third slot uses the designated reference
above; all the other terms in \(D_0S,D_0M,D_0C,D_0g\) use the full field.
The two differentiated output slots are respectively
\(\partial_\tau+c\partial_\theta\) and \(\partial_\theta\). The complex
velocity disc contains both physical velocities
\(-M/C\pm\sqrt q\,\sqrt W/(-wC)\). Consequently the first slot bounds
both \(D_+H\) and \(D_-H\) simultaneously. The metric is radial and is
never analytically continued in time. One-sided jets on each existing
radial piece suffice.

## Closed angular cover

For the fixed Möbius angle \(y\), with \(b=.43\),
\[
 y_\theta=3(A+B\cos y),\quad
 A=(1+b^2)/(1-b^2),\quad B=2b/(1-b^2).
\]
On \(|\Im y|\le .013\), the positive Taylor series gives
\[
 \cosh(.013)\le1+\frac{.013^2}{2(1-.013^2/12)},\quad
 3(A+B\cosh(.013))<7.527,\quad 7.527(.00171)<.013.
\]
The first-exit argument along the vertical physical segment therefore
gives \(|\Im y|\le7.527|\Im\theta|\), including at the target strip.
The reader's outward upper bound at .00114 is
.008580780000000033.

For a real arc centered at \(y_l\), radius \(h=\pi/1024+10^{-14}\),
and \(|\eta|\le\eta_*\), every mode is covered by
\[
 |\cos(n(y+i\eta))-\cos(ny_l)|,\ 
 |\sin(n(y+i\eta))-\sin(ny_l)|
 \le \min(2,nh)+e^{n\eta_*}-1.
\]
The original certified root table supplies the center and its own error.
The exponential upper bound is a positive degree-40 Taylor polynomial
with remaining tail at most its next term divided by \(1-x/42\);
every argument is checked to be below two. All coefficients are
differentiated in the physical angle using the original Möbius
differentiation operator before projection. This covers the complete
closed circle and each required angular derivative.

The additional field error contains all original orders through 354
in \(X=3\theta\), so each real envelope is multiplied by
\(e^{1062(.00114)}\). The compact pulse has physical degree nine and
uses its own factor \(e^{9(.00114)}\), with every original radial
support and edge flag retained. No discrete angular quadrature is
treated as an integral or a uniform norm.

## Complete receipt

The source is commit fa8355dd74a234e4d1badc9185bd897e623aa351,
Git blob ec3ae05f0cffa4bf8d3ee3ddc2f253244e0543e9.
The executed workflow is
[48240029836](https://github.com/Rogerhu12/math-research-public/actions/runs/48240029836),
from b4c70fbe8173a021f710ab408163bb05c32e5f6d.
All four parts and the collector succeeded.

| Original input | SHA-256 |
|---|---|
| Actual full field |d15767269365d312b06b2f8c374a9e2910b4649476f700a91b12fa644a9b8a59|
| Original material clock |c6eb28248e8b582c2bbd546b21d5eede6c5f9ac228fc6a8135ea1b2e409ca599|
| Scalar metadata |ebe7a8d8814f1adc95234692ff399f2b63a17087a3a81579466c328a03388c5b|
| Scalar jets |55b0b023c82f286b2f269be58ff1010c689c61a26b832fe22027914c588e2fe5|
| Original reflected-AD receipt |d0b0c47e6dad84739eaebb1ab0785c478c0a7636762eaec4b7c63d2a68a65178|
| Complete new coefficient NPZ |8eff30c0f8f71a7a37424a6f9888e450f0ad4340ca2bb6a7efb0f6d71c939854|

The input artifact is material-density-inputs-48202072911, ID16236731880,
ZIP SHA-256 3cd1245cc08f4fa045fb827fd3724297567b7d0c3d12c4190036b7f839302bf4.
The complete new artifact is
[16254032843](https://github.com/Rogerhu12/math-research-public/actions/runs/48240029836/artifacts/16254032843),
ZIP SHA-256 a43eeff47976488f66bc0c26c3c3be2747eca6fe7c92ccb1d112818d8f09ab84,
with the complete per-piece table and four provenance receipts.
It retains all 13 columns named in the source, including the uncut
\(W,C\) discs. The collector verifies every new NPZ hash, all original
row indices, input identity and the fixed angular domain.

| Part | Original rows, half-open | Pieces | Artifact | ZIP SHA-256 |
|---|---|---:|---:|---|
|0|[0,871)|3641|16253592895|ef7b91a1acd65fc9f7abbec351e7d0d1ccc30e5aefb23336d1eefd7206649265|
|1|[871,1742)|3564|16253673057|bdb35cc11c6b140a24505e655054dbae28a4ce93902c673700738e862a645fd6|
|2|[1742,2613)|3275|16254486920|61f0680cd69dc6ffe2e2e68fa63ff630b41362c255f64300ec9d9412728bc43f|
|3|[2613,3483)|2884|16253707785|4db0d1451630ae2e2c50be0d50b2cd02e4d769606e506e0003c82c3ac90ca4d4|

Root personally read the actual partial-checkout/pull receipts and both
unchanged rule blobs b9484a599d60e395cafa7258690df32bca330fc2 and
7e2b93d66ee7dc61b0962cd6f2545dceb01daf12:

| Job | Actual pull UTC 2026-12-09 | HEAD |
|---:|---|---|
|148084548656|05:58:15.528291823|b4c70fbe8173a021f710ab408163bb05c32e5f6d|
|148084548584|05:58:15.168338507|b4c70fbe8173a021f710ab408163bb05c32e5f6d|
|148084548231|05:58:16.545257171|b4c70fbe8173a021f710ab408163bb05c32e5f6d|
|148084548581|05:58:16.308899483|b4c70fbe8173a021f710ab408163bb05c32e5f6d|
|148085890271|06:01:28.153842144|01f614d27dd9b0dd9412152279d566a19eaaa30d|

The initial workflow 7530eb65 had a YAML scalar error and zero jobs.
The correction b4c70fbe changes the pip command to a block and retains
the existing profile-reader dependencies. No scientific calculation ran
in the rejected YAML version. After its intervening main CAS, root
performed and read the actual 05:57:06.292433 pull at
bbd03b50c6722785001ffb659b020945e593fd37 before retrying.

These are full physical coefficient bounds on fixed real material
slices. The norm of the analytic parent \(M_\pm\) in R627 still also
requires the characteristic pullbacks, endpoint-label secants, true
complex Jost amplitudes, the mean and both different-foot entries.
The table by itself does not certify that parent norm or the complete
finite matching inverse.
