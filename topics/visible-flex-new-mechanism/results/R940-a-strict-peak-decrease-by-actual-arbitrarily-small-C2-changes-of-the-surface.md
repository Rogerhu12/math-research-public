# A strict peak decrease by actual arbitrarily small C² changes of the surface, even at a nonzero first-order equilibrium

**Proved.** Let $X$ be a $C^2$ embedding of a compact closed surface into three-space, let $g$ be positive $C^1$ and keep $g$ fixed. If the maximum relative metric error is $0<e<1$, then arbitrarily close to $X$ in $C^2$ there is an embedding of **strictly smaller maximum relative error**. The mirror symmetries in the [rank-one release lemma](./R940-releasing-every-equilibrium-by-rank-one-additions-off-the-mirrors.md) can be retained. Every strict geometric margin for diameter, marked and unmarked separation from another pose, and reach survives a sufficiently small change. No hypothesis on a contact locus or on curvature signs is required.

The construction also realizes a compact family of strict inequalities of the form below. This version will allow a motion to be modified at all its worst times. Smallness of the new second derivatives relative to the old ones is important here. Nearly isometric approximations obtained only in a weaker topology would not give that control.

## Data for the construction

Write $A=dX^t dX$ and $\mathcal L_X W(v,v)=2dX(v)\cdot dW(v)$. Take the finite data of the release lemma
$$
      T=\mathcal L_X W+\sum_i b_i^2\,d\phi_i^2,\qquad
              \sigma T(v,v)\le-\delta
          \quad\text{when}\quad |v|_g=1,\ A(v,v)=1+\sigma e .           \tag{1}
$$
Here $d\phi^2$ denotes a symmetric square. We allow $X$ in a compact family in $C^2$, with continuously chosen unit normals in $C^1$, and $W,b_i$ continuous in the family with values in $C^2$. Phases are fixed smooth functions on neighborhoods of fixed compact chart supports. Wherever a term is used, both eigenlines of $g^{-1}A$ are simple and $d\phi_i$ is nonzero on both. For the family version assume these conditions on the closed joint supports in parameter and material space. We just need continuous coefficients on a compact parameter space, for example a compact space of tuples of poses and finite weights. No parameter derivatives will be taken.

Choose positive constants $k_i\ge1$ and put $\psi_i=k_i\phi_i$. Choose them successively large enough that both $d(\psi_i+\psi_j)$ and $d(\psi_i-\psi_j)$ are nonzero on both eigenlines on all joint overlaps, for $i\ne j$. This is possible by domination using compactness. Copies of one term by symmetries with disjoint supports can share the same constant. Use a fixed small $r>0$ and a large integer $n$.

## Producing the positive squares

For the unit normal $N$ use a smooth material approximation $N_n$ satisfying, uniformly,
$$
 \|N_n-N\|_0=o(n^{-1}),\qquad \|dN_n-dN\|_0=o(1),\qquad
                 \|D^2N_n\|_0=o(n).
$$
Use a smooth partition on precompact charts, extend localized functions by zero, and convolve with a compactly supported even mollifier of radius $1/n$. The first estimate follows by subtracting the linear Taylor polynomial, the last by subtracting a constant from the first derivative before differentiating its convolution. Uniformity follows from the common modulus of the first derivatives. One may average over the finite symmetries. The normal need not be exactly unit after smoothing.

Begin with
$$
       Z_n=X+n^{-2}\left(rW+\sqrt{2r}
                  \sum_i k_i^{-1}b_i\cos(n\psi_i)N_n\right).             \tag{2}
$$
Its $C^1$ difference is $O_r(1/n)$ and
$\limsup_n\|Z_n-X\|_{C^2}\le C\sqrt r$, with $C$ independent of $r\le1$. Put $P_i=b_i d\phi_i$. Direct differentiation gives
$$
 \begin{split}
 n^2(Z_n^*g_{\rm Eucl}-A)={}&r\mathcal L_X W+
    \sqrt{2r}\sum_i k_i^{-1} b_i\cos(n\psi_i)\mathcal L_X N\\
   &+2r\Big(\sum_i\sin(n\psi_i)P_i\Big)^2+o(1).
 \end{split}                                                          \tag{3}
$$
The potentially growing linear term vanishes up to $o(1)$ because $dX$ is perpendicular to $N$ and $n\|N_n-N\|_0\to0$. The terms with $db_i$ vanish in the same limit. The error is uniform in material points and the compact parameters, for fixed $r$.

Expanding products in (3) gives
$$
                    rT+\sum_\rho H_\rho\cos(n\rho)+o(1),               \tag{4}
$$
with phases $\psi_i$, $2\psi_i$, $\psi_i-\psi_j$ and $\psi_i+\psi_j$. Indeed the self-square contributes $rP_i^2(1-\cos(2n\psi_i))$ and the distinct pairs contribute $2rP_i\odot P_j$ times the difference of the two cosines, with normalized symmetric product. Each coefficient $H_\rho$ is continuous. Keep separate terms indexed by their sources even if some phase functions agree.

## Canceling every oscillation on both eigenlines

On the support of each coefficient choose local $g$-unit directions $v_1,v_2$ for the two eigenlines. There is a unique tangent vector $B_\rho$ along $X$ solving
$$
            2(dX(v_j)\cdot B_\rho)\,d\rho(v_j)
                   =-H_\rho(v_j,v_j),\qquad j=1,2.                     \tag{5}
$$
The two spatial tangents are independent, and both phase factors are bounded away from zero. Reversing signs of either direction does not change the solution. Thus these continuous vectors are well-defined globally on the supports and extend by zero where their coefficients vanish. The equations can be solved on open simple neighborhoods of the joint supports. In particular, the zero extensions are continuous also when parameters turn a coefficient off.

Smooth these vectors in material charts at radius $1/n$ as before. They have approximants $B_{\rho,n}$ with errors $o(1)$ and derivatives of orders one and two bounded by $o(n)$ and $o(n^2)$ respectively. Keep their supports in slightly larger compact charts in the simple regions, uniformly for all large $n$. Now take the actual embedding candidate
$$
               X_n=Z_n+n^{-3}\sum_\rho \sin(n\rho) B_{\rho,n}.          \tag{6}
$$
This last change has $C^2$ norm $o(1)$ and first differential of order $O_r(n^{-2})$. It adds to the scaled metric in (4) exactly the terms
$$
       2\sum_\rho \cos(n\rho)\,(dX\cdot B_\rho)\odot d\rho+o(1).
$$
By (5) the remaining bounded oscillatory tensor $E_n$ in
$$
               n^2(X_n^*g_{\rm Eucl}-A)=rT+E_n+o(1)                   \tag{7}
$$
vanishes on **both** eigenlines wherever supported. It is zero off a fixed closed subset of the simple region. Nothing requires cancellation of the off-diagonal entry. No derivative of the shape operator was taken.

The construction is compatible with the mirrors. For a symmetric sphere use the outward normal. Form (2) with the same frequencies and transported amplitudes and phases on the disjoint copies. For the last correction one can average the full vector sum in (6) over the group, since its leading metric effect is linear, the oscillatory part to be canceled is invariant and the two lines transform equivariantly. This retains the cancellation and estimates.

## Strict peak decrease

For a fixed pose, the set of signed $g$-unit tests is compact. On all tests sufficiently near the peak the signed $T$ evaluation is at most $-\delta/2$. The signed $E_n$ evaluation there can be made uniformly smaller in absolute value than $r\delta/4$, by further decreasing the fixed width of the near-peak region. Indeed $E_n$ is uniformly bounded, supported in the uniformly simple region, and vanishes on both lines. Any sequence of tests tending to the maximum there tends in direction to one of the two lines in local frames. Alternatively use the Rayleigh quotient and the positive eigenvalue gap on the supports. On the complement the original tests have a fixed positive gap to the peak, and (7) is bounded. Thus for all sufficiently large $n$ the new maximum is at most $e-r\delta/(8n^2)$. Exactly the same argument works for compact parameters, testing relative to one common peak level, if the strict inequalities hold on tests attaining that level and none exceed it.

First choose $r$ small and then $n$ large to obtain the required $C^2$ closeness. Embeddedness is open in $C^1$ here. For a strict reach threshold, the normal ball inequalities on distant pairs and the Taylor expansion at nearby pairs with uniform strict curvature margin give openness in $C^2$, as in the [fixed middle construction](./R940-one-polynomial-middle-sphere-and-a-stress-alternative-for-global-best-errors.md). The distance margins are continuous already in $C^0$. This proves the claim.

The size of the guaranteed decrease depends on the particular pose or compact family. Iteration alone does not give a lower bound for the total decrease, and no uniform higher-derivative control of the resulting positions is asserted.
