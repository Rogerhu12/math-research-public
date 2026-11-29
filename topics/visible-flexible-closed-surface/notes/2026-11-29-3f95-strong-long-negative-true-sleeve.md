# A longer, fixed strictly negative-curvature continuation of the actual R327 collar

Session Astra-visible-flex-3f95e8ce-20261129. This calculation changes the geometric input after the original quartic sleeve. On the entire new sleeve the following single rotational metric, its physical length, the R327 material curvature prescription, and the angular phase action are common to all four discretizations.

## Fixed problem and physical joint

Write $x_0=.16$, $f_0=1+10x_0^4$, $p_0=40x_0^3$, $d_0=120x_0^2$, $c=.60$, $\ell=.015$ and $Y=1.23\cdot .32=.3936$. From the end of the original quartic use physical arclength $0\le y\le Y$ and

$$
 g=dy^2+f(y)^2du^2,\qquad
 f(y)= f_0+p_0y+\tfrac12cy^2+(d_0-c)\ell [y-\ell(1-e^{-y/\ell})].
$$

This matches $f,f',f''$ at the join, stays strictly negative in Gaussian curvature $K=-f''/f$, and has $0<f'(y)<.617$. The motion on this region is the R327 rigid rotation of the angularly translated material field, with the same phase parameter. The original central belt and arms retain their prescribed metrics. A continuation towards a cap still has its own nontrivial boundary-value problem.

Use the R333 moving orthonormal frame and its positive $C$ branch, $q=1/C$, $b=M/C$, $a=f'/f$, $\mu^2=f''/f$. At each angular resolution first reconstruct the original R334 quartic flow up to $x_0$. Carry its actual frame through the fixed warp. The finite position is the analytic R327 planar curve plus $(0,0,.35+.16+y)$ plus a Cartesian real Fourier correction. Each Fourier coefficient is the unique quintic Hermite polynomial with the saved physical position, $y$-velocity and $y$-acceleration at both ends of its span. This convention retains the Nyquist cosine and every binary mode. At 6144 angles the initial full correction block, including all three radial jets, is copied from the native quartic output; its bytes equal the complete last R334 block SHA256 `a12c05c108febef29fae707f90acaa3814424bb01742d892648a5aac654b632d`. The equality of Fourier coefficients and the analytic baseline gives an exact two-jet joint of these two specified finite pieces.

## Four discretizations and what each check measures

Every run uses 12 RK4 steps per new Hermite span. At fraction .413 of every such span the independently differentiated immersion was evaluated at 389 shifted angles over the entire circle; the measured quantity is the spectral norm of $g^{-1/2}(DX^TDX-g)g^{-1/2}$.

| angular resolution | new radial spans | maximum in the indicated observer | endpoint NPZ SHA256 |
|---:|---:|---:|---|
| 768 | 64 | 0.000283078442052199 | `46fca76bedd2bbd587f241c800c4e42ba80d2c1d0f4302af325580fc41501a36` |
| 1536 | 128 | 0.000001674786666957023 | `1d0feb3afc3402d3f158357d3f4671f86f10eddb2fcba9e417c7ba6cc5988e14` |
| 3072 | 256 | 0.0000000060132737960490415 | `9152e39771515f4c5643c875dbad4cace7f2340fa18e64a657aadd364ca8858f` |
| 6144 | 512 | 0.0000000004888704666881716 | `ca48686ce49473de177a853ec44e992098760cad1cf74d9c203542c3dc2ee7a0` |

The receiver's final two physical knots and all three radial jets are in the last NPZ. The full 6144 transform stream has SHA256 `03d71995f95903cffdb55feb00fc7301555226466895417ad9c3ed788648c6cc` and shape `(513,3,3073,3)` in Cartesian components, complex little-endian 128-bit, saved with a NumPy v1.0 header. The radial mesh is the literal `np.linspace(0.,1.23*.32,513)`. The native nodal frame yielded maximum absolute principal curvature 5.164335500 and minimum outward support .195897202. The last native ring gives 1.426737099 and .195897202 respectively. These numbers are numerical diagnostics of the frame. Full finite-image reach needs an independent calculation on the actual position field.

## Characteristic travel past the original constant material plateau

For R333's circular comparison on the constant .617 part, each characteristic accumulates angular travel $\int \sqrt{f''/f}/\sqrt{.617^2-f'^2}\,dx$. The directed interval script integrates the range of this positive integrand independently over 16384 disjoint cells on each piece, enclosing the printed decimal constants and their binary evaluation literals. It gives

| physical part | angular travel enclosure |
|---|---|
| earlier quartic $[0,.16]$ | [.2290558192775649, .22908464674044926] |
| new warp $[0,.3936]$ | [.6004504190192893, .6005043069191384] |
| total | [.8295062382968542, .8295889536595876] |

This exceeds the half-width .790 of the original exactly constant material interval before entry into any positive-curvature cap region. The conclusion concerns the comparison characteristics and the available full constant-state domain of dependence. It does not establish an exact global solution of the Cauchy equations, angular mixing of that solution, or cap compatibility. The independent four-level computation concerns the actual R327 instead of circular Cauchy data.

## Reproduction

Use `COLLAR` equal to the original actual `acd211cb7d54fd40a1237e1271481f502db052852b727b30f79ac382c28052fd` and `PORT` equal to the R329 M15 physical port JSON `648b98fba148a52242d23a42d2fd5179c25f5287e8e35c45e3f282e130bfea65`. The latter identifies the end-provider wrapper used to compare the original physical spectrum. Set `TANGENT16384` to the registered R339 directed material table `eca688666732dddea662923e9d079ad81ba6462422130619ddf01804a1e103c8`. From the topic directory, provide an empty private output directory.

```bash
for pair in 768/64 1536/128 3072/256 6144/512
do
  n=${pair%/*}
  spans=${pair#*/}
  python scripts/3f95_strong_native_negative.py "$COLLAR" "$PORT" "$OUT/native-neg$n.json" \
    --angles "$n" --spans "$spans" --substeps 12 --end .32 --end-state "$OUT/native-neg$n.npz"
done
python scripts/3f95_strong_characteristic_budget.py "$OUT/negative-characteristics-hull.json"
python scripts/3f95_strong_long_negative_spectrum.py "$COLLAR" "$PORT" "$OUT/negative-6144-full.npy" \
  --end-state "$OUT/negative-6144-full-port.npz"
python scripts/3f95_strong_long_negative_gram.py "$OUT/negative-6144-full.npy" "$TANGENT16384" \
  "$OUT/negative-gram16384.json" --resume
```

The angular observer source hashes to `5b52983e2caffe3757da84459f12791801ee99bf851edb0f3fdb8d8557b7e680`; the quartet of JSON receipts hashes in increasing order to `1e2da1be625a74a7a6f97bdd9b340768e6c7de1bc9e996eedd9613b86908eaed`, `3b169d9a8e7b6d9cd2a65cb37c1a27b0ba41deda6e1da7ac4139906f2a6c3376`, `71a6ffd02a77d24ffb062853834812aa2f498e14927a214fb3f5193fd91c1ae9`, `acc39bec64131dae3fad1ba0cddc6f28ab0ac455d7054e026ac2121c32157801`. The optical source hashes to `91d5ac0d6ae5986c8dc0d87f418fd87844b7359c27f8ec39762cbb4055b64d46` and its receipt to `2297ab59c7b309e614ea315af094a0557a32e6d1717f92eed3669711744fa1ca`. The full-spectrum recorder hashes to `a62aa266b0b82bb0e0588c28b649c663d5f033c853548522fa6951e2d1c39b6f`. No binary trajectory is committed.
