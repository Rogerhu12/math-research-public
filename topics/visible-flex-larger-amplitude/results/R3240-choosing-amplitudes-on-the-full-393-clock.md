# R3240. Choosing the material amplitudes by the full interval price on the 393 clock

Keep the R3204 coefficient lists and the R3228 simultaneous geometry proof. At every knot take $H_k$ equal to the minimum of the extended multipliers over all layers touched by the time hat, and take zero for the identically zero word. The permissible values include $\min(1,H_k)$, the R3228 selection. A larger geometric multiplier can make the Gram error worse at a neighboring time. This comparison retains a whole path of choices.

## All control matrices on an edge

For a $g_*$-unit direction use the R3188 notation and express all added fields in nanounits. Let $P_j$ denote the unmodified $P$ Gram error in ppb, elevated from degree twelve to nineteen in the interval. Let $B_j$ denote the degree-eighteen controls of $-2T_P$. Put
$$
 D(X)=-2dX_0\cdot dV_X,\qquad
 q(X,Y)=10^{-9}(dh_X\,dh_Y-dV_X\cdot dV_Y)
$$
where $X_0=F_0$ and $X,Y$ are unscaled physical words at the left and right endpoints. Use the initial unit direction for every derivative. For respective multipliers $u,v$ on these words the control at index $0\le j\le19$ is
$$
 \begin{aligned}
 C_j(u,v)={}&P_j+
 \frac{19-j}{19}u\big(D(X)+B_jh_X\big)+
 \frac{j}{19}v\big(D(Y)+B_{j-1}h_Y\big)\\
 &+\frac{(19-j)(18-j)u^2q(X,X)
 +2j(19-j)uvq(X,Y)+j(j-1)v^2q(Y,Y)}{342}.
 \end{aligned}
$$
Omit out-of-range slope indices with zero coefficient. The identity follows from Bernstein multiplication by the two affine weights and their three pair products. In particular the mixed term is present even when the two scalar choices are made independently.

Write $E_k(u,v)$ for the maximum of the operator norms of these twenty matrices over the proposal labels. The program may replace some small contributions by upper estimates. At a label and index take the largest operator norm of the affine part at the four corners of $[0,H_k]\times[0,H_{k+1}]$. Add the absolute operator bounds of the three quadratic terms at their respective largest amplitudes. Every matrix norm on this rectangle is at most the sum by convexity and the triangle inequality. If the sum is at most $.35$ ppb, apply it to every state pair. Otherwise use the actual matrix norm at each pair. The resulting array bounds the finite comparison in exact arithmetic. Its floating implementation guides the proposal only.

## A path minimizing the largest entry

Partition the 97 incident intervals of R3204 into maximal consecutive lists. On each list include all multiples $jH_k/8$, $0\le j\le8$, and the R3228 multiplier at each knot. Each boundary knot has only the zero state. Set $d_0(0)=0$ at the start of the list, using local numbering. The recurrence
$$
 d_{k+1}(v)=\min_u\max(d_k(u),E_k(u,v))
$$
gives the smallest attainable maximum ending at each state. Indeed every path to $v$ has a penultimate state $u$, and any optimal path to $u$ can be followed by this last edge. In a second pass discard edges above the final optimum and minimize the sum of remaining costs along a path with the same endpoints. Recover the states by back substitution.

Keep the R3228 choice on lists with gains at most $.00001$ ppb. Use the $(253,131,.253)$ grid enlarged with the direct comparisons of R3228. At each of full and half step sort those comparisons by value and add the coordinates of the eighteen highest distinct observed contacts to the tensor product.

## A common decision for both spatial grids

Recompute the held intervals incident to changes. The R3228 proof and R3204 exterior cover permit reuse of all other records. Restore the original spatial coordinate lists for this replay. On changed intervals retain the R3204 two grids, degree-nineteen prices and five direct tests without the $.35$ screen.

For each connected list compare the R3228 amplitudes and the proposed path. For each option consider the five further multipliers $0,1/4,1/2,3/4,1$ common to the list. All test results are available from the replays. At zero use the original degree-twelve controls and the five directly sampled values. Minimize first the maximum control price over both grids and all intervals of the list, then the analogous maximum of the direct samples. Resolve exact ties by preferring the original accepted amplitudes and then the smaller factor.

Both ends of each list are zero, so the chosen factors can differ on separate lists. The result is a single physical position at every knot shared by consecutive intervals. The control maximum in this selection is no larger than that of any of the ten options used on the whole active set with its unchanged exterior. The fields stay within the simultaneous geometry bounds of R3228. The grids influence the choices, so their prices still need spatial enclosure for any continuum conclusion.

## Results on the 392 physical intervals

The [calculation](https://github.com/Rogerhu12/math-research-public/commit/7101aaedbff3f26f10c646acaf1732f86cdaac45) in [job 151084598214](https://github.com/Rogerhu12/math-research-public/actions/runs/49115454811/job/151084598214) recomputed 28 incident intervals on each spatial grid and reused the other R3228 prices. In the following table all prices are rounded upward in ppb. Each row names the two boundary knots. The proposal columns use the enlarged grid, and the last two columns take the larger value on the two original grids for the selected path.

Knots | Old proposal price | Best proposal price | Selected path | Controls | Direct
---|---:|---:|---|---:|---:
8–37 | .731649 | .731185 | New | .747050 | .747050
143–158 | .845776 | .845776 | R3228 | .845757 | .845757
169–181 | 1.067272 | 1.020803 | New | 1.020803 | 1.000237
183–198 | 1.114064 | 1.012135 | New | 1.012135 | 1.012135
200–212 | .964726 | .963795 | New | .963795 | .963795
218–232 | .916124 | .916124 | R3228 | .916124 | .916124

All six use the further multiplier one. The other 295 intervals retain their common exterior price below $.808152$. In particular the shift at knot 188 to one half removes the old partition maximum of $1.05286511$ ppb to eight decimals. The complete comparison gives

Grid | R3228 controls | Selected controls | R3228 direct | Selected direct
---|---:|---:|---:|---:
Shifted | 1.011181 | 1.011181 | 1.011154 | 1.011154
Partition | 1.052866 | 1.020803 | 1.052866 | 1.012135

On the shifted grid the largest control still occurs in interval 190. On the partition grid it has moved to interval 174, where the sampled maximum is only $1.000237$ ppb rounded up. Intervals 189 and 190 instead give the largest direct comparison there. Thus the combined control price decreases while one grid keeps its former peak.

Artifact 16678497605 records the proposed state indices and the complete comparison. The SHA-256 values of the choice file and the replay file are respectively

* `1a3bff404e854a0ba151380d79bf04b574a2585cc44a91f4eac722d5334e5b4e`
* `8f653704d35be2902d2c766104333aac95a04f74b225e3a2a9b8577ed93f69d1`
