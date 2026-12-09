# R1482 — Complete diameter and material-motion bounds for a finite closed map

## Claim and exact object

The exact finite words identified below define C² maps of the material sphere with diameter D<1.430024. Compare each map with its material relabeling q→q+9π/32. The uniform distance modulo EVERY translation and orthogonal matrix, including reflections, is greater than .2918134, hence greater than .20406194D. Immersion, embedding, reach, a common metric and positive image distance are separate requirements.

The north is the exact real degree-24 Fourier/quintic Hermite map of its77 captured dyadic value/first/second-derivative rows,with the polar interpolation and two torus replacements below. The south is its z-reflection. Real coordinates,trigonometry and mathematical π define the map;intermediate rounded point evaluations do not.

The original V8 capture was 418001 bytes, SHA256 1119b0e0c5f43daf74659030877f467b03a94e899917b3572b4ca5d13381d57a. A separate native reconstruction returned a DIFFERENT 418024-byte word, SHA256 57fdb5fe926d48194da6ca03c86d1459b415cee978c1024471bad4499891751c. Each has its OWN two complete certificates. Each certificate belongs to its identified input.

Pure sources and original parameters: 8f4f4c97153098cba874b14797d869af5e299242, parent 0e31583973562fddd6e03e2888aebd290f311220; necessary scope correction 977c0d4a077a48494c47753f1fd01557ccf421be. Native source closure and same-process artifact capture: cb7fb2f742eda8f5c38c1955a1bf927f3d914c0e. Entry: nonmirror_frozen_radius_cold.js rebuild; pinned mode rejects a SHA different from the original V8 word.

## 1. Closure and symmetry

Horizontal Fourier terms have odd frequency and vertical terms even frequency. At the waist the constructor sets the vertical position and vertical second radial derivative identically zero, and the first radial derivative identically (0,0,1). Those exact constraints persist through the torus replacement. North and reflected south have matching jets through order two at the identified waist. Shared value/first/second derivative rows give C² joins between radial cells.

At the last cell, angular frequency k>0 uses powers ρ^k,ρ^(k+2),ρ^(k+4), where ρ=tip−s. The constant mode uses the pole value and ρ²,ρ⁴,ρ⁶. The functions ρ^k cos(kq),ρ^k sin(kq) are homogeneous polynomials in ρ cos q,ρ sin q. Thus the map is regular as a C² function at the material pole. This proves a closed C² MAP, without asserting rank two or injectivity.

The exact parity and reflection give X(−s,q+π)=−X(s,q). The full image is centrally symmetric, so D=2 sup|X|. Mere radius preservation on an unrelated map would give only D≤2 sup|X|.

## 2. Complete Hermite and polar enclosure

For a cell of length d with endpoint value, first and second derivative rows y,u,a, its six Bernstein control rows are

yL, yL+duL/5, yL+2duL/5+d²aL/20,
yR−2duR/5+d²aR/20, yR−duR/5, yR.

Every point is a convex combination with the SAME nonnegative weights in all coordinates. Bisect each cell longer than 1/16 three times by interval de Casteljau. The complete cover has 83 cells and 498 control curves.

For a control curve V(q), evaluate all Fourier terms at q_j=2πj/512. Half-turn parity reduces the distinct norms to 256. With M=Σk²(|a_k|₁+|b_k|₁), sup|V''|≤M. The one-dimensional Dirichlet Green formula bounds the error of linear angular interpolation by M(2π/512)²/8. The interpolant lies in the convex hull of its endpoint vectors. Hence the maximum enclosed node norm plus this error bounds the entire real curve; the Bernstein argument covers every real point in the cells.

On the polar cell put x=(tip−s)/d∈[0,1]. Each remaining coefficient is A x^k+B x^(k+2)+C x^(k+4), using k=2 for the constant mode. The pole norm plus the sum of absolute magnitudes of all coefficients bounds the whole cell. A,B,C come from all three actual endpoint jets.

## 3. Entire torus and transition

Let c,T,R,ω,a be the captured centre, horizontal tangent, radius, angular speed and positive turning speed; N=(Ty,−Tx). The producer sets R from 1033/2000 and ω from R·11/20; their captured binary values define this input. The proof retains the captured |T| instead of assuming its rounded normalization is exactly one.

For ξ=q−π/2 in a marked half-turn the horizontal torus vector is

±[c+(r(s)/ω)(N cos(ωξ)+T sin(ωξ))],

with height sin(as)/a and r(s)=R+ω(1−cos(as))/a. The support has 0≤s≤j=.032 and |ξ|≤36π/256+.005+.15. Using 0≤r−R≤ω a j²/2, |sin(as)/a|≤j and moving-frame speed ω|T|, the full norm is at most

|c+RN/ω|+|T|a j²/2+|T|(R+ω a j²/2)|ξ|+j.

The product of the radial and angular cutoffs lies in [0,1]. The actual position is a convex combination of this torus and the bounded base, so their bounds cover the full transition. Flat cutoff endpoint jets give C² joins.

## 4. Correct phase and all Euclidean motions

Take northern waist labels q0=5π/8 and q0+π. The material shift 9π/32 takes them to q1=29π/32 and q1+π. The first pair is in the exact torus core at ξ=π/8; the second is outside even the angular blending sector and uses the finite Fourier waist row.

Let r0,r1 be the HORIZONTAL radii. Each opposite pair has chord length 2r_i. If a rigid motion Qx+b gives maximum material error ε, preservation of pair distance and the triangle inequality imply |2r0−2r1|≤2ε. Thus ε≥|r0−r1| for every Q∈O(3), including det Q=−1, and every b. 

For the interval box below, a northern pair may have nonzero equal heights; its chord is still twice its horizontal radius. The kernel accordingly uses only horizontal components for this marker. The phase is exactly 9π/32; the superseded 44/256 marker is not used.

## 5. Complete exact certificates

The kernel uses BigInt intervals in units 2^-92 with outward signed floor/ceil. Constants are converted from their actual IEEE sign, exponent and mantissa. Machin's formula uses alternating arctangent remainders. Grid trigonometry uses Taylor bounds at π/512, interval recurrence and quadrant symmetry. The separate marked angle obeys |ωπ/8|<1/2; fifteen Taylor terms and one outward unit enclose each remainder. Integer square roots are bracketed by consecutive integers. Increasing knots and positive denominators are checked.

Each full run covers all 77 rows, 83 cells, 498 control curves, 512 angular nodes and the entire polar and torus pieces. The second run expands every permitted Fourier scalar, INCLUDING permitted zero entries, and each positive knot, pole, tip, torus shape/frame/centre datum by ±2^-32. It retains exact frequency parity, the zero waist knot, support widths and phase.

| Exact input and complete cover | D·2^92 upper | mark·2^92 lower |
|---|---:|---:|
| Original V8 word | 7081133789757306892422456202 | 1444989990937446815722063766 |
| Original V8 word's full box | 7081133832342651907490433562 | 1444989954488928623081771110 |
| Independent native word | 7081133789757307159150547112 | 1444989990937446952175597186 |
| Independent native word's full box | 7081133832342652174218524510 | 1444989954488928759535303881 |

Integer comparisons give D<1.430024 and mark>.2918134 on each exact word, and mark>.29181339 and mark>.20406194D on each full box. 

**Box scope:** every member defines a northern image and its prescribed reflected image. The diameter bound concerns their UNION; the material inequality concerns the northern labelled chords. Perturbing permitted even vertical waist coefficients can break the glued waist. The FULL box therefore gives no closed map, immersion, regular pole or common metric. The C² closed-map claim applies to the exact captured words and the subfamily separately retaining ALL gluing and polar constraints.

Native run48286288017/job148241749072 naturally completed at 2026-12-09T10:56:54Z, workflow commit cc3b3e34834940b1e8355e0078a4125c09782a47. Its full 939-byte LF output has SHA256 985244cc883153862d58e8ffbf0ffee729ac4ae180a09e3981333155d0564ae4. Artifact [16274595875](https://github.com/Rogerhu12/math-research-public/actions/runs/48286288017/artifacts/16274595875), ZIP168298B/SHA256 ab7e3c90cc435460d6f75a4c17d031585acd966a72cb1cf429570fe59a4b8e03, contains THAT process's physical-word.json and radius-interval-certificates.json. The numerical word remains in that artifact. Every other runtime needs its own certificate or proved fixed-box membership.

## 6. Actual changed receivers retaining the bounds

The 18-control family rotates each actual northern XYZ vector about its local azimuthal basis direction and about ez by two smooth material-dependent angles. The fields are π-periodic, vanish in an open waist collar and vanish before the pole. The south is reflected. Each rotation preserves the actual norm at EVERY real point. Central symmetry and the unchanged four waist labels give the SAME diameter and marker for all controls. These controls specify different static receivers, not an asserted common-g motion.

A larger bounded family changes radii too. After these rotations let Y be the point, B=.723, u=|Y|/B and a=.49 tanh H, where H is smooth and zero through the waist and fixed windows. Set Z=[1+a(1−u²)]Y. For fixed a∈[−.49,.49], f(u)=u[1+a(1−u²)] has f(0)=0,f(1)=1 and f'≥.02 on [0,1]. Thus f maps [0,1] into itself. This pointwise range conclusion remains valid when a varies with the material point; it does not differentiate that varying a. The preceding radius bound puts Y inside B. Hence D_Z≤1.446 while the preserved waist chords give mark>.29181339>.2018D_Z.

Neither argument bounds derivatives, curvature or self-intersection. The completed full physical/polar budgets in the accompanying note fail the common metric and, for the 28-control word, the sampled curvature-times-diameter gate. The relabeling used for the marker has unchanged image. The required movie must still pay positive image distance, all-time reach, all three Gram bounds and the same-input high-precision refinement.
