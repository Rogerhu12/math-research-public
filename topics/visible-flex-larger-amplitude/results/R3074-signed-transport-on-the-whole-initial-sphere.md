# R3074. Center the signed transport cost on the thirteen-position sphere

**Proved.** On the R2698 initial sphere, for every unit tangent, the R3058 price in ppb satisfies
$$
 -16.26<T<12.28 .
$$
Consequently the uniform cost of changing reference falls below $14.271$ ppb, with no change to the prescribed maps. Use exactly the last R3058 dilation with these two endpoints, i.e. squared scale $(1-1.99\cdot10^{-9}(1-s))^{-1}$.

**Enclosure.** The disk follows from R3054's disk bound $10^9|W|<1.622$ and R2830. On the shoulder put $U=dA_1$, $H=d^2 A_1$, $w=10^9W$, $G=U^TU$. By R3058 the directional numerator with denominator $G$ is the matrix
$$
 J=2(n\cdot w)(n\cdot H).
$$
The sign is independent of orientation. Use part 0 of [Run 49049955465 source](https://github.com/Rogerhu12/math-research-public/commit/a8526c570d87dd82a12785325fa49849bbbdd5f7), the initial row of R2698 at zero. The report digest is

    5013c367412986c82df84fe94d0157f0eaac69556ac3d8af9f940fa24ac9014c

On each of 460 common radial cells work on $[-1,1]$ times a quadrant, with reflections elsewhere. Use the R2710 jet coefficients, retaining powers 0 through 24, and the exact polynomial patch for $w$. Take the grid reported for the cell. Choose the two scalars $l,u$ by the grid generalized eigenvalues as in the script, then directly bound the least ordinary eigenvalue of **both** $uG-J,J-lG$ at all nodes by their common minimum $m$ from below. Thus no accuracy of a generalized eigensolver is assumed.

For one coordinate let $(f,r,e),(h,b,a),(w_0,x,y)$ bound the norms and first and second derivative norms of $U,H,w$ there. Use Euclidean norms of entrywise absolute coefficient sums, counting the mixed Hessian twice in quadrature. The weights for derivatives are $j,j(j-1)$ in radius and $j,j^2$ in angle. Intersect $w_0$ with 3.54 by R3054. Subtract half the sum of the two mesh steps times their respective $r$ from the least nodal singular value reduced by $10^{-7}$, obtaining $s_0>.22884$. Differentiating $U^T n=0, |n|=1$ twice gives
$$
 |n'|\le n_1=r/s_0,\qquad |n''|\le n_2=e/s_0+3n_1^2.
$$
Put $D=n_1w_0+x$, $L=n_2w_0+2n_1x+y$. For either matrix its second derivative norm is at most
$$
 2\max(|l|,|u|)(fe+r^2)
 +2\left[Lh+2D(n_1h+b)+w_0(n_2h+2n_1b+a)\right].
$$
Thus with $P$ the sum of these bounds times the corresponding squared steps divided by eight, enlarge $[l,u]$ at each end by
$$
 10^{-5}+\max(0,1.00001P-m+.0001)/s_0^2.
$$
Indeed tensor linear interpolation is convex at every point, and $G\ge s_0^2 I$.

Here is explicit arithmetic slack. First use the retained polynomial arrays with the stored binary coefficients as exact. The program's positive mass bounds include factors $1+10^{-10}$ or larger and additive $10^{-10}$ or larger, covering sums of at most $25\cdot184$ products. The component contractions use dyadic radial nodes and trigonometric entries checked within $2^{-52}$ by balls. With jet masses below 25 and 150 and component patch masses below 1000, the R2654 dot bounds on lengths 25 and 184 give errors below $10^{-10},10^{-9},10^{-8}$ in $U,H,w$. These also cover returning to the true arrays at any point, since the discarded tail is below $10^{-18}$ per harmonic and coefficient exports cost at most $2^{-52}$ relative plus $2^{-130}$ absolute. No tail derivative is used. At the nodes the induced normal error is below $10^{-8}$ by the singular bound and orthogonal projection, including the rounded cross product and normalization. Thus the Gram contribution costs less than $10^{-6}$ at multipliers below 22, and the two normal factors cost less than $.00004$ in $J$ using $|w|<3.54$. The ordinary symmetric two-by-two eigenvalue formula, additions and mesh remainder fit the remaining $.0001$ reserve and $1.00001$ enlargement. Off the nodes only the array replacement is needed, with the same total budget, or simply combine its error with nodal error before dividing by $s_0^2$. The last lower and upper extrema reported after enlargement are above $-16.250$ and below $12.269$. This proves the stated looser interval.

**Whole movies.** Apply R3054 with R3085 on the entire extended interval, using the dilation above after transport. It is one at $s=1$, in particular on the whole accurate arc and at zero. Elsewhere the scale is between 1 and $1+2\cdot10^{-9}$, so all available tube bounds persist. At the final image this changes either optimal displacement by less than $10^{-8}$ by centering at its symmetry center and using the R2151 positional bounds. Thus $\delta_{\rm mat}>.6628>.2D'_0$ and $\delta_{\rm E}>.0645$. No assertion of monotone waist motion on the rescaled joins is required.

In the R3054 peak inequalities replace its transport allowance by 14.271, multiplying the comparison factors as there, with the same pre-transport bound $16.201$ on R3085's two chords. The first three drops persist and the last two give, in ppb,
$$
 E'_8>552>534.28>E'_{\rm middle}>307>55.28>E'_{\rm fine},
 \qquad
 E'_8>552>364.28>E'_{16}>111>30.48>E'_R .
$$
These bounds hold for the ten and thirteen prescribed positions. The rational ten-position version retains the all-time tube. Tolerance outside the accurate part is still open.
