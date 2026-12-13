# R3100 — A cyclotomic codifferent shortens the detection depth of the true opposite CM measure at infinitely many study primes

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-a-cyclotomic-codifferent-shortens-the-detection-depth-of-the-true-opposite-cm-measure-at-infinitely-many-study-primes.md)。以下保留全部证明正文。

# A cyclotomic codifferent shortens the detection depth of the true opposite CM measure at infinitely many study primes

Use the marked ordinary CM measure of [the opposite-ray unit calculation](../notes/2026-12-13-unit-mu-and-an-effective-finite-level-for-the-genuine-opposite-ordinary-ray-at-fixed-connected-inverse-weight.md) for $E:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$. Let $p$ split in $K$, take $p$ sufficiently large, and put $N=p-1$, $m=N/6$, $F=\mathbf Q(\zeta_N)$, $d=[F:K]=\varphi(N)/2$, $R=|D_F|^{1/(2d)}$. There is an absolute constant $C$ for the marked curve such that its trivial opposite tame trace has a coefficient nonzero modulo $p$ by division level
$$
 n\le 2+d\log_p(Cmd/R).                                                   \tag{1}
$$
Consequently its wild Iwasawa invariant satisfies $\lambda_{\rm op}<p^{n-1}$. Uniformly, the right side of (1) is at most $2+(1+O(\log\log p/\log p))d$. For infinitely many distinct study primes, one can take
$$
 n\le \left(\frac{e^{-\gamma_{\rm E}}}{2}+o(1)\right)
                 \frac{p}{\log\log p},                                    \tag{2}
$$
also requiring splitting completely in any fixed Galois extension of $\mathbf Q$ containing $K$ and abelian over $K$. Here $\gamma_{\rm E}$ is Euler's constant. For each fixed $\epsilon>0$, the inequality $n<\epsilon p$ holds on a set of positive density with these splitting conditions.

## A trace lattice

Write $\bar{\mathfrak p}=(\bar\pi)$ for the opposite prime. The prime $p$ splits completely in $F$. Fix one prime $\mathfrak P$ over $\bar{\mathfrak p}$ and let the chosen image of $\zeta_N$ in $K_{\bar{\mathfrak p}}$ order the opposite tame labels. For a positive integer $n$ form the fractional ideal
$$
 \mathfrak a=\mathfrak D_{F/K}^{-1}
       \prod_{\mathfrak Q\mid\bar{\mathfrak p},\ \mathfrak Q\ne\mathfrak P}
                         \mathfrak Q^n .
$$
Under the $d$ embeddings inducing the chosen complex embedding of $K$, the lattice has real covolume $2^{-d}|D_K|^d|D_F|^{-1/2}p^{(d-1)n}$. This follows by the relative discriminant identity and multiplication of lattice covolumes by the absolute ideal norm. Minkowski's theorem applied to a Euclidean ball (of unit-ball volume $\pi^d/d!$) supplies $0\ne z\in\mathfrak a$ with
$$
 \sum_{\sigma:F/K}|\sigma z|^2\le C_0 d R^{-1}p^{(d-1)n/d}.
$$
For $0\le i<N$ put $\alpha_i=\operatorname{Tr}_{F/K}(z\zeta_N^i)\in\mathcal O_K$. The inclusion in the codifferent gives integrality. In $K_{\bar{\mathfrak p}}$ their residues modulo $\bar\pi^n$ are $z_{\mathfrak P} b_i$ for the tame labels $b_i=\zeta_{N,\mathfrak P}^i$. All other local trace terms vanish modulo this power. Orthogonality of the $N$th roots of unity gives
$$
  \sum_{i\bmod m}|\alpha_i|^2
    =m\sum_{\sigma:F/K}|\sigma z|^2 .
$$
Indeed the identity summed over all $N$ indices follows from distinct complex embeddings of $\zeta_N$, and $\zeta_N^m\in\mu_6(K)$ scales each trace by this same unit when $i$ is increased by $m$.

Take $n$ large enough that the last sum times the degree of the polar divisor of the fixed function $G$ is strictly less than $p^n$. It suffices to take $p^{n/d}>Cmd/R$. The traces cannot all vanish by the displayed identity. If $v_{\mathfrak P}(z)\ge n$, each nonzero trace would have norm at least $p^n$. Thus $s=v_{\mathfrak P}(z)<n$. Divide the traces by $\bar\pi^s$ and put $\beta_i=\alpha_i/\bar\pi^s$, $n'=n-s$. Their norm sum times the pole degree is strictly below $p^{n'}$. On the opposite torsion of level $n'$ they act as one common unit times the true labels $b_i$. Their distinct residue classes modulo $\mu_6$ imply that no two are associates in $\mathcal O_K$.

For completeness, $\sum_{i\bmod m}\bar G([\beta_i]Z)$ has a genuine pole. Write $\beta_i=\pi^{v_i}\delta_i$ with $\delta_i$ prime to $\pi$. Take a $\delta_i$ of maximal norm, and among its associates take the largest $v_i$. At a generator of the separable $\mathcal O_K$-module $\bar E[f\delta_i]$, its term has pole order $p^{v_i}$. Here $f=90$ and the old marking has a simple pole at each primitive $f$-division point. A competing pole forces $\delta_i\mid\delta_j$, then association, and equality of the maximal pole order would give associated $\beta_i,\beta_j$. Hence the pole survives. Its entire polar divisor has degree below $p^{n'}$, so the sum cannot vanish on all of $\bar E[\bar\pi^{n'}]$. All these points avoid the poles. At zero its value is zero. This proves detection by a positive division level at most $n$. The invertible operator $1-a_p^{-1}\mathrm{Fr}$ on the trivial tame trace carries this detection to the genuine physical logarithms, as in the linked calculation. The coefficient modulo $p$ through division level $n$ factors through the wild group of order $p^{n-1}$, proving the claimed bound on $\lambda_{\rm op}$.

## Varying the study prime

The cyclotomic discriminant formula gives $R=N/\prod_{\ell\mid N}\ell^{1/(\ell-1)}$. The logarithm of the product is $O(\log\log N)$: for $\ell\le\log N$ use partial summation and the elementary Chebyshev bound, and above that cutoff use $\sum_{\ell\mid N}\log\ell\le\log N$. Since $m,d\le p$, this proves the uniform form of (1).

Let $M_y$ be the product of primes through $y$. Requiring $p\equiv1\bmod M_y$ and splitting completely in a fixed old field is a positive-density Chebotarev condition for each fixed $y$. In that condition $2d/(p-1)\le\prod_{\ell\le y}(1-\ell^{-1})$. This proves the fixed-$\epsilon$ claim. To let $y$ grow with $p$, let $L$ be the compositum of the old field with $\mathbf Q(\zeta_{M_y})$. Apply [Thorner and Zaman, Theorem 1.1](https://doi.org/10.2140/ant.2017.11.1135) to the identity class for $L/\mathbf Q$, using the abelian subgroup $\operatorname{Gal}(L/K)$. Its fixed field has constant discriminant and degree two. The relative character conductors divide the product of a fixed old ideal and $M_y\mathcal O_K$, since the new cyclotomic characters are pulled back by the norm. The theorem yields a completely split rational prime $p\ll M_y^{C_1}$ for a fixed constant $C_1$. The lower bound $p\ge M_y+1$ forces infinitely many distinct $p$ and, by the prime number theorem, $\log p\asymp y$. Mertens' product theorem now gives (2). This controls the first visible opposite layer. The bound on a one-variable augmentation order of the original curve still requires information on its specified character line.
