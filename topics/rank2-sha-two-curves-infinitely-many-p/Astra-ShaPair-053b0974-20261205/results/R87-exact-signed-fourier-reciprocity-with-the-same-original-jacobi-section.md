# R87. Exact signed Fourier reciprocity with the same original Jacobi section

**Status.** Proved intermediate result. The formula retains the original scalar, all cell signs, and all logarithmic weights. Nonvanishing of the required principal sum is still unproved.

This uses the [R85 definitions and global integrality](R85-the-original-signed-fourier-cells-as-a-bounded-height-opposite-division-tower.md), the [R85 individual complex bound](R85-supplement-a-uniform-house-bound-for-every-original-signed-cell.md), and the original R45 annular identity. Equations (3) and (4) referenced below are the genuine moment formula of R85 and its house supplement, respectively.

This strengthens the pointwise house estimate. For each sufficiently large split $p$ there are generators $S_j\in E'[\bar\pi^j]$ and scalars $c_{d,p,j}$ such that for every residue class $a\bmod p^j$, with zero interpreted by $P(O)=0$,
$$
          \bar\pi^j m_{a,j}=c_{d,p,j}\,P^{\mathrm{op}}_{\rm ar}(aS_j).
                                                                            \tag{5}
$$
Here $P^{\mathrm{op}}_{\rm ar}$ is formed by the *same* signed $P_d$ of R43 through its smooth ordinary formal specialization at the opposite embedding. Equivalently it is the original algebraic torsion normalization given by the four Gaussian multiplications applied with $\bar\pi$. The constants lie in a fixed finite subset of $K^\times$, independently of $p,j$. They have complex absolute value one and, for the generators specified below,
$$
    c_{d,p,j+1}=\varepsilon_{d,p}\, c_{d,p,j},\qquad
                     \varepsilon_{d,p}=(p/d)\in\{1,-1\}.                   \tag{6}
$$
For instance, the square root of a complete toric Gram matrix is not being chosen separately at each $a$. All entries and phases in (5) are in the original field of definition.

**Finite-dimensional rotation.** Continue the notation of the house proof. The construction
$$
 G_\alpha F(w)=V_0((\bar\alpha/\alpha)w)
$$
defines a linear isometry of the original degree-$D=4d$ theta space into itself, for every input in that space; the defining chirp $4c=D B/A\bmod q$ is independent of the section. To check that no flat character is left at frequency zero, compute the constant in $W_{h+kv}V_0$ for $h+kv\in\Lambda'$. It is $\exp(\pi i k(2ck-l)/q)$ with $l=qD\operatorname{Im}(\bar h v)$. We have $q\mid 2ck-l$; the quotient is even since $q$ is odd and $l$ is even. Thus the constant is one. The norm equality is precisely the orthogonality proved above.

On the finite Heisenberg operators one has
$$
         G_\alpha W_{h/D}=W_{r h/D}G_\alpha,\qquad
         r=\alpha/\bar\alpha\bmod 2D\mathcal O_K,\quad h\in\Lambda.          \tag{7}
$$
The parameter on the right is taken modulo $2\Lambda$; a change by $2\Lambda$ gives exactly the same operator on this space. To see (7), moving $W_{h/D}$ past $W_{bv}$ in $V_0$ gives $W_{h/D}V_a$ with $a=-\operatorname{Im}(\alpha h)$. Select $k\in2\Lambda$ such that $\bar\alpha\mid h+Dk$, possible by coprimality. Then $D\operatorname{Im}(\alpha k)\equiv a\bmod q$, so $V_a=W_k V_0$. The Weyl composition $W_{h/D}W_k=W_{h/D+k}$ has no sign because $k\in2\Lambda$. Upon rotating coordinates its index numerator is $h'=(\alpha/\bar\alpha)(h+Dk)\in\Lambda$, congruent to $r h\bmod2D$. This proves (7).

The degree-$D$ theta space on this elliptic curve has dimension $D$. Its $W_{1/D}$ and $W_{i/D}$ give a primitive $D$th-root commutator; their unitary eigenvalues consequently come in one cyclic orbit of length $D$ with one-dimensional eigenspaces. Their common commutant consists only of scalars. Hence $G_\alpha$ depends **projectively** only on $r$, and if $r=1$ it is scalar. Two such operators with the same $r$ differ by a scalar of modulus one, by isometry. At this stage the fixed original $F$ itself has not been assumed an eigenvector.

**Which opposite point is evaluated.** Fix a complex embedding and compatible $Q_j,\zeta_j$ as before. Write $Q_j=k_j/\alpha_j\pmod\Lambda,\ \zeta_j=e_{p^j}(t_j)$, with $\alpha_j=\pi^j$ and $k_j,t_j$ rational unit residues modulo $p^j$. Since $pQ_{j+1}=Q_j$, one has $k_j\equiv\bar\pi_\pi k_{j+1}\bmod p^j$, where $\bar\pi_\pi$ is the chosen image of $\bar\pi$ in $\mathbf Z_p$; also $t_{j+1}\equiv t_j\bmod p^j$. Choose $h_j\in\Lambda$ with
$D\,\operatorname{Im}(\alpha_j h_j)\equiv t_j k_j^{-1}\bmod p^j$, and set
$$
 S_j=(\alpha_j/\bar\alpha_j)h_j\pmod\Lambda.
$$
Its numerator over $\bar\alpha_j$ is congruent to
$2i D^{-1} t_j k_j^{-1}\bmod\bar\alpha_j$: for $m+in=\alpha_jh_j$, $m+i_0n=0\bmod q,\ i_0=B/A$, and its image at $\bar\alpha_j$ is therefore $2 i n$. Hence $S_j$ is a generator, independent of the lift $h_j$. The compatibility just obtained for $k_j$, with conjugate Gaussian reduction on the opposite line, gives
$$
                p S_{j+1}=[\bar\pi_\pi^2\bmod p^j]S_j .
$$
Indeed $r_{j+1}\equiv\pi r_j\bmod\bar\alpha_j$ for the numerator $r_j$ of $S_j$. The other factor $\pi$ comes from $p/\bar\alpha_{j+1}=\pi/\bar\alpha_j$, and multiplication by the rational residue $\bar\pi_\pi^2\bmod p^j$ is multiplication by $\pi^2\bmod\bar\alpha_j$.

After the frequency reindexing $a\mapsto a\,t_j/k_j$, the identity $W_{a h_j}V_0=V_{a\,t_j/k_j}$ gives
$$
 |\bar\pi^j m_{a,j}|=\|(G_{\alpha_j}F)(aS_j)\|_{\rm theta}.
$$
The norm is $\|H(w)\|_{\rm theta}=\exp(-\pi D|w|^2/2)|H(w)|$. Now use the *actual* annular identity of R45 before taking absolute values:
$$
       \bar\pi^{j+1}m_{p a,j+1}
           =\varepsilon_{d,p}\,\bar\pi^j m_{[\bar\pi_\pi^2 a],j}.
$$
The compatibility of the opposite generators shows that the two adjacent transforms $G_{\alpha_{j+1}}F,\ G_{\alpha_j}F$ have the same theta norm on every point of $E'[\bar\pi^j]$. As $j$ tends to infinity along **each** residue modulo the order of $\pi/\bar\pi\bmod2D$, the transforms on either side stay fixed up to a scalar of modulus one. The union of these division grids is dense in the complex torus because the grid spacings are $p^{-j/2}$. The two fixed sections thus have equal norms everywhere. Their quotient has constant modulus away from the zero set, so it is a constant of modulus one. For the zero residue class modulo that order the relevant operator is already scalar by (7). Passing round the finite residue cycle proves that $G_{\alpha_j}F$ itself is a scalar of modulus one times the *original* $F$ for every $j$.

**Restoring the phase and field.** The representative $w=(\alpha_j/\bar\alpha_j)a h_j$ of $aS_j$ has integral squared norm $|a h_j|^2$. For any opposite torsion point with such a representative, its arithmetic value is exactly $e^{-\pi D|w|^2/2}F(w)$. Indeed the earlier modulus leaves a unit phase $\tau$. For every Gaussian $\beta\equiv1\bmod\bar\alpha_j$, comparison with $R_\beta^P$ and the exact doubled-lattice translation gives
$$
       \tau^{N\beta-1}=\exp\!\left(i\pi D\,\operatorname{Im}(\beta)|w|^2\right)=1 .
$$
The four opposite choices used in the Bézout proof have exponent gcd one. This proves the assertion at every nonzero $aS_j$, including nonprimitive points; at zero the section vanishes. In the equality $W_{a h_j}V_0=V_{a\,t_j/k_j}$, evaluation at zero thus restores the genuine phase on that opposite value, leaving only the common unit scalar from $G_{\alpha_j}$ times $\bar\alpha_j/|\alpha_j|$. This proves (5) at the complex embedding. As both sides are algebraic, it is an algebraic identity for the points and scalar so obtained. The Galois permutation of all $m_{a,j}$ agrees with that of the true opposite values, so the quotient $c_{d,p,j}$ is fixed by $G_K$ and belongs to $K$ (all nonzero points in that grid have nonzero values). The annular relation and the compatibility of $S_j$ now give (6) as an exact algebraic equality.

Finally, at every finite place $v\ne\bar\pi$, $E'[\bar\pi^j]$ reduces injectively on a good model (passing to a fixed extension for the old bad places). This includes $v=\pi$: the opposite endomorphism is an étale isogeny there, or its connected $p$-divisible complement supplies this assertion. For primes away from $p$ it follows from prime-to-residue-characteristic torsion. Among the $\varphi(p^j)$ distinct reductions of primitive points one therefore avoids the fixed effective divisor $\overline D_P$, of fixed degree $D$, once $p$ is large. The exact intersection formula proved above gives $v(P_{\rm ar}^{\rm op}(aS_j))=k_v-d e_v$ at that point. The integrality of $C\bar\pi^j m_{a,j}$ bounds $v(c_{d,p,j})$ uniformly below, by zero outside the fixed denominator support and fixed bad places. At the remaining place $\bar\pi$, all primitive points are in the formal group, with parameter valuation $1/\varphi(p^j)$: this follows in the integral multiplicative formal coordinate by $\zeta_{p^j}-1$. The fixed leading order four of $P$ with unit coefficient gives $v_{\bar\pi}P_{\rm ar}^{\rm op}(aS_j)=4/\varphi(p^j)<1$. Since $c_{d,p,j}\in K$ has integral valuation there, its valuation is again nonnegative by integrality. The norm-one identity $c_{d,p,j}\overline{c_{d,p,j}}=1$ pairs valuations so the fixed-place bounds are two-sided. Only finitely many fractional ideals and then only finitely many Gaussian unit multiples can occur. This proves the uniform finite ambiguity. In particular inserting (5) into the genuine moment formula (3) leaves a single fixed old Jacobi section on the opposite division group, with all cells and every logarithmic weight retained.

**Verification.** Root and dedicated overall reviewer independently checked the complete Weyl phases, finite Heisenberg intertwining, the coherent opposite generators, the finite-residue-cycle density argument, the arithmetic phase at nonprimitive points, and every finite-place bound. The scalar conclusion uses the full algebraic equality and Galois covariance; equality of complex absolute values alone would not suffice.
