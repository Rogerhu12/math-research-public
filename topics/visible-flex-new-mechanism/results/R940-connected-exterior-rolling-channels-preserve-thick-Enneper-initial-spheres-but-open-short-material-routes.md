# Exterior rolling-ball channels and measured material paths on four new closing caps

Four complete initial bodies preserve the native Enneper donor through $q=43/40$ and reserve one, two, four or six open channels in the exterior. The channels run towards $z=-\infty$. In the finite-source evaluation all four bodies have spherical boundary. Three clear the thickness-to-diameter test. The independent path measurements find short routes through every new cap at phase $.60$.

| Exterior channels | Removed free sites | Added front sites | Finite diameter | Finite global radius | Largest sampled hard chord minus initial path | Largest sampled three-position deficiency |
|---:|---:|---:|---:|---:|---:|---:|
| 1 | 1151 | 347 | 4.282871 | .446104 | .175447 | .663089 |
| 2 | 2313 | 636 | 4.240404 | .446104 | .175242 | .654596 |
| 4 | 2888 | 728 | 4.255202 | .410608 | .367791 | .657555 |
| 6 | 4226 | 951 | 4.179271 | .444735 | .699396 | .642369 |

## Exterior geometry and actual initial shape

For a tip $c=(c_x,c_y,c_z)$ the exterior source is the whole half-line $J_c=c-\mathbb R_{\ge0}e_z$. For every candidate interior center $a$ the squared distance to this ray is $(a_x-c_x)^2+(a_y-c_y)^2+((a_z-c_z)_+)^2$. Fix the horizontal coordinates in advance. The highest allowed tip is selected by testing the complete $352$-interval, $1024$-azimuth native inward-center grid. If $d_h$ is the horizontal distance to a grid station $a$, its allowed tip height is at most $a_z-\sqrt{b^2-d_h^2}$ for $d_h<b$. Here $b$ is $2R=1$ inflated by the native covering error $2.76(q/704+q\pi/1024)$, rounding, and an additional $200/Q$, $Q=6553600$. The tip is rounded down and every resulting squared-distance predicate is checked with integers. The full half-line therefore clears *every* analytic inward center. All 22,529 registered native inward centers remain in each new body.

Old free sites within the radius-one tube of an exterior ray are removed. New inward centers on concentric spherical and cylindrical fronts around that ray clear every other exterior ray and the native outward-center continuum. The construction retains fronts inside the former source convex hull to control diameter. This changes the occupied inner source set and the actual closing surface. The Wells defining function puts every open half-radius ball about every exterior ray in the positive region. Each connected channel therefore reaches the unbounded exterior. The first ray is at $(.62,-.75)$, the second case uses it together with its central horizontal reflection, and the last two cases use four and six independently placed rays. [Channel arrays and physical source construction](../scripts/r940_cut_open_exterior_rolling_ball_channels_into_a_complete_Enneper_cap_and_measure_the_actual_new_surface_paths.py)

## Complete physical measurement

The finite Delaunay mixed-cell test prices every potential zero cell, and the alpha-complex calculation gives $(b_0,b_1,b_2)=(1,0,0)$ for every source. These are numerical finite-source measurements with explicit generic perturbations of order $10^{-7}$. Each new physical surface is independently sampled by marching cubes and projection to the new primal-dual level. Along the new surface graph every link of chord $d$ uses $2r\arcsin(d/(2r))$, for $r$ just below the measured finite radius. Registered angles include the three previously identified material marks and their reflected and rotated choices. Each positive entry in the last two columns identifies an initial route or a joint constraint that the proposed material motion fails in this numerical model. A continuous-source displacement or a verified thickness for all intermediate phases would require further estimates. The positive deficiencies already direct subsequent construction away from these four shapes. [Three-position constraint on the reference metric](R940-a-single-complementary-material-point-obstructs-the-prescribed-full-Enneper-motion-on-the-fixed-thick-source-sphere.md)

Run $47805505354$, job $146582294269$, artifact $16054195111$, $6{,}300{,}428$ bytes, SHA-256 `59e10f80e13c3c70bc04ebca3933477cb4c9601f38dc6a2caee37de2f3e0081b`. All four source arrays, complete projected meshes and full per-group measurements are retained. [Complete numerical measurements](https://github.com/Rogerhu12/math-research-public/actions/runs/47805505354)
