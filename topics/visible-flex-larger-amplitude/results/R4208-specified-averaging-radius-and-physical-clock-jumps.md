# R4208. A specified averaging radius and physical clock jumps

For the R3924 changes on $20,33,38$, including R4164, use the uniform disk mean of $hN$ in material coordinates at $r=2^{-96}$. Take the reflected cylinder lift of R3844. The other fields and the initial metric are unchanged. Use R3924's R3840 estimates on the support including this collar, since the radial charges count intersections with $10^{-12}$ tolerance. There is zero difference near the boundary of the chart.

Indeed $|D^2(hN)|<.0016$ almost everywhere by R3840 and R4164, using $|dN|<10$ and $|D^2N|<50000$. This bounds the Lipschitz constant of the differential since the first derivatives agree on seams. Averaging changes the differential by at most $.0016r$ and hence the price by less than $10^{-15}$ ppb even with the R3924 pullback denominator. To compare signed curvature with the average of the unsmoothed signs, the differential differs from each sampled one by at most $9r$, so the unit normals differ by at most $50r$ by stretch $.209$. The second derivative differs from the averaged second derivative by at most $10000r$ from the carrier. Hence the charge is below
$$
 (10000+9\cdot50+3.0238\cdot6.1\cdot9)r
$$
on unit chart vectors. This fits the positive remaining reserves. R3840 gives continuity into $C^2$. For R4124's spatial jumps one can choose the other argument in the same open cell at distance between $10^{-10}$ and $2\cdot10^{-10}$ from the other new break. These neighborhoods avoid old knots by R4124 and each nonzero jump polynomial is nonzero somewhere in the interval. For a truncated angular series take a nonzero radial jump away from the old angles in the same way.

For the clock jump at $5/8$ take the complex coefficient of $[\partial_u V^x]$ at index 96. This coefficient is unchanged by the truncations. At the specified new radial knot the jump of its third derivative exceeds $3\cdot10^{-7}$ in modulus. Thus on one neighboring cubic span the absolute third derivative exceeds $1.5\cdot10^{-7}$. On width $w>.0039$ by the knots_r check in R3924, successive Markov bounds on a suitable real projection give
$$
 \sup |[\partial_u V]|\ge\sup |[\partial_u V^x]_{96}|
 >1.5\cdot10^{-7}w^3/(18\cdot8\cdot2)>3\cdot10^{-17}.
$$
Take a point where this strict inequality holds. In the fixed-label chain rule of R4124 the tangential projection of the inverse-map term has length above $6\cdot10^{-18}s$. The other term, the average of $s[\partial_u h]N$, has tangential projection of length at most $s\cdot32(4\cdot10^{-9})10r$ by the eighths and normal Lipschitz bound. Hence this clock is present for every positive attenuation with the single radius above.

The radial-width check refers to the new graph knots, not the old pressure grid: [49267778056](https://github.com/Rogerhu12/math-research-public/actions/runs/49267778056), job 151577893894, loads knots_r from artifact 16727127918 and checks its length 200 and minimum gap above $.0039$. The DIRECT_HULL check bounds the normal field values on pieces 38, 20 and 33 by $2.29322882,2.94171236,1.66827821$ nanounits. These are field-value bounds, whereas the $5.13$ nanounits used in R4064 bounds B-spline input coefficients. The field bound remains below four after R4164.
