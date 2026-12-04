# Smooth meridians close at the rotated hard ports and their first full annuli have large curvature between the mirrors

Run 47391902173, job 145247191206, completed the first actual three-dimensional annuli after rotating the complete $S=.94,h=.47$ polar disk by a world quarter-turn relative to the fixed larger shoulder. The cap's material angle is shifted along with its orientation, so both actual axes and all original cap data have the new spatial registration. The same six previously returned piecewise circular mirror pairs supplied only their turning extrema and seed lengths. Each new pair has continuous signed curvature, the true receiving curvature of the finite rim function, both positions and tangents, and one common physical length. All six pairs have a positive height speed on the measured mesh. The new complete surfaces retain these two axes and use both actual hard two-jets over the whole circle.

For each permitted turn between two headings, smooth cubic ramps take the original endpoint curvature to the chosen turning rate and back, with a central constant-curvature arc absorbing the remaining heading change. The absolute meridian curvature is bounded by $1/.345$ from this definition and the hard endpoint rates. Straight dwells have nonnegative length. Their contributions to total length and every position are linear at fixed headings, so each fit can enforce the true length and displacement while measuring all intermediate shell and centered support conditions. Heights and meridian gradients were reconstructed from the single arclength integral of the heading. Two Gauss orders enter proposal and reread. Maximum observed errors in the endpoint positions, tangent and acceleration were below $9\,10^{-16}$ on the selected finite data.

| Cut | Pole height | Shared physical length | Largest world norm, axes 0 / 1 | Smallest centered support, axes 0 / 1 | LP attempts, axes 0 / 1 |
|---:|---:|---:|---|---|---|
|0.35|1.43|1.99822635|1.755494 / 1.625929|1.166472 / -0.181631|120 / 120|
|0.46|1.45|1.84517648|1.657872 / 1.610785|0.421164 / -0.115030|96 / 120|
|0.56|1.465|1.64320695|1.657941 / 1.550259|0.679386 / -0.136448|96 / 120|
|0.62|1.5|1.60419446|1.657941 / 1.584696|0.702303 / -0.136448|72 / 160|
|0.69|1.45|1.57398654|1.657941 / 1.549171|0.542248 / -0.357051|72 / 160|
|0.72|1.5|1.63443180|1.657872 / 1.602401|0.435980 / -0.203483|72 / 160|

The second meridian has negative centered support in all these configurations. This invalidates the common-origin support criterion on these particular curves. A negative centered support at a point by itself does not imply a self-intersection or a normal-ball contact.

## Complete physical annuli

The physical radial coordinate interpolates the two actual normalized meridian height profiles at each longitude. The horizontal radius remains positive by interpolating its logarithm, or the logarithm of an elliptical profile. The full left and right angular traces and their two physical radial derivatives are then restored. At fixed world longitude, with normalized coordinate $x$, the terminal radial material rates are $a=L z_s/z_x$ and $d=(L^2z_{ss}-z_{xx}a^2)/z_x$. A positive cubic density integrates these data across the annulus. The world angular coordinate interpolates both real hard material phases with their first and second radial derivatives. The reference $p$ for each pair is the exponential of the quintic interpolating the actual two hard log-radius jets on its selected common arc length.

| Pair index | Physical interpolation | Largest sampled curvature | Relative Gram error | Smallest $X\cdot N$ | Largest $|X|$ |
|---:|---:|---:|---:|---:|---:|
|1|0|64.56527|2.770830|-0.115030|1.657840|
|1|1|198.17226|2.770830|-0.154427|1.657840|
|1|2|133.59015|2.770830|-0.119171|1.660253|
|4|0|100.06587|1.918562|-0.357051|1.657911|
|4|1|331.69605|1.918562|-0.359496|1.657911|
|4|2|171.11734|1.918562|-0.357051|1.660286|

Pair 1 uses $\alpha=.46,H=1.45$ and pair 4 uses $\alpha=.69,H=1.45$. The retained pair 1, design 0 graph has independent curvature peaks of $64.87944$ and $64.51641$ at normalized radius $.30640601$ and distinct longitudes. Both material reads give a peak Gram error above $2.7708$. The final eigenvalues range from $.01781497$ to $3.77086858$. On the two independent layouts the inner ball penetrations are $.298481$ and $.298565$ and the outer values are $.035164$ and $.035483$. The centered support reaches $-.11503043$. Both actual coordinate Jacobians remain positive at the tested points, with final material Jacobian above $.3902$. The six edge discrepancies against the original shoulder data, independent shoulder reference and cap respectively have maxima $7.831\,10^{-8}$, $8.000\,10^{-6}$ and $2.368\,10^{-10}$. The endpoint agreements and the bound on meridian curvature have a different scope from the two full-angle failures.

The full physical and material six derivatives and both actual curve definitions are stored in 
`complete-quarter-rotated-nonround-annulus-0.npz` (6228597 bytes, SHA-256 `bc98bb13891f1627dd93ac702cbd7fdcd4492e47410a2852faf82ab756d16a36`) and
`complete-quarter-rotated-nonround-annulus-1.npz` (19163993 bytes, SHA-256 `65bc53c0abe3cabfb6526a31c0d16fc322128bb872169bae0d9012d31b892a24`). All twelve actual mirror files, with rolling curvature data for every segment, are in the same archive.

Trigger `66145288309a224131586851663c4c360c59bd57`, entry `0e0f44eb6177763d29e0fd8aa7266fa502cb7ad8`, physical curve operator `68d9528eeb34da4cee49b0f231dcf6649f4a1605`, full annular operator `238960406998608f971d8da027789bb377eea372`, configuration `e62847d58ce5104d58eba707639ebec3f350f69f`, workflow `23a7fae119bfda3483956ef74decfdb9aa698237`. The 61209-byte summary has SHA-256 `120cd8f36b79344963bbdee2b3e18ea684d05240a2c789dee91d86f7935cc476`. Source and configuration SHA-256 are respectively `4e508588bccd3fe2ff98b0a68513f3696abdd22932120f8d4e9da812d6809e0f` and `1e4e663448490bab1093c4df02225f3aacfcec105f5741278076bd6b9a427d7d`. Archive 15871955514 has 25578598 bytes and SHA-256 `7895ab7c8d4bf56e5914a23a5074b5afc444cb33680d93444988e8a04bda923a`. Science took 26091174373 ns; outer elapsed time was 26621022299 ns. The full upward-graph obstruction for the original cap alignment and the independent spherical extension result for the hard data have been retained separately.
