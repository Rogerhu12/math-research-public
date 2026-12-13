# R2893 — Integral diagonalization of the one-line transformation and its complete list of precision losses

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-integral-diagonalization-of-the-one-line-transformation-and-its-complete-list-of-precision-losses.md)。以下保留全部证明正文。

# Integral diagonalization of the one-line transformation and its complete list of precision losses

Keep the [ordinary one-line operator](../notes/2026-12-13-a-scalar-curvature-formula-at-every-angular-depth-and-lossless-recovery-from-one-moving-line-on-a-positive-density-set.md) over a finite unramified ring $R=\mathcal O/p^a$ at a sufficiently large split study prime $p$. Take $n=p^a\mid q-1$ for the regular split conductor $q$, $d=(q-1)/n$, and a surjective index $\ell:\mathbf F_q^\times\to\mathbf Z/n$. Work with
$$
           \mathcal A=R[C_n],\qquad
           \partial[i]=i[i],\qquad K_0=\sum_{x\ne0}\ell(1-x)[-\ell(x)]
$$
where $\ell(0)=0$. The actual identity is
$$
      u\nabla G=D+A(E+d e_0 N),\qquad
      \nabla=\partial+\lambda+\eta K_0,\qquad N=\sum_i[i].                 \tag{1}
$$
Here $G=qB$ has zero augmentation, $A=\operatorname{aug}\partial G$, $u=e_0+e_\infty$ is a unit, $\operatorname{aug}E=-u$, $\lambda=(\operatorname{aug}\partial E)/u$, and $\eta=(e_0-e_\infty)/u$. The horizontal ratio $\eta$ belongs to $\mathbf Z/n$ since the two horizontal values after division by the empty normalization are in the marked $K$ completion. The term $D$ is formed by the two choices of a horizontal line left in place, with the other axis varied and summed at each index.

Choose a primitive $q$th root $\zeta$ in the unramified enlargement, and put
$$
       P=\sum_{x\ne0}\zeta^x[\ell(x)],\qquad
       L=\sum_{x\ne0}\ell(x)\zeta^x,\qquad
       \Lambda=\lambda+\eta L .
$$
For any integer lift $k$ of $\eta$, including a negative one,
$$
                       \boxed{\quad \nabla=P^{-k}(\partial+\Lambda)P^k .\quad} \tag{2}
$$
Denote by $t\in\mathbf Z/n$ the arithmetic Frobenius shift of the order-$n$ Eisenstein list at the marked place over $p$, in the convention that the value at $i$ goes to that at $i+t$. Put
$$
                s=\nu_a(t+\eta\ell(p)),\qquad \nu_a(0)=a .
$$
The kernel of the transformation $G\mapsto D$ on the entire zero-augmentation module is, as an $R$-module,
$$
                     \bigoplus_{i=1}^{n-1} R/(p^{\min(s,v_p(i))}) .           \tag{3}
$$
In particular its exact length is $\sum_{j=1}^s(p^{a-j}-1)$. This gives the full finite-precision defect, even when the residual scalar in the one-line calculation vanishes. The assertion is about linear recovery of the unknown list, without an assumption that arbitrary inputs arise from CM points.

## The integral Gauss calculation

The augmentation of $P$ is $-1$, so $P$ is a unit. Let $Q=\sum_{y\ne0}\zeta^{-y}[-\ell(y)]$. Direct multiplication with $x=zy$ gives
$$
                       PQ=q[0]-dN,\qquad P^{-1}=q^{-1}(Q-dN).
$$
For $(\partial P)Q$, before combining the coefficients belonging to the same index, the contribution for $z=1$ is zero. At $z\ne0,1$ the coefficient of $[\ell(z)]$ contributed by $z$ is
$$
       \sum_{y\ne0}(\ell z+\ell y)\zeta^{(z-1)y}
            =-\ell z + L+\ell(z-1)=L+\ell(1-z^{-1}).
$$
Thus $(\partial P)Q=L(dN-[0])+K_0$. As $(\partial P)N=L N$ and $q=1$ in $R$, this proves
$$
                              (\partial P)P^{-1}=K_0-L[0].                 \tag{4}
$$
The Leibniz rule is valid on $\mathcal A$ since $n$ is zero in $R$. Formula (2) follows directly, with no division by the group order. In particular if an integer representing $\eta$ is changed by $n$, the extra unit $P^n$ has derivative zero.

## Frobenius and the elementary divisors

Let $\varphi$ denote the unramified arithmetic Frobenius on $R$. One has
$$
              \varphi(\lambda)-\lambda=t,\qquad
              \varphi(L)-L=\ell(p),\qquad
              \varphi(\Lambda)-\Lambda=t+\eta\ell(p).                    \tag{5}
$$
The first equality is the exact shift identity: $E_i$ shifts by $t$, with fixed normalized sum $-u$, so the first coefficient changes by $tu$. One can divide by the nonzero empty value throughout. The second equality uses $\zeta\mapsto\zeta^p$ and $\sum_{x\ne0}\zeta^x=-1$. These calculations are integral modulo $n$. The fixed subring of an unramified ring modulo $p^j$ under $\varphi$ is $\mathbf Z/p^j$, as is clear from Teichmüller digits. Thus $s$ is precisely the largest $j\le a$ at which $\Lambda$ agrees with a rational integer modulo $p^j$. Changing the primitive root $\zeta$ shifts $\Lambda$ by a rational integer, preserving this maximum.

Choose $i_0$ with $i_0+\Lambda=0\bmod p^s$. The diagonal coefficient at $i$ in (2) has valuation exactly
$$
                       \nu_a(i+\Lambda)=\min(s,\nu_a(i-i_0)).               \tag{6}
$$
This also covers $s=0$ and $s=a$. Put $Y=P^k G$; its coefficients sum to zero, and the change of variables is invertible on this hyperplane. In (1), $A$ is read off by $2uA=\operatorname{aug}D$. Accordingly the restriction of $D$ to zero-augmentation inputs has the same kernel as the restriction of $\nabla$. In the $Y$ variables the unrestricted kernel consists of independent coordinates killed by the individual diagonal coefficients. One may choose those at $i\ne i_0$ arbitrarily in their annihilator ideals; their sum with minus sign belongs to the largest annihilator ideal, that at $i_0$. This gives the unique remaining coordinate and proves (3). The same calculation recovers a compatible list from actual data: divide the known coefficients of
$$
                     P^k u^{-1}\big(D+A(E+d e_0N)\big)
$$
by $i+\Lambda$ to their indicated precisions for $i\ne i_0$, and fill in the omitted coordinate by the zero sum. Every choice of the remaining allowed digits gives the same output, by (6) and consistency with the actual input. Even for $s=a$ the loss in any retained coordinate is at most $a-1$.

All $s$ in the indicated range occur on positive-density sets of $q$ at any fixed depth. For completeness, the order-$n$ Kummer extensions for $p$ and $\pi_p/\bar\pi_p$ over $K(\mu_n)$ have joint group $(\mathbf Z/n)^2$. At order $p$ this follows over $K(\mu_p)$ by the valuation matrix in the preceding result. Passing to $K(\mu_n)$ retains the two order-$p$ radicals independently since their translation group is the commutator group over $K$ whereas the cyclotomic extension is abelian over $K$. Full surjectivity modulo $p$ implies full image on the order-$n$ translations. Again a cyclotomic element with multiplier nontrivial modulo $p$ gives every translation by commutators. Thus the full translations are independent of the CM torsion and finite abelian twist restrictions over $K$. Choosing zero on the rational $p$ radical and a shift $t$ of valuation $s$ on the ratio radical proves the claim by Chebotarev, with the same regular torsion choice as in the preceding result.

The kernel count pertains to the full list and leaves its first coefficient determined even in the most singular case. Establishing nonzero first coefficients at infinitely many different study primes remains the original arithmetic problem.
