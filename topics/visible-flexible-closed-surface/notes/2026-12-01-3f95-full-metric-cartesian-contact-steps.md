# Full-metric position updates with moving curvature contacts

The 1962 field has a true normalized Gram error greater than 0.07079120474 at chart 5, t=0.41284403669724773 and angle 2π·4320/16384. The new Cartesian group acts on the full half meridian. Its 437 real coefficients span twenty radial intervals and angular modes through seven. It adds to 1962 and leaves both the R395 reference metric and the 2352 material chart fixed. The final coefficient digest is 187bcfde4b7a91a702799ee78d67cf340c14ef938fb39ec61e1023f096eea8d8.

Whitening by the full material reference at each actual position gives three residuals, the two diagonal Gram entries minus one and the mixed entry multiplied by √2. The sparse analytic Jacobian contains the physical first derivatives of every active column. We solve its weighted regularized normal equations by conjugate gradients, with a diagonal preconditioner. The spatial weight increases with the eighth power of the normalized pointwise spectral defect.

The first unconstrained trial factor 0.2 reduced the training metric from 0.0709298 to about 0.0600. It gave a positive upper principal curvature on the flat shoulder of about 0.0953. For each trial, the new method collects the two signed Gram eigenvalue directions, the curvature extremes, the upper shoulder curvature, and the diameter supports at the actual position. It transports their affine contact constraints to the original coefficient coordinates. A cyclic dual projection in the radial Sobolev metric retains the accumulated constraints. The original nonlinear positions are then recomputed for every proposed line factor. The first accepted full trial had metric 0.0609141 and upper shoulder curvature below −0.00464.

Three steps on each of three different training meshes finished at normalized Gram peaks 0.0508072, 0.0435543 and 0.0375916, respectively. The final training maximum absolute principal curvature was 2.600999511 and the sampled diameter was 3.71695330. The next two independent grids gave Gram peaks 0.03758273 and 0.03759150. The first independent mesh detected curvature 2.61047715, above the former radius-0.3833 curvature limit. The complete radius and metric require their own interval covers.

The physical field, all nine accepted records and both parent identities can be reproduced from the recorded controls. From the topic scripts directory, run

```sh
node 3f95_short_waist_d2_complete_metric_contact_steps.cjs "$fields" "$base54a7" "$parent1962" "$work/187b.json"
```

## Continuous fixed-metric comparison

The whole-angle, whole-meridian calculation for 187b gives the outward decimal upper bound **0.04750000000000001**, strictly below the parent point bound **0.07079120474544460**. Starting with all 392 original radial intervals, including the altered outer 216, the three resolutions accept 267, 64 and 372 terminal leaves. Four leaves require the stationary-marker allowance. At every level the paid numerator and the unfinished cells sum to the full width; the last numerator is 15576890575604482885591488987660288 in units of 2⁻¹¹² with no unfinished cells. Body rotation and the actual endpoint-marker estimate apply at all phases.

An independent complete-position bound gives the three chart radii at most 1.572969528870840, 1.652328839981140 and 1.861036919228766. All 216 altered outer spans occur in that third chart. Twice the maximum plus the two stationary-marker allowances bounds the actual diameter by **3.722074638457533**. The material lower bound exceeds 0.19300000000663. Transversality exceeds 0.12019283025 and the chord between marks 2 and 3 changes by more than 0.03368766824. On a third independent numerical grid the Gram peak was 0.037586492 and the maximal absolute principal curvature was 2.61025185. The complete radius-0.375 tube with reference-circle radius 0.85 is being verified independently. Endpoint image incongruence uses transversality and global embeddedness.

Run the additional consumer on all three physical archives.

```sh
node 3f95_short_waist_d2_full_contact_certificate.cjs gram "$fields" "$base54a7" "$parent1962" "$work/187b.json" "$work/187b-gram.json"
node 3f95_short_waist_d2_full_contact_certificate.cjs size "$fields" "$base54a7" "$parent1962" "$work/187b.json" "$work/187b-size.json"
node 3f95_short_waist_d2_full_contact_certificate.cjs tube "$fields" "$base54a7" "$parent1962" "$work/187b.json" "$work/187b-tube.json"
```
