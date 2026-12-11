# R1852 — A weight-three test on one fixed level with all moving primes removed

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-a-weight-three-test-on-one-fixed-level-with-all-moving-primes-removed.md)。以下保留全部证明正文。

# A weight-three test on one fixed level with all moving primes removed

Use $E:y^2=x^3+225$, $N=24300$, the fixed marked map $\phi$, and the linear polynomial of [the two-logarithm calculation](../notes/2026-12-11-two-inert-logarithms-and-one-linear-harmonic-polynomial-on-both-study-prime-lattices.md). Fix a positive nonsquare integer $a$ and put
$$
                                M=\operatorname{lcm}(16N,4a) .
$$
Take sufficiently large $p\equiv2\bmod3$ with $(a/p)=-1$. Let $f=q$ or $f=qr$ for distinct primes $i\mid f$ satisfying
$$
             i\nmid pM,\qquad i\equiv-1\bmod p,\qquad
             i\equiv2\bmod3,\qquad (a/i)=-1 .
$$
Examples are $a=2$ with $p\equiv11\bmod24$, or $a=7$ with $p\equiv71\bmod120$ and $(p/7)=1$. In either case the auxiliary choices exist by the Chinese remainder theorem and Dirichlet's theorem. Fix an odd character $\eta$ modulo $60$ extended by zero on nonunits.

We construct reductions of cusp forms $G_{p,f,\eta}$ of **weight three on the fixed level $\Gamma_1(M)$** satisfying
$$
    \boxed{\quad
          \dim_{\mathbf F_p}\operatorname{Sel}_p(E/\mathbf Q)\ge3
                \ \Longrightarrow\ \overline G_{p,f,\eta}=0.
        \quad}                                                      \tag{1}
$$
The reductions transform by a character under $\Gamma_0(M)$. If nonzero, their first nonzero index is at most
$$
                   \frac14[\mathrm{SL}_2(\mathbf Z):\Gamma_0(M)] .   \tag{2}
$$
In particular the bound is independent of $p$ as well as $f$. One nonzero coefficient proves that the entire usual $\Sha(E/\mathbf Q)[p^\infty]$ is zero. The fixed level refers to the reductions. The initial characteristic-zero theta expressions have level dividing $Mf$.

## An integral extension at the study prime

Use the two lattices $L_0,L$ and their forms $Q_0,Q$ at each marked supersingular vertex $x$ as in the two-logarithm calculation. With the unramified crystalline frame there, write
$$
           w^*=\begin{pmatrix}b&D\\pC&-b\end{pmatrix},
                \qquad J_x(w)=2c_0 b+h_1 C,\qquad w\in L_0 .
$$
Here $b$ denotes the diagonal entry, reserving $a$ for the fixed integer. Its reduction is the action on the Hodge line, independent of the chosen frame. The map $w\mapsto\bar b$ has kernel $L$ and its image is the trace-zero line in $\mathbf F_{p^2}$ by the division residue field description. Choose $\kappa\in\mathbf F_{p^2}$ with $\kappa^2=a$. It spans that line. Define an integral rank-four lattice and a linear polynomial by
$$
      \mathcal L_x^+=
       \{(w,n)\in L_0\oplus\mathbf Z:\bar b=\kappa n\},
      \qquad R(w,n)=\frac{Q_0(w)+a n^2}{p},\qquad J_x^+(w,n)=J_x(w).
                                                                         \tag{3}
$$
Indeed $Q_0(w)\equiv-b^2\bmod p$. The congruence in (3) has index $p$. Before the index change and division of the form, the Gram determinant is
$32N^2p^2\cdot 2a$. This follows from the determinant of the radical lattice in [the quaternary calculation](../notes/2026-12-11-a-weight-five-contraction-with-an-index-bound-independent-of-the-inert-conductor.md) by $[L_0:L]=p$ and $Q_0=pQ$ on $L$. Consequently
$$
                   \det\mathcal L_x^+=64N^2a .
$$
In particular the lattice is self-dual at $p$. The vector $e=(0,p)$ is primitive, has norm $ap$, satisfies $J_x^+(e)=0$ and has orthogonal complement exactly $(L,Q)$. At fixed $a$ only finitely many positive definite integral lattice classes occur, by the determinant bound. The marked vector can vary.

Let $\nu(w)$ denote the scalar on the cyclic subgroup of order $60$ in the marking. The kernel $\mathcal L_x^\flat$ of $\nu$ has index $60$, determinant $64N^2a\cdot60^2$ and level dividing $M$. Away from $p$ the congruence in (3) imposes no condition. At $3,5$ the ternary form there is locally $-(u^2+Nvw)/p$ with $u$ divisible by $3,5$ respectively in the kernel. At $2$ it is $-(u^2+4Nvw)/p$ with $4\mid u$. This gives level dividing $16N$ on the ternary part at all these primes, as in the quaternary calculation. The unary part contributes level dividing $4a$ away from $p$. In particular $M$ divides $16Na$, and one can also use that coarser level throughout. The index and the determinant follow from the scalar coordinate, and both lattices remain self-dual at $p$.

## The expression and its ordinary-primary implication

For each $i\mid f$ choose $\sqrt a$ in the quadratic residue field extension at $i$. For $A$ a trace-zero matrix on the $i$-torsion of the marked source, write $A^2=d(A)I$. Use the following weight on its lines, with the notation of [the finite Weil calculation](../notes/2026-12-11-the-nonsplit-quotient-of-the-finite-weil-weights-and-the-identically-zero-split-summand.md)
$$
          \Psi_i(A,s)=
           \begin{cases}
             W_{s\sqrt a}(A),&s\ne0,\ d(A)=a s^2,\\
             0,&\text{otherwise}.
           \end{cases}                                               \tag{4}
$$
Integral representatives on actual lines can be chosen constant under simultaneous scaling of $A,s$, using $A/s$ on the support. Take zero off the support. For a tuple of lines $(H_i)_{i\mid f}$ let $g$ be the quotient by their direct sum and $y$ its marked target. Choose integral algebraic lifts of the linear polynomials on $L_0$ at the finitely many vertices. Use tildes for all these lifts. Form
$$
 \begin{split}
      G_{p,f,\eta}(\tau)
       =\sum_x\sum_{(w,n)\in\mathcal L_x^+}
          \eta(\nu(w))\!
             \sum_{(H_i)}
                    \left(\prod_{i\mid f}
                         \widetilde\Psi_i(w\bmod i,n\bmod i)(H_i)\right)
                    \widetilde J_y(gwg^{-1})\
                         \mathbf e\big(R(w,n)\tau/f\big),
            \qquad \mathbf e(t)=\exp(2\pi i t).
 \end{split}                                                         \tag{5}
$$
The argument of the polynomial is taken at $p$. The exponents are integral by (4). In particular $R/f$ uses the divisor $pf$ of $Q_0(w)+a n^2$, with no extra factor of $p$ in the polynomial.

To prove (1), fix $n$ and $B=Q_0(w)$ in (5). The unit marking test gives the required split unit discriminant at $2,3,5$ as in [the marking calculation](../notes/2026-12-11-a-linear-index-bound-for-the-entire-inert-theta-test-by-a-generic-square.md). For fixed $B$ each orientation fixes $\nu(w)$ and conversely. At each $i\mid f$ the discriminant $-B$ is nonsquare by the support and the square root for the logarithm is $n\sqrt a$. This choice is constant on each orbit. Three cases at $p$ exhaust the sum.

* If $p\nmid B$, the field of discriminant dividing $-B$ by a square is inert at $p$. Of the two types exactly the one with eigenvalue $\lambda$ of $w$ satisfying $\bar\lambda=\kappa n$ enters (3). There is a whole orbit of that type at each order in the lifting bijection of [the companion calculation](../notes/2026-12-11-the-companion-inert-lattice-and-the-integral-of-the-whole-weighted-theta-series.md). On this orbit the polynomial reads $2\lambda\log_E\phi/p$ after reduction, by (4) of the two-logarithm calculation.
* One has $p\mid B$ if and only if $p\mid n$ by (3). If $p\parallel B$, then $w\in L$ and $B'=B/p$ is a unit. The condition in (3) is automatic. The orbit bijection of [the ramified calculation](../notes/2026-12-11-an-intrinsic-inert-logarithm-and-the-whole-harmonic-theta-series-for-the-original-primary.md) for $Q(w)=B'$ applies with one fixed choice of type. The reading is $-B'(\log_E\phi)_{\rm odd}/\lambda$ for $\lambda^2=-pB'$, by (5) of the two-logarithm calculation.
* If $p^2\mid B$, then $w\in p L_0$ by the division radical identity, and the polynomial is zero modulo $p$ at every target.

For $f=q$ apply the indicated reading to the first relative moment of the ramified and companion calculations. For $f=qr$ apply it to the intrinsic product moment of the two-logarithm calculation. These are full orbit sums for each separate order and type, killed under $d\ge3$ without any class number condition. This proves (1). At $p\parallel B$ for a single $q$ there is in fact an additional sign restriction explained below.

## Signs and types

The change $n\mapsto-n$ alone interchanges the two choices of $\kappa$. It multiplies the product of line weights by $(-1)^{\omega(f)}$ because each assigned root is negated. Thus at $p\nmid B$ for one prime it is important to retain the single type in (3). Summing over both choices of $\kappa$ would kill the expression for $f=q$. At $p\mid B$ both signs of $n$ already enter and the single-prime contribution cancels. For two primes the signs agree.

Simultaneous negation of $(w,n)$ preserves (3). It preserves each local vector by simultaneous scaling and changes both $\eta(\nu(w))$ and $J$ by a sign. Its contributions agree. Negating $w$ alone changes the lattice choice just as negating $n$ alone does. All these statements refer to the reduced contraction, so arbitrary constants in the line representatives are immaterial.

For a level prime $t\mid N$, let $\epsilon_t$ be the Atkin–Lehner sign on the newform of $E$ for the full $t$-power. Transport of $w$ through that marked isogeny preserves its Hodge eigenvalue at $p$. It reverses the scalar on the $t$-part of the marking, since the complementary split factor has the opposite eigenvalue, and preserves the others. The line weights are transported identically up to constants, and the logarithm of the image changes by $\epsilon_t$, since the difference of the two maps after multiplication by this sign is constant torsion. Thus the factor from this reindexing is $\eta_t(-1)\epsilon_t$ for the local component of $\eta$. One should take
$$
                          \eta_t(-1)=\epsilon_t
                               \qquad(t=2,3,5).
$$
These choices exist modulo $4,3,5$ respectively, and give odd $\eta$ since the total Fricke sign is negative. In particular full Fricke transport has factor $+1$. Composing it with simultaneous negation preserves the marking root and again gives factor $+1$. This checks the stated symmetries without asserting nonvanishing.

## Why both moving levels disappear

On $f\mathcal L_x^\flat$ take the form $R/f$. Its dual is $(\mathcal L_x^\flat)^\vee$ for $R$, and its finite module has the old discriminant part with form multiplied by $f$ and the parts $\mathcal L_x^\flat/i\mathcal L_x^\flat$ for $i\mid f$. Each latter form in the additive character of denominator $i$ is a nonzero multiple of
$$
                              -d(A)+a s^2 .
$$
Indeed away from $p$ the matrix and integer coordinates are unrestricted at $i$, and the other denominators give just a common unit. The determinant is nonsquare there. The old classes used in (5) are the scalar-residue classes from $\mathcal L_x^+/\mathcal L_x^\flat$ with the corresponding inverse scaling by $f$. They are isotropic. The marking character transforms by a common character under scalar units.

The polynomial is linear harmonic in four variables. Poisson summation therefore gives weight $4/2+1=3$, and the components vanish at every cusp by positive definiteness and the positive degree. As in the quaternary calculation, the upper triangular actions in the finite Weil law give a finite character on $\Gamma_0(Mf)$ in characteristic zero. At $i\mid f$ this uses precisely isotropy and simultaneous scaling invariance of the lifted vectors. The common old character is independent of the vertex by the determinant and signature formula and the common marking scalar action. The entire discriminant is prime to $p$, and the dual lattices locally at $p$ coincide with the original lattices there. Hence all Fourier expansions after slashing are integral at the chosen prime above $p$.

For clarity we check the kernel of the contraction at each $i\mid f$ after reduction, including when the other prime is also being transformed. First, constant line vectors pair to zero even with all other lines fixed. At fixed old source and transported vector this is the full $i$-neighbor sum of $J$ at the other target. For each of the three cases of the orbit reading above this follows from the exact Hecke relation $a_i=0$ on the lifted point. The relation includes all horizontal and downward lines and holds without any splitting condition at $i$. Even if a conductor contains $i$, the element transported through the isogeny is integral at $p$ and rational on the CM lift, which suffices for the readings by homogeneity. This argument also applies to the fractional indices produced by a finite transformation. It does not require support as in (4) at the transformed primes.

Second, the split shell $E_t$ at $i$ from the finite Weil calculation pairs to zero in the global sum whenever each other local factor is a split or nonsplit shell vector. At each fixed $n,B$ the two eigenlines at $i$ give the two horizontal Artin permutations on every order, preserving the selected $p$-type as well as the marking scalar. The other local shell vector is transported under these permutations up to a constant on its lines, already killed by the first assertion. The two permutations thus give identical totals with opposite signs. When $p^2\mid B$ the assertion follows from pointwise vanishing as before. This proves that the tensor of the nonsplit quotients suffices after every finite transformation, by invariance of the split subspace at each prime.

At $i$ take an additive character $\psi$ absorbing the common unit of the local form. In the Fourier kernel $\psi(-\operatorname{tr}(AY)+2a s m)$ the coefficient at $d(Y)=a t^2$ of the unnormalized transform of (4), modulo split errors, is
$$
             -i\sum_{s\in\mathbf F_i}
                   \psi(2a s m)\big(\psi(-2a st)-\psi(2a st)\big)
              =-i^2(\mathbf 1_{m=t}-\mathbf 1_{m=-t}) .
$$
Here $i$ denotes the prime. This is the nonsplit Fourier formula of the finite Weil calculation. The normalized rank-four Gaussian sign is $-1$ by the nonsquare determinant. Hence the normalized inversion fixes the vector modulo the killed errors. The phase generators fix it by support. This proves that every slash by $\Gamma_0(M)$ reduces to the original expansion up to the common old character, trivial on $\Gamma_1(M)$.

One can read this last assertion as actual descent of the cusp form in characteristic $p$. Work on the full-level component with prescribed Weil pairing over an extension containing the necessary roots of unity. The level $Mf$ is prime to $p$ and at least three. Integrality and equality of the reduced sections follow from the [Katz $q$-expansion principle, Section 1.6](https://web.math.princeton.edu/~nmk/old/padicpropMFMS.pdf). On the open curve the map forgetting auxiliary full level to $\Gamma_1(M)$ is a finite étale torsor for the change-of-level group on this component. The invariant section descends by faithfully flat descent. It extends and vanishes at the cusps because its pullback does, as is seen by the local orders on the finite cover. This uses no averaging by a group order divisible by $p$.

Finally (2) also follows directly without descent by taking the norm of (5) to $\Gamma_0(M)$ and applying the bound in the quaternary calculation with weight three. Every coset factor has the same reduced order, and one cancels the number of factors as ordinary integers. The indices of the original ternary norms inside (5) can still grow with $pf$. The fixed weight and level do not establish the required nonvanishing for infinitely many $p$.