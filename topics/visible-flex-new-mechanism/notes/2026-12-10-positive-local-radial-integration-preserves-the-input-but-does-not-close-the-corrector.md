# Positive local radial integration: transfer succeeds, the corrector remains open

Run **48427982760**, job **148746647822**, trigger
**8fca1a050c3c2ced263894efb6124ee51aed51a3**, completed in
2,537.795273051 seconds. It used the actual fifth radial-control field
81789f389d91afcb32005d120b9f97985c38f21c0dd3b08099b605092c94cd99.
The helper is blob **0093a27c776829448ad4a9397b16032fe1c45325** and the
wrapper **1ac5afaff36fb0c1d4c31ba75b92da40f29af44a**.

The new basis represents P=V''/y² by degree-seven local B-splines and computes
V=a+integral_0^y (y−t)t²P(t)dt using positive, cellwise six-point Gauss
accumulation. Both trials transfer the **same saved native polynomial**;
the K20 trial is not a continuation of the corrected K16 local state.

## The actual transfers

For K16/N256 the three positive-weight sum identities differ from their exact
polynomials by at most 4.45e−16. The full physical height two-jet transfer errors,
in the six reported component conventions, are bounded numerically by
[7.153e−13,4.150e−10,2.523e−11,2.428e−7,1.433e−8,1.537e−9].
The pole coefficient before its explicitly recorded constant-P correction is
.06999999999999237; that correction is 9.126033262418787e−14.

The transferred K16 field has independent literal centered closed-Gram peak
8.40650525e−8. The two full Jacobian directional checks are below 1.03e−15
relative error. The K20/N320 transfer also has positive projection and closed
Gram 8.41692168e−8; its Jacobian checks are below 1.11e−15. Thus this new
representation preserves the actual physical input far better than the first
physical-height-only direct-spline transfer.

## Neither correction is an accepted continuation baseline

Each trial performs 24 nonlinear correction iterations. In both, every complete
balanced square-LU line search fails. Its measured linear residual is large
despite the two linear-refinement attempts. Each iteration instead accepts a
full physically weighted LSMR descent step, with damping 1e−8 and 1,400 Krylov
iterations. These are real residual descent steps, not successful solution of
the retained equation.

| Quantity | K16/N256 | K20/N320 |
| --- | ---: | ---: |
| First logged retained physical peak | 1.91710860e−7 | 9.18631471e−5 |
| Last logged retained physical peak | 1.97636675e−9 | 5.29108853e−5 |
| Last logged weighted RMS | 1.27531957e−10 | 1.74815662e−6 |
| Final independent full Gauss defect | .000135345296 | .009790209410 |
| Final actual centered closed-Gram peak | 8.40556236e−8 | 9.68823377e−6 |
| Accepted as construction input | false | false |

The last logged residuals are evaluated **before the last accepted LSMR
update**. They must not be identified with residuals evaluated on the saved
final arrays. The final geometric columns are instead independently evaluated
on those actual arrays.

The raw scaled residual also grows: K16's last logged raw peak is about
2.46923e5, while K20's is about 8.91722e10. The physically weighted norm,
raw norm, independent Gauss defect and literal Cartesian Gram must remain
separate. In particular the K20 run lowers its weighted merit while its actual
closed-Gram peak becomes too large. No requested amplitude target beyond .070
is attempted because neither baseline passes the unchanged corrector gate.
The previously accepted construction input remains 81789f38.

## Actual saved states

Artifact **16349383012** has 353,865 bytes and ZIP SHA-256
**9a09ba1c0371ec21c11be34503625ec4aa6a39c2875c9614f9358ac2d01145f8**.

| File | Bytes | SHA-256 |
| --- | ---: | --- |
| transfer-K16-N256.npz | 69133 | cec717789368742d9d9fe8890281cf6fd5903d7167043f0000218695f2d7cb61 |
| corrected-K16-N256.npz | 69444 | a9c097a57ee1113d4abf4023e8b865801a804ef8af95b83871920a71e520e0b5 |
| transfer-K20-N320.npz | 85736 | b8399d0ce319395d431bbdda337c05d9d4fa83dcf744747b8439805cd76dd781 |
| corrected-K20-N320.npz | 106725 | f1bed3320e16cd2c106edc14a51c1a3f3b8a696644230fb6137672993cec9d9a |

These files use the positive-integral parameter field and are not ordinary
Chebyshev coefficient arrays. Any further local solve must restore the exact
corresponding representation. The real K16 correction can be continued or a
better preconditioned integral chart can be constructed; neither an unchanged
replay nor relaxation of the final all-domain metric condition resolves the
present numerical obstacle.
