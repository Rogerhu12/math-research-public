## Nonzero incoming weight

An arbitrary constant addition \(0\le u\le.001\) at the right-hand material circle can be propagated through this same entire parameter strip. The left addition is at most
\[
1.064963\,10^{-7}+8.91415u.
\]
The two signed numerators stay above \(1.00124\,10^{-9}\) and admissibility stays above .13589762.

To reproduce the second endpoint run the same gate-budget checker with right initial weight .001. It returns left numerator 8914255228705779084593725153 at decimal scale \(10^{30}\), minimum signed numerator 1001246312890442729577 and minimum admissibility 135897624170119580201535386956 at the same scale. For an intermediate \(u\), take the convex combination of the two already-certified weight profiles with coefficient \(u/.001\). Monotonicity in the backwards radial direction and \(0\le d<.01\) survive. The lower inequality \(L-\alpha d'-Bd>0\) and the admissibility bound are affine in the two profiles, so their lower endpoints survive on every leaf. Exact subtraction of the two computed left endpoints gives the stated slope bound.
