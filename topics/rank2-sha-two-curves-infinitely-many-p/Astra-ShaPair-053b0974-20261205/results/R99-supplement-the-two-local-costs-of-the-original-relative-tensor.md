# Both local denominator exponents of the original relative tensor

Fix a sufficiently large good Gaussian split $p=\pi\bar\pi$ and $1\le h\le3<p-1$. Use the two actual Jacobi rows and all phases of R85, R87 and R99, the [bilateral supplement](R99-supplement-bilateral-integral-primitives-of-the-original-principal-tree.md), commit `86f03d7da63db9da790886e3a09c6267629175a1`, and the [three-direction supplement](R99-supplement-three-compatible-directions-and-original-primitive-size.md), commit `dec11b176db6ae62a3b501f0baab027943cd6468`. Put $L_j=K(E'[\bar\pi^j])$, $F_j=L_j^{\Delta}$, $\Delta=\mu_{p-1}$, $N_j=p^{j-1}$, $G_j=\operatorname{Gal}(F_j/K)=C_{N_j}$, $K=\mathbb Q(i)$. The chosen study place is $\pi$. The totally ramified place of $L_j$ is $\bar\pi$. Label the wild quotient by $\sigma=\kappa=1+p$. Write $Q_j=Q_{j,h}$ for the unique augmentation-zero solution over $K$ of $\prod_{i\le h}(\sigma^{\beta_i}-1)Q_j=w_j$, for any three compatible $\beta_i\in\mathbb Z_p^\times$. All the estimates of denominator exponents below are uniform in this triple.

### The actual relative tensor and its right action

For $F=F_j,\ G=G_j$ use the étale isomorphism
$$
 F\otimes_K F\longrightarrow\prod_{g\in G}F,\qquad a\otimes b\longmapsto(a\,g(b))_g.
                                                               \tag{1}
$$
Its diagonal $G$-invariants identify with $K^G$. Write $x_f$ for the invariant tensor with coordinate function $f:G\to K$. This is the actual original tensor for $f=w_j$. Indeed in $L_j\otimes L_j$ start with
$$
 C_0\bar\pi^{-j}\sum_{a\bmod p^j} B_{137,a,j}\otimes B_{219,a,j}.
$$
The exact permutation law of R85, with the R87 normalization of both rows, makes this diagonally invariant. Its value at $g_c$ in (1) is $W_j(c)$, including the terms with $p\mid a$. Apply $\sum_{\eta\in\Delta}1\otimes\eta$. By diagonal invariance the result is fixed under $\Delta$ separately in both factors. It lies in $F_j\otimes F_j$ and is precisely $x_{w_j}$, with the unaveraged tame sum.

The three triples selected one $p$ at a time can be implemented by the same three elements of the Galois group of the full CM torsion field, acting only on the right tensor factor. At $\bar\pi$ the inertia image is all local units on the connected axis by R85/R99, is trivial on its étale complement, and is trivial on torsion of order prime to $p$ by good reduction. The global image therefore contains each individually supported local-unit factor, and its closedness includes their full product. Take the connected coordinate of $\tau_i$ to be $\kappa^{-\beta_i(p)}$ and all other coordinates to be 1. In (1), $1\otimes\tau_i$ sends $f(g)$ to $f(g\tau_i)$. The minus sign agrees with the coefficient shift of left multiplication by $\sigma^{\beta_i}$ in the group ring. Hence application of the three global right differences, or their first $h$ factors, carries $x_{Q_j}$ to $x_{w_j}$. This construction concerns the tensor before multiplication. Ordinary diagonal Galois action fixes its $K$-valued coordinate function.

Let $a_v(f)$ denote the least nonnegative integer $a$ such that a uniformizer to the $a$-th power times $x_f$ belongs at $v$ to the tensor order $\mathcal O_F\otimes_{\mathcal O_K}\mathcal O_F$. The valuation at either place over $p$ has $v(p)=1$. Write
$$
 P(T)=M_{137}((1+T)^{-1}-1)M_{219}(T),\qquad r=\operatorname{ord}_{T=0}P .
$$
This bounded series has integral $\mathbb Z_p$-coefficients: it is the principal measure with the $K$-valued unit cells of R99. Each factor is nonzero. For example the full moment of weight $k=p-1$ is $\Omega^k P_{d,k}\ne0$ by the original all-weight calculation R49. Removing $p\mathbb Z_p$ multiplies it by $1-\epsilon_{d,p}\bar\pi^{-1}(p/\bar\pi^2)^k$ by R45/R87. The second term has complex absolute value $p^{-1/2}$. This unit-restriction moment belongs to the principal branch since $p-1\mid k$.

For fixed $p$ and all sufficiently large $j$, the two costs are
$$
 \begin{split}
 a_{\bar\pi}(Q_j)&=j+O_p(1),\\
 a_{\pi}(Q_j)&=0\quad (r>h),\\
 j-1-v_\pi(C_0[T^r]P)\ \le\ a_{\pi}(Q_j)&\le j-1\quad (r\le h).
 \end{split}                                                       \tag{2}
$$
The original double-bad hypothesis gives $r\ge4$. Other configurations can also satisfy $r>h$.

### The ramified-place cost

The different exponent of $F_j/K$ at $\bar\pi$, for the uniformizer valuation upstairs, is
$$
 d_j=jN_j-\frac{N_j+p-2}{p-1}.
$$
Indeed the full Lubin--Tate layer has different exponent $j(p-1)N_j-N_j$ by R99, and $L_j/F_j$ is tame of degree $p-1$ and different exponent $p-2$. Hence the integral trace ideal of $F_j/K$ for $j\ge2$ is $\bar\pi^{j-1}$. Write the group-ring operator $D_f(y)=\sum_g f(g)\,g(y)$. If $\bar\pi^a x_f=\sum u_i\otimes v_i$ is integral locally, (1) gives
$$
 \bar\pi^a D_f(y)=\sum_i u_i\operatorname{Tr}_{F_j/K}(v_i y)
      \in \bar\pi^{j-1}\mathcal O_{F_j},\qquad y\in\mathcal O_{F_j}.        \tag{3}
$$
The eigenvalues of $D_f$ are $\widehat f(\chi)=\sum f(g)\chi(g)$ for all characters, by the normal basis theorem. The integral matrix in (3) forces $v_{\bar\pi}(\widehat f(\chi))\ge j-1-a$.

For a faithful $\chi$ of $G_j$, inflation of the parent vector has zero Fourier coefficient. Thus
$$
 \widehat w_j(\chi)=C_0\bar\pi^j P(\chi(\kappa)-1).
$$
Let $\mu,\lambda$ be the Weierstrass invariants of $C_0P$ at $\pi$, and $e_j=\varphi(N_j)$. For all large $j$, the unique term of lowest valuation in the distinguished polynomial at a faithful root gives $v_\pi\widehat w_j(\chi)=\mu+\lambda/e_j$. The R99 bilateral identity $\bar w_j=\eta_{p,j}[\rho] w_j^\#$, with the actual $\rho=-219/137$ and $\eta_{p,j}$ from a fixed finite set of $p$-units, gives the same valuation at $\bar\pi$. Indeed complex conjugation on $K(\mu_{N_j})$ exchanges the two places and takes this Fourier value into a unit times itself. Every $\chi(\sigma^{\beta_i})-1$ has valuation $1/e_j$. Formula (3) therefore gives
$$
 a_{\bar\pi}(Q_j)\ \ge\ j-1-\mu-(\lambda-h)/e_j .                         \tag{4}
$$

For the upper bound we record the integral order that acts on $\mathcal O_{F_j}$. For $1\le m<j$, put $e=p^{j-m}$. The different in $F_j/F_m$, divided by $e$, is
$$
 d_j/e-d_m=(j-m)N_m+(1-e^{-1})(p-2)/(p-1).
$$
Its floor is $(j-m)N_m$. Consequently $e^{-1}\operatorname{Tr}_{F_j/F_m}$ carries $\mathcal O_{F_j}$ into $\mathcal O_{F_m}$. The averaging idempotents onto every intermediate field and their successive differences all preserve the local lattice. They cut the group algebra into its rational primitive-conductor components $K_{\bar\pi}(\mu_{p^u})$ for $0\le u\le j-1$. On each, the image of the integral cyclic generator algebra is the full local integer ring, since $K_{\bar\pi}=\mathbb Q_p$. Thus the maximal order of the entire local group algebra preserves $\mathcal O_{F_j}$.

At every nontrivial character of order $p^u$, the integral values of $w_j$ give $v_{\bar\pi}\widehat Q_j(\chi)\ge-h/\varphi(p^u)>-1$, and the trivial Fourier value is zero. Therefore $\bar\pi D_{Q_j}$ belongs to this maximal order and sends the lattice into itself. Under $a\otimes b\mapsto (y\mapsto a\operatorname{Tr}(by))$, the endomorphism lattice corresponds exactly to $\mathcal O_{F_j}\otimes\mathfrak D_{F_j/K}^{-1}$. Since $d_j/N_j\le j$, we obtain $a_{\bar\pi}(Q_j)\le j+1$. If $r>h$, all coordinates of $Q_j$ are integral, so $D_{Q_j}$ already preserves the lattice and the upper bound improves to $j$. Together with (4) these statements prove the first line of (2).

### The étale-place gain

At $\pi$ the finite algebra of opposite division is unramified, so (1) identifies its integral tensor order with the product of the integral coordinate rings. In particular $a_\pi(Q_j)$ is exactly the common coordinate denominator exponent at this place. If $r>h$ the bilateral integrality theorem gives zero cost.

For the other case use $T=\sigma-1$ and the local ring $\mathbb Z_p[G_j]$. Up to degree $h$, all nonconstant coefficients of $(1+T)^{N_j}-1$ are divisible by $N_j$, and its linear coefficient is $N_j$. Thus $I_j/I_j^{h+1}$ has basis $T,\ldots,T^h$ over $\mathbb Z_p/(N_j)$, by triangular elimination with leading unit after factoring $N_j$. In particular $N_j w_j\in I_j^{h+1}$; all $U_b=(\sigma^b-1)/(\sigma-1)$ for $p\nmid b$ preserve $I_j$ unimodularly. The canonical mixed primitive has denominator at most $p^{j-1}$.

If $r\le h$, let $z_j$ be the class of $w_j\in I_j^r$ in $I_j^r/I_j^{r+1}$, written in the basis $T^r$. Here $r\ge1$ by the original vanishing of both unit masses. R99 stabilization gives
$$
 z_j=C_0\bar\pi^j[T^r]P+\epsilon\pi z_{j-1}\pmod {p^{j-1}}.               \tag{5}
$$
Indeed a lift realizing inflation is multiplication by $\sum_{t=0}^{p-1}\sigma^{tN_{j-1}}$, which multiplies this leading coefficient by $p$. The ambiguity modulo $N_{j-1}$ disappears modulo $N_j$ after this multiplication. Starting with the trivial first level, (5) equals $C_0\bar\pi^j[T^r]P\sum_{k=0}^{j-2}(\epsilon\pi/\bar\pi)^k$ modulo $p^{j-1}$; the sum is a unit. If $p^a Q_j$ is integral, its augmentation is zero, so $p^a w_j\in I_j^{h+1}$. Thus $p^a z_j=0$, yielding the lower bound in (2). In the special case $r=h$ the indicated leading coefficient is the entire obstruction and the lower bound is exact once positive.

### One finite compositum and its cost

Take a finite set $\mathcal S$ of eligible split primes, with one level $j_p\ge2$ at each, and $F=\prod_{p\in\mathcal S}F_{p,j_p}$ denoting the compositum. The degrees $N_{p,j_p}$ are powers of pairwise distinct rational primes, so $[F:K]=\prod_p N_{p,j_p}$ and the Galois group is their product. The genuine invariant tensor $X=\sum_p x_{Q_{p,j_p}}$, using the natural embeddings into $F\otimes F$, has coordinates $\sum_p Q_{p,j_p}(g_p)$. The same right differences carry it to the corresponding sum of the actual $w_{p,j_p}$. Its largest coordinate at the archimedean embeddings is at most the sum of the bounds (2) of the mixed-primitive supplement. In particular this estimate uses each $p$'s coefficient norm once. No multiplicative normalization of the trace or degree is implicit.

At either prime over $p\in\mathcal S$, each other summand is integral. Its coordinates have denominators supported only at its own study prime, by invertibility of the cyclic differences on augmentation elsewhere, and its field is unramified at $p$. Conversely, applying the normalized partial traces on both factors from $F$ to $F_{p,j_p}$ recovers $x_{Q_{p,j_p}}$: all the other coordinate functions average to their zero augmentations. The degree of each partial trace is prime to $p$, so these traces preserve the local integral orders. Thus the two exponents at this $p$ for $X$ are precisely (2). For instance under double-bad throughout $\mathcal S$ the contribution of these ramified primes to the log absolute norm of its order denominator is $\sum_p(j_p+O_p(1))\log p$, even though its coordinates are Gaussian integers. The corresponding étale primes have zero cost; for $r_p\le h$ they cost $(j_p+O_p(1))\log p$ each. This is one actual tensor for a specified finite compositum. The degree and the tensor both change when the levels or the set change. The comparison does not force any order $r_p$ below four.

### Fixed old places and the complete finite-place budget

The fixed CM character has a fixed finite-order inertia character at each old bad place: on local units its finite component factors through the fixed conductor. Let $m_0$ be the product of these finite image orders and exclude primes dividing $m_0$. The quotient $\operatorname{Gal}(F_j/K)$ is a $p$-group, so all these old inertia images vanish in it. At all remaining places other than $\bar\pi$, unramifiedness is already the good-reduction assertion used above. Thus $F_j/K$ is unramified away from $\bar\pi$ after fixed exclusions.

For a place of residue characteristic different from $p$, $N_j$ is a unit and the cyclic differences are integral automorphisms of the augmentation summand. Hence every coordinate of $Q_j$ is integral there. Unramifiedness identifies the tensor order with its integral coordinate algebra there as well. There are consequently no further finite-place denominator terms for $x_{Q_j}$, or for the displayed finite-compositum sum. The sum of the two costs at each study prime is its complete finite-place budget. The constants in $O_p(1)$ depend on the actual original $\mu_p,\lambda_p$ and leading coefficient. This notation does not give a uniform error when the set of study primes grows.
