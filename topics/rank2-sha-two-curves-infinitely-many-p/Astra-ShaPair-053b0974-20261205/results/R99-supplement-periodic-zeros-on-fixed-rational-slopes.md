# Periodic exact zeros on every fixed rational slope of the original paired trace

Use the full trace $U_j(c)$ and its Gaussian normalization $W_j(c)=\bar\pi^{-j}U_j(c)$ from R99. Choose nonzero relatively prime rational integers $t_1,t_2$ and put
$$
c_*=\frac{219t_2}{137t_1},\qquad D_*=4(137t_1^2+219t_2^2).
$$
Exclude the fixed primes dividing $2D_*t_1t_2\cdot137\cdot219$ and the original old exceptions. For every remaining split study prime $p=\pi\bar\pi$ and every positive $j$ for which $(\bar\pi/\pi)^j\equiv1\bmod 2D_*\mathbf Z[i]$, the actual unit label $c_*\bmod p^j$ satisfies
$$
U_j(c_*)=W_j(c_*)=0 .
$$
Thus every multiple of the exponent of $(\mathbf Z[i]/2D_*\mathbf Z[i])^\times$ works for every such $p$. For any fixed finite collection of rational slopes one may take one common multiple and remove the union of their fixed exceptional sets.

Use the common connected generator and root of unity for both signed measures. The opposite-generator construction of R87 determines the opposite generator for degree $D_d=4d$ by a common primitive residue multiplied by $D_d^{-1}$: in its notation $\alpha_jh_{d,j}\equiv(2i/D_d)t_j/k_j\bmod\bar\alpha_j$. Hence $D_{137}S_{137,j}=D_{219}S_{219,j}$ in the opposite cyclic group. After changing its common generator by a unit the ordered pair $(S_{137,j},c_*S_{219,j})$ is $(t_1S,t_2S)$. Reindex the **complete** sum over $a\bmod p^j$ by the unit taking $S$ to $1/\alpha$, where $\alpha=\bar\pi^j$. This reindexing also preserves $a=0$.

On the common doubled period lattice define the genuine section
$$
 F_*(z)=P_{137}(2\Omega t_1 z)P_{219}(2\Omega t_2 z).
$$
The two original weights add after multiplication by $t_1,t_2$, so $F_*$ has degree $D_*$, the exact doubled-lattice Weyl multiplier, and $F_*(0)=0$. The product of the two arithmetic chirps in R99 (3) is exactly the degree-$D_*$ chirp: writing $\alpha=A+iB$, its coefficient satisfies $4AC\equiv D_*B\bmod p^j$. The original row phases are constants independent of $a$. Consequently $U_j(c_*)$ is their fixed nonzero scalar times $\sqrt{p^j}$ times the value at zero of the one-dimensional normalized Weyl transform of $F_*$. Rotating the transformed argument fixes zero.

R87 (7) proves, for every vector of this degree-$D_*$ theta space, that the rotated transform intertwines the Weyl generators at indices $h/D_*$ and $(\alpha/\bar\alpha)h/D_*$ modulo $2\mathbf Z[i]$. Under the stated congruence the two generators agree. Their commutant is scalar by the irreducible finite Heisenberg action. The transform therefore has zero value at the origin. Only the common congruence class of this one-dimensional operator is used; the stronger R87 eigenvector property of the separate original $P_d$ is not required for their product. The conclusion concerns a specified full correlation cell. The principal Mellin coefficient sums over all unit labels.
