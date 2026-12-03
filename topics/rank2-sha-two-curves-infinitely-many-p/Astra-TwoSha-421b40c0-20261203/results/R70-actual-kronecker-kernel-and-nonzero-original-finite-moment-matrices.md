# The actual Kronecker kernel, its Gaussian symmetry, and nonzero original finite moment matrices

Use [the original fixed tame-residue array](R68-all-depth-original-ordinary-trace-from-fixed-tame-residues.md). Write $r_T$ for the multiplicities of $\operatorname{div}R_d$, $f=f_d=\partial\log R_d$, $d=137,219$, $\Lambda=\beta\mathbf Z[i]$, $\omega=dz$, $c=\pi_{\mathbf R}/\beta^2$. The symbols $\sigma,\zeta$ in this note denote the Weierstrass sigma and zeta functions of this one square lattice, with $\sigma'(0)=1$. Fix representatives of the tame marks; the formulas are independent of that choice. Put
$$
 F(u,z)=\sum_{k,l\ge0} S_{k,l,d}\frac{u^kz^l}{k!l!},
 \qquad H(u,z)=F(u,z)+f(z).
$$
We prove an identity of germs which in particular gives convergence on a bidisk:
$$
 \boxed{\quad H(u,z)=\sum_T r_T e^{c u\bar T}
              \frac{\sigma(z-T+u)}{\sigma(z-T)\sigma(u)}.\quad}      \tag{1}
$$
At $u=0$ the common pole cancels because $\sum r_T=0$. The function $H(0,z)$ equals the original $f(z)$, since $S_{0,l,d}=0$ by the complete étale norm in the supplement to R68.

### Derivation and the two-variable Fourier series

In the notation of R68, residue at $O$ of $e^{-u\zeta(s)}J(u,\partial)^{-1}\partial^lf(s)\,ds/u$ is $\partial^lf(0)$ by the defining operator identity. At a marked point $T$ the function $B_T(s)=\zeta(T+s)-c\bar T$ is holomorphic. Transfer the invariant derivatives from the marked simple pole to this test by residue integration by parts. Taylor re-summation in $z$ gives exactly
$$
             uJ(u,\partial_z)H(u,z)=-\sum_T r_T e^{-uB_T(-z)}.       \tag{2}
$$
All coefficient operations here are finite and apply first where $z$ is outside the polar set. At $z=T+s$ use $\zeta(-s)=-\zeta(s)$. If $[\ ]_{\rm pol}$ denotes the negative Laurent terms in $s$, one has precisely
$$
       [e^{u\zeta(s)}/u]_{\rm pol}=-J(u,\partial_s)(1/s).
$$
Indeed the coefficient of $s^{-j-1}$ in $e^{u\zeta(s)}$ is $(-1)^{j+1}$ times that in $e^{-u\zeta(s)}$, and $\partial_s^j(1/s)=(-1)^j j!s^{-j-1}$. Applying $J^{-1}$ in (2), which also preserves formal holomorphy in $s$ coefficientwise, shows that $H$ has just a simple pole at $T$ with residue series $r_Te^{cu\bar T}$. Translation $z\mapsto z+\lambda$ multiplies it by $e^{cu\bar\lambda}$, by the quasi-periods $\zeta(z+\lambda)-\zeta(z)=c\bar\lambda$. The right side of (1) has exactly these principal parts and multipliers, by the sigma transformation. Their difference is a formal series with entire coefficients in $z$. Its first possible nonzero coefficient must be an entire periodic function, a constant $b$. For the next coefficient the differences on periods must be $bc\bar\lambda$. Its derivative would then be entire and periodic and hence constant, so the increments would be complex multiples of $\lambda$. Considering the periods $\beta$ and $i\beta$ gives $b=0$. This proves (1), with no unknown holomorphic constant.

For example, the periodic completion $e^{-cu\bar z}H(u,z)$ satisfies, as torus distributions,
$$
    (\partial_{\bar z}+cu)(e^{-cu\bar z}H(u,z))
              =\pi_{\mathbf R}\sum_T r_T\delta_T .
$$
The local coefficient of each delta distribution is exactly its original residue. The zero Fourier mode vanishes, since the right side has mass zero and multiplication by $u$ on formal coefficients is injective. With character $\exp(2\pi_{\mathbf R} i\,\operatorname{Re}(\bar\gamma z)/\beta)$ at $\gamma\in\mathbf Z[i]$, the eigenvalues of $\partial_{\bar z},\partial_z$ are $\pi_{\mathbf R}i\gamma/\beta,\pi_{\mathbf R}i\bar\gamma/\beta$. Therefore, for $k>l+1$,
$$
 S_{k,l,d}=\frac{\pi_{\mathbf R} k!(-c)^k}{\beta^2}
 \sum_{\gamma\ne0}\widehat r_d(\gamma)
      \frac{(\pi_{\mathbf R}i\bar\gamma/\beta)^l}
           {(\pi_{\mathbf R}i\gamma/\beta)^{k+1}}.                    \tag{3}
$$
The sum converges absolutely in this range, so it may be evaluated at $z=0$. This identifies the array with actual Eisenstein–Kronecker coefficients in the stated normalization. The exact finite Fourier coefficients of the original $r_d$ are in [the complete marked convolution, R17](../../Astra-2Sha-a091f83b-20261203/results/R17-exact-weil-evaluation-of-the-two-original-robert-divisors.md).

### Symmetry on the true multiples-of-four block

Put $\alpha=d(1-i)^3=-2d(1+i)$. Write $h_{k,l}=\partial_u^k\partial_z^l H(0,0)$, so $h_{k,l}=S_{k,l,d}$ for $k>0$ and $h_{0,l}=\partial^l f(O)$. There is a true functional equation
$$
   \alpha H(\alpha z,u/\bar\alpha)
      =-2id\big(H(u,z)+i^{-1}H(u/i,z/i)\big).                       \tag{4}
$$
In $z$, the left transforms at $\lambda$ by $e^{cu\bar\lambda}$: the additional phases at $T$ are trivial since $\bar\alpha T\in\Lambda$. Its candidate poles are $T_\gamma=\beta\gamma/\alpha$, and the residue there is $e^{cu\bar T_\gamma}$ times
$$
 \sum_A r_A\exp\big(c(\alpha T_\gamma\bar A-\overline{\alpha T_\gamma}A)\big)
    =\widehat r_d(i\gamma)
    =-4id\sin\big(\pi_{\mathbf R}(\Re\gamma+\Im\gamma)/2\big)\chi_d(N\gamma).
$$
The last equality is R17's exact Gauss formula using its common divisor $2(\delta_{\mathcal C}-\delta_{-\mathcal C})*V_d$, $\mathcal C=\beta/(1-i)^3$. The actual $r_d(T_\gamma)$ on the dyadic classes $\pm d\bmod (1-i)^3$ is $\pm2\chi_d(8)\chi_d(N\gamma)$ and is zero on the other classes; the $[i]$ rotation gives the same two coefficients on $\pm id$. The sine is $\chi_{-4}(d)$ on the positive two classes. The identity $\chi_{-4}(d)\chi_d(8)=1$ holds for both $137$ and $219$. Even-norm $\gamma$ and Gaussian nonunits at the odd marking primes have zero on both sides. Thus the transformed residues equal those for $-2id(r_d+[i]_*r_d)$. The sigma identity $\sigma(iz)=i\sigma(z)$ gives the second summand on the right of (4). The same quasi-period uniqueness as for (1) proves (4), either at generic $u$ or as a formal germ; the apparent $z=0$ singularity on the left is removable by zero mass. Comparing coefficients for $4\mid k,l$ gives
$$
                     \alpha^k h_{k,l}=\alpha^l h_{l,k}.               \tag{5}
$$
Here $-2id(1-i)=\alpha$ and $\alpha^4=\bar\alpha^4$. In particular $S_{4j,0,d}=\alpha^{-4j}\partial^{4j} f(O)$ for $j>0$. The first such value is nonzero: the original weight-five derivative has the absolutely convergent nonzero Hecke Euler product in R65's calculation of the fixed Lie coefficients, or directly in the original weight specialization R3/R4 with $j=5$. The leading Lie coefficient of $\log R_d$ at that order differs by the displayed nonzero factorial when differentiated to $f_d$.

### An entire kernel and bounds for the actual consecutive minors

Let $\mathcal S=\operatorname{supp}\operatorname{div}R_d$ and take negation-paired representatives. The entire function
$$
 A(z)=\prod_{T\in\mathcal S}\sigma(z-T)/\sigma(-T)
$$
has $A(0)=1$. It has algebraic Taylor coefficients: the logarithmic derivative is a sum of $\zeta(z-T)$ whose constant terms cancel in opposite pairs; subsequent derivatives are algebraic derivatives of $-x$ at those marks. The coefficients of $\sigma(u)/u$ are algebraic as well. Since $F(0,z)=0$, the kernel
$$
                    \frac{\sigma(u)}{u}A(z)\frac{F(u,z)}u
$$
is entire on $\mathbf C^2$ by (1). Its supremum on $|u|\le R$, $|z|\le R'$ is at most $\exp(C_d(1+R^2+(R')^2))$ for $R,R'\ge1$. This follows by writing (1) after clearing denominators, applying the sigma quasi-period bound $|\sigma(w)|\le C\exp(C|w|^2)$, and using the maximum principle at the removable loci. The entire $A(z)f(z)$ satisfies the same bound: on translates of a fixed fundamental parallelogram its local poles have cancelled and the finite product's quasi-period multipliers have that growth. For separate radii one may use the boundary in each variable to handle powers of $u$ in denominators.

On the consecutive $n$ rows and columns starting at zero, multiplying a coefficient matrix by two separate power series of constant one acts on the left and right by triangular matrices of determinant one. Apply this to $F/u$: its original matrix has entries $S_{i+1,j,d}/((i+1)!j!)$, $0\le i,j<n$. Cauchy's inequality on the two optimized circles bounds each cleared coefficient by $\exp(-\tfrac12 i\log(i\vee1)-\tfrac12j\log(j\vee1)+O_d(i+j+1))$. The determinant bound follows by the expansion or Hadamard, retaining the separable row and column factors:
$$
 \log\left|\det\left[S_{i+1,j,d}/((i+1)!j!)\right]_{i,j<n}\right|
                       \le-\tfrac12 n^2\log n+O_d(n^2).             \tag{6}
$$
This implies $+\tfrac12 n^2\log n+O_d(n^2)$ as an upper bound on the log modulus of the unnormalized determinant. It allows the determinant to be zero.

On the actual multiples-of-four block project both $u,z$ separately by averaging their four rotations and denote the result by a subscript $4$. The corresponding clean kernel is
$$
 \frac{\sigma(u)}u\left(\prod_{\delta\in\mu_4}A(\delta z)\right)
                                \frac{F_4(u,z)}{u^4}.
$$
The two multipliers have constant one and are power series in $u^4,z^4$ separately; $F_4$ is divisible by $u^4$. Thus the same argument on consecutive coefficients of $u^4,z^4$ gives
$$
 \log\left|\det\left[S_{4(i+1),4j,d}/((4i+4)!(4j)!)\right]_{i,j<n}\right|
                       \le-2 n^2\log n+O_d(n^2).                    \tag{7}
$$
The logarithmic upper bound on the unnormalized determinant is $2n^2\log n+O_d(n^2)$. These identities do not use an arbitrary column subsequence in the triangular determinant argument.

### A specified positive Gram determinant at every size

Let $B$ be the cardinality of $\bigcup_{\delta\in\mu_4}\delta^{-1}\mathcal S$. For each $n\ge1$ set
$$
 L_n=\left\lfloor\frac{4n+B+8nB}{4}\right\rfloor,\qquad
 M_n=(S_{4i,4j,d})_{1\le i\le n,\ 0\le j\le L_n}.
$$
Then the exact algebraic matrix satisfies
$$
                        \det(M_n\overline{M_n}^{\,t})>0.              \tag{8}
$$
One may scale each row or column by any fixed nonzero constants, including the reciprocal factorials. Formula (8) does not assert that a particular leading square minor in (7) is nonzero.

First, the functions $[u^{4i}]F_4(u,z)$ for $1\le i\le n$ are independent. If $\lambda=\beta$ and $m$ is an integer, the precise quasi-periods and the two independent averages give
$$
  F_4(u,m\lambda)= \left(\sum_{j\ge0}\frac{(cm\beta u)^{4j}}{(4j)!}\right)
                     H_4(u,0),
$$
using $f(m\lambda)=f(0)=0$. The factors separate since for fixed $\xi\in\mu_4$ the four $\xi\bar\delta$ permute $\mu_4$. The latter series $H_4(u,0)$ has order exactly four by (5) and the nonzero weight-five coefficient. Thus the $4i$th coefficients at these points are polynomials in $m^4$ of successively exact degrees $i-1$.

Here is a finite jet bound for their restrictions at the origin. On the universal vectorial extension use $\mathbf C^2/\{(\lambda,c\bar\lambda)\}$ and compactify each additive fiber to $\mathbf P^1$, obtaining the smooth ruled surface $X\to E$ with infinity section $C_\infty$. Its normal bundle is trivial since the transition maps on the affine fiber are translations, hence $C_\infty^2=0$. Completing the rotated summand $H(\xi u,\delta z)$ by $\exp(-\xi\bar\delta u w)$ in coordinates $(z,w)$ makes it invariant under the full period lattice in this surface. Each $u^{4i}$ coefficient of the average is a meromorphic function on $X$, with pole order at most $4i$ at $C_\infty$ and at most one on each of the above $B$ fibers. Indeed locally it is a polynomial in $w$ of degree at most $4i$ with meromorphic coefficients having at most those simple base poles, by (1). It is algebraic by projectivity of the ruled surface. Along $(z,0)$ these positive $u$ coefficients are exactly the original rows. The constant $u$ coefficient $f$ discarded from $F$ does not affect this construction.

The translation-invariant vector field $V=\partial_z$ with $dw=0$ is regular on $X$: group translations extend to the projective fibers and fix infinity. Its one-parameter leaf in the open group is Zariski dense. In fact a proper algebraic subgroup containing it would have a one-dimensional identity component mapping isogenously onto $E$ since its Lie image is nonzero on the base. Such a subgroup must be an elliptic curve (the kernel is finite and a connected affine one-dimensional algebraic group cannot dominate $E$). The period condition for its horizontal line would require $c\bar\lambda=0$ on a finite-index sublattice in this $dw=0$ frame, which is impossible. The same density holds for a translate of the leaf. In particular no irreducible divisor meeting the open group is $V$-invariant.

A nonzero linear combination $G$ of the rows extended as above has pole bound $R C_\infty+B\,\mathfrak f$, $R=4n$, where $\mathfrak f$ is the numerical fiber class. It is regular at the chosen origin on the leaf. For each irreducible component $C$ of its zero divisor other than $C_\infty$, write $C\equiv a C_\infty+b\mathfrak f$ numerically. These integers are nonnegative, since $a=C\cdot\mathfrak f$ and $b=C\cdot C_\infty$, and $a+b\ge1$. The ruled-surface numerical group is generated by the section and fiber, as follows also by restricting a divisor to a generic fiber and subtracting that many sections. With multiplicities $n_C$, numerical equivalence of the zero and pole divisors gives $\sum n_C a\le R,\ \sum n_C b\le B$. For the second inequality, actual poles here are only at $C_\infty$ and the listed fibers, so it holds for the actual pole divisor.

The normal derivative by $V$ of a local equation of $C$ gives a globally defined section of $\mathcal O_X(C)|_C$; it is nonzero because the curve is not invariant. Its zero length is $C^2=2ab$. This remains valid for an integral singular component, since a generically nonzero section on the integral proper curve cuts an effective Cartier divisor and its degree is the degree of the line bundle. If a local equation of $C$ vanishes to order $j$ on the leaf at the origin, its derivative vanishes to order $j-1$. The local quotient by these two equations then surjects onto $\mathbf C[[z]]/(z^{j-1})$ via restriction to the smooth leaf. Hence $j\le1+C^2$. Summing with multiplicities gives
$$
              \operatorname{ord}_{(z,0)}G\le R+B+2RB .
$$
A zero combination of all columns through $4L_n$ would have order at least $4(L_n+1)$, since each averaged row has only multiples of four. This contradicts the bound for independent rows. Thus $M_n$ has rank $n$, proving (8) by the usual complex Hermitian Gram identity.

The positive statement is about the specified rectangular finite truncation. Equations (6)–(7) apply to the stated consecutive square minors. Passing from divisibility in the distinguished two-dimensional weight grid to additional Smith factors of a full matrix would require control of its other tame residue classes. Neither (5) nor (8) establishes that transfer or the infinite-prime finiteness statement.
