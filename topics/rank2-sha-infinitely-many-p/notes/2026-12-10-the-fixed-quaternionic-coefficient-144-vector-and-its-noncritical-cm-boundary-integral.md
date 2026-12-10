# The fixed quaternionic coefficient-144 vector and its noncritical CM boundary integral

Let $K=\mathbf Q(\delta)$, $\delta^2=-3$, $\mathcal O=\mathcal O_K$, $\mathcal R=\mathcal O+j\mathcal O$, $j^2=-1$, and fix $G=(\mathcal R/180\mathcal R)^\times$, $H=\mathcal R^\times$ of order twelve. The physical inputs are the given degree-$90$ section $C$ of $E_{225}$ and $R_*=a_{22500}/a_{22500}(O)$. Replacing the unit frame $B$ by $R_*$ preserves the original first derivative $F'(0)$ since $C(O)=0$, $B(O)=R_*(O)=1$. We identify the full old quaternionic eigensystems contributing to the logarithmic period. In particular the period is a fixed nonzero rational multiple, with the explicit local scale below, of the period of one fixed rational vector in the quaternionic transfer of $f_{144}$.

## A single-step spherical zero at every old state

Use the integer function on $G$
$$
 w(s)=\frac{D_*}{\delta}\operatorname{ev}\rho(s^{-1})
                     (C\otimes R_*-R_*\otimes C),
$$
extended by zero off the old special-unitary image $S_0$. Here $D_*$ clears the denominators of these actual test sections. Write $w_c(s)=w(s/c)$; $w$ is supported on $Ns=1\bmod180$. Left multiplication by $H$ fixes $w$: the integral quaternion units fix the evaluation at the origin. Right multiplication by a diagonal unit fixes $w$ and by an antidiagonal unit negates it, by the separate six-unit invariances and simultaneous conjugation in [the marked conic transfer](2026-12-10-one-fixed-conic-function-and-the-complete-hecke-recurrence-for-the-marked-cm-shells.md). These are different actions. For the Hecke computation we use the **left** invariance.

On $V=\mathbf C[H\backslash G]$ put the uniform Hermitian inner product and the spherical operators, for $\ell\nmid180$,
$$
 A_\ell u(s)=\frac1{12}\sum_{NR=\ell}u(Rs),\qquad [\ell]u(s)=u(\ell s).
$$
In this display and the corresponding square shell the sums use all integral norm generators. A scalar factor $1/12$ recovers the genuine cosets. The Brandt module is the usual weight-two module of the definite quaternion algebra at the principal level-$180$ subgroup: the maximal order has class number one by the norm-Euclidean argument in the marked conic transfer, so the finite double-coset set at this level is exactly $H\backslash G$. The formula for $A_\ell$ follows by factoring the local lattices through their norm-$\ell$ principal ideals. Inversion of a norm-$\ell$ matrix in the old group is $R^\dagger/\ell$, and the adjoint permutes the complete norm shell. Hence $A_\ell^*=[\ell]^{-1}A_\ell$.

For any sufficiently large inert $\ell$, put $S_{2,\ell}u(s)=12^{-1}\sum_R u(Rs)$ over the primitive norm-$\ell^2$ matrices. Then
$$
     [\ell]^{-1}S_{2,\ell} w=-(\ell+1)w,\qquad A_\ell w=0.         \tag{1}
$$
Indeed each $R/\ell$ belongs to $S_0$ on reduction. For $s\in S_0$ apply the [full evaluation-functional sphere identity (1)](2026-12-10-the-exact-cm-space-of-the-centered-first-moments-and-their-one-hundred-eight-old-coordinates.md) to the whole tensor $\rho(s^{-1})(C\otimes R_*-R_*\otimes C)$. The order of the two actions is the pullback order, so the first equality in (1) follows at that $s$. For $s\notin S_0$ all terms vanish by the same support rule, since $S_0$ is a subgroup. The tree count gives $A_\ell^2=S_{2,\ell}+(\ell+1)[\ell]$ on all of $V$. Therefore $\langle w,A_\ell^*A_\ell w\rangle=0$, which proves the asserted single-step zero in characteristic zero. In particular no limiting extraction of the first moment is needed in (1).

## The complete away-from-level systems of the physical tensor

Let $\ell=\lambda\bar\lambda$ be split with $\ell\equiv1\bmod180$ and identify $a=\lambda\bmod180$ in the norm-one group. Put $\tau=a\bmod\delta\in\{1,-1\}$ and choose $b/\bar b=\tau a$ modulo $180$. The split norm shell consists of matrices with old reductions in $S_0$ by the lift in [the oriented split transform (4)–(7)](2026-12-10-the-oriented-split-spherical-trace-and-the-exact-unary-transform-of-every-old-cm-coordinate.md). Its two covectors are $\tau(eW(b)^{-1})^{\otimes2}$ and $\tau(eW(b))^{\otimes2}$, with scalars $\lambda$ and $\bar\lambda$ respectively; $e$ denotes unary evaluation. This identity is for full covectors. The scalar simultaneous operators $W(b)^{\otimes2}$ commute with $\rho(s^{-1})$ for all $s\in S_0$, as proved there by the coprime correspondence index calculation. Both ordered tensors have the same simultaneous eigencharacter. [The physical coefficient-144 calibration](2026-12-10-the-rank-zero-coefficient-144-form-in-the-physical-moment-and-its-rational-winding-symbol.md) gives the first multiplier $\eta_{144}(a)$ and the second $\eta_{144}(\bar a)$, in the convention $\psi_{144}((\lambda))=\lambda\eta_{144}(\lambda)$. Thus, including the zeros off $S_0$,
$$
                 A_\ell w=a_\ell(f_{144})w .
                                                                    \tag{2}
$$
In particular (2) gives the eigenrelation on the whole old function rather than its value at a single matrix.

The nonzero systems appearing in $w$ are precisely
$$
 \pi_{144}\otimes\chi,\qquad
 \chi\in\widehat{(\mathbf Z/180)^\times}/\langle\chi_K\rangle .
                                                                    \tag{3}
$$
Here we use the corresponding definite quaternionic transfers on $V$. To see this, decompose the finite space into simultaneous eigensystems at the good primes. The Brandt operators there are commuting normal operators. Norm characters, which have trace a unit times $\ell+1$, are excluded by (1). On a cuspidal constituent the Jacquet–Langlands correspondence gives a weight-two cuspidal newform of fixed finite level. It has trace zero at all sufficiently large inert primes by (1), and hence agrees with its twist by $\chi_K$ outside a finite set. At the split primes this last agreement is automatic. Strong multiplicity one and the quadratic self-twist criterion give a CM constituent induced from $K$, with infinity type $(1,0)$ after choosing the embedding. See [Ribet, §4](https://doi.org/10.1007/BFb0063943).

Write its finite ideal character as $\eta$ in the same convention. Choose a conjugation-stable ray modulus containing its conductor, that of $\eta_{144}$, and $180\mathcal O$. For each unit residue $a_0$ in this ray with $Na_0=1\bmod180$, choose two generators $\lambda_i$ of prime ideals in the residue $a_0$ with distinct split rational norms. The ray-class prime ideal theorem gives these choices; degree-two prime ideals have zero density by norm. For both primes (2) gives
$$
 \lambda_i(\eta(a_0)-\eta_{144}(a_0))+
 \bar\lambda_i(\eta(\bar a_0)-\eta_{144}(\bar a_0))=0.
$$
The two rows are independent, since the divisors of $\lambda_i/\bar\lambda_i$ are supported at different prime pairs. Thus $\eta/\eta_{144}$ is trivial on the kernel of the norm reduction modulo $180$. It descends to a character of the norm image, which extends to a character of $(\mathbf Z/180)^\times$ by elementary finite abelian duality. This proves containment in (3) without presupposing a conductor bound for $\eta$ beyond the fixed ray used in this argument.

Conversely twisting by any such character is multiplication on $V$ by $U_\chi(s)=\chi(Ns)$, meaning $(U_\chi v)(s)=\chi(Ns)v(s)$. It preserves left $H$-invariance, and $A_\ell U_\chi=\chi(\ell)U_\chi A_\ell$. Because $w$ is supported on $Ns=1$, $U_\chi w=w$. The vector $w$ is nonzero. For example the [physical calibration](2026-12-10-the-rank-zero-coefficient-144-form-in-the-physical-moment-and-its-rational-winding-symbol.md) identifies its derivative with the original one; the verified finite usual-primary result at $89$ and the signed comparison give a nonzero derivative there. Equivalently one can test the finite old vector before clearing denominators, with the same physical normalization. The change from $B$ to $R_*$ at $89$ only needs the actual first derivative: over the fraction field both masses at zero equal $90$, so division around the augmentation and their derivative comparison are valid even if one has used a different integral clearing convention. Each system in the orbit of any constituent therefore actually occurs in $w$. The only Dirichlet self-twists of $f_{144}$ are $1$ and $\chi_K$: restriction of the induced representation to $G_K$ gives the two characters whose ratio has nontrivial infinity type, so a finite order twist cannot interchange them. There are $48/2=24$ distinct systems in (3). This determines their Hecke eigenvalues at every prime away from the level, while retaining their specific old vectors.

Write $w^0$ for the simultaneous isotypic projection of $w$ onto $\pi_{144}$. This is a fixed rational vector: the space and the good Brandt operators are rational and the system of $f_{144}$ is rational, so the idempotent in the finite semisimple rational Hecke algebra is rational. It retains all old multiplicities on that isotypic component. Each of the projections of $w$ onto a distinct twist is $U_\chi w^0$, including their actual normalizations, by $U_\chi w=w$. Consequently
$$
 w(s)=24w^0(s)\quad\text{at every }s\in G\text{ with }Ns=1\bmod180,
 \qquad A_\ell w^0=a_\ell(f_{144})w^0\quad(\ell\nmid180).          \tag{4}
$$
The same argument with $R_0=a_{5625}/a_{5625}(O)$ gives $f_9$ in place of $f_{144}$ by the oriented physical calibration. The reference is part of the construction; the frame $B$ alone is not asserted to be a toric eigenvector. This identification concerns the definite algebra of discriminant $3$ and the stated Type-CM test, with the cubic component for $K(\sqrt[3]{10})$ retained for $R_*$. The earlier ordinary Hamilton pair with $\pi_{300}$ uses different local inputs.

## The boundary distributions of slope one half

Take a good inert study prime $p$ and the tree of the split algebra $\mathcal R\otimes\mathbf Z_p=M_2(\mathbf Z_p)$. Use the norm-minus-one circle $\mathscr T_p=\{x\in K_p:Nx=-1\}$ as its boundary in the conic coordinate. Indeed it is the fixed set of $x\mapsto-1/\bar x$ at $p$, hence a copy of $\mathbf P^1(\mathbf Q_p)$. With base vertex $o$ given by the maximal order, cylindrical sets at depth $k\ge1$ are the residue classes in $\mathscr T_p\bmod p^k$. They are indexed by the primitive norm-$p^k$ matrices modulo **left** $H$, by their kernels $(x,1)$ modulo $p^k$. Explicitly the residue is $\bar\beta/\alpha$. The norm equation implies $N(\bar\beta/\alpha)=-1\bmod p^k$. Matrices with the same kernel differ by a left unit by the local elementary divisors, and the number of cyclic index-$p^k$ local lattices is $(p+1)p^{k-1}$. This equals the cardinality of the norm fiber modulo $p^k$ by unramifiedness. The lifting of the local lattices to global principal ideals follows from norm-Euclideanity. The kernel description also shows that inclusion of cylinders is reduction of the indicated residues.

For any old state $s\in G$ define a vertex function $b_s$ by zero on odd vertices and on an even vertex $v$ of depth $2h$, represented by $M$, by
$$
                        b_s(v)=w(p^{-h}Ms), \qquad b_s(o)=w(s).
$$
One may instead use $w^0$ throughout. The definition is independent of the left unit. At all vertices the sum over their $p+1$ neighbors is zero. At an even vertex this follows from the odd rule. At an odd vertex of depth $2h+1$ the sum is $(A_p w)(p^{-(h+1)}Ms)$: its outgoing edges have primitive matrices $RM$, and its unique return gives $RM=pM_0$, hence the exact normalized weight $w(p^{-h}M_0s)$ of the parent. Thus (1) proves the assertion at every vertex. The function carries its global old state. A norm-one quaternion $\xi\in\mathcal R[1/p]$ acting on the tree changes $b_s(\xi^{-1}v)$ to $b_{\xi s}(v)$, since $p^{-h}M$ represents the even vertex up to the left stabilizer $H$. In particular it is invariant under the principal level-$180$ subgroup. No local assumption at the ramified prime $3$ has been changed.

For either root $\rho$ of $\rho^2=-p$ and a directed edge $e=(v_-,v_+)$ put
$$
               a_\rho(e)=b_s(v_+)-\rho^{-1}b_s(v_-).
$$
The sum of $a_\rho$ over the $p$ forward continuations of $e$ is precisely $\rho a_\rho(e)$, by the neighbor identity and $\rho^2=-p$. This is the weight-two edge refinement for the unnormalized $U_p$ given by the sum on forward edges. On a forward cylinder inside $e$ assign masses $\rho^{-j}a_\rho(e')$ to the subcylinders ending $j$ steps later. The sum relation is exactly distribution compatibility. These masses are bounded by a fixed constant times $p^{j/2}$ in absolute value. Riemann sums for every locally analytic test converge: changing the tags after $j$ refinements changes a Lipschitz test by $O(p^{-j})$ in absolute value, and the nonarchimedean sum is bounded by the largest product. The same proof works for tests Hölder of order greater than $1/2$. Thus these formulas supply the noncritical distribution-valued lift directly. They are equivariant under the stabilizer action by transport of the edges and of the tags. Any lift satisfying this growth bound and the refinement rule has the given integral on a locally analytic test, by the same approximation. This construction uses neither a change of discriminant nor an extension of an external control theorem to our old ramified place.

On the whole boundary from $o$, the masses are $\rho^{-k}a_\rho(e)$ at depth $k\ge1$. Their sum at the first level is $(p+1)b_s(o)/p$. At depth $2h$ they are $(-p)^{-h}b_s(v)$; at depth $2h+1$ they are $(-p)^{-h}b_s(v_-)/p$. The two refinements therefore give the same whole-boundary distribution in this normalization with zero odd vertex function. Denote it by $\mu_{p,s}^w$ or $\mu_{p,s}^{w^0}$ as appropriate. Its dependence on the fixed finite old state has not been removed.

## The exact logarithmic test

For an even sphere matrix $M=Q(\alpha,\beta)$ take $P_M=\bar\beta/\alpha$ and define
$$
             x_M=P_M/\sqrt{-NP_M},\qquad
               \sqrt{-NP_M}\in1+p^{2h}\mathbf Z_p .
$$
This is well defined, lies in $\mathscr T_p$, and has the prescribed reduction modulo $p^{2h}$. The alternative point $P'_M=-1/\bar P_M$ gives precisely the same $x_M$. Indeed $P'_M=P_M/(-NP_M)$ and the corresponding square roots are reciprocal. Left units either preserve the marked point or interchange these two. The logarithm of the midpoint is exactly
$$
          \log_p x_M=-\tfrac12\log_p(\alpha\beta/\overline{\alpha\beta}).
$$
At old state $s=1$ the logarithmic Riemann sum on the even level, with the cleared weight of the physical pair $(C,R_*)$, is consequently $-1/(24(-p)^h)$ times the logarithm of the complete quotient $u_{p^{2h},p^h}/u_{p^{2h-2},p^{h-1}}$ for that pair. The factor twelve counts the left unit lifts. The signed full-shell identity [at the marked derivative, equation (4)](2026-12-10-a-fixed-split-prime-divisor-series-and-holomorphic-theta-coefficients-for-the-original-first-derivative.md) applies to the physical reference by the identical bilinear comparison with its mass $p+1$ and zero mass of $C$. Set $g_p=(1+p\delta)/(1-p\delta)$. Taking the limit gives
$$
 \boxed{\displaystyle
  24\int_{\mathscr T_p}\log_p x\,d\mu_{p,1}^{w^0}(x)
   =\int_{\mathscr T_p}\log_p x\,d\mu_{p,1}^{w}(x)
   =\frac{2D_*(p+1)\log_p g_p}{p\delta}\,F'(0).}                   \tag{5}
$$
The first equality already holds for the whole distributions: $N(p^{-h}M)=1$ at every even vertex, so (4) applies at each one before summation, and odd cylinder masses follow from their parents. For $s=1$ the total mass vanishes because $w(1)=0$. Thus the marked logarithmic integral is insensitive to a constant added to the logarithm. Equation (5) makes the coefficient-144 quaternionic eigensystem and its specific old vector independent of $p$. The study prime enters the boundary, the refinements and the local logarithm. A comparison with a logarithm of a fixed algebraic Heegner divisor would have to retain its nontrivial cubic old component and the supersingular, unramified local refinement. Nonvanishing of this period at infinitely many $p$ remains open.
