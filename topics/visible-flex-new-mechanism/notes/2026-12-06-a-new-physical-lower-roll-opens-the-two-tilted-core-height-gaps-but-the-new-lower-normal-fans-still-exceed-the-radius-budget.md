# A changed physical lower roll opens two tilted core gaps, while their true lower fans fail the curvature budget

Run 47653987656 / job 146096103823 constructs two genuinely changed initial bodies with pole tilt \(\alpha=\pm .08\). Both now have a positive sampled core height gap, after changing the physical lower reflected quarter and the inward parallel radius. Both fail the local curvature requirement on their newly constructed lower circular normal fan. This is a finite witnessed failure of these two inputs; no whole rolling-ball certificate or common metric is claimed.

## Input change and actual geometry

The previous twelve tilted-core inputs used \(r_s=.47005,\ R=.47\) and failed their outer height gap below the radial raise. The new literal inputs use \(r_s=.4652,\ R=.4655\), target reach \(r=.4651\), with \(q=.8352,\ H=2.0048,\ a=.9416\). The floor raise remains \((.55,.50,.16)\). Its reflected quarter is recomputed with the new roll; its geometry is not copied from the earlier reference.

[Scientific source](../scripts/r940_change_the_actual_lower_roll_and_core_offset_before_reading_two_complete_tilted_initial_bodies.py), commit dc04677057699c01ca044fa8e0c2c66aeae851f5, blob 9345b0555c08f95516c4e5f4e266d1a9b6acfe4b, SHA256 9f8e216d9363403b73d9b29e1b343c3c3d228611e960fb1b4d06f2515f23370d.
[Literal configuration](../computations/20261206-two-true-tilted-bodies-with-a-smaller-lower-roll-and-core-offset.json), commit a036465e, blob ab386b20ae9cb23e29143157b417d53af72cd897.
The one-time trigger is 37445a29675eb379de6738aa3ad083f543481f6f.

Each input includes 36,188 actual samples across the upper normal fan, true wall, lower normal fan, radial floor and rebuilt reflected quarter, with six physical position derivatives. The new quarter has cut .7092175065681623, end .7308344512249859, complete span .7524513958818095, and inward-core starting radius .011849999462606009. The code's output key "unchanged_quarter_image" is inherited nomenclature: in this run its actual stored field is the freshly recomputed new-roll image.

## Returned measurements

| Actual tilt | Outer and full sampled core height gap | New lower-fan maximum positive curvature | Material fan witness \((v,u)\) |
|---:|---:|---:|---:|
| \(-.08\) | .0122401272571 | 2.34416740897 | (.8, 1.86556637614) |
| \(+.08\) | .0124344432872 | 2.35960416489 | (.766666666667, 4.40967821832) |

Both exceed \(1/.4651<2.151\). The same witnesses have actual core-edge radial distances .557206055925 and .570261824335. Thus they lie beyond the .55 raise onset, but the original ramp has not yet added enough slope to remove the positive circular-fan curvature there.

The upper fan's maximum absolute curvature is \(1/.4655=2.14822771214\). The actual wall peaks at 2.09102837866 and 2.08813276347. The radial floor and rebuilt quarter stay at or below 2.14961306966 on these grids. The smallest planar interpolation Jacobian is .011849999462606. The true upper-core Cartesian inverse residual is below \(2.644\times10^{-13}\); position and angular seam-jet error is below \(1.422\times10^{-13}\), and the actual parallel-curvature identity error below \(2.80\times10^{-12}\). These checks rule out substituting the old reflected quarter or an unrounded surrogate for the observed failure.

The circle fans still require a separate transverse \(C^2\) sewing construction. That is immaterial to the present local curvature failure. Since the working geometry already fails, the driver performs neither the later full signed-ball tests nor its held-out geometry grid for these two inputs.

## Evidence and scope

Scientific runtime is 1.702592517 seconds. The complete returned geometry, six jets, new quarter, inverse and seam diagnostics are saved in Actions artifact 15989442814, 17,871,808 bytes, SHA256 65fd30e80348452f4a10b28fcb0efc69f4a2f543e44af8fdd663a005daaced16. The run restores only the literal smaller-body configuration and creates the two new physical inputs once. It does not replay the failed twelve tilted cases or fit another common-metric PDE.

Moving the radial raise onset would be a further changed input, not a result of this run. No such modification is asserted to pass here. The old terminal hard pose also retains its separate material-distance restrictions. The continuing complete-core construction now uses the new non-Enneper radial metric disks with positive-curvature exit circles, whose hard-geometry windows are being verified separately.
