# Whole material two-cap border on the final scalar

The fixed degree-96 balanced scalar and clock are respectively 27cddcefea556a55e1bcf9e783451c9a99afe3d181197cb884302601aa95e203 and 86e3bde8b157aaa1be27f021e18d3a25f28f727af06b24e7333bfbc6b779b8b8. The actual endpoint mean difference is positive and less than $4.418090\,10^{-16}$. The first Möbius coefficient of the true balanced field at the fixed material anchor $5.244888502563817$ differs from $0.11684735196900431$ by a positive amount below $8.746879\,10^{-17}$. The anchor is evaluated from the complete integrated and balanced time polynomial. These are bounds on both true gauge residuals at this reference. The directed endpoint and anchor intervals are in the [whole receipt](2026-12-06-e68bc6c3-R487-low-schur-complete-material-receipt.json).

## Border with all meridional modes and both polar graphs

Retain $\cos(3j\theta)$ for $0\le j\le m$, where $m=3$ or $7$, in the physical angle. Integrate $d\tau\,d\theta/(2\pi)$ and use the physical $H^1$ metric. Use the symmetric type-fixed R476 volume field, its true projected two polar Dirichlet graphs and the two actual gauge functionals. Store the weak parameters $\delta\eta,\delta\kappa$ for the physical amplitude and fixed-profile KW border. In the reported dilation the corresponding columns are scaled by $1/16$ and $1$, both gauges by $1$. The compact physical metric column was evaluated separately for a later phase constraint. No high angular elimination or optical-phase row is included in this estimate.

The 19,601 physical elements cover the two cuts and the anchor as nodes; 26,850 common cells include the balanced scalar subdivisions and the requested positive turning layers. Zero-nodal functions are eliminated by the R496 coercivity argument, so the origin of the meridional Schur complement is the whole radial variational space. The nodal form and source rows were priced with the [physical coefficients and frozen weight](2026-12-06-e68bc6c3-R487-low-schur-true-angular-weak-rows.mjs), [signed arrow assembly](2026-12-06-e68bc6c3-R487-low-schur-material-arrow-assembly.mjs), [two-polar bordered inertia](2026-12-06-e68bc6c3-R487-low-schur-material-arrow-inertia.mjs) and [complete execution source](2026-12-06-e68bc6c3-R487-low-schur-complete-material-ci.mjs).

| Physical field | Nodal scalar dimension | $\|\partial_\eta\|_{(H^1)^*}$ | $\|\partial_\kappa\|_{(H^1)^*}$ | $\|\partial_\lambda\|_{(H^1)^*}$ |
|---|---:|---:|---:|---:|
| $m=3$ | 78,408 | $<2.423156$ | $<.386774$ | $<1.480493$ |
| $m=7$ | 156,816 | $<2.428487$ | $<.386784$ | $<1.481231$ |

These are bounds on the **true reduced nodal source** in its actual material mass metric, before the parameter rescaling in the dilation. The signed nodal source uses both derivative and value tests. Its interval remainder is controlled by a direct dual error plus its true zero-nodal elimination contribution. At the northern mouth the physical amplitude additionally pays the existing true metric-to-cap cost $0.000011165$. The frozen KW row uses the prescribed finite FE harmonic weight with its positive $C^9$ convolution. Its analytic coefficient bound on the required strip was $42.216971$.

For each $m$, let $B$ be the square reduced bordered matrix in the direct sum of nodal $H^1$ and the two Euclidean scalar norms. Every singular value of $B$ occurs, with both signs, in $\mathscr D=\left(\begin{smallmatrix}0&B^*\\ B&0\end{smallmatrix}\right)$, counting multiplicities including zeros. The constant orthogonal sum/difference rotation diagonalizes the two scalar-field blocks in the dilation as the signed symmetric nodal forms. Lower bound the positive block by the verified lower element envelope and the negative block by minus the upper one. The two source-error arrows use $2|\langle h,\delta b\rangle p|\le y\|h\|^2+\|\delta b\|^2p^2/y$, distributed over the two copies and the two parameter rows as in the inertia source. The true unscaled positive cap graphs are included by a full $H^{1/2}\to H^{-1/2}$ allowance separately at each cut, with nominal coefficients $.225620999$ and $.143429934$. Their rounding is included. The scalar field's symmetric type-fixed matrix is the one under test; the fixed extra allowance in the dilation is $2\,10^{-8}$ on the field. R501 can use exactly this Gauss field at its base. It has only the separately bounded, much smaller true frozen-KW derivative.

For a shift $a$ and Young price $y$, the computed Hermitian lower comparison is bounded above by $\mathscr D-aI$. Its numerical congruence has physical normalized operator residual at most $r$ after including interval entry and arithmetic errors, so $\mathscr D-(a-r)I$ has at most the number of negative pivots of the certified congruence. The ideal half-dimension is $n+2$. Therefore an excess $k\ge0$ bounds by $k$ the number of singular values strictly below $a-r$. Taking $a=.003$, $y=.0015$ gave

| $m$ | Negative pivots | Excess | $r$ upper | Lower bound for the third smallest singular value |
|---|---:|---:|---:|---:|
| 3 | 78,412 | 2 | $.000040745$ | $.00295925$ |
| 7 | 156,820 | 2 | $.001326147$ | $.00167385$ |

The other three shifts $.0005,.00008,.000012$ also gave excess two in each case. The comparisons do **not** certify a positive smallest or second-smallest singular value. They bound the dimension of the unresolved space of the fully reduced, finite-angular bordered system. The inertia counts alone do not identify the two singular vectors as the center, amplitude, KW or any other physical combination. They provide no invertibility assertion after adding omitted angular modes. The true omitted meridional field is accounted for in these Schur operators; a bound on its reconstruction is a separate norm factor when applying an augmented inverse on the full volume.

## Actual ten closed positive turning layers

For each range in the first column, measure the distance in true material time from its corresponding zero towards the positive side. The directed root brackets were expanded outwards including each shared layer endpoint. All values apply to every physical angle and every point in the indicated closed range. The columns report $\inf(-B_{\theta\theta})$, $\sup|B_{s\theta}/B_{\theta\theta}|$ and $\sup B_{ss}/B_{\theta\theta}$ in that order.

| Distance | South lower | South mixed | South quotient | North lower | North mixed | North quotient |
|---|---:|---:|---:|---:|---:|---:|
| $[0,.001]$ | $.551730$ | $.455507$ | $.219371$ | $.495769$ | $.244285$ | $.061772$ |
| $[.001,.0025]$ | $.552215$ | $.455407$ | $.250347$ | $.497264$ | $.243726$ | $.085715$ |
| $[.0025,.005]$ | $.553281$ | $.455287$ | $.308222$ | $.495585$ | $.244188$ | $.093652$ |
| $[.005,.010]$ | $.557881$ | $.453430$ | $.343645$ | $.495958$ | $.243953$ | $.109845$ |
| $[.010,.015]$ | $.561477$ | $.452454$ | $.265992$ | $.496993$ | $.243296$ | $.111501$ |

The source receipt also gives the lower quotient, exact Q128 endpoints, angular-cell counts and both material metric parameters. No transfer was made from the earlier 848-node problem. The [native synchronization receipt](2026-12-06-e68bc6c3-R487-low-schur-complete-material-sync.json) records the four actual main pulls and the unchanged repository and topic rules.

## Signed Newton response on the complement of the two possible small directions

Use run 47682212711's signed time primitives including both true polar sources, with the frozen auxiliary variable initially zero. At this base R501's fixed multiplier does not change the forcing. Taking the Euclidean sum of the orthogonal angular row bounds through $j=m$ gives $6.486797\,10^{-11},6.661698\,10^{-11}$ for $m=3,7$. Add the full meridional zero-nodal force feedback $4.539\,10^{-12},8.243\,10^{-12}$ in the field dual, then the actual center and amplitude residuals in the Euclidean product. The resulting right-hand side norms on the true reduced material problems are below $6.940697\,10^{-11},7.485998\,10^{-11}$.

Let $P$ project onto two lowest **left** singular directions of the exact reduced material border and $Q$ onto the corresponding right directions, with compatible frames at a tie. The unique solution $x\perp\mathrm{ran}(Q)$ of $Bx=(I-P)f$ has physical nodal $H^1$-plus-parameter norm below **$2.345425\,10^{-8}$ for $m=3$ and $4.472323\,10^{-8}$ for $m=7$** by the third singular values above. Their two remaining projected forcing components and the nonlinear and high-angular corrections still require control. [True signed field and polar receipt](2026-12-07-e68bc6c3-R487-continuous-green-and-signed-forcing-receipt.json) · [Exact radial force elimination](2026-12-06-e68bc6c3-R487-low-schur-actual-head-forcing.md) · [Directed evaluation](2026-12-06-e68bc6c3-R487-low-schur-projected-newton-source.mjs) · [Receipt](2026-12-06-e68bc6c3-R487-low-schur-projected-newton-source-receipt.json)
