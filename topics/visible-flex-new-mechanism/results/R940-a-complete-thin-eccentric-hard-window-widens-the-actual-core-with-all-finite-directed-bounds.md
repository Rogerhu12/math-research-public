# A complete thin eccentric hard window has a wider true core and a finite directed certificate

The actual new stationary lower body and moving upper saddle satisfy all prescribed hard-component diameter, marked-displacement and signed rolling-ball inequalities on their complete domains. This is a certificate for the prescribed pieces and their mandatory inside balls. The free annular bridge, its \(C^2\) seams, its common metric and its complete continuous tube are still open.

## Exact physical input and certified output

The whole upper disk is \(0\le p\le .8662\), scale one, pole height \(H=2.15\), with motion \(U_{-t}P(e^{it}z)\). The unchanged original material witness radius is \(q_0=.865766\). The lower body uses the actual two-circle support at separation \(c=.05\), support radius \(\ell=1.041\), smoothing width .0002, round hole \(a=1.04\), roll radius \(r_s=.5002\), curvature ramp \(\tau=.0005\), and vertical side length \(e=.002\). The target normal radius is \(r=.4997\) and the actual core offset is \(R=.4999\). All these decimals are exact rational inputs.

| Complete quantity | Directed bound |
|---|---:|
| Initial diameter of the convex hull containing all prescribed hard pieces and their required inward \(r\)-balls | \(D\le4.992856227711459\) |
| Minimum of every one of the six signed cross-piece orders, at every phase | \(\ge .04013042199080609\) |
| All-\(O(3)\), all-translation marked distance at the original witness labels | \(\ge1.4991015335119997\) |
| Entire original \(q_0=.865766\) core rim above the true reflected floor | \(\ge .05085228113636633\) |
| Entire radius-.866166 core rim above that same true floor | \(\ge .05027872723604436\) |
| Actual round core neck radius \(p_0=a-g-R\) | \(.0394\le p_0\le .0399\) |

In particular \(D<4.993<10r=4.997\) and \(0.3D<2q_0^2=1.499101533512\). The two material witness inequalities are checked on the new lower body with the original witness labels; no larger-radius replacement of the labels enters this proof. The finite exploratory diameter \(4.98567\) is not the reported certificate.

The lower body has its own full radius-\(r_s\) normal tube by its explicit convex rolling construction. The upper disk lies in the already proved sharp radius-\(1/2\) normal strip. The six cross orders use exact elimination of the lower azimuth and the entire relative phase. The core aperture and full axial inside-ball passage follow the general geometric argument in [the aperture theorem](R940-the-connected-normal-core-forces-a-horizontal-opening-of-at-least-two-rolling-radii-between-a-closed-lower-lid-and-a-genuine-upper-lobe.md). None of these statements accounts for the still-unknown bridge.

## True floor bound and cover accounting

The [complete new input and floor proof](../notes/2026-12-06-a-thinner-eccentric-lid-widens-the-true-core-while-preserving-the-original-motion-witnesses.md) shows
\[
 r_s\sin\gamma\le w\le r_s\sin\gamma+\tau,\qquad
 d\ge r_s(1-\cos\gamma),\qquad r_s\le g\le r_s+\tau.
\]
Consequently the actual reflected core floor, including its flat continuation, obeys
\[
 f_{\rm actual}(\rho)\le
 r_s+2\tau+\sqrt{(r_s+R)^2-(a-\rho-\tau)_+^2}.
\]
The two complete rim-gap certificates subtract this upper bound from the exact saddle-core height. The actual rim radii are strictly above the neck radius, so the real floor is defined throughout these comparisons. For transfer to a nonanalytic Face, its actual position and normal errors must still be paid; the exact Enneper formula at the same outer radius is not silently identified with that Face.

The hard domain is \(p/q\in[0,1]\), \(v=\cos2u\in[-1,1]\). Starting from 128 dyadic boxes, the actual adaptive computation evaluated **316** boxes, retained **222** certified leaves, and left **zero** unresolved leaves. Their exact rational normalized area is **one**. Each core-rim cover retained **57** certified intervals and no unresolved interval, again with exact normalized length one. The resulting bounds cover the whole input, not just a grid of centers.

All interval endpoints must be finite. The monotone function \(\sqrt{\max(0,x)}\) is evaluated at its exact outward lower and upper endpoints separately, then enclosed by their union. It is not evaluated by taking a square root of a rounded max/union ball that may still contain a tiny negative endpoint. Printed bound floats are rounded one additional step in the unfavorable direction.

## Actual receipt and retained data

Successful run **47629003330**, job **146016953244**, trigger **9c58ffbed56d4e438bd1c8a1ac972c188291db20**, completed the scientific computation in **.044083144 s**. This includes a four-box diagnostic of the previous kernel; it does not repeat its search or full cover.

- Source `scripts/r940_certify_a_thinner_eccentric_lid_with_a_wider_actual_core_and_keep_the_original_motion_witnesses.py`: **eab134d8f93188b88bfc747ff91c229c1d7b4fe2**.
- Configuration `computations/20261206-a-thin-eccentric-lid-with-a-wider-real-core-and-the-original-two-motion-witnesses.json`: **811dd1b8f721e841679a9f1539d0713e8e37e786**.
- Workflow blob **bcd24ca228d9d478e0b06c7b2720871f58a9f744**.
- Artifact **15979360617**, **9,841 bytes**, SHA256 **dbde19c10221e04932ab705ea1fff09df9e9fea3f6ceaf70da98c7d596a72407**.
- Complete passed/unresolved hard-box NPZ: **aef9ed3eab0cd56e97e846735694c69fc0202794251cf96b0fff6bb6aed6f58a**, 4,704 bytes.
- Final JSON: **3c6377c4de3a39d7006948f81c59c07b2b0cc21c2ba4b6067d8b784c470fa940**.
- The two true-floor covers: **2a0b4aa5334aa44e04220b59331d11416cc71adec2b177f4908eba7f9f3f29a2** and **603497d001cbe37c59ba1d8680ad4c3173fa54435b3cb9735b78f5f081791677**.

The first run 47628358711 correctly stopped on its first nonfinite box and certified none. The next run 47628763136 stopped before any probe because equality of two identical non-dyadic Arb balls was used as an order test; its input-only artifact is 15979275134, SHA256 **af9f0bfc98149777b833e217291eb3633aff8e6cdb0e05c7b5b1b8bee4a6a992**. Exact rational input comparison fixes this without changing any geometry. Neither preliminary run contributed a passed box to this certificate.

## Correction to the preceding hard-window certificates

The older source **434d281ca1f1fb804289a35085a2b28bacae59c3** used `ppos(t).sqrt()`, then reduced diagnostic floats with Python min/max without an explicit finite check. On four actual boxes from its original 100-by-300 \(c=.11\) cover, the retained new diagnostic found:

| Original box \((i,100,j,300)\) | All old intermediate quantities finite? |
|---|---|
| \((0,100,0,300)\) | No |
| \((0,100,299,300)\) | No |
| \((99,100,0,300)\) | Yes |
| \((99,100,299,300)\) | No |

Every one of these four boxes has a finite valid bound under the corrected endpoint method. This does not repair all other old boxes. The old reported numerical diameter and cross-clearance columns therefore **do not have a valid complete directed certificate** and are withdrawn as strict numerical results. The same unguarded kernel produced the \(c=.19\) row, so that row's certificate also requires a finite whole-cover repair before use. The geometric aperture proof, axial-ball argument and marked-motion inequalities do not use these nonfinite reductions and are unaffected.

The actual four-box JSON is retained at SHA256 **5a3b12a375a9b5b982ff88226beb05671b61bdd205d5e599b85a1c70eafec6fc**. The present thin eccentric body has a separate complete finite cover and replaces those old numerical windows for ongoing construction. No claim about the old continuous geometry being impossible follows from this software defect.
