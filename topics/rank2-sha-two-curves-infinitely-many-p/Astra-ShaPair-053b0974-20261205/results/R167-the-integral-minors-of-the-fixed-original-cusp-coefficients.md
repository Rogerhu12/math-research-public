# Integral minors of the fixed cusp coefficients of the original logarithm

Use the notation of the fixed Gaussian logarithm series. In particular $M=4\ell$, $t=q^{1/M}$, $h_c(t)$ is the Fourier expansion of the fixed meromorphic section of weight one at a chosen cusp, and $w_c$ is the effective width. The geometric factor is $w_c$ even when all expansions are put in the larger common parameter $t$. Set $H_c(t)=h_c(t)\Delta(t^M)$. Write $u_{c,r}=[t^r]U_c(t)$ for the fixed Gaussian symbols in the previous result. Fix one of the two primes $\lambda,\bar\lambda$ over each split rational prime, and take $v_\lambda$ with $v_\lambda(\lambda)=1$, extended linearly on the symbol coefficients.

The coefficient matrix for the original first digit, including the ordinary endpoint, is
$$
 C_{n,\lambda}=\sum_c w_c\left([t^{Mn}]H_c(t)v_\lambda U_c(t)
 -\sum_{1\le r<M}v_\lambda(u_{c,r})[t^{(M-r)n}]H_c(t)\right),
 \qquad n\ge1.                                                       \tag{1}
$$
Here the coefficient operation in the first term applies to the product. Take both rows of curves by adjoining their two fixed coefficient fields and using the respective $M,w_c,h_c$. Row indices can then be pairs $(d,n)$. The following bound applies to any selection of rows, columns and sizes, including either original curve alone.

**Integral minor bound.** There are a fixed number field $F$, a positive rational integer $b_0$ and a constant $C_0$, independent of $X$, of all the split prime columns, and of the choices of rows, such that the following holds. For $n\le X$ every entry belongs to $b_0^{-1}\mathcal O_F$. For any $s$ rows and $s$ columns let $D_{I,J}$ be their determinant. At every embedding $\tau:F\hookrightarrow\mathbf C$ one has
$$
       \log^+|\tau(b_0^s D_{I,J})|
              \le C_0(X+s)\log(2+X+s).                                \tag{2}
$$
Thus a nonzero minor produces the nonzero rational integer $N_{F/\mathbf Q}(b_0^sD_{I,J})$ with the same bound on its logarithm after multiplication of the right hand side by $[F:\mathbf Q]$. No large split column needs to be removed to obtain (2).

**A common level-one denominator.** Each interior pole of $h$ is a fixed CM point. This includes all the fixed prime-to-level Hecke translates used in constructing the principal parts. Its $j$-invariant is an algebraic integer. Take a common multiset $\mathcal J$ of these invariants and their conjugates, with sufficient multiplicity to clear all the poles of both sections. Define
$$
        D(q)=\prod_{j_0\in\mathcal J}(E_4(q)^3-j_0\Delta(q)).
$$
This is holomorphic at level one, has algebraic integral Fourier coefficients and has constant coefficient one. We can take the multiset Galois invariant. Since $E_4^3-j_0\Delta=(j-j_0)\Delta$ and $\Delta$ has no interior zeros, $D h$ extends holomorphically at every interior point. The section $h$ is already holomorphic at all cusps. Thus $D\Delta h$ is a holomorphic modular form of fixed weight and fixed congruence level. At every chosen cusp its expansion is exactly $D(t^M)H_c(t)$. The factor $D$ here clears a denominator in the coefficient matrix; the defining marked functional still uses the original $h$.

There is a fixed common integer clearing all coefficients of the finitely many $D(t^M)H_c(t)$. For completeness, each cusp scaling gives a form for a congruence group containing $\Gamma(M)$, and replacing $\tau$ by $M\tau$ gives a form for $\Gamma_1(M^2)$ with integral exponents. Indeed conjugation of $\Gamma_1(M^2)$ by $\operatorname{diag}(M,1)$ takes the upper right entry into $M\mathbf Z$ and the lower left entry into $M\mathbf Z$. The weight here is greater than two. Decompose at this fixed level into eigencharacters, newforms with degeneracies, and Eisenstein series for pairs of Dirichlet characters with degeneracies. The normalized cusp eigenforms have algebraic integral Fourier coefficients, and the positive Eisenstein coefficients are divisor sums of roots of unity times integral powers; the finitely many Eisenstein constants admit one common denominator. All basis changes and coefficients of our forms are algebraic, by solving a nonsingular finite system of Fourier equations. This yields the asserted common denominator. The same description gives a polynomial bound $C(1+k)^a$ at coefficient $k$ at all embeddings, for fixed $C,a$; the elementary polynomial Hecke bound or the usual bound for holomorphic cusp coefficients suffices. The same assertion applies to $D$ itself.

Every $u_{c,r}$, after the valuation coordinate, also has a fixed common denominator at all indices and all columns. Indeed the finite Weil labels belong to a fixed bounded-denominator set and $v_\lambda(\bar z/z)$ is an integer. At $t$-index $r$ there are $O(1+r)$ lattice points and $|v_\lambda(\bar z/z)|\ll\log(2+r)$ uniformly, by clearing the fixed Gaussian lattice denominator. Consequently all coordinates of
$$
             D(t^M)H_c(t)\,v_\lambda U_c(t)
$$
are bounded by another fixed polynomial in the Fourier index at every embedding, with one fixed denominator. The finitely many $v_\lambda(u_{c,r})$ for $0<r<M$ satisfy the same uniform assertion, including the old columns. Enlarge $F$ to contain the fixed cusp coefficients, Weil labels, and poles.

**The integral system and its complementary minor.** For $N\ge0$ let $T_N(d)$ be the $(N+1)$-by-$(N+1)$ lower triangular Toeplitz matrix with entries $d_{j-i}$ at row $j$, column $i$, $0\le i\le j\le N$, for $d(z)=\sum d_kz^k$. In our applications $d_0=1$ and $d_k$ are integral. Hence $T_N(d)$ and its inverse are integral and $\det T_N(d)=1$.

For one curve form the first block $T_X(D)$ in the variable $q$. Let its right-hand column for $\lambda$ have entry
$$
      b_{n,\lambda}=\sum_c w_c[t^{Mn}]D(t^M)H_c(t)v_\lambda U_c(t),
               \quad 0\le n\le X .
$$
Since $D(t^M)$ has only terms of index divisible by $M$, solving this triangular system recovers the uncorrected coefficient at all integer indices. For each pair $(c,r)$, $1\le r<M$, add the block $T_{(M-r)X}(D(t^M))$ in the variable $t$, with right-hand column at index $j$ given by
$$
     b_{c,r,j,\lambda}=w_c\,v_\lambda(u_{c,r})[t^j]D(t^M)H_c(t).
$$
The solution at $j=(M-r)n$ is exactly the corresponding correction in (1). Terms of zero coefficient may be kept. For two curves take the direct sum of all these blocks. Write $T$ for the resulting square matrix, and $B_J$ for its rectangular right-hand matrix restricted to the selected columns. Its size in the one-curve case is
$$
 k_X=X+1+\sum_c\sum_{r=1}^{M-1}\big((M-r)X+1\big);
$$
for the joint matrix add these two sizes. In particular $k_X\ll X+1$ with a fixed level-dependent constant. The extraction matrix $E_I$ has size $s\times k_X$. At row $(d,n)$ it extracts with coefficient $+1$ index $n$ from the first block for $d$, and with coefficient $-1$ index $(M-r)n$ from every correction block for $d$. Its other entries are zero. Thus
$$
 C_{I,J}=E_I T^{-1}B_J,\qquad
 b_0^sD_{I,J}=\det\begin{pmatrix}T&b_0B_J\\-E_I&0\end{pmatrix}.        \tag{3}
$$
The second identity is the Schur complement with $\det T=1$. Choose $b_0$ once to clear the entries of the right-hand blocks as above. This gives entry integrality for $b_0 C$ as well. The block matrix in (3) is integral of size $k_X+s$ and every entry has absolute value polynomial in $X+1$ at all embeddings, uniformly in $J$. Hadamard's inequality proves (2).

**The actual congruence.** With the orientation just fixed, let $\beta_\lambda=\lambda/\bar\lambda$ for a Gaussian prime generator. This is well defined modulo roots of unity and $v_\lambda(\beta_\lambda)=1$. On the study ray and away from the fixed exceptional primes, the previous cusp formula says exactly
$$
   b^{-1}\bar\pi^{12}M'_d(0)\equiv
       -\sum_\lambda C_{(d,p),\lambda}\,\ell_p(\beta_\lambda)\pmod p.    \tag{4}
$$
Only $r=N\lambda\le M p$ and the fixed old primes can occur. The study-prime coordinate vanishes identically there. Thus the complete matrix restricted to $1\le n\le X$ has finitely many columns even before any minor is taken. If the original derivative is zero, (4) puts its own study row in the kernel of this $p$-dependent logarithmic functional. The second curve supplies its own study row against the same functional upon using the union of the columns and the common embedding. Equation (4) does not yet imply that any fixed nonzero minor in (3) is divisible by that study prime: neither a common integral log column with a suitable archimedean bound nor row annihilation at the other indices $n$ has been established. The bound (2) controls the coefficient part of this problem.
