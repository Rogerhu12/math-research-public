# The whole hard rim excludes the old pole and yields a longer candidate with room on both mirror meridians

At material longitude zero the stored shoulder has horizontal radius 1.1108093794946132 and height .24823649012859833. Its distance to the old pole of height 1.235 is 1.4857993478215474. The entire meridian prescribed by the old metric has length 1.268075550279547 on rational reconstruction. The squared length ratio minus one is **greater than .37287**. Applying the radial-curve length inequality to the exact dyadic spatial point and exact rational reference gives the lower bound at finite relative metric tolerance. Both the previous free-pole development and its bounded shoulder transfer used this same invalid combination of pole and length.

A new fixed choice has pole height 1.1575000000000002 and meridian length 1.48. It passes the finite circle of two-ended turning tests and both planar mirror windows. Its positive rotational metric closes the two shoulder moments exactly in the saved finite convention. Its physical realization remains open.

## All shoulder endpoints and the two signed turns

Run 47335482004 used all 16384 already saved material endpoints. The outer tangent at each was reconstructed from the derivatives of its registered ruling map and the saved unit normal. Thirty-five independent comparisons with the implicit three-by-three jet evaluator differed by at most 3.854e-10. At the old length, the intersection of the closed height intervals defined by all direct chords is [−.36341548,.85988846] to the displayed outward precision. For the old height and registered pole direction the endpoint tangent test raises the required length to 1.52638065. The fixed hard rim and its reflection already have diameter at least 2.27641, independent of the new pole.

For each support direction the computation integrated the endpoint turning loss for curvature at most B. The maximizing time split clips (L+(a−b)/B)/2 to [0,L], where a,b are the two endpoint tangent angles to that direction. Four successive applications use the preceding length lower bound. Monotonicity of each endpoint loss in its allotted length preserves the necessary direction. The whole-sphere bound B was 10 divided by a physical diameter lower bound including the two poles and reflected rim.

The signed mirror test uses an additional hypothesis. The candidate is locally convex across the polar disk, each meridian belongs to its spatial mirror plane and the pole has the registered upward normal. For a mirror end heading θ, expressed positively downward from its outward polar tangent, a monotone turn at speed at most B must spend at least dθ/B of time per traversed angle. Remove the displacement (sin θ,1−cos θ)/B of that compulsory turn. The remaining displacement belongs to (L−θ/B) times the convex hull of the unit heading arc. The program includes complete extra turns whenever the available length permits them.

These two mirrors exclude the **old fixed length at every pole height** under the preceding hypotheses for the finite terminal data. The long mirror chord gives H<.87. On the short mirror the radial displacement is less than .39, the height exceeds .24, the heading is between 1.9 and 2 radians, and 1.4<tan(θ/2)<1.5. The circle and its reflection enforce B<4.5. As BL<2π, there is no extra winding. Projection of the remaining displacement onto its middle heading gives

$$
 L\le r+(H-z)\tan(\theta/2)+\frac{\theta-2\tan(\theta/2)}{B}.
$$

It follows that H>.24+(1.26−.39+.8/4.5)/1.5>.938. For the half-turned polar frame the outward short-meridian displacement is negative, while its monotone heading ends below π/2 with no available extra turn. Its radial displacement must be positive. This signed-curve argument concerns exact geodesic meridians and the stated convex mirror class. The elementary chord inequality above separately covers a single nonzero tolerance for the fixed pole and metric.

## A new registered length and curvature distribution

The height, length and two polar frame phases gave 7304 sampled combinations, of which 30 cleared the preliminary margins. One new small linear program selected a degree-eight nonnegative Bernstein curvature density at the prescribed length while preserving both radius moments and polar regularity. Longitude phase is zero. The source physical diameter gives a necessary curvature ceiling 4.319654427645788. The minimum remaining ordinary mirror or all-endpoint margin was .0049032520. The additional mirror test integrating the profile-dependent lower turning rate K/B had excesses −.0076641687 and −.0602664518 respectively. The rational whole-metric upper bound is K≤3.560688193706512. These numbers admit a new material input for the more restrictive spatial tests. They give no normal tube or closed isometric surface.

## Reproducibility

The exact fraction for the old pole's relative squared stretch lower bound is `657855625244977467500127115744038740756336725471975098731494614249124831434333435088394117570086144374049577/1764293128158925919732847415947815259125574131244873117074425375797612772712793698251997806232382904775737344`. The selected new metric and polar seed are `selected-meridian-length-and-pole-height-with-registered-terminal-room.npz`, 8875 bytes, SHA-256 `73019aaa1dd9595a69b71731a7353e3f19f48b01011f04eb1dda407698ab30c5`. The parent input was `f2f2ac74cbf340b28809afd9cdc5394b59cb65f95315206e73e72d6406b30078`. The source did no old full disk, curvature taper, or scalar fit.

Run 47335482004, job 145049623633, used trigger `5c067cde0415e8a89173610b19d83d2a6c81bc73`, entry `5deecd1546e804c653ac1c85af8f8b6dbf1403f0`, configuration `a74f190212a0d6b510a487da73b70d95f190a14e` and workflow `aaefe66cb09c241f6ac68812c35332901a0e15d1`. The outer 9371469900 ns includes 8578016644 ns on the contained timer. The complete summary has 281190 bytes and SHA-256 `6e088180c5d8fb132adf66dd1611c3f0e482666ba532f3de87be0f237e975c22`. Artifact 15840937851 has 88072 bytes and SHA-256 `d70dadaf0ad8e010c556601de9aa188de3d586416e94a95098ce1e5e4d334118`.

[Official run](https://github.com/Rogerhu12/math-research-public/actions/runs/47335482004)
