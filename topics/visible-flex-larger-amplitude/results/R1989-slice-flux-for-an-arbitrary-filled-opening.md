# R1989 Slice flux for an arbitrary filled opening

Let S be a parametrized oriented surface with rectifiable boundary C, possibly an offset $F+tN$ as in R1985. Write $D=\tfrac12\oint_C P\times dP$. For any unit n put
$$
 L(z)=\oint_{n\cdot P\le z} dP,\qquad
 I_n=\int_{\mathbb R}|L(z)|\,dz .
$$
Then the area with multiplicity is at least
$$
 \sqrt{(n\cdot D)^2+I_n^2}.                                    \tag{1}
$$
The signed boundary integral uses all the indicated portions together. It works for several components and does not require that the filling be a graph.

Indeed let $n=e_3$. Then $L_3(z)=0$ by the closed-curve chain rule. Use any field $(a(z),b(z),c)$ for constant c and $a^2+b^2\le1-c^2$. Its flux is the boundary integral of $B(z)\,dx-A(z)\,dy+c x\,dy$, with $A'=a,B'=b$. Fubini on the first two terms gives $\int(aL_2-bL_1)\,dz$. Smooth approximations attain the supremum $\sqrt{1-c^2}I_n$ of this part. Optimizing in c proves (1). Also $(\sum_i I_{n_i}^2)^{1/2}\le\sqrt{\lambda_{\max}(\sum_i(I-n_in_i^\top))}\,{\rm area}(S)$ by integrating the norms of the transverse projections of the area vector.

For a polygonal boundary L is piecewise linear between consecutive vertex heights, with possible jumps from horizontal segments. Thus the midpoint sum on this partition underestimates $I_n$ for the polygon by convexity. To transfer a lower bound to a curved boundary, one may subtract the area of a spanning ribbon between the curves, applying (1) to the original filling with that ribbon attached. In particular if corresponding points of a common parametrization are within d, the straight interpolation ribbon costs at most d times the average of the two lengths.

## Consequence for the entire free interior

Use the R1925 arm data, $q=.33$, $r=.996$. In each of the eight faces take $P=F-rN$ on its two arms and one belt quarter. Its interior can be arbitrary. If the whole sphere has reach at least r then, by R1985 and the parallel area identity,
$$
 \mathcal A-r\mathcal H\ge 8dw-r\,16wS/c-4\pi r^2+8\,{\rm RHS}(1).
$$
The reach ratio forces this r if the R1941 initial end labels are kept. This constraint is independent of registration on the interior. Put $n=(-12062,550112,835004)$ normalized to length one.

Use integer enclosures in units of $10^{-16}$ as in R1949, with the same verified trigonometric brackets for the two arms. The offset of a unit turn of signed curvature $\kappa=\pm1$ has derivative $(1-r\kappa)$ times the original tangent. Use N equal angular subintervals on each such turn and also on the belt turn. On the latter the position is the sum of a linear function of the angle and a rotating vector of norm $1-r$. All apertures are below $\pi$. Linear interpolation of any of these curves has error at most $\pi^2/(4N^2)$ by the second derivative bound in angle. The script verifies coordinate errors below $10^{-6}$ at the rounded vertices in units of $10^{-9}$ in physical space. The original contour length is below $d+4L<30$ and the polygon length is checked below 30 too, so subtract
$$
 30\left(\pi^2/(4N^2)+2\cdot10^{-6}\right)
$$
from the polygon bound.

In projected heights before normalizing n, the midpoint fractions for crossing edges are rational. Round their contributions to L down in each coordinate, using the same integer length units. Subtracting two units per active edge from the integer square-root lower bound for the norm covers all rounding. Dot products for the normal component of vector area are exact integers before division, with an upper bound for the normalization denominator. This gives a lower bound on (1).

Run 48794019517, job 150014281019, used the same n for four q values. Each entry is a strict lower bound on the whole area if $\mathcal H\ge114.204861$.

| q | $N=128$ | $N=256$ |
| ---: | ---: | ---: |
| .31 | 204.9222 | 204.9493 |
| .32 | 204.9434 | 204.9706 |
| .33 | 204.9448 | 204.9719 |
| .34 | 204.9262 | 204.9533 |

All four final bounds exceed the R1949 upper target $204.930984$. Thus **no filling at all** of this fixed network meets both terminal targets there at the required reach. This leaves open other arm schedules or different terminal values. The gap persists for sufficiently close R1929 smoothings. Their offset boundaries converge uniformly with bounded length by the uniform reach and the bounded lengths of the original arms. Apply the ribbon comparison again. As in R1969, the integrated curvature constraint is appropriate for smooth isometric motion or when explicitly imposed as a second scalar goal.

The preceding search in run 48792023611, job 150007311391, used 33 inclinations and offsets $-.996,-.74,-.37,0$, trying 289 directions with four refinements of at most 100 Nelder-Mead iterations apiece for each pair. At the most negative offset the selected directions were also tested at subdivisions 40,128,512. The numerical estimate at $.33$ on level 512 was $205.20593$ with the provisional R1985 curvature sum. The search subdivided the long straight arm intervals too, giving a different midpoint test. The certified bounds above use only the actual turn subdivisions.

Artifacts 16525328039 and 16527281074 contain the search and certificate JSON respectively, SHA256 `94c0eeb5523e876908806166a97405a983db974ddde75907df1ec7654481bd3a` and `1a0941df8af84d04aad5cde44961732823bc0f9006105fdf614c33631a921f53`. Restore the [search](../notes/r1989-134.json) and [certificate](../notes/r1989-138.json) with the R1839 loader, adding the R1985 sources for the search and the R1969 source for the certificate.
