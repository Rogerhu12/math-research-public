# R2247. A common-metric obstruction on two strictly positive time sections

**Computer-assisted theorem.** At each of $t=5/256$ and $s=1/16$ independently choose any position in the full twelve-direction R2317 simplex on the R2151 material sphere. For every positive definite material metric $g$, the maximum relative spectral error of these two induced metrics with respect to $g$ exceeds $.8575984181$ ppb. In particular, changing only the physical initial surface or declaring a new reference metric cannot produce $.01$ ppb while retaining these two sections inside the simplex with their material labels. The R2243 positive-time fields modify those sections.

**Proof.** Use the R2179 contacts of the $5/256$ section. At a contact $i$ with material direction $v_i$, normalize the two squared tangent lengths by the same original $g_0(v_i,v_i)$, obtaining $a_i(t),a_i(s)$. Write $\sigma_i$ for its sign and $m_i$ for its positive rational weight, with $\sum m_i=1$. If both times are within $\epsilon<1$ of some common metric, then $|a_i(t)-a_i(s)|\le\epsilon(a_i(t)+a_i(s))$, by comparing the extremes $(1\pm\epsilon)g(v_i,v_i)$. Consequently
$$
 \epsilon\ \ge\
 \frac{\sum_i m_i\sigma_i(a_i(t)-a_i(s))}
      {\sum_i m_i(a_i(t)+a_i(s))}.
$$

For a single section write its tangent vector as $A+\sum w_j B_j$, including the zero displacement as vertex zero and using nonnegative weights summing to one. The quadratic term lies between zero and $\sum_j w_j|B_j|^2$. Therefore the signed length error at a contact is bounded on each side by the corresponding weighted vertex expressions, interchanging sides when the contact sign is negative. First aggregate using $m_i$ with the *same* vertex index at every contact. Minimizing the lower expression and maximizing the upper expression over the thirteen vertices gives bounds $L_t,U_t$ for the signed sum of $a_i(t)-1$. Maximizing the unsigned quadratic vertex sum gives $C_t$ bounding $\sum m_i(a_i(t)-1)$. Thus a positive numerator gives $(L_t-U_s)/(2+C_t+C_s)$ as a lower bound valid for every pair of section choices, including unrelated weights.

The 320-bit Arb run uses the exact dyadics of R2317, the repaired azimuthal bases, exact material contacts and rational weights of R2179, and the three constrained spline families with their actual continuous blends. Every aggregated vertex interval radius is below $10^{-20}$; the reported bounds are rounded outward and checked against the intervals. Using the same $t=5/256$ and changing $s$ to $1/2$ and $1$ gives respective lower bounds $.6546589867$ and $.6231715149$ ppb. The result applies to the stated position sections. New physical directions or material re-registrations require their own evaluation.

[Immutable program and parameters, run 48907820166](https://github.com/Rogerhu12/math-research-public/commit/5ca088eca53dc8ca6fa1033cd9ad1adbbb063c14) · [Original physical simplex](R2317-a-contact-lower-bound-for-every-full-twelve-direction-sphere.md). The SHA-256 of the uncompressed two-positive.json is `c38c6677cc2bf86c938648fe88240975531454a764441a1d0133c77165636375`.
