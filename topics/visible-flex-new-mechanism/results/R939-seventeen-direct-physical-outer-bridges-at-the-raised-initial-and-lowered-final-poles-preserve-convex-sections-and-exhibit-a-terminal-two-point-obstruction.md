# Seventeen direct physical outer bridges at the raised initial and lowered final poles preserve convex sections and exhibit a terminal two-point obstruction

**Official numerical result.** The complete annular positions of the ring-23 family were rebuilt in physical height at pole heights $1.39$ and $1.27$, with the intrinsic polar radius $1.10$, cut $.83$ and spindle parameter $.69$ through $1$. Run 47506732951, job 145632596988, completed 17 physical frames and two independent material layouts at nine of them. Its physical body time was 116.085895019 seconds. The terminal geometry fails at two distinct points of the free bridge, independently of any supplementary hard-donor samples. [Official run](https://github.com/Rogerhu12/math-research-public/actions/runs/47506732951)

## The actual measured fields

For each fixed horizontal normal direction $n$, the physical height at which the cap becomes the donor is found from the true cap normal on the centered port. A monotone map of height then transports the original outer support into the new pose. On an upper open collar the exact new upper cap supplies the support, with its derivatives in height and normal angle. At intermediate times the common map acts on the complete adjoining fields before applying the cap correction. The two reflected halves retain the waist motion. This construction permits each horizontal radius of curvature to be read directly from $h+h_{\phi\phi}$. The full normal operator uses $p=h_z$, $a=\sqrt{1+p^2}$ and $b=h_{z\phi}$,
$$
S=\frac{1}{a(h+h_{\phi\phi})}(1,-b/a)^{\mathsf T}(1,-b/a)-\frac{h_{zz}}{a^3}e_2e_2^{\mathsf T}.
$$
The normalized height–bearing Jacobian in the two material layouts is positive at every measured station. Each phase is compared to the actual induced tensor of the new initial surface on its own layout. Both true hard donors were evaluated independently at the ends, with the prescribed derivative conversion by $1.68$.

| Phase | Minimum horizontal radius | Peak absolute principal curvature | Independent annular area ratio | Independent relative metric eigenvalues |
|---:|---:|---:|---:|---:|
| 0 | 0.26055 | 3.61450 | 1.000000 | 1.00000 to 1.00000 |
| 0.125 | 0.22998 | 3.86310 | 1.004336 | 0.64165 to 1.51767 |
| 0.25 | 0.19327 | 4.26269 | 1.014739 | 0.50179 to 1.79627 |
| 0.375 | 0.27026 | 3.79225 | 0.992702 | 0.38247 to 1.96548 |
| 0.5 | 0.22530 | 4.41220 | 0.974329 | 0.31699 to 2.37500 |
| 0.625 | 0.25253 | 4.66656 | 0.984473 | 0.27725 to 2.34679 |
| 0.75 | 0.27489 | 5.96869 | 1.007007 | 0.26614 to 3.09150 |
| 0.875 | 0.30409 | 6.24507 | 0.993172 | 0.26458 to 3.22764 |
| 1 | 0.25181 | 6.54626 | 0.979557 | 0.26880 to 3.53554 |

The eight intervening physical fields were also stored. The lowest measured horizontal radius over all 17 fields was $.1933$ to four decimal places. The terminal peak was at $(z,\phi)=(.6918281,4.4942228)$. On the independent material layout the terminal peak was $6.54105$. Its material end-jet discrepancies were at most $2.0\times10^{-8}$ at the shoulder and $9\times10^{-16}$ at the cap. The endpoint size and motion budgets for the exact hard pieces are given separately. [Hard size, motion and signed normals](R939-the-translated-initial-spindle-and-the-lower-terminal-pole-meet-the-hard-size-width-material-motion-and-signed-tube-budgets.md)

## Location of the ball witnesses

At the run's test radius $.3009028200888$, the two terminal physical free-region nodes 5212 and 9656 have separation $.3523928990$ and penetrate the negative normal ball by $.1108544953$. Nodes 4863 and 1838 separately penetrate the positive normal ball by $.0212552882$. Each index is below $84\cdot144$ and belongs to an ordinary interior radial row of the free bridge. The independent material check finds a $.10924169$ negative penetration at distance $.33692227$. In particular this failure persists when both endpoints are required to lie on the constructed surface. The first and last poses pass the registered two-hard-piece length prerequisite used to select their heights. Local bending, nonlocal normal balls and simultaneous material strain remain active requirements.

The routine also reported a first-frame cloud diameter $3.0090282$ and a first-frame negative penetration $.0605974$. That cloud included a supplementary entire constant-height spindle section out to $q/h+.008$. The physical glue has an angle-dependent upper cut. These two mixed-cloud statistics are recorded as diagnostics pending restriction to the actual hard domain. The independent initial material annulus alone had maximum origin radius $1.4816470$.

The immutable archive contains 17 physical grids of height, normal angle, six support traces, position, normal and both principal curvatures, plus 18 material grids of positions and their complete two-jets and induced tensors. Artifact 15926917115 has 19228368 bytes, ZIP SHA-256 `77fb5f4f3cb7d97a9670bcdf44942b03c53274a30961bcf6d8894cf1f729bd6e` and summary SHA-256 `4ec0c68c951af8d9d1dbe59092f7925510a9fd989244d2f778f802d2d67dc04a`. These are finite readings. The sampled loss of thickness and material compatibility prevents this field from serving as a completed example. [Physical support construction](../scripts/r939_transport_the_actual_outer_height_sections_past_two_moving_spindle_rims_and_register_the_new_surface_on_its_own_initial_metric.py) [Registered material and ball reader](../scripts/r939_compare_the_registered_two_pose_family_directly_in_its_true_outer_height_sections_with_the_initial_pole_at_one_point_three_nine.py)
