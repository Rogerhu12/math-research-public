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
