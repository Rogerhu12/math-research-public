# The original finite cap test at sixteen spindle witnesses

The penultimate stages of the spindle construction test each moving compact field against an actual finite set of cap points. A continuous enlarged cap provides safe bounds on their distances but previously left 750 apparently possible activations at the terminal time and 528 at the middle time. The decision can instead be made on exactly the sample set used to define this map.

With horizontal axis \(a\), polar axis \(b\), material polar coordinates \((\theta,u)\) and cap constants \(S,h\), put \(\eta=\arcsin(\sin\theta\cos u)\) and \(\psi=\arctan(\tan\theta\sin u)\). Relative to the moving pole the spatial point is
\[
 S E(\eta\mid h^2)a+Sh\cos\eta\sin(\psi/h)(b\times a)
       +Sh\bigl(\cos\eta\cos(\psi/h)-1\bigr)b .
\]
The material set consists of 29 circles of 192 equally spaced angles, followed by the pole. The true pole shift is updated between groups whenever the actual compact field moves the cap. Its directed displacement enters the next product. The elliptic integral is enclosed by the inherited composite Simpson remainder, with 512 nodes per evaluation of the interval rule. Integer boxes at scale \(2^{-38}\) first discard points separated by a coordinate; the remaining tests use interval arithmetic. Equality to one is tested by containment in the singleton. In a previous diagnostic a test of interval inequality with one was insufficient to count indeterminate gates, although its reported position bounds were still broad enclosures.

Run 47659133694, job 146112382241, matched all 5,569 indices to the original evaluated cap and its final translated cap. The largest floating comparisons were \(3.04\,10^{-12}\) at time 1 and \(2.97\,10^{-12}\) at time .4297180823948236. The directed cap evaluation then proved every one of the 3,228 terminal and 906 middle candidate gate values equal to one.

| Time | Material points | Largest coordinate-position error at stage 18 |
|---|---:|---:|
| 1 | 5 | \(5.40560\,10^{-9}\) |
| .4297180823948236 | 11 | \(2.79109\,10^{-7}\) |

The reported errors apply to the positions after this particular stage of the ancestor chain. Propagation through subsequent spatial maps and comparison with the exact rational four-point obstruction tolerance are still required for a final rejection of a complete object. The artifact 15991537974 has 3,585 bytes and SHA-256 f5f1537a726e74a07a87e594d8d74eaa89e4c7fbc48a5fd86e1a404397b450e4. The file containing the directed boxes is **directed-spindle-witness-positions-after-the-actual-discrete-polar-product.json**. [Verified cap evaluator](../scripts/r940_evaluate_each_actual_polar_sample_in_the_guarded_spindle_product_and_enclose_its_true_sixteen_cartesian_witnesses.py)
