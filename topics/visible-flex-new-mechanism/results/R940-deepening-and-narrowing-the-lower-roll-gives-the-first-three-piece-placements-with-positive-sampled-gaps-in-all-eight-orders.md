# A deeper lower roll admits three physical pieces on the independent grid

The two hard components are the horizontal-axis long cap centered at \((.32,0,3.04)\) and the static rolled shell with a lower off-axis support near \(P=(3.6,0,-2.6)\). Between them we place the reversed \(m=6\) minimal annulus with waist radius 3.34. On the shell the first support interpolation has width .065 and shrinks the lower opening by .37 while lowering it by \(L\). The second support interpolation has width .005 and uses \(P\). Their formulas fix the actual surfaces at every azimuth. The three pieces are still disconnected. A single complete \(C^2\) surface requires two additional joining collars.

Run **47604353583**, job **145939465948**, reused the sixteen stored physical placements from 47603150198. It formed twelve choices of the new lower shell, solved 33 new constrained rigid-placement problems and inspected a separate middle grid of 29 radial stations and 337 angles, the complete saved inner meridian, and 385 by 257 outer support parameters. It did not re-solve the shape or the two-shooting-mode equations. All relevant comparisons reduce exactly in the phase variable to projected two-dimensional distances. The spatial coverage in this run is finite.

For opening \(b=3.90\), outer cut \(q=.16\) and inner cut \(q=.01\), two actual poses have positive values in every measured order. The columns give distances from a signed center to the opposite surface minus one. The first four compare the minimal annulus to the inner handle, the rest to the static shell. Within each pair the opposite piece supplies the signed center first.

| Lowering | Inner − | Middle − | Inner + | Middle + | Outer − | Middle − | Outer + | Middle + |
|---|---:|---:|---:|---:|---:|---:|---:|---:|
| .30 | .845848 | .149327 | .0078820 | 1.368831 | .0104225 | .137928 | .0086373 | .118965 |
| .45 | .845848 | .149328 | .0078832 | 1.368831 | .0104225 | .137928 | .0086373 | .136316 |

Both finite initial hull estimates were 9.984849. The four independent hard-to-hard samples gave gaps above .17417. The terminal tip and the strict lower support already give diameter \(>10.36\), and a preserved hard pair gives marked half-chord \(>3.12405\). The other 31 placements did not pass all eight signed tests on the independent grid. A true positive result on all spatial points still requires directed coverage of the middle and both hard pieces. The successful placements depend on the altered full shell, which changes the former negative lower-ball interaction by a macroscopic amount.

The off-axis support interpolation changes especially rapidly in the physical azimuth. In the new independent directed calculation its transition has its own coordinate \(a=(h_K-P\cdot n)/.005\in[0,1]\). At a fixed meridian normal \(n=(\sin\gamma\cos\phi,\sin\gamma\sin\phi,\cos\gamma)\), let \((R,Z)\) be the centered, already deepened support. Then
\[
 \cos\phi=\frac{R\sin\gamma+(Z+2.6)\cos\gamma-1.01-.005a}{3.6\sin\gamma}.
\]
Only the part satisfying \(|\cos\phi|\le1\) belongs to the transition. The centered and lower-sphere branches use their own exact feasibility inequalities, including the axial endpoints. This removes reliance on the width of a uniform azimuthal sampling panel. The continuous certificate uses the smaller lowering .30 first, with the exact Cayley rotation of the three binary coefficients derived from its recorded matrix. The search's floating rotation matrix is the numerical source for that choice.

Source commit **79c17f5bdf9482e73c3aca473030f7ab31417436**, source blob **18b87f52d435a0d8d74b0e4d8c906b75c4879e8a**, workflow trigger **4972c1c79b4da2c2bc4cadd3c96e877ac291d4bf**. Artifact **15968569237**, 41,023,872 bytes, SHA-256 **8f60d16cde098df78529219366734835917fc952c19041524eb568672d97a030** retains all 33 full poses, their sampled position and normal fields and ordered tests. The new directed input uses source **431e71f5f3d91bed498d31de46d2e786b69097bc**, trigger **b88b76760fe6efcc2650162ecc75ccf7367d0950**. A distinct mathematical issue persists at both middle rims. The circular Gauss–Codazzi data fix every jet of an unknown smooth radial continuation; analytic collars initially reproduce the supplied minimal patch. Infinitely flat departures and \(C^2\) limiting collars remain open.

[Exact lower-shell support](R940-a-single-static-lower-support-extension-of-the-wide-shell-retains-the-whole-opening-and-forces-a-far-terminal-surface-point.md) · [Earlier sixteen placements](R940-sixteen-physical-placements-of-a-complete-minimal-return-identify-the-two-sided-clearance-needed-at-a-wider-hard-opening.md) · [Intrinsic interface recurrence](R940-one-asymptotic-direction-on-a-full-material-circle-fixes-every-radial-jet-of-an-unknown-metric-continuation.md).
