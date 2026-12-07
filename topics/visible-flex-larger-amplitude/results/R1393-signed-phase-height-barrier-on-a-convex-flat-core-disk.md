# R1393 — Signed phase-height bounds on a convex flat-core polar disk

**Status: proved, with the physical boundary hypotheses stated below.** Astra-larger-6b811939-20261207 / 2026-12-08 (Asia/Taipei). This is a conditional obstruction and an exact local construction, not completion of the closed-surface problem.

The radial metric is smooth in a Cartesian chart at the pole and on the closed disk. All embeddings and heights below are C². Statements using the maximum principle concern the positive annulus and its inner rim; no strict maximum principle is asserted inside a wholly flat subregion.

Let a radial material disk have a Euclidean inner part of radius $b$ and a strictly positive annulus ending at circumference $2\pi R$. Suppose a closed candidate realizes it as a $C^2$ disk, the selected upward normal has positive vertical component, and the upward second form is nonnegative on the core and positive on the annulus. Write $z$ for its vertical height. Only this height has to be single-valued on the material chart. The projection to the horizontal plane need not be assumed globally one-to-one.

For $t\in\mathbb R$ write $W_t(r,q)=z(r,q+t/2)-z(r,q-t/2)$. The maximum and minimum of $W_t$ on the outer rim bound its values throughout the positive annulus and on its inner rim. For $(q\mapsto-q,q\mapsto q+\pi)$-invariant heights the same signed assertion holds in the single sector $0\le q\le\pi/2$, using the outer arc and zero as boundary values. Indeed $W_t$ vanishes on both straight edges. This sector version applies even when the full-circle absolute maxima have considerable spare room.

Here is the proof, including the flat-core degeneracy. Put $B=\nabla^2_g z$, $D=1-|dz|_g^2$, and $L(z)=D^{-3/2}(\det_g B-KD)$. Both rotated heights solve $L=0$ by the Gauss equation. On their straight segment $D>0$ and $B\ge0$, with $B>0$ on the open annulus. The divergence of $\operatorname{cof}_g B$ is $-K\nabla z$ in two dimensions. Using $(\operatorname{cof} B)B=(\det B)I$ gives the distributional identity
$$
 DL(z)v=\operatorname{div}_g[D^{-3/2}(\operatorname{cof}_g B)\nabla v].
$$
In $C^2$ the identity follows by interior smoothing and distributional passage to the limit. Integrate along the height segment to get $\operatorname{div}(A\nabla W_t)=0$ with $A$ positive semidefinite and strictly positive on the annulus. Test on the whole disk or the whole sector with $(W_t-M)_+$, where $M$ bounds the specified outer and side values. Its Dirichlet energy vanishes. Its gradient vanishes on the connected annulus, where the rim trace makes its constant zero. Pass continuously to the inner rim. Change signs for the lower bound. The argument has no boundary-flux assumption on the inner seam.

**Application to four literal traces.** Use a Euclidean core $b=.06$ with the two opposed $x$ rolls and the two opposed $y$ rolls of the four-roll source, at the touching threshold $a=1/\sqrt2$. Their constants are $.62$ and $.60$. In either axial direction the rim height above the minimum at a diagonal is
$$
 v_k=d\int_0^1\sin(kd\exp(1-1/t))\,dt,\qquad d=.06(1-1/\sqrt2)>.0175 .
$$
Both values exceed $.00005$. In fact the sine is at least $.99$ times its argument; on $[1/3,1/2],[1/2,3/4],[3/4,1]$ the exponential is at least $1/8,1/3,7/10$, respectively. Hence $v_k>.99\cdot.60\cdot.0175^2\cdot67/240>.00005$. Taking $t=\pi/4$ gives $W_t(b,3\pi/8)=v_{.60}$ in the first sector.

At $R=.12$ take one of the four circular height tables specified below. In all four tables the maximum of $W_{\pi/4}$ at the equally spaced points of the first sector is below $10^{-7}$. For the two near-umbilic inputs this follows from their full oscillation, respectively $5.977299\cdot10^{-8}$ (normal chart) and $2.769606\cdot10^{-8}$ (mixed chart). For the two ordinary inputs the absolute full oscillation is much larger. The **signed** sector maximum is below $2\cdot10^{-18}$ in each. Sample counts are $256,256,512,512$ on the full circle. This calculation uses the sampled height words as boundary data. The four runtime word IDs, in this order, are e4064a845d17298abe27a47e6da51e85ecd485e9, 5a118ae64f7375a4f63866d23cd48357d7fa8d1b, d207cf782c37a0fdf8d0e4bc1ec99e3e32264b68 and e253aca4f21c6300d4e10f6cb548d7167b870fac.

There is a generous fully continuous consequence without a validated elliptic solution of any Galerkin system. Suppose an exact candidate preserves the stated whole core and has principal curvatures bounded by $5$. Suppose its height at all the designated outer marks is within $8\cdot10^{-6}$ of one table after a single vertical translation. If its radial joining annulus is positive, with the designated $.99<p_R\le1$ and the twofold mirrors, the candidate is impossible. In proper radial coordinates $r_s$ decreases from $1$ to $p_R$ across the positive annulus, so the radial length from the pole is at most $R/.99$. Its normals remain within $5R/.99<\pi/2$ of the original vertical normal; they give the required upward sign. On the annulus the sign of the second form is positive by connection to the nonzero positive core shape on a rim arc. On the outer circle
$$
 |z_{qq}|\le R|p_R|+5R^2\le .192.
$$
The circle equation is $F_{qq}=-Rp_RF_s+R^2 nN$. Thus $|W_{qq}|\le.384$, and the linear-interpolation allowance on a $2\pi/256$ cell is below $.000029$. The heights' possible disagreement contributes $16\cdot10^{-6}$ to a phase difference. The entire outer signed maximum is consequently below $.000046$, contradicting the inner mark. This asserts a barrier for exact realizations of specified physical data. It gives no lower bound on a merely uniform metric strain. A changed core, a different external trace or a negative layer requires its own test.

For construction, one can free the entire central height trace $f$ instead of prescribing both end-circle curvature functions. Choose $q_*\in(0,\pi/2)$, and set $A=b\cos q_*$, $B=b\sin q_*$. On $|x|\ge A$ let $U(x)=f(\arccos(|x|/b))-f(q_*)$; on $|y|\ge B$ let $V(y)=f(\arcsin(|y|/b))-f(q_*)$. Extend both by zero inward. When $U,V$ are $C^2$ convex with $|U'|,|V'|<1$, their strictly active strips are disjoint on the disk. Then
$$
 F=(\int_0^x\sqrt{1-U'(t)^2}\,dt,\ \int_0^y\sqrt{1-V'(t)^2}\,dt,\ f(q_*)+U(x)+V(y))
$$
is an embedded isometric Euclidean disk with a genuine central flat disk of radius $\min(A,B)$. The orientation-preserving diagonal horizontal projection proves embedding. The actual outward radial height derivative is $-(\cot q)f'(q)/b$ on the $x$ arc and $(\tan q)f'(q)/b$ on the $y$ arc, with continuous endpoint values. The two-sided traces are obtained by reflection. This is a one-function physical boundary map. In the nonempty curved interiors of the arcs the nonzero angular curvature and the zero Gauss equation determine the remaining radial second derivative once the height and normal derivatives match. At isolated zero-curvature directions use continuity; on any open inactive arc the second derivative still has to match. Positivity of the collar does not by itself solve its oblique boundary problem.

More generally any $C^2$ convex height attaining zero intrinsic Gaussian curvature on a Euclidean disk attains its minimum on its rim: otherwise subtracting a sufficiently small $\epsilon|x|^2$ produces an interior minimum with $\nabla^2 z\ge2\epsilon I$. For an off-axis global minimum of a twofold mirror-symmetric height, its four reflections bound a rectangle on which the height must be constant. Fourfold symmetry alone ensures a central planar disk of radius $b/\sqrt2$. At each such minimum that is a vertex of a two-dimensional flat face, the full two-jet of the height agrees with the plane by $C^2$ continuity. A generic nondegenerate angular minimum is therefore not a $C^2$ flat-core construction.

## Complete independent reproduction of the four physical boundary words

The four sources in the following table are in `computations/south_6b811939/` at fixed commit `9d6392bec87735237c8c72f2d1642ba21c6639ed`. None is a saved Newton state or a generated observation.

| File | UTF-8 bytes | SHA-256 |
|---|---:|---|
| `four_real_ports.js` | 2056 | `18cd8293933f8464ce8ef338eb4e9256907671d21d81a1f853564ec0e1fcdedd` |
| `r1390_actual_port.js` | 3476 | `f51ebfc265610f3f2ccdbc7b98141aa7d3bc389dcd5a8bc413fe9eb61fbda8ca` |
| `signed_flat_core_budget.js` | 1856 | `d1579114f29a1936cdfe2f2e4b754093aeaf91ecf70084e93abcac9e59247611` |
| `free_flat_core.js` | 3211 | `2acfa6d970ec921391e1c75a14d9a1b2ab44af78f52ee258fbf08d9535c86648` |

The same pinned folder contains the independent positive-metric builder, cap solver/auditor and scalar pole solver:

| File | UTF-8 bytes | SHA-256 |
|---|---:|---|
| `south_two_peak.js` | 5387 | `572e7d6646dc94a58b7ada071bfffe76138aef7634c7aa46c3616894951f7573` |
| `south_cap_probe.js` | 5587 | `bbb047424d6ae65400402addfc06bce5d93fcbbc3aeeb672a27d8e814efa68e2` |
| `south_cap_dense.js` | 3307 | `de1fc077d5220f9dabd0f755eb9a08563db63a0cf031f4afb17bb0976a5b230a` |
| `south_pole_port.js` | 1040 | `a1a5426ef5ef5ab18d47b743faeaf1a6cf8080a7f54a464313aa0c22be90b6ad` |

The sibling `reverse_6b811939/r389_inner_m_disk.js` is the complete original 7613-byte spin implementation, Git blob `cdd5f724fcc4c70c582a230671eb93135f4df83e`, SHA-256 `106ef8eaf9167d4173ec3ae31c107cdc6590d9c27ccf071db5f218411eae7842`. Its recursively imported receiver, safe Lobatto and conformal-overhang sources are already present at the same pin; their identities also appear in the [complete two-cap source manifest](../notes/2026-12-07-two-cap-full-angular-tail-and-cartesian-audit.md). No package installation is required beyond Node.js. Root executed the same sources through the available JavaScript V8 runtime during the terminal outage.

The full literals are in `four_real_ports.js`, including the three rim data, every prescribed coefficient, seven positive metric weights, all four spectral/radial orders, physical cut radius and integration counts. Ordinary charts prescribe their respective first modes
$$
n_2=-.6962148056666755,\qquad m_2=-.3125410074187707.
$$
Near-umbilic charts instead solve for that single first mode at each order so that the actual polar anisotropy is below $5\cdot10^{-13}$. All remaining prescribed higher coefficients and the entire radial metric stay fixed. The normal and mixed charts are different caps; their data are not merged into a common solution. Each starts at the literal cold source, continues through $J=7,9,11,13$ with radial orders $17,20,23,26$, and then integrates the true polar Gauss–Weingarten equations to circumference radius $.12$ with 180 radial steps.

From the topic directory, run:

```sh
node computations/south_6b811939/four_real_ports.js near n 256 > /tmp/near-n.json
node computations/south_6b811939/four_real_ports.js near m 256 > /tmp/near-m.json
node computations/south_6b811939/four_real_ports.js ordinary n 512 > /tmp/ordinary-n.json
node computations/south_6b811939/four_real_ports.js ordinary m 512 > /tmp/ordinary-m.json
node computations/south_6b811939/signed_flat_core_budget.js /tmp/near-n.json /tmp/near-m.json /tmp/ordinary-n.json /tmp/ordinary-m.json
```

These JSON files are runtime observations and must not be committed. No historical generated word is required to run these commands. In the actual cold reproduction the ordinary height arrays were bit-identical to the corresponding old recorded words. Near-umbilic complete six-jet arrays differed by at most $2.37\cdot10^{-15}$ and $3.03\cdot10^{-16}$; the height entries differed by less than $9\cdot10^{-19}$. The new words themselves were passed through the integer kernel. This comparison is not an assertion of binary identity for all floating-point solver paths.

| Actual cold word | Full-circle points | Signed first-sector minimum | Signed first-sector maximum |
|---|---:|---:|---:|
| near, normal chart | 256 | $-5.977298512486323\cdot10^{-8}$ | $5.976541983879202\cdot10^{-8}$ |
| near, mixed chart | 256 | $-2.769576540329055\cdot10^{-8}$ | $2.769605869125391\cdot10^{-8}$ |
| ordinary, normal chart | 512 | $-.0006349793640030863$ | $1.734723475976807\cdot10^{-18}$ |
| ordinary, mixed chart | 512 | $-.00019901015044828784$ | $0$ |

All four actual calls returned the strict checks: sampled outer upper bound $10^{-7}$, interpolation allowance $2.9\cdot10^{-5}$, per-mark tolerance $8\cdot10^{-6}$, total outer upper bound $4.6\cdot10^{-5}$, and inner lower bound $5\cdot10^{-5}$. Every sampled binary64 height is interpreted as its exact dyadic value. The kernel checks its exponent range and converts it to an integer in units $2^{-61}$; all differences and final strict comparisons use BigInt. The interpolation estimate uses the rational upper bound $\pi<22/7$. It does not turn the approximate polar cap into a validated exact solution. The theorem instead applies to any exact candidate whose designated physical heights obey the explicit tolerance.

## Exact free-core source and its limited domain

The separate `free_flat_core.js` realizes the two-strip formula in the proof. Its independent inputs are `disk(rho, cut, controlX, controlY, quadratureOrder)`, with nonnegative Bernstein controls for each second derivative and complementary strip thresholds. A positive central flat disk and an exactly Euclidean first form follow analytically because the two strictly active strips do not intersect inside the material disk. Numerical quadrature only evaluates the displayed horizontal primitives.

For example, a returned development case with $\rho=.06$, $\mathrm{cut}=.12$ has a true central flat radius $.0072$; the finite sampled analytic Gram and Gauss checks were $4.44\cdot10^{-16}$ and $2.61\cdot10^{-18}$. These small residuals are checks of the exact formula, not a solved external joining annulus.

The published source is intended on $0\le r\le\rho$ and explicitly rejects a world request outside that disk. Its auxiliary primitive clamps the polynomial coordinate at $1$ before a constant-second-derivative extension. That extension is C² but need not be C³. It therefore cannot be used without modification as a C² height-ring reconstruction across exterior lines $r\cos q=\rho$ or $r\sin q=\rho$. Work on a different complete smooth continuation must declare that new input separately. This limitation does not affect the exact inner disk formula, the signed maximum principle, or the four-word obstruction above.

## Remaining whole-problem responsibility

This result eliminates only the stipulated positive joining annulus with that strong two-directional core and the stated physical boundary tolerance. It does not exclude weaker or one-directional cores, different complete boundary traces, or annuli with negative Gaussian curvature. It gives no lower bound on a uniform first-form defect of arbitrary approximate surfaces. A successful replacement must still return one actual C² closed body, one entire fixed metric, the required material displacement, positive image change, all-time reach and refinement to the original solver tolerance.
