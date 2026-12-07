# R1330: complete packet evaluator and an open-time Cartesian movie

**Status: complete numerical source and actual small-run observations.** This is a design computation for one common material metric. It has not produced the required uniform ppm movie.

## Exact parent and a zero-control entry

The sources [r1330_packet_movie.py](../computations/r1330_packet_movie.py), [r1330_packet_points.py](../computations/r1330_packet_points.py) and [r1330_packet_points.cpp](../computations/r1330_packet_points.cpp) evaluate the actual signed R1330 body and its material registration. They take the original body packet with SHA256
`d84ba30358da84240c11ca7b5afc31a6d7479325e881fde3dbe5f46a7e8747a1`
and the material packet
`03eed60fe7cdffa2c74337872e568d25c65c1749c585430724dadceba470c07e`.
The full parent regeneration is already recorded in R1377. Its actual public run 47752715523 supplies artifact 16030906875, ZIP SHA256
`01c470f825dd43a9bd8afaa94fc602c2ca8495553efcb56c80a16d92f15ac12a`.
The new workflow authenticates that archive and both decompressed packets. It does not require a previously optimized control array or a saved Cartesian grid.

The ABI builder authenticates the original signed-roll source and all three Cartesian/Gram support sources. It retains their analytic first and second derivative formulae and evaluates the actual roll integrals by 16-point Gauss quadrature. The fast ABI uses binary64 point arithmetic. It is a numerical evaluator, not an outward-rounded certificate. The previously completed comparison with the actual 345 by 79 parent grid had errors below 1.8e−15 in position, 1.6e−12 in first derivatives and 2.41e−9 in second derivatives; the four original profile columns differed by less than 1.8e−14.

A 259-station native seed is built from those two packets. Newton inversion then locates each new material point, including its true first and second jets. The canonical Hessian includes the full second derivative of the inverse material map. Four distinct grids are generated at run time. The first two train the design; the third chooses the initial static-step factor; the fourth is unused in either choice.

## The whole family being represented

Write $A(v),R(v)$ for the authenticated original target profile and $\Psi$ for its actual material registration. On the shoulder the base movie is the original physical movie in material coordinates $(v,p+h)$, followed by the ambient rotation about the body axis through $-h$. Here $-\pi/4\le h\le\pi/4$. This ambient motion only conditions the numerical problem and does not change the rigid-motion quotients.

The static and dynamic Cartesian corrections use all three world components. The angular factors are cardinal cubic splines, with the joint material/time reflection rules stated in the source. The time factor is a polynomial of degree two in
$
 z=\frac{2u}{1+u^2},\qquad u=4h/\pi .
$
Thus every control vector defines a function on the complete closed time interval, not a collection of unrelated phase surfaces. Angular and time samples below are only observations of that function.

At the mirror waist the axial correction is odd, with value and second derivative zero. Each transverse correction has value and first radial derivative zero; its second radial derivative is free. The endpoint control ties impose these identities for every angle and every time. At material $v=.998$ the last three radial cubic coefficients vanish, so the correction and both radial jets vanish. Extend it by zero through the original remainder and both original cap pieces, applying the same ambient rotation to the entire original closed movie. This gives the explicitly defined closed C² continuation and preserves the original waist labels and cap pieces. Their retained point identities do not supply a new diameter or a new whole-body reach estimate.

The single time-independent target has the form
$
 g=A^2 M_{11}(v,p)\,dv^2+2AR M_{12}(v,p)\,dv\,dp+
 R^2 M_{22}(v,p)\,dp^2 .
$
All three entries are design variables, with $M_{11},M_{22}$ even and $M_{12}$ odd under the material reflections. They extend by the original metric outside the support. The source prints a conservative coefficient bound for the smallest multiplier eigenvalue; its floating-point value is a diagnostic. A selected candidate still needs a rigorous positive-definiteness bound. Optimizing this metric is not refinement of an already frozen metric.

## Actual optimization and what its constraints mean

The static stage starts with zero Cartesian and metric coefficients. It uses all Cartesian second jets and two material grids, then tests the factors 1, .75, .5, .25 and 0 on the two training grids and the third grid. The dynamic stage likewise starts at zero, trains nine exactly aligned phases on both training grids, and retains one common target throughout time.

The linear programs constrain the true linearized relative Gram eigenvalues, both principal curvatures and the radius. The curvature derivative includes the variation of the normal and of the inverse first form. Cut exchange adds newly offending points, and line search evaluates the nonlinear world. None of these finite rows proves a global normal tube or an interval-wide Gram bound. The final diagnostic uses 49 phases on each of four grids. A different stationary factor, target, world vector or time space defines a different candidate; its geometry must be paid again.

The normal command is:

```bash
python computations/r1330_packet_points.py computations POINT_BUILD --fast
python computations/r1330_packet_movie.py BODY_PACKET MATERIAL_PACKET \
  POINT_BUILD/points_fast.so RUNTIME_WORK \
  --static-steps 9 --movie-steps 9 --cut 55 --time-phases 9
```

The directory-external workflow visible-larger-6b811939-r1330-packet-movie.yml performs that full computation. It uses a partial sparse checkout, an actual pull and immediate comparison of all three governing READMEs. Source/read identities, the output controls, observations and full log are runtime artifacts; generated grids and arrays are not committed.

## Completed small-run observations

The actual native run used
`--smoke --static-steps 1 --movie-steps 1 --cut 12 --time-phases 5`
and exited zero. Its four grids had 40 by 17, 57 by 33, 61 by 49 and 73 by 65 points; the largest material inversion residual was 3.15e−13. The selected static factor was 1. The table gives the subsequent 17-phase dynamic audit. The initial column already includes that chosen static correction.

| Grid | Initial peak relative Gram | Final peak relative Gram | Final sampled curvature × centered diameter |
|---|---:|---:|---:|
| Training A | .00380418740 | .00380228715 | 9.994693060 |
| Training B | .00380639303 | .00380538710 | 9.999048178 |
| Validation | .00380255609 | .00380567803 | 9.996717083 |
| Independent | .00380429878 | .00380738149 | 9.998064547 |

The independent error increased. This is a successful source replay, not a successful metric improvement. The static output SHA256 was
`2de7a317ebba525d6dda2bf8832cc30a9c6a91b6c998ab5420c125a7e8ff1159`
and the dynamic output SHA256 was
`9133df4b926afe1f360a91bb20c722a22ab79e81105e9c8868a9afea30c64f60`.
No controls or diagnostic arrays are input to the new normal run.

Source SHA256 identities are respectively
`4e3b2864b229a72ef4432f6249a045bb208634ec785d354827cff559849e99ce`,
`434bca1a2baa03bdc069c6845f1f953cb2bd35a6110c7bcb2a460e8fd4a6ef90`
and
`ed252dfe4a6e5fac0172ce70ba76b12863a1b2f0da70a2555d6f4f8a82e68fe9`.
The normal public run from these complete sources has now returned; its actual outcome is recorded below. The remaining obligations are one candidate's uniform Gram error, fixed-entire-metric refinement, full geometry and same-material mesh delivery.

## Completed public run: four grids and 49 phases

The normal zero-control run [47759903911](https://github.com/Rogerhu12/math-research-public/actions/runs/47759903911), job 146431714119, completed on 2026-12-07 at 06:01 UTC. All scientific output was read. The actual partial checkout and pull read source commit `91177d771115d2efeeeb06fa272e1daf9e49827f`; the immediate root/topic/definition README difference was empty. The parent archive and both complete packets were authenticated, and the actual ABI compiled successfully.

The four grids were 124 by 49, 195 by 97, 251 by 145 and 297 by 193. The largest material inversion residual was 4.779e−13. Nine static iterations selected factor .75 using the prescribed three grids. At that stage the unused-grid peak was .0037892307417965935 and its sampled curvature–diameter product was 9.999071971246657.

Nine dynamic iterations then used the specified nine training phases; two selected a zero step. The independent final 49-phase audit returned:

| Grid | Peak before dynamic correction | Final peak | Final sampled C D |
|---|---:|---:|---:|
| Training A | .003765961727336365 | .003765026753071708 | 9.998267315709702 |
| Training B | .003768749796830946 | .0037659766378254243 | 9.998446399201280 |
| Validation | .003790222401716476 | .0038167806402761065 | 9.998537426778654 |
| Independent | .0037892307417968876 | .0038212456086239165 | 9.999737926649704 |

The final independent samples had $C=3.8920589022097527$ and centered $D=2.569266852814653$. The printed global multiplier coefficient diagnostic was .9997071436792737. These finite numerical values do not certify a new whole-body tube. The dynamic training improvement failed to carry to the independent grids, so this returned candidate is not a successful common-metric improvement.

The uploaded runtime artifact is 16033856878, named `r1330-packet-material-movie`, size 12050 bytes. Its uploader and metadata both report ZIP SHA256 `029e881ff25e407e7b3b59acf7238995eef606ee377aa20048c8da21160782d0`. It contains both complete control arrays, observations, the full numerical log and source/read identities. This receipt reads the completed log and archive metadata; it does not claim an independent local ZIP download during the host outage. The source, parameters and failed outcome are retained while the next design changes the high angular world/chart space.
