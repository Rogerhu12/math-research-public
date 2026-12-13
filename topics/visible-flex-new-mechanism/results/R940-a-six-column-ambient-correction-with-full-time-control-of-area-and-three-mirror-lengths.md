# A six-column ambient correction with full time control of area and three mirror lengths

**Proved.** The four scalar constraints used in the [coupled physical solve](../notes/R940-physical-middle-corrections-and-cubic-paths-on-the-refined-disks.md#thirty-two-line-and-area-conditions-on-nine-moving-physical-disks) have the following nonlinear correction on actual continuous immersions. It uses a $4\times6$ matrix of integrals per pose. Once the explicit inequalities below hold for the entire time range, it produces one continuous family that has all four scalars exactly constant, with computable costs in both rolling directions, the pointwise common metric, the initial diameter and both displacement tests. It does not require inverting a discretized surface equation, and the three length cuts can be fixed marked curves even without symmetry. We do not assume or infer that the pointwise error then vanishes.

## Inputs and four rows

Consider a $C^2$-continuous motion of a fixed closed material surface by $C^2$ embeddings $X$ with three fixed regular closed material curves. At a pose write $I$ for the four positive integrals, in order area and the three lengths. Choose target values $I^*$ independent of time. Fix a physical scale $s>0$ and put $q_i=X_i/s$, $i=1,2,3$. Use a positive bound $m_i\ge\sup|q_i|$. For $w=(a,b)\in\mathbb R^6$ make the actual ambient change
$$
             Y_i=X_i+a_i X_i+b_i X_i^3/(3s^2).
$$
It preserves every coordinate mirror. Take each row of $J$ to be the **normalized** integral of the following six functions, with the indicated original measure.
$$
  (p_1,p_2,p_3, q_1^2 p_1,q_2^2 p_2,q_3^2 p_3),\qquad
  p_i=
  \begin{cases}
       1-N_i^2 & \text{on the surface with unit normal } N,\\
       T_i^2 & \text{on a curve with unit tangent } T .
  \end{cases}
$$
Thus each row is divided by its own $I_\alpha$. Indeed the derivative of the ambient map is diagonal with entries $1+h_i$, $h_i=a_i+q_i^2 b_i$. For length the norm ratio is the norm of the diagonal map on $T$. For area use the cofactor on $N$, whose $i$-th component is multiplied by $(1+h_j)(1+h_k)$ with the other two indices. Linearizing the four exact integral ratios gives precisely $J$.

For mirror circles in the three orthogonal coordinate planes with nonconstant projections onto both axes of their planes, the three length rows on the first three columns are automatically independent. After ordering by omitted axis the matrix has zero diagonal and positive off-diagonal entries. Its determinant is the sum of the two positive triple products. After eliminating those columns, only **one** of the remaining three area entries need be nonzero. This provides a scalar test for the extra freedom beyond the three lengths.

At each pose take $P=J^T(JJ^T)^{-1}$ when $J$ has full rank, or any continuous right inverse. Put $d_\alpha=I_\alpha^*/I_\alpha-1$. Use row vectors $P_i$, with indices $1,\ldots,6$, and the following bounds, evaluated at the two endpoints $z=0,m_i^2$ for each axis:
$$
 \begin{aligned}
 D&=\max_{i,z}|(P_i+zP_{i+3})d|,&
 B&=\max_{i,z}\|P_i+zP_{i+3}\|_1,\\
 L_0&=\max_i m_i|P_{i+3}d|,&
 L_1&=\max_i m_i\|P_{i+3}\|_1 .
 \end{aligned}
$$
Bounds above the true maxima suffice. In particular if $m_i\le m$, $\|P\|_\infty\le C$ and $\|Pd\|_\infty\le c$ in induced and vector max norms, use $D=(1+m^2)c$, $B=(1+m^2)C$, $L_0=mc$, $L_1=mC$. All bounds can be taken uniformly.

## Fixed point on four numbers

Suppose there are $\eta\ge0$ and $\delta\ge0$ such that
$$
 D+B\eta\le\delta\le .01,\qquad
                3.1\delta^2\le\eta,\qquad 6.3 B\delta<1.             \tag{1}
$$
Then there is an exact correction of the form $w=P(d+e)$, $\|e\|_\infty\le\eta$. For any $w$ in that range, $\max|h_i|\le\delta$ throughout the entire coordinate box by linear interpolation. Let $E(w)$ be the four ratios $I(Y)/I(X)$ minus the constant vector of ones and $Jw$. Write $l=2\delta+\delta^2$. The norm on a segment from a unit vector to a vector at distance at most $l$ has second derivative operator norm bounded by $1/(1-l)$. Hence
$$
 \|E(w)\|_\infty
       \le \delta^2+\frac{l^2}{2(1-l)}\le 3.1\delta^2 .
$$
This counts the quadratic cofactor entries separately. The corresponding length estimate uses only $\delta^2/(2(1-\delta))$. For a change in $h$ of max norm one, the cofactor vector varies at rate at most $2(1+\delta)$ and its nonlinear part at rate at most $2\delta$. The differential of the norm changes by at most $l/(1-l)$. The sum
$$
              2\delta+2(1+\delta)l/(1-l)\le 6.3\delta
$$
bounds the differential of the pointwise remainder. Again the length bound is smaller. Taking normalized integrals proves the same bounds on the ratios. The map $e\mapsto-E(P(d+e))$ preserves the closed box and contracts it by (1), so iteration from zero solves the exact equations. After $n$ steps the error in max norm is at most $\eta(6.3B\delta)^n$.

For uniform bounds the convergence is uniform over the entire parameter range. The correction is continuous in time in $C^2$, since the coefficients are continuous and only an ambient cubic is applied. Every pose already meeting its targets remains unchanged. The indicated least Euclidean norm right inverse commutes with permutations of the three ambient axes and the corresponding permutation of the rows, and sign reflections leave the squared data unchanged. Hence exchange-related poses stay related for invariant targets and a common scale.

## Pointwise and global costs

Writing $g_X,g_Y$ for the pullbacks, one has
$$
      (1-\delta)^2 g_X\le g_Y\le(1+\delta)^2g_X,\qquad
      D(Y_0)\le (1+\delta) D(X_0).
$$
Thus an original uniform relative Gram budget $\epsilon$ against one fixed $g$ can be increased to $(1+\epsilon)(1+\delta)^2-1$ without changing $g$. For any original reach lower bound $R>0$ a new one is
$$
 R'=\frac{(1-\delta)^2}{(1+\delta)/R+2(L_0+L_1\eta)/s}.              \tag{2}
$$
In fact the ambient map $\Phi$ has Hessian operator norm bounded by $H_*=2(L_0+L_1\eta)/s$ on the box, by its diagonal entries. Every original chord $p'-p$ maps to a chord of length at least $(1-\delta)|p'-p|$, by the positive lower slopes of the coordinate functions. This proves injectivity, and the lower derivative bound proves immersion. Against any new unit normal $\nu$ at $\Phi(p)$ the linear chord term has absolute product bounded by $(1+\delta)|p'-p|^2/(2R)$ because $D\Phi(p)^T\nu$ is an original normal. Here we used both original rolling inequalities. The Taylor remainder adds at most $H_*|p'-p|^2/2$. This proves the chord inequalities at (2), which imply the stated reach by comparing squared distances at any two nearest feet. No separation cutoff or extra local curvature hypothesis is needed.

Finally write $u_t=\delta_t\max_M|X_t|$, allowing the pose's own bound on $|h_i|$. The ambient change vanishes at zero, so displacement is at most $u_t$. Each of the marked minimax discrepancy and the unmarked rigid Hausdorff discrepancy between times 0 and $t$ decreases by at most $u_0+u_t$, by the two triangle inequalities for every rigid placement separately. For an antipodal axis witness one can instead evaluate the two scalar cubics at the marked coordinates, often with a smaller loss. If the marked bound is strict at the exchanged endpoint and a three-mirror axis intercept immediately before it assumes infinitely many different values on every such tail, both strict tests hold at a common time. Indeed the [finite placement result](./R940-three-material-reflections-give-the-exact-marked-optimum-and-allow-a-sign-changing-waist.md#finitely-many-placements-within-an-unmarked-congruence-class) permits only finitely many of these values for a congruent image.

## How the integral test enters a refinement

One may use this operation for discrete positions or separately on an entire sequence of motions. With fixed target integrals from the same material metric, uniformly bounded $B,L_1,m_i,1/s$ and right inverses, and uniform original error $\epsilon\to0$, the area ratios to that metric lie in $[1-\epsilon,1+\epsilon]$ and the length ratios lie between the square roots of these endpoints. In particular $d=O(\epsilon)$ uniformly, so $D,L_0=O(\epsilon)$ and one may take $\delta=2D$, $\eta=3.1\delta^2$ for all sufficiently small errors with $D$ a uniform upper bound. The correction also has vanishing Gram and tube costs. Conversely the four integral equalities alone give no rate on the original pointwise error. The integral and operator-norm tests on an individual set of time labels only give a conclusion there.

The inputs for the physical disk calculations use dimensionless positions $q$ and unnormalized area vector $c$ or curve velocity $v$. Thus the seven integrands per row before the final normalization are the mass $|c|$ or $|v|$ and
$$
 p_i\,\mathrm{mass}=|c|-c_i^2/|c| \quad\text{or}\quad v_i^2/|v|,
 \qquad q_i^2 p_i\,\mathrm{mass}.
$$
A common scale factor per integral cancels in its row. These are exactly the columns needed for (1), with no finite differentiation of reparametrizations or triangulated lengths.
