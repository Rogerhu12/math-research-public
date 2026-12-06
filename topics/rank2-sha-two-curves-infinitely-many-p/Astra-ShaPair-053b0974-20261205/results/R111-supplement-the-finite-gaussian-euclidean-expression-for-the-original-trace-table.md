# The finite Gaussian Euclidean expression for the original trace-one table

Retain the notation, original Jacobi functions $f_d$, and nonzero constants $s_d,c_d$ of the common-minor calculation. Write

$$

 h(z)=\sum_X b_X U(z-X),\qquad f_d(z)=c+\sum_Y e_Y U(z-Y),
 \qquad G(z)=(U(z)^2-x(z))/2.

$$

Here $X$ runs through the eight nonzero $3$-division points with $b_X=w(-X)$, and $Y$ comes from the actual old Jacobi divisor, of weights $-\gamma_b,+\gamma_b$ at $-Y_b,T_0-Y_b$. Keep repeated labels with their multiplicities. Both residue sums vanish. For the allowed $Q$ the complete $h$-sum at $\lambda$-division is zero. This removes $c$ before taking any reciprocal trace.

Choose a least-length nonzero Gaussian lift $u$ of the angular multiplier modulo $\lambda$. Starting with $a_{-1}=\lambda,\ a_0=u,\ A_{-1}=0,\ A_0=1$, put

$$

 a_{i+1}=a_{i-1}-k_i a_i,\qquad A_{i+1}=A_{i-1}-k_i A_i

$$

for Gaussian nearest quotients $k_i$, stopping with $a_{L-1}$ a unit and $a_L=0$. Write $Z_i=a_i X-A_i Y$. Then

$$

 \frac{C_d(u)}{s_d}
 =\sum_{X,Y} b_X e_Y
 \left(\sum_{i=0}^L(-1)^{i+1}U(Z_i)U(Z_{i-1})
 +\sum_{i=0}^{L-1}(-1)^i\overline{k_i}G(Z_i)\right).                    \tag{1}

$$

A zero $Z_i$ in the interior is interpreted by combining its two incident edges and replacing their sum, with signs included, by $(-1)^{i+1}k_i\,DU(Z_{i-1})$. Its vertex term is zero. There are no adjacent zero vertices. The formula involves only a fixed finite alphabet of products $U(R)U(S)$ and values $G(R),DU(R)$ at nonzero old torsion points. Coefficients of this alphabet are Gaussian integers, including the stated old residue multipliers as part of each fixed letter.

For precision, apply the R104 three-leg identity (4) for the completed Kronecker function $K(z,t)$ to

$$

 K(z-X,s t)\,K(a_i z-A_i(Y+y),s v_i)\,
                   K(a_{i-1}z-A_{i-1}(Y+y),s w_i),
 \qquad t+\overline{a_i}v_i+\overline{a_{i-1}}w_i=0 .

$$

Use the same Euclidean reciprocity as in R104: the old argument at every step keeps its matching $A_i$; the spectral pair changes by $(v_i,w_i)\mapsto(w_i,v_i+\bar k_i w_i)$. The sum of residues gives the two division traces with their denominators $a_{i-1},a_i$ and the third leg at $X$. At the terminal unit the last term has the same formula with $i=L$ by the exact CM-unit covariance of $K$. Expand $K=s^{-1}t^{-1}+U+s tG+\cdots$. In the initial complete $\lambda$-trace the single-leg terms vanish by the two zero residue sums, so its constant coefficient is exactly $C_d(u)/s_d$. In the third legs the two intermediate $G$-coefficients combine to $(-1)^i\bar k_i$ since $w_{i+1}/v_{i+1}=v_i/w_i+\bar k_i$. The first and last $G$ terms depend on just one of $X,Y$ and are killed. Finally take the *constant* in $y$ at $\bar y=0$, after summing the two edges if $Z_i=0$. Indeed $U(-A_i y)=-1/(A_i y)+O(y^3)$, while $Z_{i+1}=Z_{i-1}$ and the difference of the two neighboring regular factors has leading term $-k_i A_i y\,DU(Z_{i-1})$. The result is the replacement stated after (1). At a zero vertex $A_i\ne0$ since otherwise the determinant $\pm\lambda$ makes $a_i$ a unit (an interior remainder has magnitude smaller than $|\lambda|$), which cannot kill $X$. Adjacent zeros would force $\lambda X=\lambda Y=0$ by the same determinant; the endpoints $\lambda X$ and $-A_LY$ are also nonzero. This proves (1), including collisions. Its relative predecessor, R104 (5)–(6), used a double-pole second derivative, an extra derivative in $y$ and a full rational division grid. Here the actual simple-pole functions, primitive axis, and the trace-one zero of the complete $h$-sum are retained.

For $u=1$ there is a single quotient $k_0=\lambda$. The two endpoint terms range over a fixed set and $X-Y$ is always nonzero. Comparing (1) with the exact diagonal trace from the common-minor calculation on an unbounded sequence of admissible primes gives

$$

                    c_d=\sum_{X,Y} b_X e_Y\,G(X-Y)\ne0 .

$$

The coefficient of this parabolic term is nonzero for each of the two original old markings. In particular a representation by bounded finite-state endpoint terms alone, or by a weight-zero finite-type cocycle vanishing on the full old congruence translation subgroup with bounded endpoint terms, cannot give the same values: on this single translation family such a cocycle is bounded, whereas here the growth is proportional to $\sqrt Q$. The calculation does not identify a cuspidal Bianchi symbol.

Finally every ratio $r_i=|a_{i-1}|/|a_i|$ with $i=0,\ldots,L-1$ is at least $\sqrt2$, and their product is $|\lambda|$. Consequently $\sum r_i\le |\lambda|\,L\,2^{-(L-1)/2}\ll|\lambda|$ and $\sum (1+|k_i|)\ll|\lambda|$. Formula (1) proves the original uniform pointwise bound $|C_d(u)|\ll_d\sqrt Q$; the nonzero diagonal shows this order is attained on both curves. These are the same integral $C_d(u)$ as in R109 and no denominator depending on the Euclidean quotients has been introduced. The formula and its growing principal minors do not decide the low angular moments modulo the study prime.


The common-minor calculation cited above is [R111](R111-a-common-growing-minor-of-the-original-one-axis-correlations.md). The exact three-leg identity used here is the already registered [R104](R104-gaussian-euclidean-reciprocity-for-the-original-torsion-trace.md), with the constant coefficient and the two original simple-pole factors specified in this proof.
