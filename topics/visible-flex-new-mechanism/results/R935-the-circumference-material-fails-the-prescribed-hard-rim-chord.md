# R935. The circumference-protected material fails its prescribed hard-rim chord

The fixed material in this statement is exactly the circumference-protected reference with SHA256
`b9d7313e6147ff2ad0ac6b1d5e799214baadb489e2acb6da776502d70244b1e9`.
It is the reference introduced at public commit `18323954a7024c9edcb876ae32d246dc141eadf9`, with its two prescribed physical hard collars. This is distinct from the earlier reference excluded by the short separating latitude, and from the subsequently constructed pointwise-short reference with a flat complete return.

**Conclusion.** There is no $C^1$ map of this material core having the prescribed positions on both hard rims and satisfying
$$X^*e\preceq(1+\eta)M,\qquad 0\le\eta\le1/64.$$
In particular it cannot supply the required exact isometry or the relative three-Gram tolerance $10^{-6}$. No embedding or reach hypothesis is needed for this obstruction.

Use the two curves in [the complete two-swing hard-rim argument](R935-two-material-curves-and-the-fixed-hard-port-chord.md). For the same frozen material they have the same length
$$L_a=H\sqrt{1+a^2/J^2},\qquad H=\int_0^1m/d\,dy,\qquad J=\int_0^1m/d^2\,dy.$$
Their opposite swing angles eliminate the unknown total mixed twist. Among their freely chosen common starting angles, at least one actual pair of prescribed endpoints has chord at least the lower bound in that argument. The endpoint comparison uses the true lower oval, the true upper folded circle and their actual material registration.

Public run **46334641502**, job **141572057981**, at head `b91e17aee1656ff2cfb25f4f43af7462371258ec`, completed the directed comparison on **1040 radial cells** at refinement 16. Every cell includes the prescribed 96 angular samples of this material. For the swing $a=2\pi/8=\pi/4$, the actual output gives
$$
L_a\le
\frac{105866083101957049696013}{75557863725914323419136},\qquad
c_a\ge
\frac{106701700729286275793889}{75557863725914323419136}.
$$
The outward interval evaluation of the same comparison gives
$$
\frac{c_a^2}{L_a^2}-1\ \ge\
\frac{598743790186200084439}{37778931862957161709568}
\ >\ \frac1{64}.
$$
For the final strict comparison the numerator on the right is larger than
$590295810358705651712=37778931862957161709568/64$.

The assumed metric upper bound would make the image of each curve have length at most $\sqrt{1+\eta}\,L_a$. A curve's length is at least the distance between its endpoints. Applying this to the endpoint pair above requires
$$1+\eta\ge c_a^2/L_a^2>1+1/64,$$
which contradicts the stated range of $\eta$. Any candidate closed family containing this prescribed core already fails at the reference phase.

The coarser refinements 1, 2, 4 and 8 did not exclude the input; those earlier inconclusive readings remain unchanged. The final strict bound, not their workflow status, proves this conclusion. The actual transient result is artifact **15339063213**, **2693 bytes**, SHA256
`981413e1f22b54c33a46fc5f0d39596b10ec1dcd82c335787566f6ca3580c728`.
The repository contains the source, fixed parameters and this consequence; no whole interval table or reproduced log is needed here.
