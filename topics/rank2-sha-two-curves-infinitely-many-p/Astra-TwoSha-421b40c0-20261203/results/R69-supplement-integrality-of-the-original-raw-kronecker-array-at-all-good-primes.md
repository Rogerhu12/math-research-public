# Integral unnormalized coefficients of the original mixed Kronecker array at both ordinary and inert primes

Write $\Lambda=\beta\mathbf Z[i]$ for the period lattice of $E_1$ in its fixed invariant differential, $A_\Lambda={\rm area}(\mathbf C/\Lambda)/\pi=|\beta|^2/\pi$, and $r_T$ for the multiplicities of either of the two fixed Robert divisors. In particular $r_{-T}=-r_T$ and the support consists of nonzero torsion points killed by a fixed positive integer $N>1$. The array $S_{k,l,d}$ from [R68](R68-all-depth-original-ordinary-trace-from-fixed-tame-residues.md), with its kernel proved in [R70](R70-actual-kronecker-kernel-and-nonzero-original-finite-moment-matrices.md), lies in its stated fixed number field. There is a finite set of rational primes independent of $k,l$ such that
$$
 v(S_{k,l,d})\ge0
 \quad(k,l\ge0)
 \tag{1}
$$
at every place above every prime outside this set, including the primes inert in $\mathbf Q(i)$. For each remaining finite place $v$ one has $v(S_{k,l,d})\ge-C_v(1+k+l)$. Formula (1) concerns the raw differentiated coefficients, before division by $k!l!$.

We use two published theorems. K. Bannai and S. Kobayashi, *Algebraic theta functions and p-adic interpolation of Eisenstein–Kronecker numbers*, Duke Math. J. 153 (2010), 229–295: Theorem 1.17 in [arXiv:math/0610163](https://arxiv.org/pdf/math/0610163). G. Kings and J. Sprang, *Eisenstein–Kronecker classes, integrality of critical values of Hecke L-functions and p-adic interpolation*, Ann. of Math. 202 (2025), 1–109, [publication](https://annals.math.princeton.edu/2025/202-1/p01): the theorem/definition numbers for their integral specialization and its explicit value below are from [arXiv:1912.03657v4](https://arxiv.org/pdf/1912.03657), §§2.4, 3.7 and 4.2. We need their integral *torsion-value* class; no ordinary interpolation or general unsmoothed integral $L$-value assertion is used.

For $k\ge1$, the original Kronecker formula reads
$$
 S_{k,l,d}=(-1)^{k+l}\,l!\,A_\Lambda^{-k}
                       \sum_T r_T\,e^*_{k,l+1}(-T,0;\Lambda).            \tag{2}
$$
Indeed the fixed kernel is $\sum_T r_T\Theta_{-T,0}(z,u)-f_d(z)$ and $k!l!$ times its coefficient of $u^k z^l$ is $S_{k,l,d}$. The simple $1/u$ terms in the individual translates cancel, and $f_d(z)$ only changes $k=0$, for which R68 gives $S_{0,l,d}=0$. Theorem 1.17 of Bannai–Kobayashi has coefficient $(-1)^{k+l}e^*_{k,l+1}/(k! A_\Lambda^k)$. In their convention the zero-phase Eisenstein–Kronecker number at $y\notin\Lambda$ is, by continuation, the lattice sum with terms $\overline{y+\lambda}^{\,k}/(y+\lambda)^{l+1}$. This is exactly $E^{k,l+1}(y,0;\Lambda,\{1\})$ in Kings–Sprang Definition 3.24; insert $|y+\lambda|^{-2s}$ before continuation to $s=0$.

Choose the finite group of units $\Gamma=\{1\}$, allowed since the Gaussian unit group is finite. Then $k$ on the conjugate embedding and $-(l+1)$ on the given embedding make a critical infinity type for every $k,l\ge0$. Let $D=E[N]$, give it the function $T\mapsto r_T$, extended by zero. This is an integral function of total sum zero as required in Proposition 2.27 and Definition 2.28. Enlarge the fixed base once so that $E,E^\vee$, their CM, the torsion marks, and bases $\omega,\omega^\vee$ of the two Hodge lines are defined, with good integral models after excluding finitely many primes including the divisors of $2N$.

Set $h=\langle\omega,\omega^\vee\rangle_{\rm dR,E}$ in the complex conventions of Kings–Sprang. The quotient $h/A_\Lambda$ is a fixed nonzero algebraic number. To see this choose the $\mathbf Z[i]$-homology generator with $\Omega=\beta$. Their Proposition 4.6 states $\Omega^\vee=2\pi i h/\bar\Omega$. Under the algebraic principal polarization $E\simeq E^\vee$, the chosen algebraic dual differential pulls back to an algebraic multiple of $\omega$, and the rational homology class defining $\Omega^\vee$ has period in $\beta\mathbf Q(i)$ for $\omega$. Hence $\Omega^\vee/\beta$ is nonzero algebraic and $h/A_\Lambda=\Omega^\vee/(2i\beta)$. Exclude its finitely many nonunit places. For any positive integer $q>1$ prime to $N$ and a nonzero $x\in E[q]$, the specialization theorem with $\mathfrak b=(q), \mathfrak c=(N)$ and Corollary 3.28 show that
$$
         l!\,h^{-k}\sum_T r_T E^{k,l+1}(x-T,0;\Lambda,\{1\})
                                                                \tag{3}
$$
is integral wherever $q$ and the fixed exceptions are units. One can base-change to a field containing $E[q]$ and localize away from $q$. The point has the required nonzero prime-to-$N$ torsion order, and lies outside $D$. The tensors $\omega^{[l+1]},(\omega^\vee)^{[k]}$ are integral divided-symmetric generators of rank-one lines, so reading their scalar in Corollary 3.28 makes no further division by a factorial. Replacing $h^{-k}$ by $A_\Lambda^{-k}$ in (3) preserves local integrality.

Here is the desmoothing at the original marked origin, which itself belongs to $D$. Fix any odd rational prime $p$ outside the exceptions and choose a positive integer $q>1$ satisfying
$$
                             q\equiv1\bmod N,\qquad q\equiv-1\bmod p .
$$
There is no need that $q$ be prime. The lattice identity
$$
 \sum_{x\in E[q]} E^{k,l+1}(x-T,0;\Lambda,\{1\})
        =q^{l+1-k}E^{k,l+1}(-qT,0;\Lambda,\{1\})
$$
follows by partitioning $q^{-1}\Lambda$ into its $\Lambda$-cosets, scaling the lattice by $q$, and continuing in $s$; the initial scaling exponent is $l+1-k+2s$. No zero argument occurs since $0\ne T\in E[N]$ and $(N,q)=1$. Since $qT=T$, the sum of (3) over $x\ne0$, after matching the bases, is $(-1)^{k+l}(q^{l+1-k}-1)S_{k,l,d}$. This is integral at every place over $p$. Reflection $T\mapsto-T$ gives $S_{k,l,d}=0$ whenever $k+l$ is odd. In the other parity $l+1-k$ is odd, including when negative, so $q^{l+1-k}-1\equiv-2\bmod p$. The smoothing factor is a unit uniformly in the indices. This proves (1) without assuming ordinary reduction, and the resulting inequality for the fixed-field number descends from the field of the auxiliary torsion points.

For the finitely many excluded places write
$$
 \sigma_{-T}(z)=e^{\bar Tz/A_\Lambda}\sigma(z-T)/\sigma(-T).
$$
Its logarithmic derivative has constant $U(-T)$, an algebraic number, and higher coefficients obtained by integrating $-x(-T+z)$. The latter is analytic on a positive-radius disk at any fixed nonarchimedean place: the characteristic-zero formal elliptic logarithm/exponential converges near zero and the rational $x$ is regular at $-T$. One can see the positive local radius of that formal logarithm directly by integrating an invariant differential in an algebraic smooth local parameter on a sufficiently small disk, then applying analytic inversion. Integrating a convergent power series on smaller disks and exponentiating on a sufficiently small disk proves convergence there of $\sigma_{-T}$ with unit constant. The same argument at the origin applies to $\sigma(z)/z$, since $\wp(z)-1/z^2$ is regular and has positive convergence radius after subtracting the principal part. Consequently $\sigma_{-T}(z+u)/(\sigma_{-T}(z)\sigma(u))$ is meromorphic on a fixed small bidisk, with simple pole along $u=0$; the sum of its polar parts is zero and the fixed $f_d$ is regular at zero. The resulting analytic kernel has valuations of its Taylor coefficients bounded below by $-C_v(1+k+l)$ by the bidisk Gauss norm. Multiplication by $k!l!$ preserves this bound. For rows and columns with indices $O(n)$, each $n$-square determinant hence loses at most $O(n^2)$ at these finitely many places in the number-field product formula.

This pays the finite-place denominator cost for the original unnormalized matrix or any of its minors with linearly bounded indices. An arithmetic lower bound sharper than the ordinary double Kummer baseline remains necessary for a contradiction from the central Selmer hypothesis.