# A physical Bernstein-time update on the released 53d waist

The new trajectory is a quadratic Bernstein polynomial in *independent Cartesian correction controls*. In the co-rotating frame let C(t)=(1−t)²C₀+2t(1−t)C₁+t²C₂ and h=πt/3. Insert this C(t) into the untrimmed native 512-span, degree-37, two-polarization position space. Keep the original 4492 base, 53cc marking, 53d target, all six charts and t∈[0,1]. The spatial material grids are fixed in longitude. At phase t the Fourier base and all Cartesian angular basis functions are therefore evaluated at u−h. The outer rigid rotation preserves every scalar Gram and curvature measurement on that patch.

The initial trajectory repeats the measured 46c controls in each time slot, exactly representing the same incoming family. The three temporal slots give 115425 real candidate coordinates before pinning the equatorial witness. The training objective uses eleven spatial grids at t=0,1/4,1/2,3/4,1. Its adjoint distributes the physical gradient by the Bernstein weights and includes the correct phase weights of the global smooth maximum. A centered derivative on all three native time slots agrees within 4.228e−9 relative error. Nine uniformly spaced times on the same eleven material grids are used for acceptance.

| Quantity | Incoming 46c | New cbc58607 trajectory |
|---|---:|---:|
| Joint peak on 9 times × 11 grids | 1355.62024381 ppm | 1337.27563205 ppm |
| Maximum difference between native time-control entries | zero | 6.12578897599e−9 |

The three control blocks changed by 9.28603356e−8, 8.88644576e−8 and 9.23615480e−8 in maximum norm. The trial gain was .07. The nine accepted physical relative Gram peaks, in increasing time order, were 1337.248947, 1337.049551, 1336.857875, 1336.691988, 1336.588989, 1336.721341, 1336.887788, 1337.065176 and 1337.275632 ppm. The maximum temporal control variation is small but finite; this is a genuine additional time degree of freedom. It proves neither convergence toward a fixed exact realization nor continuous spatial Gram control.

## Geometry at every time

The temporal interval verifier checks all three literal controls for cyclic-threefold parity, fixed equatorial rows and strict Bernstein-span positivity of the k=3 height harmonic on the two former rotational shoulders. These linear properties survive convex combination at every t. For visibility and global embedding it bounds the original trimmed difference and the untrimmed correction from each temporal control separately. Convexity bounds the position supremum, intrinsic differential norm, and their common geometric consequences uniformly. The resulting differential bound is <.046492616, D<3.694629263, δmat/D>.05013223761, and the endpoint marked-frame distance test is >.15854458724. Hence the family consists of C² embeddings, depends continuously in C² on t, and satisfies δE>0.

For the four previously paid elliptic circles and the mirror-breaking phase test, the joint interval calculation first encloses each actual radial Fourier coefficient between the smallest and largest of the three time-control coefficients. It then transforms this interval through the quintic Bernstein chart, the physical Cauchy data, and the entire 120-degree sector, using 2560 directed arclength panels and a 6144-node full-circle angular grid. The interval hull contains all intermediate times. The two flat v=.3 circles are positive definite, and the two curved v=.025 circles are negative definite. The two normalized mirror-phase witnesses at physical v=.7 remain below −.00002226778 and −.00002252539 throughout. These four circles omit the independently reported problematic material latitudes of the 46c parent. Their survival does not repair the full curvature-sign conditions on the rest of the surface. A separate reach certificate for this temporal position remains open.

## Reproduction

The disk-backed Fourier support and sparse native rules are reusable and may be regenerated. The cache compares the physical field, metric, marking, radial/frequency representation, observer source identity and individual grid. Per-time cache entries contain the exact phase, coefficient vector, included grids and target identity. The earlier all-in-memory run stopped under resource pressure before writing a new trajectory.

```sh
export MALLOC_ARENA_MAX=1 OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 MKL_NUM_THREADS=1
python -u fdae-r476-temporal-cartesian.py --scripts "$S" --native "$P/native.npz" --reference "$P/metric.npz" --overlay r474-xyz01/step-1.npz --warp r474-warp02/step-3.npz --warm r476-chiral03/step-4.npz --allow-warm 46c37c8a4996faee09cf431743184802f91d64f124239785a57161f5d355ea7a --out r476-time02 --grid-cache r476-grids --time-cache r476-times --degree-t 2 --training-times 5 --audit-times 9 --step-ppm 120 --steps 1 --new-grid 1069 211 .6289
python -u fdae-r476-temporal-certificate.py --scripts "$S" --native "$P/native.npz" --reference "$P/metric.npz" --original "$P/field.npz" --overlay r474-xyz01/step-1.npz --release r476-time02/step-1.npz --warp r474-warp02/step-3.npz --out r476-time02/step1-cert.json --angles 6144 --arc 2560
```

Temporal control SHA-256 cbc58607eeae84a1f51b35854af7b137f47d46fe9ccb7247b94030240f79ceda; archive ad4f9219c79c7bb9f34b743c6e5a862bb4dfacf29cc74c85b8c9d9047cef7762. Temporal solver 7ae1c4b9d8a2445ad9026296ae416cf256deb1a66880e7cb658f2f5cf3f6c464, grid cache d35c6353ebaea1989ac64d5e2d8ad541d1020382b415d8f46506a6e3918588fe and continuous verifier ee9dffcb5a5e4ea1b6766983b223ca995ea140c3718a7674bb3fe9554b5f847e.
