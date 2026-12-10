# The bounded old matrix alphabet at all depths and the first integral moment of the single original theta coordinate

Let $C,B$ be the two rigidified sections of $L=\mathcal O(90[O])$ on the coordinate curve $E_1$ for the arithmetic curve $E_{225}$. Keep the place $p$ good, inert and outside the fixed old exclusions. Put $d=90$, $\Lambda=\mathcal O_K$, $K=\mathbf Q(\delta)$ with $\delta^2=-3$, $r=p+1$, and $g=(1+p\delta)/(1-p\delta)$. The norms, area form and unitary complex lattice coordinates are those of [the first graph descent](2026-12-10-descent-of-all-first-layer-weil-graphs-to-the-fixed-old-theta-lattice-and-their-marked-depth-two-kernels.md). Let $C_R=D_R$ denote the integral angular coordinate for a tame-averaged section $R$ as in [the complete signed spectrum](2026-12-09-the-complete-signed-finite-flat-spectrum-and-all-principal-character-values-of-the-original-inert-theta-graph.md); below we write $D_R$ only. The original series is $F=D_C/D_B$, with $F(0)=0$, $D_B(0)=r$. Its nonzero derivative is equivalent to finiteness of the complete usual primary group at this prime.

We produce integral elements in actual cyclic group rings at every odd depth. Their individual coefficients belong to the sum of $r$ copies of one finite set of algebraic numbers depending only on the fixed sections. Signed division gives the single original coordinate times an integral unit. In particular its derivative can be read by sums of the ordinary integer labels of the cyclic group against those actual bounded rows.

## The complete rows

Take $h\ge1$, $N=p^h$, and $e=2h-1$. Fix a Teichmüller element $\theta_0$ of norm $-1$ in the unramified local quadratic extension. Put $\theta_{\epsilon,j}=\theta_0\epsilon g^j\bmod N^2$, with $\epsilon\in\mu_r$ and $j\in\mathbf Z/p^e$. For fixed sections $R,S$ of the old line define
$$
 b_h^{R,S}(j)=\frac1N\sum_{\epsilon\in\mu_r}
                    \sum_{x\in\Lambda/N}
               R(x/N)\,S(\theta_{\epsilon,j}x/N).                    \tag{1}
$$
These are the unitary coefficients in the straight rigid frames, including the origin. Take an integral lift of $x$ and use the same lift for the two coordinates. Replacing $x$ by $x+N l$ gives total fiber multiplier $e_N(\frac d2(1+N\theta_{\epsilon,j})[l,x])=1$, where $N\theta_{\epsilon,j}$ in this multiplier denotes the field norm of the slope. Changing the slope by $N^2$ also leaves the coefficient unchanged. We use $N_K$ below for the field norm when necessary. The expression is independent of the Teichmüller choice of $\theta_0$ since the other choices differ by $\mu_r$.

Here is the true old evaluation of each summand of the outer sum. For $\vartheta=\theta_{\epsilon,j}$ choose $a,b\in\Lambda$ with $N_Ka+N_Kb=N$ and $b/a=\vartheta\bmod N$. To see existence including primitivity, take the lattice $b=\vartheta a\bmod N$. Its covolume is $3N^2/4$. The open four-dimensional ball of squared radius $2N$ gives a nonzero vector of squared norm $N$ by Minkowski and the congruence. Its perpendicular $(-\bar b,\bar a)$ also belongs to the lattice. The two vectors form a $\Lambda$-basis because the determinant is $N$, of absolute norm $N^2$, the index of the lattice. Hence $a,b$ are units at $p$: if either were divisible by $p$ both basis vectors would have this property, whereas $(1,\vartheta)$ lifts to a lattice vector. Write $M$ for the matrix with these two basis columns.

Put $k=(\vartheta a-b)/N\bmod N$ and $u=\frac d2[k,b]$. With the true rigidification of $M^*$, replacing the second lift $\vartheta a t$ by $bt$ contributes $e_N(u N_K t)$ from $S(bt/N)$ to $S(\vartheta at/N)$. On degree $dN$ let
$$
 W_{u,N}=N^{-1}\sum_{t\in\Lambda/N}e_N(uN_Kt)G_{t/N}.
$$
Exactly as in the first-layer proof this operator conjugates $G_{t/N}$ to $G_{\eta t/N}$ without an extra character, where $\eta=(u-d/(2\delta))/(u+d/(2\delta))\bmod N$. The denominator and $1-\eta$ are units. The same coefficient orthogonality proves unitarity over this finite ring: a nonzero $v\bmod N$ gives a nontrivial additive character on the entire ring because $u-d/(2\delta)$ is a unit and the trace pairing is perfect.

Choose $M'$ of determinant $N$ with $\ker M'=\operatorname{diag}(\eta,1)\ker M\bmod N$ by the same lattice argument. The kernels are complementary free lines modulo $N$ because they are transverse after reduction modulo $p$. The two-invariant-space proof, with projections onto the actual rigidified lifts, now gives
$$
 \frac1N\sum_{x\bmod N}R(x/N)S(\vartheta x/N)
       =[U_Q(R\otimes S)](O,O),\qquad
 U_Q=N(M'^*)^{\rm adj}M^*,\qquad Q=M'M^\dagger.                    \tag{2}
$$
Indeed the two image spaces have dimension $d^2$ by translation orthogonality; the zero-label coefficient $1/N$ compares $(W_{u,N}\otimes1)M^*$ with $N$ times projection to the other invariant space exactly. The matrices use the original Hermitian metrics with Haar probability. The matrix $Q$ has determinant $N^2$, is primitive at $p$ and has kernel of slope $\vartheta\bmod N^2$. For the last assertion $M^\dagger(1,\vartheta)/N$ has coordinates $((1+N_K b\, k/b)/a,k)$ modulo $N$. Its slope divided by $-b/\bar a$ equals $x_0/(x_0-1)$ for $x_0=N_K a\,k/b$. From $N_K\vartheta=-1\bmod N^2$ and $N_Ka+N_Kb=N$ one gets $\operatorname{Tr}(k/b)=1/N_Ka\bmod N$, whence $x_0=1/2+\delta u/d$. The slope ratio is therefore $\eta^{-1}$. Primitivity follows from transversality of $\ker M'$ to $\operatorname{im}M^\dagger$ modulo $p$. The determinant gives the full kernel once the indicated primitive vector belongs to it.

## Why the same fixed integral group works at every depth

The first-layer argument for integrality of $p^{-1}$ times a theta sum does not justify division by $p^h$ from one reduction. Instead we factor the exact isometry (2). Write $\Gamma=\Lambda^2$. For a rational unitary matrix $g_0$, let $D(g_0)=[\Gamma:\Gamma\cap g_0^{-1}\Gamma]$. Its normalized isogeny correspondence, on an old section $v$ in the unitary frame, has the formula
$$
 (\mathcal T_{g_0}v)(z)=D(g_0)^{-1/2}
      \sum_{\ell\bmod\Gamma\cap g_0^{-1}\Gamma}
       e^{-\pi i d[\ell,z]}\,v(g_0(z+\ell)),                       \tag{3}
$$
where $\ell$ runs in $\Gamma$ and the two area forms are added. The evenness of $d$ makes (3) independent of representatives. For (2) take $g_0=MM'^{-1}=(Q/N)^{-1}$. The lattice $M'\Gamma$ is inside the intersection in (3); the index of each is $N^2$ by the elementary divisors of the primitive matrix $Q$. Thus they agree. Averaging the pullback over the $N^2$ preimages of $M'$ gives its metric adjoint, with the displayed fiber multipliers. Consequently $\mathcal T_{g_0}=U_Q$ including its positive real normalization.

The correspondences multiply without a scalar when their indices multiply. Indeed for two successive pullbacks the subgroup
$$
 \Gamma\cap g_2^{-1}\Gamma\cap(g_1g_2)^{-1}\Gamma
$$
has index at most $D(g_2)D(g_1)$ and is contained in $\Gamma\cap(g_1g_2)^{-1}\Gamma$. If $D(g_1g_2)=D(g_1)D(g_2)$ both bounds are equalities. In particular representatives for $\Gamma/(\Gamma\cap g_1^{-1}\Gamma)$ can be chosen in $\Gamma\cap g_2\Gamma$. Writing these as $g_2\ell'$ allows the composite of the sums in (3) to use the single integral lift $\ell+\ell'$. Its only extra phase is $e^{-\pi i d[\ell',\ell]}=1$. The composed sum is exactly (3) for $g_1g_2$, with the order of operators following the pullback convention.

A primitive quaternion matrix $Q$ of norm $p^{2h}$ factors into $2h$ integral norm-$p$ quaternion matrices up to an integral unit. In fact its kernel modulo $p$ is a norm-$(-1)$ graph: the columns of the adjoint are isotropic modulo $p$ and span that kernel. Choose a norm-$p$ right factor $A$ with this kernel. Then $QA^\dagger/p$ is integral, since the columns of $A^\dagger$ lie in the kernel. The quotient stays primitive since $Q=(QA^\dagger/p)A$ is primitive. Iterate and absorb any remaining integral unit. Pairing consecutive factors gives $h$ primitive norm-$p^2$ matrices; otherwise the whole product would be divisible by $p$. After division by $p$ each pair has correspondence index $p^2$ and their product has index $p^{2h}$. Every such pair is of the first-layer form $M'M^\dagger$ with transverse kernels, since the adjoint of a norm-$p$ quaternion matrix again has norm $p$. The induced ratio of the two kernel slopes is norm one and distinct from one, hence comes from a unique finite Cayley parameter. Their integral isometries were proved in the first graph descent. Multiplicativity in (3) now proves that (2) is a product in the very same fixed finite group of simultaneous integral old isometries. This works for every $h$.

Consequently there is one finite set $\mathcal V_{R,S}$, independent of $p,h,j$, of actual algebraic numbers such that each coefficient (1) is the sum of $p+1$ elements of this set, counted with multiplicities. A fixed integer clears their finite-place denominators and their norms at every infinite embedding are bounded solely in terms of the tests. Each row coefficient therefore has absolute value $O_{R,S}(p+1)$ at every such embedding, uniformly in depth. This bound uses the old section itself and a genuine nonbacktracking factorization of its quaternion matrices.

## The unique primitive characters and signed division

Regard $b_h^{R,S}=\sum_j b_h^{R,S}(j)\tau^j$ in the cyclic group ring with $\tau$ of order $p^{2h-1}$. Here are the orientation and the reference normalization. On sections on the $N$-grid use the inverse-pullback convention $T v(x)=v(g^{-1}x)$ in the rigid frames, including the multiplier when the lift changes. Give two such vectors the bilinear pairing
$$
                [v,w]_h=N^{-1}\sum_{x\bmod N}v_x w_{\theta_0 x}.
$$
This is well defined in the fibers, is nondegenerate by its permutation of the grid, and is invariant under simultaneous norm-one action by reindexing. It pairs the tame-invariant subspace perfectly with itself since the tame projector is self-adjoint for this bilinear pairing. In this convention $b_h^{R,S}(j)$ is $[R,T^{-j}S_{\rm tame}]_h$, where $S_{\rm tame}$ is the unnormalized tame average. If the marked angular operator uses the opposite convention one inverts $\tau$ in the corresponding single-factor identity below.

The tame-invariant space has one-dimensional eigenspaces for the trivial character and for each character of order $p^{2i-1}$, $1\le i\le h$, by the complete signed spectrum. All other characters are absent. The inverse characters pair perfectly on the two factors. At $\tau=\alpha$, summing $\alpha^j b_h(j)$ selects eigenvalue $\alpha$ in the second factor and $\alpha^{-1}$ in the first. The integral coordinate theorem says that the ratio of the components of $C_{\rm tame}$ and $B_{\rm tame}$ is $F(\alpha-1)$ on an $\alpha$ eigenspace. Every reference component is nonzero by cyclicity of the unit frame and $D_B(0)=r\in\mathcal O^\times$. Thus, writing $\iota(\tau)=\tau^{-1}$, one has at every finite level the true group-ring identities
$$
       b_h^{C,B}=F(\tau^{-1}-1)b_h^{B,B},\qquad
       b_h^{C,C}=F(\tau-1)F(\tau^{-1}-1)b_h^{B,B}.                 \tag{4}
$$
They hold on the missing characters also, where all rows vanish. The ratio on the trivial eigenspace is $C(O)/B(O)=0$.

For $h\ge2$, projection of $b_h$ to the level $p^{2h-3}$ group gives $p b_{h-1}$. Indeed summing the $p^2$ lifts of the index annihilates the highest primitive stratum of order $p^{2h-1}$. The contribution from the points of the form $p x'$ is the same as the earlier grid with its own frames, and the factor is $p^2/p$ from the normalized pairings. At level one the augmentation of $b_1^{B,B}$ is $r$: summing over the $p$ powers annihilates the nontrivial stratum and reads $p\,r/N$ at the origin. Hence the augmentation of $b_h^{B,B}$ is $p^{h-1}r$.

Set $Y=\tau-1$ and put
$$
 P_h(Y)=\prod_{i=1}^{h-1}\Phi_{p^{2i}}(1+Y),\qquad
 \Psi_h(Y)=Y\prod_{i=1}^h \Phi_{p^{2i-1}}(1+Y).
$$
The vanishing on the absent characters gives $b_h=P_h a_h$, with $a_h$ integral modulo $\Psi_h$. Indeed exact division of a polynomial representative by the monic product $P_h$ has zero remainder in characteristic zero and uses only integral operations. Changing the representative adds a multiple of $P_h\Psi_h$. Projection sends $P_h$ to $pP_{h-1}$, so the classes $a_h$ are compatible modulo the $\Psi_h$. These distinguished moduli tend to zero in the $(p,Y)$-adic topology. Completeness gives a unique $a(Y)$ in the integral power-series ring: every lift of successive classes gives a Cauchy sequence, and the principal ideals are closed. By the augmentation and (4) we obtain
$$
             a^{B,B}(0)=r,\qquad
             a^{C,B}(Y)=F\bigl((1+Y)^{-1}-1\bigr)a^{B,B}(Y).
                                                                    \tag{5}
$$
In particular the exact signed division for the mixed row is a unit times the single original $F$. This argument uses its marked reference, rather than a comparison only of two squared periods.

## One integer-label moment

For each $j$ choose any integer lift of the cyclic index. In the marking of (4), (5) gives for all $h\ge1$
$$
         -r F'(0)\ \equiv\
               p^{1-h}\sum_{j\bmod p^{2h-1}}j\, b_h^{C,B}(j)
                                                  \pmod {p^h}.        \tag{6}
$$
To check precision, the constant term of $a_h^{C,B}$ is zero, $P_h(0)=p^{h-1}$ and $\Psi_h'(0)=p^h$. Differentiation of an arbitrary group-ring lift may add a multiple of $p^{2h-1}$ before division by $p^{h-1}$. These two errors give exactly the displayed modulus. Replacing the lifts of $j$ has the same harmless cost. All the numbers on the right side have one fixed allowable old denominator and can be made algebraic integers by clearing it everywhere. For the two original sections they belong to $K$, and reality of the rigid data gives $\overline{b_h^{C,B}(j)}=b_h^{C,B}(-j)$: conjugation inverts the principal norm-one direction and changes the norm-$(-1)$ Teichmüller base by a tame factor. With symmetric integer lifts the sum in (6) is therefore purely imaginary.

It follows that infinitude of the usual $p$-primary group at a retained prime is equivalent to the divisibility of the raw first moment by $p^{2h-1}$ for every $h$; if any one of these divisibilities fails, that primary group is finite. Formula (6) has uniformly bounded individual old coefficients across all depths for a fixed $p$. It does not assert that the strengthened divisibility fails for infinitely many primes.
