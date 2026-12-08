# The material Hessian in the centered torus chart

The stored physical world field is evaluated in coordinates $p$. The original harmonic spline map is $Q_t$. Write $o_t$ for its two-component origin. In the source implementation, $\Phi_s$ is the composition of the two periodic shears at weight $s$, $a$ is the accepted phase amplitude, and $b$ is the accepted material translation. Before the final registered material corrections the raw coordinate obeys
$$
 u=\Phi_{at}\bigl(\Phi_t^{-1}(Q_t(p)-o_t)\bigr)+t b.
$$
The two shears are compounded in this expression even when the final corrections to the material clock vanish. The updated source follows this identity before applying the last sine-spline maps. Its first derivatives must reproduce the saved first-jet oracle at identical material labels and current physical time.

With input indices first, the derivative of a composition $h\circ f$ is $Df\,Dh$. Its Hessian is $D^2f\,Dh+(Df)^T D^2h\,Df$ with the corresponding contractions on the two input slots. For an invertible $f$ with matrix $J$, the inverse Hessian is $-D^2f[J^{-1}\cdot,J^{-1}\cdot]J^{-1}$. The same operations, including the analytic second derivatives of the scalar shear functions, give the second derivative of the actual immersed surface in its final material coordinates. The raw and registered tangent arrays are checked independently at every saved station. A centered difference of the complete first-jet evaluation at neighboring material positions tests the second-jet reconstruction.

The earlier two-jet source omitted the middle two shear maps and the translation when independently inverting the final material coordinates. The 49-time prices computed by the original first-jet evaluator and the separate interval proofs about physical images and two macro markers were computed directly on their own registered material chain. The updated curvature and optimization inputs must be regenerated with the corrected full material Hessian. When a previous native host has already started on the old checkout, its forward/inverse check records the mismatch.
