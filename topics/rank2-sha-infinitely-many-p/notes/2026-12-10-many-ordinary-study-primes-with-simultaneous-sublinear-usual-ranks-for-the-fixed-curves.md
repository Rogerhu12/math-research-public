# Many ordinary study primes with simultaneous sublinear usual Selmer ranks for the fixed curves

Let $\mathcal E$ be a fixed finite set of rational elliptic curves $y^2=x^3+B$, with $B\ne0$. For a good split prime $p$ write $r_{C,p}=\dim_{\mathbf F_p}\operatorname{Sel}_p(C/\mathbf Q)$ for each $C\in\mathcal E$. For every $\epsilon>0$ there exist $\theta<1$, $c>0$ and $X_0$, depending only on the fixed family and $\epsilon$, with the following property. For every $X\ge X_0$ at least
$$
 \frac{X}{\log X}\exp\big(-c(\log X)^\theta\big)                     \tag{1}
$$
distinct primes $p\le X$ are good, ordinary and nonanomalous for every member and satisfy
$$
 \max_{C\in\mathcal E}r_{C,p}
   \le \left(\frac{e^{-\gamma}}{2}+\epsilon\right)
                     \frac p{\log\log p}.                            \tag{2}
$$
One may include $E_{225}$ and both of the original degree-thirteen test curves $E_{37},E_{81289}$ in this same set. The ranks in (2) count the full usual residual groups. The lower bound (1) is $X^{1-o(1)}$ and can still represent a proportion tending to zero. The bound in (2) grows with $p$.

## One ray for the actual coefficients of every curve

All the curves have full CM by $\mathcal O_K$, $K=\mathbf Q(\sqrt{-3})$, over $K$. For each curve use its own primitive CM character $\psi_C$, conductor $\mathfrak f_C$, conductor-orbit elliptic function, and invariant differential. We verify why [the sublinear bound for the original residual rank](2026-12-10-a-sublinear-bound-for-the-usual-residual-selmer-rank-on-an-unbounded-sequence-of-ordinary-study-primes.md) gives, for fixed $g=2^s\ge2$, on the common ray below,
$$
 r_{C,p}\ \le\ \frac{\varphi(p-1)}2
          \left(1+\frac1g+O_{g,\mathcal E}(1/\log p)\right).         \tag{3}
$$
For each $C$ choose a fixed proper smoothing ideal prime to $6\mathfrak f_C$. Its norm has strictly larger archimedean absolute value than $\psi_C$ of that ideal. The corresponding norm-minus-character smoothing factor is a $p$-adic unit outside a finite set. Rubin's elliptic-unit generator and characteristic-ideal comparison apply to the $\psi_C\bmod p$ Teichmüller component of the one-sided division tower of $C$. The local unit functional $\int(x/[x])^g\,d\mu_u$ reduces to the unit mass on this component. The full Selmer group for the residual coefficient is the $p$-torsion of the finite Bloch--Kato group for $\psi_C^{\,g+1}/[\psi_C\bmod p]^g$. At a bad place the nontrivial CM inertia has order dividing six, so taking the power and dividing by the Teichmüller power preserves that inertia on the nose. At the two $p$-adic places the finite conditions follow from positive marked weight, weight zero at the conjugate place, and nonanomalousness, as in (2) of the sublinear comparison. Kato's noncentral theorem there applies to the weight $g+2$ theta series of the appropriate conjugate finite twist of $\psi_C^{\,g+1}$. Finally induction from $K$ of $C[\mathfrak p]$ is the original $C[p]$ over $\mathbf Q$; restriction and conjugation identify the usual local conditions in this splitting.

The smoothing and the old primitive orbit keep the poles of $D_C^g(D_C\Lambda_C/\Lambda_C)$ at fixed nonzero torsion points for each curve. Smoothing prime to the conductor ensures that no translate denominator introduces a pole at the origin. The archimedean lattice count therefore has the same exponent $(g+1)/2$ for every curve, with a family-dependent constant. The tame coefficient field is $K(\mu_{(p-1)/g})$ in each case. Applying the same product formula yields (3). Each group in (3) uses the elliptic function and Gauss sum of its own curve. Simultaneity enters through the choice of study prime.

Take an integral ideal $\mathfrak f_*$ divisible by every $\mathfrak f_C$. Choose $g$ large and then $0<\theta<1$ close enough to one that
$$
 \frac{e^{-\gamma}(1+1/g)}{2\theta}<\frac{e^{-\gamma}}2+\epsilon .
$$
Set $x=(\log X)^\theta$, $B_x=\prod_{\ell\le x}\ell$ and $\mathfrak m=4g\mathfrak f_*B_x$. In the identity class of the full ray group modulo $\mathfrak m$, a degree-one prime $\mathfrak p$ over $p$ has a generator $\varpi\equiv1\bmod\mathfrak m$. Thus $\psi_C(\mathfrak p)=\varpi$ for every $C$, after using the marked CM type on each. The opposite choice has the conjugate trace and gives the same nonanomalousness. We have $a_p(C)\equiv2\bmod4$ and $p\equiv1\bmod4gB_x$. In particular $p>B_x$, so all the fixed exceptions eventually disappear.

## Counting the prime ideals and estimating the ranks there

For the ray field $L/K$ take the abelian subgroup equal to $\operatorname{Gal}(L/K)$ in the proof of Thorner--Zaman, Theorem 1.1. Their equation (3.2), with the degree-one count in (3.1), gives
$$
 \#\{\mathfrak p:\,N\mathfrak p\le X,\ \deg\mathfrak p=1,\
                 \mathrm{Fr}_{\mathfrak p}=1\}
       \gg_K \frac{X}{Q^5[L:K]\log X}
$$
in the range specified there. Here $Q$ is the maximum norm of the conductor of the characters of the ray class group. Both $Q$ and $[L:K]$ are at most $N\mathfrak m$, by the conductor bound and the ray class exact sequence with $h_K=1$. Also $N\mathfrak m=\exp(O_{g,\mathcal E}((\log X)^\theta))$. The condition on $X$ in (3.1), which is polynomial in the conductor and modulus for fixed $K$, holds for all large $X$. The conductor bound increases without bound: otherwise only finitely many characters could occur, whereas the ray quotient modulo $\mathfrak m$ has unbounded order. Each rational prime supplies at most two prime ideals. Absorbing fixed constants gives (1). [Thorner–Zaman, *An explicit bound for the least prime ideal in the Chebotarev density theorem*, §3, (3.1)–(3.2)](https://arxiv.org/pdf/1604.01750#page=12).

For every counted prime use $\varphi(p-1)/p\le\prod_{\ell\le x}(1-1/\ell)$ and $\log\log p\le\log\log X=(\log x)/\theta$. Mertens' product formula, (3), and $p>B_x\to\infty$ give the bound $e^{-\gamma}(1+1/g)/(2\theta)+o(1)$ for the left side of (2) multiplied by $(\log\log p)/p$, uniformly over the counted primes and the fixed curves. The choice of parameters proves (2).
