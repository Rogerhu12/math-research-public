# Spatial variance of rational Bernstein frames and the common metric of a polynomial motion

**Proved.** The Gram comparison for a moving frame and a fixed reference frame can be tested at separate spatial coefficient indices with the time products formed exactly. It costs a spatial error quadratic in the first differences of the two arrays. An alternative cost vanishes whenever the scaled arrays differ by a single orthogonal transformation. This result supplies a sufficient test for a single target over a complete motion. Its application still requires checking the inequalities on every cell.

## Frames and weights

Let $F_a(t),C_a$ be real matrices of equal size $m\times p$, indexed by a box $0\le a_j\le d_j$, with all degrees $d_j\ge1$. At a spatial parameter point let
$$
 F=\sum_a w_a F_a,\qquad C=\sum_a w_a C_a.
$$
The weights are probabilities for independent coordinates. In each coordinate they are Bernstein weights of degree $d=d_j$ with an optional positive affine denominator, namely
$$
 w_i=\binom di x^i(1-x)^{d-i}
 \frac{(1-i/d)r_0+(i/d)r_1}{(1-x)r_0+xr_1},
 \qquad r_0,r_1>0 .
$$
The ordinary case is $r_0=r_1$. For example a common frame with columns $X_v$ and $X_\theta/(1-v)$ can use the Bernstein coefficients of $((1-v)X_v,X_\theta)$ divided by the coefficients of $1-v$. The weights above reconstruct the frame. At a pole one first cancels the exact vanishing factor and then uses ordinary weights. All statements are pointwise in other parameters, so interval enclosures may be used for the coefficients.

Write $G(H)=H^T H$. For each axis $j$ suppose $E_{F,j}$ dominates $G(\Delta_jF_a(t))$ in positive semidefinite order on every forward edge and throughout time. Define $E_{C,j}$ likewise. If $F_a$ is a time Bernstein polynomial one may take the same bound at every time coefficient, by convexity of $G$. For example, the identity matrix times the maximum squared Frobenius norm over the edges and time coefficients works. Set
$$
 S_F=\tfrac14\sum_j d_j E_{F,j},\qquad
 S_C=\tfrac14\sum_j d_j E_{C,j}.
$$
For $0<e<1$ it suffices at each spatial index to verify
$$
 (1-e)G(C_a)+S_F\prec G(F_a(t))
 \prec (1+e)(G(C_a)-S_C).                                   \tag{1}
$$
Then $(1-e)G(C)\prec G(F(t))\prec(1+e)G(C)$ everywhere. If $F_a(t)$ has degree $n$ with Bernstein coefficients $F_{a,i}$, the degree $2n$ time coefficients to test in (1) are
$$
 \sum_{i+l=k}\frac{\binom ni\binom nl}{\binom{2n}k}
 \operatorname{sym}(F_{a,i}^T F_{a,l}),\qquad
 \operatorname{sym}H=(H+H^T)/2.
$$
One may subdivide these degree $2n$ time polynomials first. For spatial subdivision apply de Casteljau to the numerators and denominators, then re-form the normalized coefficients and edge bounds.

## Proof and an edge estimate that keeps cancellations

The weights on each axis are the law of a sum of $d$ independent Bernoulli variables. Of these $d-1$ have success probability $x$ and the last has probability $xr_1/((1-x)r_0+xr_1)$, as is seen by convolution. Reveal all these individual variables consecutively in any fixed order. For any matrix array $H$ write $H^k$ for the conditional expectation after the first $k$ variables and $M_k=H^k-H^{k-1}$. Since each increment has zero conditional mean, the cross terms cancel, giving
$$
 V(H):=\sum_a w_a G(H_a)-G\left(\sum_a w_a H_a\right)=
 \sum_k \mathbb E\,G(M_k).
$$
If the current variable is $b$ of probability $q$ on axis $j$, the increment equals $(b-q)$ times the average of the forward differences $\Delta_j H$ over the unrevealed variables with the prefix fixed. Its conditional second moment is therefore $q(1-q)$ times the Gram matrix of this average. By convexity it is bounded by $E_{H,j}/4$. Hence $0\preceq V(H)\preceq S_H$. Taking spatial convex combinations in (1), subtracting $V(F)$ and inserting $V(C)$ proves both inequalities.

There is a joint version for any $\lambda>0$. Suppose for every pair of forward edges $a,b$ along the same axis $j$ one has
$$
 -L_j\preceq
 \operatorname{sym}\big((\Delta_j F_a)^T\Delta_j F_b
 -\lambda(\Delta_j C_a)^T\Delta_j C_b\big)
 \preceq U_j
$$
with positive semidefinite $L_j,U_j$. Averaging over both edge indices with the same conditional law gives exactly the difference of the two Gram matrices of the conditional averages. Thus
$$
 -\tfrac14\sum_j d_j L_j\preceq V(F)-\lambda V(C)
 \preceq \tfrac14\sum_j d_j U_j .
$$
In (1) one can replace $S_F$ by $\tfrac14\sum d_jU_j$ for $\lambda=1-e$, and replace $(1+e)S_C$ by $\tfrac14\sum d_jL_j$ for $\lambda=1+e$. Both joint errors vanish at the corresponding scale for $F_a=\sqrt\lambda Q C_a+B$ with $Q^TQ=I$ and $B$ independent of the spatial index.

A cheaper joint bound uses a single orthogonal $Q$ and arrays $P=F-\sqrt\lambda Q C$, $T=F+\sqrt\lambda Q C$. If every forward edge on axis $j$ has $\|\Delta_jP\|_{\rm op}\le p_j$ and $\|\Delta_jT\|_{\rm op}\le t_j$, then $L_j=U_j=p_jt_j I$ works. Indeed the symmetrized expression is the symmetrization of
$(\Delta_jP_a^T\Delta_jT_b+\Delta_jT_a^T\Delta_jP_b)/2$. The matrix $Q$ may depend on time but must be common to the edges being compared.

The factor $d_j/4$ in the individual estimate is sharp already for a scalar array $H_i=i$ on one axis at $x=1/2$ with ordinary weights, which has unit edge differences and variance $d_j/4$.
