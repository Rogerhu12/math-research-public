# The two full finite Cartan incidence maps on the physical scalar block

**会话核验：2026-11-30。** 接续[固定负二完整远端重标](R1082-fixed-minus-two-complete-far-generator-change.md)。根直接计数相同双线、共顶双线及互异四线三个整数矩阵项，再核实际 old/companion 格；不依赖未构成实际算子的角色分解。

Use the scalar marked midpoint module of the preceding cyclic-generator comparison. Fix the prime-to-$p$ module and its full good-Hecke projection throughout. The following integral identity is local, so it works on the entire module before projection. In particular it can be applied to the actual localized four-dimensional scalar module with its old and companion vectors.

Let $S=\mathbf P^1(\mathbf F_p)$ and let $\mathscr E$ be the unordered pairs of distinct elements of $S$. Ordered pairs are allowed on the original scalar edge module. Symmetrization in the two endpoints is integral since $p$ is odd, and the far incidence of an ordered array is twice the incidence of its symmetrization. Indeed a projective trace-zero, nonzero-determinant matrix is an involution in $\mathrm {PGL}_2(\mathbf F_p)$. Both orientations of each exchanged pair occur. For a split involution its two fixed lines are omitted.

Let $C_s,C_n$ be respectively the split and nonsplit such involutions, as elements of $\mathrm {PGL}_2(\mathbf F_p)$. Their stabilizers are the respective torus normalizers. Define the rectangular $0/1$ matrices
$$
 A_i(x,\{a,b\})=\mathbf1_{xa=b,\;xb=a}\quad (x\in C_i,\ i=s,n),
 \qquad B(a,\{b,c\})=\mathbf1_{a=b\ {\rm or}\ a=c}.
$$
The transposes use ordinary sums on the displayed finite fibers. With $J$ the all-ones endomorphism of the unordered-pair module there is the integer identity
$$
                   A_s^\mathrm tA_s+A_n^\mathrm tA_n
                       =pI+J-B^\mathrm tB.                         \tag{1}
$$
For the same pair the left side counts $p-1$ involutions: for the pair $0,\infty$ they are exactly $z\mapsto u/z$, $u\in\mathbf F_p^\times$. For distinct pairs sharing a point there are none. For two disjoint pairs, put the first pair at $0,\infty$ and write the other as $\{c,d\}$ with $cd\ne0$. Precisely the involution $z\mapsto cd/z$ occurs; its type is split if and only if $cd$ is a square. These are exactly the three entries of the right side. Matrix (1) is equivariant for the full determinant action and for transport of the local frame. Tensoring with the original tame marks and making the finite vertex-stabilizer average preserves (1). No normalized measure of denominator $p$ has been used.

On $\ker B$ one has $J=0$, because the sum of the components of $Bv$ is twice the sum of the components of $v$. Consequently the operator $R$ on the left of (1) is exactly $pI$ there over any coefficient ring in which $2$ is a unit. Its action on the constant vector is $p(p-1)/2$. This can also be counted directly: a fixed pair is exchanged by $(p-1)/2$ involutions of each type. A split involution exchanges $(p-1)/2$ pairs and a nonsplit involution exchanges $(p+1)/2$. On the vertex-augmentation summand $B^\mathrm t\{f:\sum_{a\in S} f(a)=0\}$ the operator is $I$, since $BB^\mathrm t=(p-1)I+J_S$. These formulas keep the distinction between counting ordered and unordered fibers.

Apply this to the physical localized ordered-edge scalar module. Its true companion $g_D$ is symmetric: the split invariant line of the local smooth cuspidal coefficient is fixed by the Weyl element, since the normalizer is of order two modulo the torus and the reduction of the primitive functional is invariant and nonzero. Fiberwise, $Bg_D=0$: at a chosen line $a$, summing the values on $\{a,b\}$ over $b\ne a$ gives an invariant functional under the Borel stabilizing $a$. The finite cuspidal type has no such functional in characteristic zero, so the actual integral sum is zero. Hence $Rg_D=p g_D$ integrally. For the midpoint vector $h_0$ the local function is constant and $Rh_0=p(p-1)h_0/2$.

The two ordered endpoint old vectors have Gram matrix $(p+1)d\left(\begin{smallmatrix}p&-1\\-1&p\end{smallmatrix}\right)$, $d$ a fixed unit. First remove them by their integral old projection. It commutes with exchanging the endpoints. On the remaining localized integral lattice only the symmetric midpoint vector and the symmetric companion occur over the fraction field. On that lattice the product of the two actual torus incidences consequently satisfies
$$
 \left(R-\frac{p(p-1)}2 I\right)f
          =\frac{p(3-p)}2\,\Pi_{g_D}f,                            \tag{2}
$$
where $\Pi_{g_D}$ denotes the rational projection with kernel the midpoint old direction. The left side is everywhere integral. Its scalar on the companion has valuation exactly one for $p>3$. This supplies an actual torus-incidence formula for $p$ times the companion projection. Equation (2) does not assert that $\Pi_{g_D}$ is integral.

The second copy of the residual scalar line can be seen directly. Let $\mathcal O$ be the unramified physical ring and scale $g_D$ by a unit so that $g_D\equiv h_0\bmod p$ as scalar functions, as established by the primitive split-functional comparison. Write $g_D=h_0+pL$ with $L$ integral in the localized lattice. Since $h_0$ is orthogonal to the companion and has norm $p(p+1)d$, pairing $L$ with the midpoint dual gives $-(p+1)d$, a unit. Thus the reduction of (2) is nonzero on $L$ and lands in the line spanned by the actual scalar $h_0$; it vanishes on $g_D$ and on $h_0$. The fact that the $p$ is sharp **on this localized lattice** follows from the integral lift $L$. It does not require the existence of a nonzero toric value.

This incidence equality counts *all* split and nonsplit local projective involutions at one and the same vertex, with their actual transposes. A global Picard period uses the projective classes of its specific integral embeddings and their prescribed weights. Replacing the sum of the two local transposes in (1) by a sum of two global periods from distinct quadratic fields would change the operators and their support. For the fixed $d=8$ calculation only the split incidence enters the period itself, with its original dyadic test and the 136 marked terms. The nonvanishing of its divided value on infinitely many study primes remains open.
