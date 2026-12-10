# All elementary divisors of the higher-weight groups from one global matrix at either reduction type

**Proved.** Use the fixed progression $L\mid n$ and the genuine finite groups $B_{C,n,p}$ of the [simultaneous depth theorem](2026-12-10-one-fixed-level-higher-weight-form-realizing-whole-usual-selmer-groups-at-arbitrary-simultaneous-depths.md). Here $C=E_{225}$. Keep any one sufficiently large good nonanomalous $p$, ordinary or supersingular, with $r_p=p-\chi_K(p)$. Throughout, take $r_p\mid n$ and $a=1+v_p(n)$.

There is **one matrix over $O[[X]]$ for this prime**, with $O$ at most the unramified quadratic extension of $\mathbf Z_p$, independent of the weight and containing no Bloch–Kato logarithm or finite-line choices. Its specialization is a presentation of global degree-two cohomology with unrestricted ramification at the study prime. Let $\lambda_1(n)\ge\lambda_2(n)\ge\cdots$ be the valuations of the specialized Smith factors in *decreasing* order, padded by zeros. Then, as abstract groups,
$$
           B_{C,n,p}\ \simeq\
          \bigoplus_{i\ge1}(\mathbf Z/p^{\lambda_{2i-1}(n)})^2 .    \tag{1}
$$
Write $s=\operatorname{corank}_{\mathbf Z_p}\operatorname{Sel}_{p^\infty}(C/\mathbf Q)$, and $A$ for the quotient of the usual $p$-primary Tate–Shafarevich group by its maximal divisible subgroup. There are positive integers $k_1\ge\cdots\ge k_{s/2}$ and integers $b_i$ depending only on $p$ (and the fixed curve) such that **uniformly for all these weights with $a$ sufficiently large**
$$
          B_{C,n,p}\simeq A\ \oplus\
                 \bigoplus_{i=1}^{s/2}(\mathbf Z/p^{k_i a+b_i})^2 .
                                                                    \tag{2}
$$

Thus the original primary group is finite exactly when only one pair grows. The assertion is about the full elementary divisors of each group, not just the truncations through $p^a$. If $k_i=1$ then $b_i\ge0$.

## The matrix and its evaluation

Let $S$ consist of $p$, the old bad places and infinity. Over $K$ write $\psi$ for one of the $p$-adic CM embeddings, $O$ for its completed coefficient integers ($\mathbf Z_p$ at a split prime), and $\gamma$ for a generator of the principal norm-one units of $\mathcal O_K\otimes\mathbf Z_p$, read at the chosen embedding. Define
$$
         \langle\psi/\psi^c\rangle=\gamma^\ell,\qquad
         \mathcal T=\operatorname{Ind}_{G_K}^{G_{\mathbf Q}}
                       O[[X]]\big(\psi(1+X)^\ell\big).
$$
The angle brackets remove the finite residue part. The continuous character $\ell:G_K\to\mathbf Z_p$ vanishes on old inertia. Put $x_n=\gamma^n-1$, with $v_p(x_n)=a$. Then $\mathcal T/(X-x_n)$ is the integral central twist $T_{C,n,p}\otimes O$: the removed finite part has order dividing $r_p$, and the two lattices agree up to homothety by residual absolute irreducibility. At zero we get the original $T_p C\otimes O$.

Take any finite presentation of
$$
             \mathcal H=H^2(G_{\mathbf Q,S},\mathcal T)
$$
over $O[[X]]$. For clarity, this cohomology of compact coefficients is the inverse limit at finite quotients: the finite cohomology groups satisfy Mittag–Leffler, so no derived-limit term occurs. Degree three vanishes by $p$-cohomological dimension two ($p$ odd). Consequently the long exact sequence for multiplication by $X-x$ gives
$$
          \mathcal H/(X-x)=H^2(G_{\mathbf Q,S},\mathcal T/(X-x))
$$
at every $x\in pO$.

Taking $x=0$ and reducing again modulo $p$ gives a finite group. Topological Nakayama (or lifting generators successively in all finite quotients) gives finite generation, and the coefficient ring is Noetherian. This proves existence and the specialization property of the matrix.

## Why no local correction is needed in the odd positions

Write $T=T_{C,n,p}$ and $D=T\otimes\mathbf Q_p/\mathbf Z_p$ over $\mathbf Z_p$. We first work without the unramified coefficient extension. The compact $H^2(G_{\mathbf Q,S},T)$ is the Pontryagin dual of the subgroup of $H^1(G_{\mathbf Q,S},D)$ with zero localization at all places in $S$. Indeed $T^*(1)\simeq T$ via determinant, and the terminal degree-two local groups vanish by the absence of residual invariants at $p$ and the old places. This is the unrestricted/strict Poitou–Tate sequence. The vanishing at old places and the good-prime unramified conditions were checked in the simultaneous depth proof. Thus this strict subgroup is the kernel of
$$
            B_{C,n,p}\longrightarrow H^1_f(\mathbf Q_p,D).
$$
The target is a single copy of $\mathbf Q_p/\mathbf Z_p$, by the one-dimensional finite local space and the definition by propagation. Hence the strict subgroup is a subgroup of the finite group $B_{C,n,p}$ with **cyclic quotient**. Dualizing and extending scalars to $O$ preserves the list of elementary exponents. This proves in particular that the specialized matrices have full row rank.

If a finite abelian $p$-group has exponents $d_i$ in decreasing order and a subgroup with cyclic quotient has exponents $\lambda_i$, then $d_i\ge\lambda_i\ge d_{i+1}$. Indeed after multiplying both groups by $p^m$ the subgroup still has cyclic quotient. Its minimal number of generators is at most that of the larger group (compare $p$-torsion), and at least that number minus one (lift a generator of the quotient). These numbers count exponents strictly greater than $m$, proving interlacing. Flach's alternating pairing is perfect on $B_{C,n,p}$ by finiteness and the self-dual finite conditions, as in the simultaneous depth proof. Thus $d_{2i-1}=d_{2i}$ for every $i$; one may split off hyperbolic pairs of maximal order successively. Interlacing forces $\lambda_{2i-1}=d_{2i-1}$ and proves (1).

## The eventually affine exponents

For each minor size $j$ up to the number of rows, consider all the nonzero $j$-rowed minors as series in $X$. At least one exists by full row rank at the nonzero specializations. For each such series $P(X)$ with initial term $cX^k$, at any argument of valuation $a>v_p(c)$ the initial term strictly dominates, giving $v_p(P(x))=ka+v_p(c)$. Taking the minimum over the finite list eventually gives an affine function of $a$ with integral slope. These minima are the successive partial sums of Smith exponents in increasing order, so individual exponents are eventually affine with nonnegative integral slopes. This coefficient argument is uniform in the unit part of the input. The number of growing exponents of the matrix is its row rank loss at zero, since the zero-slope partial sums are exactly the sizes for which some minor has nonzero constant term.

At zero the same Poitou–Tate argument gives the strict dual for $C$. The ordinary rational point Kummer map here means the usual map at both reduction types. Its image at $p$ has corank one: a nontorsion rational point remains nontorsion in $C(\mathbf Q_p)$ and has nonzero formal logarithm after a suitable nonzero multiple. The full local finite group has corank one, so the global-to-local image has corank exactly one. Thus the rank loss is $s-1$; the odd positions among these growing exponents are $s/2$ in number, since $s$ is even.

Finally at exponent $a$ the simultaneous depth comparison identifies $B_{C,n,p}[p^a]$ with the usual finite Selmer group. Its abstract type for sufficiently large $a$ is
$$
                 (\mathbf Z/p^a)^s\oplus A.
$$
Indeed the usual divisible-coefficient Selmer group is the sum of its maximal divisible subgroup and a finite group, and the Kummer exact sequence identifies the finite quotient with $A$. Global invariants cause no kernel. Comparing with (1) now shows every growing exponent is at least $a$ eventually and the bounded factors together give exactly $A$. This proves (2).

In particular the usual $p$-primary group is finite if and only if the third largest Smith exponent stays bounded as $a$ tends to infinity (zero padding understood). Determining this boundedness at infinitely many primes is not supplied by the eventual affine law.
