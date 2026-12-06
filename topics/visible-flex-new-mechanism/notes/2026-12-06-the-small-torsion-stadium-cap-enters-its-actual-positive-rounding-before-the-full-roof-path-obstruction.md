# The measured positive-curvature continuation of the small-torsion stadium side

The fixed cap uses the original $.04$ return, the entire variable-width flat side and the unaltered positive-curvature rounding. Its exact local continuation through the true edge and the independent upper-edge path obstruction are proved in the corresponding result. The obstruction excludes this particular side from the complete original cap for $\tau\ge.19$. [Whole side, local positive collar and original roof path](../results/R940-the-whole-variable-width-flat-side-of-the-stadium-cap-moves-on-one-metric-and-continues-through-a-positive-curvature-collar.md)

Run 47689340551 used the true polynomial smooth-maximum chart and its analytic first and second Cartesian derivatives. The reference distance, two Christoffel rows and complete Gauss equation came from that same chart. The propagated variables were the two independent shape differences, the spatial rotation frame and the actual position. Independent angular differentiation of that position relative to the exact reference and true edge supplied the three Gram entries and curvature. The tangential denominator was monitored at every integration step. The station variable is $t=1-(f_A-f_B)/\epsilon$, increasing from 0 to 2 across the rounding. Its scale is independent of arclength.

| Material phase | Angular stations | Last retained comparison station | Maximum measured Gram error there | Maximum measured absolute curvature there |
| ---: | ---: | ---: | ---: | ---: |
| 0 | 192 | 1.95 | $2.92\times10^{-7}$ | 1.03174 |
| .25 | 192 | .78000 | .01675 | 19.36 |
| .25 | 384 | .73125 | .00307 | 72.86 |
| .75 | 192 | .19500 | $1.57\times10^{-5}$ | 17.52 |
| .75 | 384 | .19500 | $1.96\times10^{-7}$ | 17.59 |
| .95 | 192 | .14625 | $5.46\times10^{-6}$ | 21.83 |
| .95 | 384 | .14625 | $6.63\times10^{-8}$ | 21.86 |

The terminal 384-station layout starts at its first interior station with Gram error $8.01\times10^{-14}$ and absolute curvature 1.01712. At $t=.14625$ the two terminal layouts already have incompatible curvature with the desired rolling radius. All six nonzero-phase integrations stopped on the tangential-curvature or field-size limit. The reference run reached its prescribed last station. These are finite developed fields. The nonexistence of a full cap for the specified large-phase side follows independently from the true material shortcut. [Full source](https://github.com/Rogerhu12/math-research-public/blob/144252b21413e45ed44ce99c2794e0648f4a1c82/topics/visible-flex-new-mechanism/scripts/r940_develop_the_unreplaced_positive_stadium_cap_rounding_from_the_real_closed_nonplanar_geodesic_and_read_its_material_compatibility.py) · [Seven retained fields](https://github.com/Rogerhu12/math-research-public/actions/runs/47689340551)

| Retained case | Artifact | Bytes | SHA-256 |
| --- | ---: | ---: | --- |
| 0.25-192 | 16004247502 | 550391 | 1e9bc804e86340d827c82fd24008554df5546b5f4f3a33fc66dadec78200e428 |
| 0.25-384 | 16004213661 | 1112144 | 4beef3af4e0cffb976b54d510627b176461f2122bc2b64185da810abec7aa718 |
| 0.95-192 | 16004079345 | 194751 | 637d8adda0f956b53b44efaf3f3718adb12fd6f22373f1c9d796f69a450bfb42 |
| 0-192 | 16003738186 | 1283023 | 87ad62ee409bf6066b073f2ead15ef4011e3eb7efc4bb69322dd712814641855 |
| 0.75-384 | 16003608464 | 501026 | 084754b1f946e5c16cb24d446f8692b17493bc6c25136129a06cd65a151d817c |
| 0.75-192 | 16003523822 | 221698 | e4b51602d3ea429d203558903a4d1d4fb8ce73f40ed18c5c055f292b67438c2b |
| 0.95-384 | 16003079938 | 446394 | 41d3d9e6c454be4792b5bb0dbbf62337d76a3ee8147e7154d20cd00d39f0c9fe |
