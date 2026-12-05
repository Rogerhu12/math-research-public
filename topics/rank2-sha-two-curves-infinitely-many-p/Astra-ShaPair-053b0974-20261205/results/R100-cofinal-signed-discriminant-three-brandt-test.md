# The signed crossed trace on a fixed definite quaternionic set of discriminant three

Use the original Jacobi sections and every sufficiently large ordinary $p=\pi\bar\pi$ of R85, R87 and R99. Put $D_1=4\cdot137,D_2=4\cdot219$, $D=\operatorname{diag}(D_1,D_2)$, $K=\mathbf Q(i)$ and $G=\operatorname{SU}(K^2,D)$. There is a fixed complex-valued function $f$ on the finite set $G(\mathbf Q)\backslash G(\mathbf A_f)/K_0$ and an integer $J>0$ independent of $p$. Identify $G(\mathbf Q_p)$ with $\mathrm{SL}_2(\mathbf Q_p)$ using the Gaussian component $X$ at $\bar\pi$. For $J\mid j$, put $s=(\bar\pi/\pi)^{j/2}$ and write $s_+$ for its $X$-component. Set
$$
 g_c=\begin{pmatrix}p^{-j}&0\\(137/219)c\,p^{-j}&1\end{pmatrix},
 \qquad d_c=s_+g_c\operatorname{diag}(\det(s_+g_c)^{-1},1).
$$
The last diagonal matrix is an integral unit. For every unit class $c\bmod p^j$,
$$
 W_j(c)=C_0c_{137,p,j}c_{219,p,j}\,f((d_c)_p).                 \tag{1}
$$
Here the scalars are exactly those in R87 (5) and R99, a fixed finite subset of nonzero Gaussian numbers. They are constant in these cofinal depths for fixed $p$ since $J$ is even. Equation (1) preserves the phases of the separate summands. It gives a globally normalized algebraic integral test on the sampled vertices, including the fixed clearing scalar $C_0$.

**The group and the fixed old section.** The group is the reduced-norm-one group of $B=(-1,-30003)$. Matrices with rows $(a,-(D_2/D_1)\bar b)$ and $(b,\bar a)$ have determinant $N(a)+(D_2/D_1)N(b)$, and $D_2/D_1$ has square class $30003$. The algebra is ramified at infinity and at $3$. At other odd nonsplit places the valuation of the second parameter is even, while $73,137$ split in $K$. At $2$ the odd unit $-30003\equiv1\bmod4$ is a Gaussian local norm.

In rational real/imaginary Schrödinger coordinates the old finite vector and the vacuum are
$$
 \phi_f(x)=\sum_{b\in\mathbf Z^2/D\mathbf Z^2}c_b\,{\bf1}_{b+D\widehat{\mathbf Z}^2}(x),
 \qquad \phi_\infty(x)=\exp(-\pi x^tD^{-1}x).
$$
The $c_b$ are determined by the actual $F(z)=P_{137}(2\Omega z_1)P_{219}(2\Omega z_2)$:
$$
 F(z)=e^{\pi z^tDz/2}\sum_{n\in\mathbf Z^2}
 c_{n\bmod D}\,e^{-\pi n^tD^{-1}n+2\pi i n^tz}.
$$
Indeed the real integral periods give Fourier expansion after removal of the displayed Gaussian. The imaginary periods give periodicity modulo $D$ after extraction of $e^{-\pi n^tD^{-1}n}$. This uses both signed old sections. These analytic Fourier coordinates need no separate assertion of algebraicity. The algebraic normalization on the entire fixed finite set is discussed below.

Use the adelic Weil representation and $\Theta(\phi)=\sum_{x\in\mathbf Q^2}\phi(x)$. For the hermitian plane and the skew-hermitian line giving $\operatorname{Im}\langle\, ,\,\rangle_D$, fix a global unitary splitting. In the standard construction take a unitary Hecke character of $K$ restricting to $\omega_{K/\mathbf Q}$, and its square for the other group; the unitary Gaussian CM character of the base elliptic curve is a choice unramified away from $2$. For the exact existence and automorphy used here see Borade, Franzel, Girsch, Yao, Yu and Zelingher, *On tori periods of Weil representations of unitary groups*, Selecta Math. 31 (2025), article 49, §4.1 and §4.1.1 (the displayed splitting-character restrictions and the tensor product immediately following), https://doi.org/10.1007/s00029-025-01047-4 . Define $f(g)=\Theta(\omega(g)(\phi_\infty\otimes\phi_f))$ on $G$. Its archimedean Gaussian spans an invariant line under the compact unitary subgroup, so $\operatorname{SU}(2)$ fixes it. The weight on the definite group is zero. Take $K_0$ to be the stabilizer of the actual finite vector in the integral compact group. Equivalently shrink to a sufficiently deep fixed principal level at $2,3,73,137$. This level is open by smoothness; at all good places the unramified lattice model fixes its spherical vector. Definiteness gives the finite double quotient. Minimal conductor is not required.

**The signed local insertion.** For rational $u=t+iv$ the Fourier formula gives the finite Heisenberg action associated to $W_u$:
$$
 \rho_\ell(u)\phi(x)=\psi_\ell\big(-t^t(x-Dv/2)\big)\phi(x-Dv).
$$
Here $\psi_\infty(y)=e^{2\pi iy}$ and the adelic additive character is trivial on $\mathbf Q$. Expand $W_uF$, change the frequency from $n$ to $n+Dv$ and apply this product formula. All factors away from $p$ fix the actual old vector for the translates in R99: there $t,v$ are integral and all $D_\nu$ are divisible by four, including at the dyadic place.

At $p$ split $V_p=X\oplus Y$ into its two Gaussian eigenspaces. Pass to the Schrödinger model on $X$, taking the spherical vector to the indicator of $L=\mathbf Z_p^2$. The space fixed by the self-dual integral Heisenberg lattice is one-dimensional on both sides, and its phase can be chosen once. Now $X$ acts by translations and $Y$ by dual modulations. R99 (3) is a normalized sum of $q=p^j$ translates with its original quadratic chirp. Its output is fixed by the local Heisenberg lattice in R99 (4): reindexing $a\mapsto a+k$, the vanishing of the coefficient linear in $a$, and evenness of the remaining sign are Weyl identities before point evaluation. The Weyl scalar at $p$ for rational $h,w$ equals the one in R99 by additive reciprocity and triviality at the other finite places. Invariance for the global lattice gives local invariance by density. This local lattice is $L'\oplus(L')^\perp$, where
$$
 L'=L+\mathbf Z_p p^{-j}(1,(137/219)c)=g_c L .
$$
The ratio is $t_{219}/t_{137}=137/219$ from the doubled-lattice opposite-generator construction of R87. Modulations give support in $L'$ and translations make the value constant there. At $x=0$ only $a=0$ contributes since the $q$ translation displacements lie in distinct $L$-cosets. The constant is exactly $q^{-1/2}$ for every $c$. If $T_g\phi(x)=|\det g|_p^{-1/2}\phi(g^{-1}x)$, the new vector is precisely $T_{g_c}{\bf1}_L$. R99 gives
$$
 W_j(c)=C_0c_{137,p,j}c_{219,p,j}\frac{\sqrt q}{\bar\pi^j}
 \Theta(\phi_\infty\otimes T_{g_c}\phi_p\otimes\phi_f^p).        \tag{2}
$$
The two local model changes on either side of the insertion are inverse.

**Removing the determinant component and the archimedean scalar.** In rational coordinates $(t_\nu,v_\nu)$ use the auxiliary $\mathrm{SL}_2$ acting by the same matrix on each pair. Its oscillator is the genuine global binary quadratic Weil representation, since the quadratic space has even dimension. Its theta functional is invariant under the rational group. For a diagonal element the local Schrödinger action is the half-density times the quadratic character of the signed determinant. At good places $\mathrm{SL}_2(\mathbf Z_\ell)$ fixes the spherical vector. These are the binary Weil formulas in Wei Zhang, *Weil representation and Arithmetic Fundamental Lemma*, Ann. Math. 193 (2021), p. 933, (11.1), https://doi.org/10.4007/annals.2021.193.3.5 . The signed determinant has square class $-D_1D_2$.

For rational $s\in K^1$, scalar multiplication by $s$ belongs to this auxiliary $\mathrm{SL}_2(\mathbf Q)$. At $p$ an integral determinant-one basis change diagonalizes the scalar torus: its two eigenlines are complementary modulo $p$ because $2i$ is a unit, and an eigenvector may be scaled by a unit to fix the determinant. Use this change for the split polarization above, identifying the translation space with the original $X$-components in both coordinates. If $s_+$ is a square, the quadratic factor in (11.1) is one, so the operator is $T_{s_+ I}$. At infinity the scalar on $\phi_\infty$ is $s$. Indeed the infinitesimal circle rotation is
$$
 \sum_{\nu=1}^2 \left(\frac{D_\nu}{4\pi i}\partial_{x_\nu}^2+
                         \frac{\pi i}{D_\nu}x_\nu^2\right).
$$
Its commutators with $-2\pi i x_\nu$ and $-D_\nu\partial_{x_\nu}$ give the positive rotation of $(t_\nu,v_\nu)$. This is the symmetrically ordered quadratic Weil generator, also obtained by differentiating the two unipotent actions in (11.1). Each Gaussian factor has eigenvalue $i/2$.

Choose a modulus $M$ supported at the old primes sufficiently deep that norm-one $s\equiv1\bmod M$ fixes the old components in this auxiliary group, by smoothness. Take $J$ divisible by $4\exp((\mathbf Z[i]/M)^\times)$. For $J\mid j$, $s=(\bar\pi/\pi)^{j/2}$ is a square, fixes these old components, and is compact at every other finite place except $p$. Rational theta invariance gives
$$
 \Theta(\phi_\infty\otimes T_{g_c}\phi_p\otimes\phi_f^p)
 =s\,\Theta(\phi_\infty\otimes T_{s_+g_c}\phi_p\otimes\phi_f^p).
$$
The right integral factor in $d_c$ fixes the spherical vector. On the split special unitary group the chosen Weil splitting is the literal $T_g$: the ratio of the two Heisenberg intertwiners is a character of the perfect group $\mathrm{SL}_2(\mathbf Q_p)$. Finally $s\sqrt q/\bar\pi^j=1$. This proves (1).

**Every value on the fixed finite set has an arithmetic normalization.** If needed shrink $K_0$ by a fixed torsion-free principal level at an odd old place (for example $73$); this does not change $f$. Fix one good split study prime $p$. Strong approximation for the simply connected group $\mathrm{SL}_1(B)$ away from $p$ (Voight, *Quaternion Algebras*, GTM 288, 2021, Theorem 28.5.3, [published chapter](https://doi.org/10.1007/978-3-030-56694-4_28), applied with $S=\{\infty,p\}$ since $B$ splits at $p$) identifies the finite adelic set with $\Gamma\backslash\mathrm{SL}_2(\mathbf Q_p)/\mathrm{SL}_2(\mathbf Z_p)$, where $\Gamma$ consists of rational elements integral with the stated level away from $p$. This is the even-vertex class set of the Bruhat–Tits tree. The full quotient graph is finite and connected. The second type also has finitely many classes because every such vertex neighbors an even vertex. Discreteness gives finite stabilizers; the auxiliary torsion-free congruence kills them. Thus the quotient, with directed edges and their reverses retained, is a finite bipartite $(p+1)$-regular graph.

For completeness all its even vertex classes occur among the $d_c$ with $J\mid j$. Their radial paths from the standard vertex run through the branches whose initial slope has both coordinates nonzero. Choose any one such first edge. All ensuing non-backtracking continuations are represented by slope lifts of that fixed residue, because the sphere is the projective-line lattice description used above; homothety by $s_+$ leaves the tree vertex unchanged. On the finite quotient directed edges let the transition matrix choose uniformly among the $p$ continuations other than the reverse. It is doubly stochastic. If an eigenfunction with eigenvalue of modulus one is nonzero, the equality case in contraction of the squared Euclidean norm shows that the outgoing values permitted after each incoming edge coincide. Any two outgoing edges at a vertex can follow some common incoming edge since the valence is at least three. Thus the eigenfunction depends only on the initial vertex, and at adjacent vertices its values differ by the fixed eigenvalue. Connectedness gives only the two simple possibilities $+1,-1$. All other eigenvalues have modulus strictly less than one, and the powers of the stochastic matrix are bounded. The powers of each parity therefore equidistribute among directed edges of the corresponding type. In particular every even vertex occurs along this cone at every sufficiently large even depth, including arbitrarily large multiples of $J$.

For this single fixed $p$ the common factor $b_*=C_0c_{137,p,j}c_{219,p,j}$ is constant on $J\mid j$. R99 and (1) now show $b_* f$ takes values in the original finite Gaussian alphabet on the entire finite quotient. This proves algebraicity and one global denominator for the fixed function; it does not require separate algebraicity of individual archimedean Fourier coordinates. Conversely the fixed source is nonzero: R45 and R49 show each $M_d$ is a nonzero series by evaluation at positive weight $p-1$. If all the sampled values vanished, the cofinal argument below would make their product the zero measure.

**The actual torus sum and the cofinal criterion.** For $a\in\mathbf Z_p^\times$, left multiplication by $t(a)=\operatorname{diag}(a,a^{-1})$ sends the slope to $a^{-2}c$. The two determinant-one representatives of the same lattice differ on the right by $\mathrm{SL}_2(\mathbf Z_p)$. Thus with $\kappa=1+p$ and $\Delta=\mu_{p-1}$ the coefficient of the actual $w_j$ at logarithmic label $x\bmod p^{j-1}$ is
$$
 C_0 c_{137,p,j}c_{219,p,j}
   \sum_{\delta\in\Delta} f\big((t(\kappa^{-x/2})d_\delta)_p\big).
$$
This formula keeps the full tame sum and both square classes.

Write $P$ for projection to a parent and $\mathrm{Inf}$ for the unnormalized inflation of the bilateral supplement. For $j\ge2$ put $S_m=P^m w_{j+m}$. The Hecke identity and $P\mathrm{Inf}=p$ yield
$$
 S_0=w_j,\quad S_1=(\bar\pi+\epsilon\pi) w_j-\epsilon\,\mathrm{Inf}\, w_{j-1},
 \qquad S_{m+2}=(\bar\pi+\epsilon\pi)S_{m+1}-\epsilon p S_m .
$$
At the chosen $\pi$-adic place the roots are $\bar\pi$ (unit) and $\epsilon\pi$ (nonunit). It follows that
$$
 \lim_{m\to\infty}\bar\pi^{-m} S_m
  =\frac{\bar\pi w_j-\epsilon\mathrm{Inf}\,w_{j-1}}{\bar\pi-\epsilon\pi}.
$$
If the sampled $w_{j+m}$ belong to the $r$-th augmentation ideal along $J\mid j+m$, that closed local integral ideal contains this limit. The denominator is a unit, and the numerator in the cell formula of the bilateral supplement is a unit times the principal level-$j$ cell measure. This proves that every cell table belongs to the same augmentation power. Passage to the bounded measure detects $T^r$. Conversely $M_\times\in T^r$ gives full global augmentation divisibility at every level by the bilateral supplement. Thus the sampled fixed definite test detects exactly this sum of orders. Simultaneous infinite usual primary groups imply the fourth augmentation condition. The first nonzero order of the resulting fixed-vector arithmetic pairing across the study primes remains to be determined.
