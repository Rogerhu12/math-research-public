# A fixed arbitrarily small weight removes all peak-set hypotheses for a search on the two annuli

**Proved.** Start with the [one thick sphere motion with exact waist and polar collars](./R940-one-actual-thick-sphere-motion-exact-on-a-curved-waist-belt-and-both-polar-disks.md). Keep this one metric $g$, all the prescribed data on smaller closed collars, and the whole time interval. Let $d$ be the distance of $g$. Fix in advance any continuous nondecreasing subadditive modulus $\omega$ vanishing at zero, positive elsewhere, and any $0<\eta<1/4$. There is a single continuous weight $1\le w\le1+\eta$, invariant under the material symmetries, and a sequence of finite-direction searches that act on positions by **ambient diffeomorphisms**, with the following alternative.

Write
$$
 P_{k,t}(x)=dF_{k,t}(x)\,g_x^{-1}\,dF_{k,t}(x)^t
$$
in ambient space, with $k$ indexing the iterations. Unless the true uniform unweighted error goes to zero, at least one of the following occurs:

* the uniform geometric margins specified below fail;
* for some $k_j\to\infty$, times $t_j$ and pairs $x_j,y_j$ with $d(x_j,y_j)\to0$,
$$
 \frac{\|P_{k_j,t_j}(x_j)-P_{k_j,t_j}(y_j)\|_{\rm op}}
      {\omega(d(x_j,y_j))}\longrightarrow\infty.                \tag{1}
$$

Here one may take for example $\omega(s)=s^\gamma$ for any chosen $0<\gamma\le1$. We assume $\omega(s)\ge c s$ on the compact distance range, automatic for such a nonzero subadditive modulus by subdivision. In particular **with $\omega(s)=s$**, under uniform geometric margins a positive plateau requires unbounded gradients of the induced metrics in fixed spatial charts. There is no further area-concentration alternative, even if some limit pose has isotropic or open spectral saturation. The sequence need not be precompact in the time variable.

The cost that decreases is a weighted supremum. In particular we do not claim monotonicity of the unweighted supremum at every step. If $E_k$ is the unweighted error and $e_k$ the new cost then
$$
                   e_k\le E_k\le(1+\eta)e_k                         \tag{2}
$$
for this single fixed $\eta$ and weight. Neither the metric nor the input motion varies with the required accuracy. The statement is conditional and does not establish the bounds preventing (1).

## A weight with finite maximizing sets for every controlled nonzero cost

Choose $C_j=4^j$, $j\ge1$. Choose nested finite nets $D_j$ of material points, invariant under the finite symmetry group, with covering radii $r_j$ so small that $C_j\omega(r_j)\le\eta 2^{-j}$. This is possible by compactness and adjoining the preceding net and all its translates. Set
$$
             w(x)=1+\sum_{j\ge1}C_j\omega(d(x,D_j)).
$$
The series converges uniformly. If $z$ is nearest to $x$ in $D_j$, every term after the $j$-th vanishes at $z$ and the terms before it can decrease by at most $\sum_{i<j}C_i\omega(d(x,z))$. Thus
$$
        w(x)-w(z)\ \ge\ \big(C_j-\sum_{i<j}C_i\big)\omega(d(x,z)).
                                                                    \tag{3}
$$
For any nonnegative function $q$ with $|q(x)-q(y)|\le L\omega(d(x,y))$ and $e=\max q/w>0$, every maximizing point belongs to $D_j$ as soon as $e(C_j-\sum_{i<j}C_i)>L$. Indeed at a maximizer $q(x)-q(z)\ge e(w(x)-w(z))$. This proves **finiteness**, even for limit functions with this modulus and no derivative information. No constant $L$ has to be supplied to construct $w$.

For a pose $F$, take $q$ equal to the maximum of $|\lambda_i-1|$ for the two nonzero eigenvalues of $P=dF g^{-1}dF^t$. These are precisely the two relative Gram eigenvalues by the singular-value identity. Ordered eigenvalues are 1-Lipschitz in the matrix operator norm by the min-max characterization. Use $q/w$ for every pose and take the maximum in space and time. From (2) and the initial bound .00146 the two nonzero eigenvalues remain uniformly bounded and uniformly positive in all accepted trials.

## Compactness needed for ambient changes

Fix the diameter, reach and two displacement tests of the initial construction with strict margins, using one fixed late witness time for both displacements. In the uniform-margin hypothesis the upper bound for $D_0$ and the two displacement tests have common positive slack and all images have reach at least a common $R_0$ strictly larger than the tube threshold retained in the search. The latter threshold can be .29872 with diameter threshold 2.98712, as in the original construction.

Uniform metric bounds give a common spatial Lipschitz bound on $F$, and positions are bounded by the fixed protected data. The maps also satisfy $|F(x)-F(y)|\ge c_0d(x,y)$ for a common $c_0>0$. For an image chord shorter than $R_0$ project the segment back to the surface. Its projection has length at most twice the chord by the two-point normal inequality as in the [individual snapshot proof](./R940-a-positive-error-plateau-needs-area-concentration-or-unbounded-metric-gradients-with-no-time-compactness-assumption.md). Apply the lower metric bound along that projected path. For longer chords use the material diameter. In particular any uniform limit remains injective.

Assuming (1) fails, $P$ has a common modulus bound $L\omega$ along the sequence: each finite initial part has such a bound since the motion is continuous in spatial $C^2$, and for distances bounded away from zero the ratios are bounded. Take the intersection of closures of tails of the sets of all individual pairs $(F,P)$ in the uniform topology. This is compact by Arzelà–Ascoli. Each pair has a rank-two positive tensor with a uniform positive gap to its zero eigenvalue and exact eigenvalues one on the closed protected set $K$. There is no need to infer the existence of $dF$ from convergence of the pairs.

For an ambient test field $W$ of compact support and step $s$, the position $\Phi_s F$ with $\Phi_s=\mathrm{Id}+sW$ has the exact new ambient tensor
$$
         (I+s\,DW(F))\,P\,(I+s\,DW(F))^t .                         \tag{4}
$$
Both position and cost extend continuously to the compact limit pairs via (4). This is the reason to keep the tensor in ambient coordinates.

## Descent at each maximizing limit pair

Suppose $e_k\downarrow e_*>0$. Every tail limit has cost at most $e_*$. At a limit of cost $e_*$ the maximizing material set is finite by (3), disjoint from $K$. Its images are distinct and outside $F(K)$. On disjoint small ambient balls around them, prescribe $DW$ at the centers to be the symmetric matrix $I-P$ there. Multiply the local linear fields centered at those points by smooth cutoffs inside the balls. These are physical ambient perturbations supported away from $F(K)$. For a unit eigenvector of $P$ with active eigenvalue $\lambda$ the derivative in (4) in this direction is $2\lambda(1-\lambda)$. Its sign is strictly improving even on a repeated active eigenvalue.

To see the uniform neighborhood assertion without differentiating eigenvectors, write the two positive eigenvalues after the change as the extremes on $\mathrm{range}(P)$ of the form
$$
  u\longmapsto |(I+s\,DW(F))P^{1/2}u|^2,\qquad |u|=1 .
$$
The moving range projections are continuous by the common gap. The signed derivatives at all maximizing directions are strictly negative after division by $w$, with uniform quadratic remainder. Off a neighborhood of these directions there is a strict initial gap by compactness. Consequently one such field uniformly decreases all sufficiently nearby actual maximizing or nearly maximizing snapshots by a positive multiple of $s$ relative to their current global bound, for all small $s>0$. At a strictly submaximal limit use zero. The support condition persists with a positive separation from the protected image. One can approximate these fields by a countable list of finite sums of cutoff linear fields on rational balls, with rational coefficients and compact supports still separated from the protected image. Use the zero field as the first entry.

## An actual search and its stability

Use initial segments of the list up to length $k$, and reciprocal positive integers $s,b$ with denominators at most $k$. At each time give a field $W_i$ weight
$$
 \min(1,\operatorname{dist}(\operatorname{supp} W_i,F_t(K)))\,
              [e_k-b-e(\Phi_{i,s}F_t)]_+ ,
$$
using first factor one for the zero field. Here $e$ is the weighted pose cost. Discard the trial if the sum vanishes at any time. Otherwise normalize to sum one, take the corresponding time-dependent weighted average of the fields, and apply its ambient step to the original positions. This preserves all protected data and is continuous in spatial $C^2$. Finite symmetry averaging may be done on the fields by rigid conjugation and the given time actions before applying the step. Only try fields with $s\|DW\|_\infty<1$ for the final averaged field, ensuring global diffeomorphisms by contraction. Test geometric admissibility and choose the best weighted cost including the zero update. As in the earlier search these are finite alternatives with exact supremum tests, without an assertion of efficient numerical evaluation.

Uniformly small ambient $C^2$ changes preserve the requested tube radius with the common slack above, even without any material second derivative bound. Indeed for a chord $v$ based at a point $p$ the new chord is $D\Phi_s(p)v+O(s)|v|^2$ and has length at least $(1-O(s))|v|$. The new normal is $D\Phi_s(p)^{-t}n$ normalized. Hence its scalar product with the new chord has absolute value at most $((1+O(s))/(2R_0)+O(s))|v|^2$. This proves the claim by the two-point inequality. Diameter and the two displacement tests persist by uniform position bounds.

The compact tail cover gives one finite prefix and uniform positive slope and step thresholds for all sufficiently late iterations, with the support separation above. Choose $s$ small and then $b$ between one third and two thirds of the slope bound times $s$, both reciprocal integers. The indicated weight sum is then positive at all times. At each label the signed quadratic expressions for the averaged trial differ from their weighted average by at most $Cs^2$ by the variance identity, uniformly over that finite prefix, also after symmetry averaging. For small $s$ the resulting admissible step improves the global cost by at least $b/2$ at every sufficiently late iteration. This contradicts a positive limit.

Finally if the material gradients of $G$ are bounded, the Christoffel formula bounds the tangential components of the second derivatives of $F$ and the tube bound controls the normal components. Thus $P$ has a uniform Lipschitz bound. This proves the stated special case. The ambient search need not retain the auxiliary radial polynomial restriction. It preserves the actual exact collars. Oscillation of $P$ or loss of geometric margins can still obstruct convergence, and no finite refinement estimate follows solely from the choice of weight.