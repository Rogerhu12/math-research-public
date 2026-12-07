# R163, third supplement — The four individual off-axis neighbours at 5 carry the full original angular row

Fix the positive-function Brandt vector $\Phi$ with $T_5\Phi=4i\Phi$ from [R108](R108-supplement-the-primitive-gaussian-brandt-vector-and-exact-calibration.md). Take any good prime $Q\equiv1\pmod8$, $Q\ne137$, name $i_Q^2=-1$, and use slope $y\in\mathbf P^1(\mathbf F_Q)$. In the original angular marking the logarithm is $-j(y)$ on nonzero finite slopes; the extra factor $i_Q$ disappears in $G_Q=\mathbf F_Q^\times/\mu_4$. Write $F(y)$ for the value of $\Phi$ on the corresponding $Q$ neighbour, and $F_z(y)$ for its value at the simultaneous neighbours $y,z$, where $z\in\mathbf P^1(\mathbf F_5)$ and $i_5=2$. At all other places use the original test. This gives actual integral values: choose a Hurwitz generator of the joint right ideal, use its inverse at the original old places, and evaluate the signed R108 table. Write
$$
 H=\sum_{y\ne0,\infty}F(y)[y],\qquad L_z=\sum_{y\ne0,\infty}F_z(y)[y]
 \quad\text{in }\mathbf Z[i][G_Q].
$$
These slope measures count the four individual representatives. The original $H_Q$ counts two lifts on each inverse angle, hence $H=2H_Q^\#$ in this convention. In particular the sign and factor converting the first moments are fixed for all slices.

Put $A=1+2i$ and $r=\bar A/A\bmod\bar\pi_Q$ with the designated embedding. The individual pieces satisfy
$$
 L_\infty=[r]H,\qquad L_0=-[r^{-1}]H,\qquad
 4L_z=(4i-[r]+[r^{-1}])H\quad(z=1,2,3,4).                    \tag{1}
$$
Both omitted endpoint values $F_z(0),F_z(\infty)$ vanish individually. In particular, under every original odd-primary logarithm the moment of each of these four slices is $i$ times the moment of the one-prime measure, with the same orientation in both.

To prove the four-slice assertion, use the rational $1+i$ as in [R108, §4](R108-one-value-brandt-pair-for-the-original-137-resolvent.md). Its matrix rotates both split slopes by $-i_Q,-i_5$. On removing it by left rational translation the test at $2$ lies on the full toric line, including the uniformizer. At $137$ the action is the original toric eigencharacter, and the two factors cancel by the global character law. At all other passive finite places it is an integral unit. Thus the four rotations act diagonally on the literal double-neighbour table without a residual sign. Modulo $\mu_4$ on $Q$, all four new off-axis slices agree. For $A=1+2i$, the two integral Gaussian generators of the horizontal ideals at $5$ are $A,\bar A$. The first acts on the $Q$ slope by $r$, the other by $r^{-1}$. The first is the infinity direction at $5$. At $2$ these generators are torus units, and at $137$ their signed first-column factors for the inverse are $(1-2\cdot37\mid137)=+1$ and $(1+2\cdot37\mid137)=-1$. This proves the two horizontal terms. Summing all six directions is the original positive $T_5$ at every fixed $Q$ slope. This proves (1). The augmentation of $H$ is zero by R108, so the derivative of either horizontal translate acquires no constant term. This gives the stated relation of moments without dividing by a nonunit for any odd study prime.

At the level of $5$ alone, the four off-axis values are equal by the same rotation. Both horizontal values are multiples of $\Phi(1)=0$. The full sum is $4i\Phi(1)=0$, so each value vanishes. A horizontal neighbour at $Q$ is likewise a Gaussian generator; removing it only rotates the $5$ directions, up to an old toric scalar. This proves the two individual endpoint vanishings. Consequently, for a norm-$5$ representative $n$ of $z$, the omitted endpoints in the R163 chart, $n_Q^{-1}0,n_Q^{-1}\infty$, have zero weight individually with the actual translated old test. The change of affine frame in [R163](R163-two-labelled-ends-and-the-hecke-equations-for-the-original-angular-products.md) therefore contributes no partial-mass correction.

There is a precise reason that a second application involves other angular data. At $5$ put $v=K_5$, the base vertex, and let $\mathcal A$ be the apartment of the marked split torus $T$. A first off-axis neighbour has data $(T;(0,\infty)_Q;n_5v)$. On left translating by $n^{-1}$ the torus becomes $n^{-1}Tn$, the endpoints become $n_Q^{-1}(0,\infty)$, and the $5$ vertex becomes $v$. The evaluation now has left argument $n^{-1}$ at the old places, equivalently the original function is evaluated with these old translates. The distance between $v$ and $n_5^{-1}\mathcal A$ is one. For example, with $n=\left(\begin{smallmatrix}1&2\\-2&1\end{smallmatrix}\right)$ of norm five, the matrix of the transported Gaussian rotation at $5$ is
$$
 n^{-1}\begin{pmatrix}1+i&0\\0&1-i\end{pmatrix}n
    =I+\frac{i}{5}\begin{pmatrix}-3&4\\4&3\end{pmatrix}.
$$
Its determinant is a $5$-adic unit, and its off-diagonal entries have valuation $-1$. It sends $v$ to a sibling at distance two. It cannot permute the five forward neighbours of $v$ among themselves. The relative torus unit quotient on these children is $(1+5\mathbf Z_5)/(1+25\mathbf Z_5)$ of order five. The bubble of five has a known sum: the full $T_5$ sum, minus the backtracking path with central character $(5\mid137)=-1$. Thus its total first moment is $4i\cdot iM+M=-3M$ for parent off the apartment, where $M$ is the initial moment.

This distinction is visible on the ray used in R163. At $p=13$, $Q=3329$, $i_Q=1600$, take the logarithm with respect to $3$, use weight $-\log_3 y\bmod13$, and retain all four $Q$ representatives as above. Here $\lambda_Q=25+52i\equiv-1\bmod13$, $(Q\mid137)=-1$, and $\log_3(13)\equiv2\bmod13$. Both components of the initial moment are zero, and all six depth-one moments are zero. For the parent $z=1$ choose $i_{25}=7$, and label its five children by their primitive image slope in $\mathbf P^1(\mathbf Z/25)$. Their actual moments are
$$
\begin{array}{c|ccccc}
 z\bmod25&1&6&11&16&21\\ \hline
 \mathrm{Re}&12&6&3&6&12\\
 \mathrm{Im}&12&7&0&6&1
\end{array}
\quad\text{in }\mathbf F_{13}.
$$
Each row sums to zero and has a nonzero component in the augmentation subspace for the order-five child group. The [exact checker](../scripts/brandt137-one-step-at-five.mjs) reconstructs the 3312-state Brandt table, tests (1) on every $G_Q$-coefficient at eight primes, and enumerates all thirty primitive norm-$25$ neighbours before computing this table. This example tests the implication from vanishing of the two particular moments at the stated prime. It makes no assumption on the $13$-primary Tate–Shafarevich group and gives no conclusion on its finiteness.
