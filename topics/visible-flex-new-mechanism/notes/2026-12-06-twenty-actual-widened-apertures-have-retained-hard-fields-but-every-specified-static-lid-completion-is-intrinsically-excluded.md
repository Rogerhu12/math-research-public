# Twenty actually widened circular apertures: retained physical fields and the independent obstruction to any filling

**Status: numerical evidence for the new hard geometry; proved exclusion of the specified complete families by the linked directed intrinsic estimate.** The new run changes the actual lower opening, upper scale and upper height. It does not rename the previous opening or rerun the original disk integration.

## New physical inputs and complete returned finite fields

Start with the two genuine d025-c040 disks ending at meridian arclength 1.2402592404322312 and 1.25. Restore their complete positions and frame fields from artifact 15989847976, SHA-256 `e63e4bd0b00362f8cd0e231a720e884543a6f0773030a4fd1f7eac87195fd8d6`. Use the literal upper placement
$F=l\operatorname{diag}(1,1,-1)F_{\rm native}+H e_z$ and outward normal $-\operatorname{diag}(1,1,-1)N_{\rm native}$.
For each cut fix one of five genuinely new opening radii $a=2.04,2.10,2.20,2.30,2.40$ and one of two lower footprint eccentricities $c=.035,.20$, then optimize only the actual upper scale $l$ and height $H$. The old opening about 2.006 cannot be selected. The proposed working normal radius is 1, with full diameter target 10.

Run **47660569460**, job **146116908373**, completed all twenty inputs in **11.655622496 seconds**. The table below records the scalar values from the complete retained hard fields; these are finite numerical checks, not a continuous certificate for a closed surface.

| Cut | a | c | upper scale | upper height | hard D | minimum signed excess | marked lower |
|---|---:|---:|---:|---:|---:|---:|---:|
| 1.24025924 | 2.04 | 0.035 | 2.508347669284 | 4.599115668854 | 9.94316812 | 0.05071756 | 3.06520127 |
| 1.24025924 | 2.1 | 0.035 | 2.495103334552 | 4.568011531061 | 9.94817458 | 0.04951272 | 3.04901669 |
| 1.24025924 | 2.2 | 0.035 | 2.478083221832 | 4.511528083483 | 9.95968841 | 0.04031159 | 3.02821811 |
| 1.24025924 | 2.3 | 0.035 | 2.468450899382 | 4.449113387422 | 9.97650369 | 0.02099946 | 3.01644741 |
| 1.24025924 | 2.4 | 0.035 | 2.459600333723 | 4.381266214545 | 9.99195426 | -0.00172077 | 3.00563202 |
| 1.24025924 | 2.04 | 0.2 | 2.445296731286 | 4.637373666416 | 10.01692426 | -0.02069550 | 2.98815302 |
| 1.24025924 | 2.1 | 0.2 | 2.438721729191 | 4.604553838068 | 10.02840234 | -0.02884525 | 2.98011836 |
| 1.24025924 | 2.2 | 0.2 | 2.428323184158 | 4.546061231132 | 10.04655523 | -0.04655523 | 2.96741134 |
| 1.24025924 | 2.3 | 0.2 | 2.418642286916 | 4.482578741383 | 10.06345531 | -0.06739960 | 2.95558128 |
| 1.24025924 | 2.4 | 0.2 | 2.409706002984 | 4.413768580272 | 10.07905551 | -0.09155141 | 2.94466114 |
| 1.25 | 2.04 | 0.035 | 2.512231223816 | 4.586207316050 | 9.96143866 | 0.03229480 | 3.10542364 |
| 1.25 | 2.1 | 0.035 | 2.499028850285 | 4.555140446830 | 9.96651795 | 0.03107602 | 3.08910390 |
| 1.25 | 2.2 | 0.035 | 2.478506445485 | 4.499090825010 | 9.97452086 | 0.02547914 | 3.06373571 |
| 1.25 | 2.3 | 0.035 | 2.459795455890 | 4.437531064763 | 9.98193377 | 0.01510276 | 3.04060664 |
| 1.25 | 2.4 | 0.035 | 2.442870686048 | 4.370199668194 | 9.98873684 | -0.00009473 | 3.01968557 |
| 1.25 | 2.04 | 0.2 | 2.422442517539 | 4.628103153831 | 10.00795162 | -0.01073737 | 2.99443387 |
| 1.25 | 2.1 | 0.2 | 2.415990499035 | 4.595064624115 | 10.01934516 | -0.01934516 | 2.98645838 |
| 1.25 | 2.2 | 0.2 | 2.415839305423 | 4.535066911937 | 10.04771581 | -0.04771581 | 2.98627149 |
| 1.25 | 2.3 | 0.2 | 2.415839305423 | 4.470368052087 | 10.07459064 | -0.07877712 | 2.98627149 |
| 1.25 | 2.4 | 0.2 | 2.415839305423 | 4.400594148467 | 10.09967817 | -0.11204903 | 2.98627149 |

For $c=.035$, the four openings up to 2.30 on each cut have positive finite signed gaps, a hard inside-ball hull below diameter 10 and a positive registered marked surplus. The largest opening 2.40 has a small negative signed gap on each cut; every returned $c=.20$ input also fails this finite screen. Those failures alone are not nonexistence proofs for other placements.

The nominal inside-core aperture radius increases from about .00390 to
$.03684999775,.09684999775,.19684999775,.29684999775,.39684999775$.
Thus this batch really enlarges the physical throat. The smaller optimized scale also means that the previous physical-radius normal-strip theorem cannot simply be transferred to these new upper pieces. No such transfer is claimed.

## Why no bridge solve is continued for these twenty inputs

The [forced-free-point theorem](../results/R940-the-complete-static-lid-forces-a-free-surface-point-in-a-narrow-radial-window-and-two-short-intrinsic-chords-regardless-of-the-joining-annulus.md), latest proof commit 82183e175db7f8574a10d92aded921b68a1c3f2f, applies to an arbitrary closed initial connection retaining this actual static lid and these upper hard placements. It uses the required normal radius inferred from genuine inside balls, not an assumed radius supplied by this finite screen.

A true inside-ball center must cross the offset hole. Its inside ball and the true outside rim balls force a free point on the initial closed surface at a known height and in a narrow radial interval. Two short ambient chords through that true point bound the intrinsic distance between actual hard material labels. The proposed terminal chord exceeds that bound even if the initial annulus and the reference metric are chosen freely.

The separate directed run **47661229320**, job **146118998252**, evaluated all twenty frozen rows above and the four original comparison inputs. Every one of these twenty requires common-metric relative error greater than **.25900**. For the widest finite-positive aperture $a=2.30,c=.035$, the short and full cuts require respectively more than **.33563** and **.34823**. This rules out the requested $10^{-6}$ accuracy for any filling with these hard placements and the required reach. It is stronger than a failure of one guessed connecting annulus. Altering a hard component's pose, material correspondence or the lower cap geometry changes the hypotheses and is a different input.

Consequently the finite-positive rows are not candidates for a new common-metric continuation. Their actual fields remain preserved, and work proceeds with lower components and reflected doubles to which this fixed-lid obstruction does not apply.

## Reproduction and retained output

- [Physical source](../scripts/r940_change_the_actual_static_aperture_and_upper_scale_to_open_a_wider_inner_core_throat_for_the_two_positive_exit_disks.py): commit 3d55168470f53753e0810ca7ef29a5081a2549c5, git blob 9458ba864b683d93861c1a82fc8e5db97ccec59a, SHA-256 `893b1aea203e25c0ecf5ac720ca0c385f99d1d4704704815cd6c8b2002a27ff5`.
- [Parameters](../computations/20261206-new-actual-apertures-for-the-two-positive-radial-disk-exits.json): commit c1fe7ab3a551c2c594306d865dc448f0691a95df, blob b20d607d36a9348d19d9df884cbc5f4d95baafee. Trigger 86a000131a9534d27ade1ff424337670ea7306d0.
- Complete new physical fields and optimizer histories: artifact **15992750041**, **25,494,698 bytes**, SHA-256 `5935ad5201200437d4f47e6143ba119961915ee3c9f7a2107b3436d6cfd30c67`.
- Directed intrinsic exclusion output: artifact **15992751126**, **3,559 bytes**, SHA-256 `7cdab471e1a04a86c7fb6d3e09e1e458391df1068e8b2a112599937d9aed93fe`. Its proof and exact verifier are linked above. No proxy bridge or new radial ODE was used.
