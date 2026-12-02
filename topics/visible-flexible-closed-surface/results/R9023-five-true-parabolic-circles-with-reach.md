# R9023 — Exact matching across five actual parabolic parallels of the fixed metric

Let $X$ be the physical eight-step, four-end-controls-fixed field with coefficient digest `ea21a270f37a5c05c6343bf63e2e8f8baeee1479894317f779d7ea3eb5ed4762`. Use the original R9009 metric, meridian integral and angular chart. There are five uniquely determined transition latitudes $\xi_j$, one in each interval below. There is a closed $C^2$ modification of this *physical* field that agrees with it to first order on the five circles and outside five arbitrarily small annuli, and satisfies identically in longitude

$$K_Y(\xi_j,u)=K_g(\xi_j)=0,\qquad \partial_y K_Y(\xi_j,u)=K'_g(\xi_j).$$

The actual Gaussian curvature therefore has the correct strict sign on both sides of each circle, uniformly in longitude in some neighborhood. The Gram tensor at the circles is unchanged. The change in the full fixed-reference Gram tensor can be arbitrarily small uniformly on the whole surface. This local conclusion leaves the global fixed-reference error of the eight-step physical field to be addressed. The precise transfer of any strict reach margin is given below.

## Directed location and noncharacteristicity

The intervals centered near $.5001$ and $.7831$ have half-width $1/50000$. The other intervals have half-width $1/10000$. The five belts are disjoint. These are the five sign changes detected in the previous global screen; the statement does not exclude additional roots outside the belts. All decimal entries in this table are rounded outwards. $C$ denotes $II_{uu}$ of the eight-step physical field, $A=II_{yy}$, $B=II_{yu}$. The final column bounds the signed nonzero principal curvature after replacing $A$ by $B^2/C$ and leaving the other entries of both forms unchanged. Quantities from $C$ onward cover the entire radial interval and every physical longitude.

| Center | $K_g$ at left endpoint | $K_g$ at right endpoint | $K'_g$ throughout | $C$ throughout | Normal change $B^2/C-A$ | Nonzero principal curvature |
|---|---|---|---|---|---|---|
| .06041659577 | [−.022445,−.004770] | [.004787,.022485] | [134.71,137.63] | [.170064,.170344] | [−.008348,.004761] | [5.8682,5.8813] |
| .19662580091 | [.036444,.042043] | [−.042091,−.036543] | [−408.31,−377.29] | [.166061,.166628] | [−.015565,.013030] | [5.9527,5.9812] |
| .50006154983 | [−.001235,−.001072] | [.001072,.001235] | [57.064,58.259] | [−.006078,−.0002409] | [4.317,5.323] | [−.4850,−.001879] |
| .78312466065 | [.001011,.008264] | [−.008228,−.001039] | [−272.56,−191.09] | [−.72184,−.16257] | [−.05579,1.02064] | [−3.079,−.5911] |
| .96802310697 | [−.004490,−.004481] | [.004456,.004465] | [42.828,46.628] | [−.939011,−.277247] | [−.021752,.029084] | [−3.7235,−1.1117] |

The relocated true zeros are not defined as the floating-point centers. The endpoint signs and the uniform derivative intervals give existence and uniqueness of each $\xi_j$. In the two original central belts neither the inner-window modifier nor the outer third-jet or projection acts, so the remaining angular coefficient fields there are finite Fourier polynomials in the native rotating frame. In the inner two additional belts, the true cuff minus its round reference is bounded by $5pb$ in position, $pb$ in its first ambient derivative, and $13pb$ in its second, with $p=.17$ and $b=10^{-5}$. Subtract the old cuff Fourier terms exactly before adding this small remainder and the derivatives of the radial taper. Conversion of its first and second derivatives to rotating native components costs at most $6pb$ and $30pb$, respectively. In the outermost belt the release mask is identically one and the third-order taper is identically zero, so the full physical child includes the subtraction of $N(N\cdot B_4)$ from the four-step ancestor correction $B_4$. Include the rim normal and its first two angular derivatives, computed from the true outer cuff, in all six physical jets. At the rational interval center, rational de Boor evaluation gives derivatives of every radial spline polynomial exactly. The interval has no intervening knot. Its full Taylor enclosure gives radial derivative bounds on the closed interval. The true meridian primitive is enclosed by a proved composite Simpson error, with direct directed trigonometric bounds for its derivatives. The physical $D=|X_y\times X_u|^2$, $H_i=(X_y\times X_u)\cdot X_i$, and $C=H_{uu}/\sqrt D$ are evaluated on 2048 longitude cells throughout the full $2\pi/3$ physical symmetry sector. Full angular coverage is used for both polarizations. The rank-one replacement has trace $(G B^2/C-2FB+EC)/D$, where $E,F,G$ are the physical first-form entries.

The original fixed metric itself retains its meridional angular reflection symmetry on these belts. It is $e(y)dy^2+\rho(y)^2dU^2$ in the registered angular chart. The directed calculation encloses its averages and registered-speed primitives on 8192 angular cells of the half-sector for the two central belts, or 4096 cells for the other three belts. Write $s=|X_{0,u}|$ for the original angular speed. Obtain $s,s',s'',s'''$ from $s^2=X_{0,u}\cdot X_{0,u}$, $\rho^{(i)}=\langle s^{(i)}\rangle$, and $U_u^{(i)}$ from $\rho U_u=s$. The $y$ derivatives of $U$ are angular primitives of the corresponding derivatives of $U_u$. These primitives vanish at both symmetry meridians since half-period normalized length is constant. Use $P=X_{0,y}-(U_y/U_u)X_{0,u}$ and $e=\langle |P|^2U_u\rangle$ through two derivatives. Then $K_g=(-\rho''+e'\rho'/(2e))/(e\rho)$ and its explicit derivative give the table. Only this part uses the stronger symmetry of the original target.

## Exact modification on each ring

Put $h=y-\xi$, $n=(X_y\times X_u)/\sqrt D$ at that circle. Set $p=(B^2/C-A)n$. For the preliminary field $Y_2=X+h^2p/2$ locally, its first jet and its $yu,uu$ jets agree on the circle with $X$, while its $yy$ jet increases by $p$. Hence $K_{Y_2}=0$ there. Set

$$q=\frac{D}{C}\bigl(K'_g(\xi)-\partial_y K_{Y_2}(\xi,u)\bigr)n.$$

Adding $h^3q/6$ changes only the third radial derivative on the circle, so its curvature derivative increases by $(C/D)n\cdot q$. The first asserted identities follow. The fields are smooth on these neighborhoods, where all spline pieces are polynomials in $y$. Compactness of the longitude circle, continuity of $\partial_y K$, and the strictly signed target derivative give uniform agreement of signs on both sides. The covariant correction fields $p,q$ are defined in ambient Cartesian coordinates and obey the threefold rotational law of $X$.

## Cutoffs preserving all seam jets and any strict reach margin

Fix a small width $w>0$ so that the five annuli are disjoint, lie within the smooth shell interior and avoid all seams and marks. For $0<\delta\ll w$ take smooth cutoffs $0\le\chi,\psi\le1$, identically one near zero, supported on $(-1,1)$. Define

$$f_\delta(h)=\psi(h/w)\int_0^h(h-t)\chi(t/\delta)\,dt,\qquad b_\delta(h)=\psi(h/w)\int_0^h(h-t)t\chi(t/\delta)\,dt.$$

Add $f_\delta p+b_\delta q$ on the upper shell, with the prescribed reflected modification on its lower shell. Near zero the profiles are exactly $h^2/2,h^3/6$. On the complement of the annuli they and all derivatives vanish. The original cylindrical attachments, exact windows, transported marked chords and outer material witness retain their full jets and values. At fixed $w$, $\|f_\delta\|_{C^1}=O_w(\delta)$, $\|b_\delta\|_{C^1}=O_w(\delta^2)$, $f_\delta''=\chi(h/\delta)+O_w(\delta)$, and $b_\delta''=O_w(\delta)$. These follow by differentiating the displayed integrals; the terms involving derivatives of $\psi$ have a primitive and first derivative of the stated small orders. Since $p,q$ are fixed smooth angular fields, $Y_\delta\to X$ in $C^1$. Outside $|h|<\delta$ every change of a second derivative tends uniformly to zero. Within $|h|<\delta$ the normal second fundamental form differs by $o(1)$ from the convex interpolation, with coefficient $\chi(h/\delta)$, between the original ring form and its parabolic rank-one replacement. In an orthonormal tangent frame the shape-operator norm is convex on symmetric forms, and first forms converge uniformly. Thus the uniform limit superior of the largest absolute principal curvature is bounded by the maximum of the original global bound and $5.982$.

For completeness, let a compact embedded $C^2$ limit surface have reach at least $R$, and suppose $C^1$-convergent physical embeddings have a uniform principal-curvature bound $k<1/r$ for some $r<R$. Their reach is eventually at least $r$. For pairs of parameter points separated away from the diagonal, the tangent-ball inequality of the limit has margin at least $(1-r/R)|X(q)-X(p)|^2$. Uniform $C^1$ convergence retains this margin on that compact pair set. For parameter pairs tending to the diagonal, uniform regular charts give intrinsic distances $s\to0$ on the perturbed surfaces. Along a minimizing unit-speed geodesic, ambient acceleration has magnitude at most $k$. Consequently $|Q-P|\ge s-ks^2/2$, and the normal component of $Q-P$ at $P$ has magnitude at most $ks^2/2$. These inequalities give the radius-$r$ tangent-ball inequality for all sufficiently close pairs since $kr<1$. The embeddings themselves follow from openness of compact embeddings in $C^1$. This separately controls focal curvature and nonlocal loss of injectivity.

The separate [R9022 own-child tube verification](R9022-eight-step-child-own-complete-normal-tube.md) gives reach at least $.126$ for the actual unmarked eight-step input. Consequently its original principal curvature is bounded by $1/.126$. The table above and the two-part argument give reach at least $.1259$ for all sufficiently small modifications. The marked transfer with $r=.1259$, $a=3\times10^{-6}$, $b=.0045$ gives $1258992446011331/10005695500000000>.1258275$. The original marked diameter was strictly below $1.256518$, so the $C^1$ convergence makes the new marked diameters less than $1.257$ for small enough $\delta$. Thus the exact five-ring modifications themselves meet strict marked reach $>.1D$, the original five-percent material requirement, and the strict image-change requirement. The argument proves existence for sufficiently small dyadic $\delta$; it assigns no particular numerical cutoff scale or fixed-target decrease. Spatial regularity and the phase family are preserved by performing the rotational transport of each modified unmarked body and the same interior-supported collar marks as before.

## Replay

`interior_parabolic_rings_interval.py` recomputes the shape-form and rank-one curvature bounds. `interior_target_boxes.py` independently computes the two endpoint signs and the derivative through each full belt, importing the derivative formulas and the enclosed moment and primitive arithmetic from `target_gauss_interval.py`. Both run from the source directory, with the frozen physical inputs and their ancestry present. The additional three belts use `other_parabolic_formulas.py` (full fixed-target derivative) and `other_parabolic_physical.py` (all-longitude corrected child).

```
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python interior_parabolic_rings_interval.py
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python interior_target_boxes.py
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python other_parabolic_formulas.py
OPENBLAS_NUM_THREADS=1 OMP_NUM_THREADS=1 python other_parabolic_physical.py
```

The two additional proof sources have SHA-256 `abb838690aca30b924fa481d5961b033937ef4137c248b90d7e15ec2dc70c707` and `f51d14fe2c677e69df55a15e21876c5292ed0eb0f867a80d08242730400acb46`. The full directed outputs `remaining-true-roots.log` and `remaining-parabolic-physical.log` have digests `e705e665dab1a352b2e4bebb7cc4746f6084866bc77be6e8023716d3163dd42b` and `977166950e1e104103d8ae0fa6b6c2e407b022dcb27d307866fa5a78d8dc5597`.

## Frozen sources and actual input regeneration

All five small sources are in `../Astra-visible-flex-fdae9923-20261202/resonant-torus/`. Their exact SHA-256 identities are:

- `interior_parabolic_rings_interval.py`: `d9646810d64030f6a6ef6744605f3866fe6f789bfacba4fbcd47d89d39fb124d`.
- `interior_target_boxes.py`: `40f4908bbf821c783212ecb26b7891eb26aeede9f1b480128db096d0521c31d2`.
- `target_gauss_interval.py`: `b1458a90ba6b16ffbd2d8841cee6b1c01294b5cc29becee22b7ef8d91767df46`.
- `other_parabolic_formulas.py`: `abb838690aca30b924fa481d5961b033937ef4137c248b90d7e15ec2dc70c707`.
- `other_parabolic_physical.py`: `f51d14fe2c677e69df55a15e21876c5292ed0eb0f867a80d08242730400acb46`.

Use the scratch layout and zero-to-five-band production in [R9018](R9018-five-band-field-own-complete-normal-tube.md), then the **contacts48**, eight-step v2 replay in [the R9022 numerical record](../notes/2026-12-02-fdae-parabolic-physical-descent-and-nested-refinement.md). The scripts here expect their own source directory to contain the complete published `resonant-torus` Python sources and regenerated `parabolic-ring-fields-01.json`; its sibling `resonant-nonlinear-work` must contain the regenerated `window-fixed01-4.npz` and `window-parabolic01-8.npz`. They verify the frozen input identities before computing intervals. No arrays or generated interval logs are required in Git. Decimal table bounds above enclose the directed results; the existence proof uses the implicit true roots, never the displayed decimal centers as exact zeros.
