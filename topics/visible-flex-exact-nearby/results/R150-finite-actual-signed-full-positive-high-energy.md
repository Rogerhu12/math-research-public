# R150 finite. Actual signed bulk coercivity beyond mode 192 on the entire positive interval

Public run [46258877786/1, job 141333721827](https://github.com/Rogerhu12/math-research-public/actions/runs/46258877786/job/141333721827) completed the [full-family positive-body test](../notes/2026-11-29-R150-finite-unbounded-positive-signed-energy-contract.md) on all 4650 original closed physical body cells and all 3594 original interfaces. It combines these cells with the actual true-root collar. The [reader](../scripts/fourfold_codazzi_finite_signed_unbounded_positive_energy.py) has SHA256 \texttt{91c7262f2f7955ee22446971596740dd5c09a8343e83f7ee362a9e1b5e855bbf}. Its full compressed coefficient input SHA256 is \texttt{1f3e5fa630f39a667a96102f103ac8977d00e580f698a83904f361c5a05c6f3c}; the historical parts and whole bytes were verified before the new arithmetic. The signed row-chain SHA256 is \texttt{82318b49f530e19f6a2e163b09f5c476ed8acd6a70ebdc8a839e9613f7b3e0c2}. The complete scientific output SHA256 is \texttt{31d1202c4e0838ebae2039eb86b17b14b2680c6905ba8f7882d96942e6312375}.

For the actual real degree96 family, all $|\delta|\le10^{-8}$, on $a=r_*\le r\le25/8$, use the single profile $\gamma=1/64$ and $t=r-a$ of the contract. Every angular mode $j\ge193$, with $M=4j$, obeys the complete quadratic-form lower
$$
 Q'+A_{\ge193}^*Q+QA_{\ge193}\ \ge\
 \bigoplus_{j\ge193}\operatorname{diag}
 \left(.9315921 M,\ .00110696(1+Mt)\right).
\tag{1}
$$
This is the whole continuous radial interval and all unbounded positive frequencies. Equation (1) is a simultaneous two-component form lower for arbitrary superpositions of frequencies. It is not a collection of independent diagonal-mode tests. It includes the variable angular multiplication and ordered primitive with the true intermediate projection. The complementary modes, including the independent mean, remain in the source of the projected evolution.

The worst signed body cells for the first line below were 2066 and 2992, respectively. The values in the table are outward relaxations. All rows use the same globally continuous profile.

| First retained mode | $c_u$ lower | $c_v$ lower | Complete complementary-to-high raw crossing upper |
|---:|---:|---:|---:|
| 193 | .9315921 | .00110696 | 108.009 |
| 257 | .9315934 | .00265601 | 136.060 |
| 385 | .9315941 | .00386521 | 192.237 |
| 769 | .9315944 | .00424390 | 361.028 |
| 4097 | .93159449 | .00425754 | 1824.889 |
| 65537 | .93159449 | .00426038 | 28854.315 |

For $n=193$ the exact outward dyadic $c_v$ is $304281293/274877906944$ and $c_u=256074093927/274877906944$. The full source crossing is at most $14844547574481/137438953472$. The weaker coefficient $c_v$ controls $\sigma_{193}$ in the [physical root/exterior receiver](R150-finite-actual-physical-Robin-and-root-signed-flux.md). Its body coefficient $2(9/8)^2/\sigma_{193}$ is below 2287. More explicitly, writing $Y=P_{\ge193}x$, $F_H=\|P_{\ge193}f\|$ and $X_L=\|P_{<193}x\|$ in ordinary radial/angular $L^2$, one obtains on the original two-end graph
$$
 {1\over2}\int_a^{25/8}\sum_{j\ge193}
 \left[.9315921M |u_j|^2+.00110696(1+Mt)|v_j|^2\right]\,dr
 +\|M^{-1/6}v_{\ge193}(a)\|^2+.080345\|v_{\ge193}(25/8)\|^2
$$
$$
 \le 2287(F_H+108.009X_L)^2+
 12.45D_R^2+\sum_{j\ge193}\min(4,67M^{-1/3})|s_j|^2+J_\Phi .
\tag{2}
$$
Here $s$ is the true normalized stable root input, $D_R$ is the full raw exterior estimate with all lower-frequency, independent height, Robin and mean inputs, and $J_\Phi$ is the sum of the before-minus-after fluxes at all physical jumps. The linked receiver proves these terms with their actual source ordering. For a larger first-mode cutoff the corresponding paid table row can be substituted directly.

With the other global profiles, $\gamma=1/32$ first passed among the tested cutoffs at $n=4097$, while the sufficient principal bound for $\gamma=1/8,1/16$ was unpaid starting at cell 1859. The first tested $n=97,129$ did not yield full positivity with any of these four profiles. All these numerical outcomes stay separate from actual invertibility of the corresponding projected differential equations. This result pays high energy and two physical trace receipts for the original degree96 family, leaving the remaining modes and their feedback, affine jumps and independent means in the matching problem.
