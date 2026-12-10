# R1592 — Sublinear bounds for the whole residual Selmer rank

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-10-a-sublinear-bound-for-the-usual-residual-selmer-rank-on-an-unbounded-sequence-of-ordinary-study-primes.md)。以下保留全部证明正文。

# A sublinear bound for the usual residual Selmer rank on an unbounded sequence of ordinary study primes

Let $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$, and let $p$ vary over good ordinary, nonanomalous rational primes in the marked split-prime comparison. Write
$$
 r_p=\dim_{\mathbf F_p}\operatorname{Sel}_p(E/\mathbf Q)
     =2+\dim_{\mathbf F_p}\mathrm{Sha}(E/\mathbf Q)[p].
$$
Here the second term includes the $p$-torsion of the maximal divisible subgroup. With $\gamma$ denoting Euler's constant, one has
$$
 \liminf_{p\longrightarrow\infty}
    \frac{\log\log p}{p}\,r_p\ \le\ \frac{e^{-\gamma}}2.              \tag{1}
$$
The primes in (1) can be taken with $a_p\equiv2\bmod4$ and with divisibility of $p-1$ by every prime up to a bound tending to infinity. In particular the original residual rank satisfies $r_p=o(p)$ along a sequence of study primes. Bound (1) allows $r_p$ to tend to infinity on that sequence. It supplies no absolute bound on the divisible corank and proves no individual vanishing of that corank.

## Integral specialization for each fixed higher weight

Use the original primitive elliptic function $\Lambda\in K(E)$ of [the weight-three Gauss comparison](../notes/2026-12-10-the-tame-gauss-sum-of-a-fixed-rational-function-and-the-order-of-the-weight-three-companion.md) with the same fixed conductor $(90)$ and smoothing $(11)$. Write $\psi$ for the $\mathfrak p$-adic CM character, $\varepsilon$ for the Teichmüller lift of its reduction, and $D=d/\omega_E$. Fix a power of two $g=2^s\ge2$ and put $k=g+1$. Define
$$
 \eta_g=\psi^k\varepsilon^{-g},\qquad
 B_g=(\mathbf Q_p/\mathbf Z_p)(\eta_g),\qquad
 W_k=D^{k-1}(D\Lambda/\Lambda).
$$
Throughout the proof for this $g$ we omit finitely many primes and take $p>k$ with $6g\mid p-1$ and $2g\mid p-1$.

The comparison is
$$
 r_p=\dim_{\mathbf F_p}\operatorname{Sel}_{\mathrm{BK}}(K,B_g)[p]
 \ \le\ v_p(S_g/G_g),                                                \tag{2}
$$
where for $0<b<p-1$
$$
 S_b=\sum_{t\in\mathbf F_p^\times}[t]^b W_k(tP),\qquad
 G_b=\sum_{t\in\mathbf F_p^\times}[t]^b\zeta^t .
$$
Here $P$ generates $E[\mathfrak p]$, $\zeta$ is a primitive $p$-th root of unity, $[t]$ is the Teichmüller lift, and $v_p(p)=1$.

We give the comparisons required when $g$ changes. The residual coefficient $B_g[p]$ is the original $\mathbf F_p(\bar\psi_{\mathrm{res}})$, where $\bar\psi_{\mathrm{res}}$ denotes reduction of $\psi$ at the **marked** place. At a bad prime the inertia character has the original nontrivial prime-to-$p$ value, since $\psi$ there equals its own Teichmüller lift on inertia. At a good place away from $p$, both residual conditions are unramified. Indeed inertia is trivial and the finite subgroup of cohomology for the divisible coefficient is the unramified subgroup. Its inverse image for the residual coefficient is unramified as well. At $\bar{\mathfrak p}$ the rational finite space is zero, since the representation is unramified of weight zero locally and Frobenius has eigenvalue distinct from one. The residual invariants there vanish by nonanomalousness. At $\mathfrak p$ the positive cyclotomic weight $k$ gives the full rational finite space, by the local Euler formula and the vanishing of both invariant spaces for the coefficient and its Tate dual. The finite tame twist is de Rham, and the dual residual invariants vanish by nonanomalousness, so the divisible local condition is full too. There are no global residual invariants. These identifications give the equality on the left of (2) by the original CM splitting over $K$ and conjugation descent in [the integral ordinary comparison](../notes/2026-12-10-the-full-ordinary-group-in-a-fixed-weight-three-selmer-group-over-the-linear-division-field.md).

The rational finite Selmer space for $\eta_g$ vanishes. Induce the infinity-type $(k,0)$ Hecke character $\psi^k(\xi^c)^{-1}$ with $\xi=\varepsilon^{-g}$ to obtain a cuspidal modular form of weight $k+1$. In the contravariant convention its coefficient twisted by $k$ contains $\psi^k\xi$ over $K$, using $\psi\psi^c=\chi_{\rm cyc}$. The twist index $k$ is in the critical range and differs from $(k+1)/2$. Kato's Theorem 14.2(1) applies over the abelian field $K$ and allows the finite conductor at $p$. Thus $\operatorname{Sel}_{\mathrm{BK}}(K,B_g)$ is finite. [Kato, §14 and Theorem 14.2](https://www.numdam.org/article/AST_2004__295__117_0.pdf#page=120).

For an original norm-coherent local unit $u$ let $\mu_u$ be the integral Amice measure with transform $(D\log f_u)(\Phi(Y))$, using its Coleman series and the height-one isomorphism $\Phi$ with $\Phi^*\omega_E=c\,dY/(1+Y)$, $c$ a unit. The functional
$$
 \mathcal M_g(u)=\int_{\mathbf Z_p^\times}(x/[x\bmod p])^g\,d\mu_u(x)
$$
has group character $\eta_g$ and reduces modulo $p$ to the same mass of $\mathbf Z_p^\times$ as in the weight-three proof. In particular it is primitive on the original free rank-one $\varepsilon$-component of the local units. Restriction identifies the finite Selmer group with the $\eta_g$-homomorphisms from the same ray Iwasawa module $X$, since the local conditions are full at $\mathfrak p$ and unramified elsewhere. The central nontrivial residual scalar kills inflation and transgression. The Rubin characteristic-ideal equality and absence of finite submodules, specialized at $\gamma_\Gamma-\eta_g(\gamma_\Gamma)$ for a topological generator of the pro-$p$ group, give its order as $p^{v_p(\mathcal M_g(\boldsymbol u_{\mathfrak b}))}$. Finiteness established above gives zero specialization kernel. These are precisely the module, smoothing generator and primitive local lattice of the weight-three proof. Fourier inversion on $\mathbf F_p^\times$ and $g$ invariant differentiations of the transform give
$$
 \mathcal M_g(\boldsymbol u_{\mathfrak b})=c^g S_g/G_g .
$$
This proves (2), including the nonvanishing of $S_g$. Replacing the denominator Teichmüller power by $[x]^b$ in the same integral also shows $v_p(S_b/G_b)\ge0$ for every $b$ with $S_b\ne0$.

## Product formula in the character field of smaller order

Put $d=p-1$, $D_0=d/g$ and $m=\varphi(D_0)/2$. Since $3\mid D_0$, $K=\mathbf Q(\mu_3)\subset\mathbf Q(\mu_{D_0})$, and the orbit of the exponent $g$ consists of $gj$ for $j\in(\mathbf Z/D_0)^\times$, $j\equiv1\bmod3$. The $\mathfrak p$-division field has degree $d$ and is totally ramified at the marked place. The character field splits completely there, so their compositum has degree $2dm$ over $\mathbf Q$. At its $m$ places over the marked place the valuations of $S_g$, counted with local degree $d$, are exactly $v_p(S_{gj})$. Changing the division generator multiplies each sum by a root of unity. Thus all conjugate sums are nonzero.

The poles of $W_k$ have order at most $k$ and are confined to the same fixed, nonzero old torsion points as for $W_2$. With $k$ fixed, one integer $A_k>0$ clears all finite denominators of $W_k(tP)$ for all sufficiently large $p$. Indeed work on good models after a fixed extension at the finitely many bad places and clear the vertical denominators of the rational section. In residue characteristic different from $p$, the nonzero $tP$ retain exact order $p$; in characteristic $p$ they have order one or $p$, while every pole reduces to a nonzero point of prime-to-$p$ order. The archimedean isogeny lattice has mesh comparable with $p^{-1/2}$ and distance at least $c_0/\sqrt p$ to each old pole. In the annulus indexed by $h$ at radii comparable to $h/\sqrt p$ there are $O(h+1)$ points. Consequently for $k>2$,
$$
 \sum_{t\ne0}|W_k(tP)|\ll_k p^{k/2}
       \left(1+\sum_{h\ge1}h^{1-k}\right)\ll_k p^{k/2}.
$$
The bound holds at both complex embeddings of $K$. Applying the product formula to $A_k S_g$, and omitting primes dividing $A_k$, gives
$$
  \sum_j v_p(S_{gj})\le m\big(k+O_k(1/\log p)\big).
$$
All these valuations are nonnegative. In particular (2) bounds $r_p$ by that sum. Since $2g\mid p-1$ and $g$ is a power of two, $\varphi(d/g)=\varphi(d)/g$. We have proved the explicit fixed-$g$ estimate
$$
 r_p\le\frac{\varphi(p-1)}2
         \left(1+\frac1g+O_g(1/\log p)\right) .                      \tag{3}
$$

## Selection of the study primes

Let $B_x=\prod_{\ell\le x}\ell$ over rational primes. Take the identity class in the ray field of $K$ of modulus $4\mathfrak f g B_x$. The least-prime theorem of Thorner and Zaman, Theorem 1.1 with the whole abelian Galois group for $A$, produces a prime ideal $\mathfrak p$ of rational prime norm $p$ in this class. In their definition (1.3) the residue degree is one; in (1.6) the maximum conductor norm is bounded by $N(4\mathfrak f g B_x)$. The absolute discriminant and degree of the fixed field of $A$, namely $K$, are fixed. In particular $p\ll_g B_x^{C}$ for an absolute constant $C$. [Thorner–Zaman, *An explicit bound for the least prime ideal in the Chebotarev density theorem*, (1.3), (1.6), Theorem 1.1](https://arxiv.org/pdf/1604.01750).

Write $\mathfrak p=(\varpi)$ with $\varpi\equiv1\bmod 4\mathfrak f g B_x$. The conductor condition makes $\psi(\mathfrak p)=\varpi$. In particular $a_p=\varpi+\bar\varpi\equiv2\bmod4$ and $p=N\varpi\equiv1\bmod 4gB_x$. Thus $p$ is ordinary and nonanomalous, and $p>B_x$ tends to infinity. These primes eventually avoid every fixed exception and satisfy the divisibilities in (3). The prime number theorem and the upper bound on $p$ give $\log\log p=\log x+O_g(1)$. Mertens' product formula yields
$$
 \frac{\varphi(p-1)}p
   \le\prod_{\ell\le x}(1-1/\ell)
   =\frac{e^{-\gamma}+o(1)}{\log x}.
$$
For each fixed power $g$ the liminf in (1) is at most $e^{-\gamma}(1+1/g)/2$ by (3). Take the infimum over these powers of two to obtain (1). All constants for the elliptic derivatives were used with $g$ fixed before taking that infimum.


## 补证：Simultaneous sublinear ranks for many study primes

完整补证原稿见 [来源笔记](../notes/2026-12-10-many-ordinary-study-primes-with-simultaneous-sublinear-usual-ranks-for-the-fixed-curves.md)。以下保留全部证明正文。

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

All the curves have full CM by $\mathcal O_K$, $K=\mathbf Q(\sqrt{-3})$, over $K$. For each curve use its own primitive CM character $\psi_C$, conductor $\mathfrak f_C$, conductor-orbit elliptic function, and invariant differential. We verify why [the sublinear bound for the original residual rank](../notes/2026-12-10-a-sublinear-bound-for-the-usual-residual-selmer-rank-on-an-unbounded-sequence-of-ordinary-study-primes.md) gives, for fixed $g=2^s\ge2$, on the common ray below,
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
