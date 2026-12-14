# The exact distance between the two actual critical zeros and a uniform lower bound for the degree of their compositum

For a large marked ordinary $p=\pi\bar\pi$ take a positive multiple $n$ of $p-1$. Denote by $r_n$ and $s_n$ the actual Weber zeros in the disk of $O$ of the original derivative $\partial^nG$ and the Euler-depleted derivative $\partial^nH_p$, respectively, where $H_p=G-G\circ[\pi]/(\bar\pi t(\pi))$. They are nonzero at all sufficiently large $n$ by the dominant original six-pole term. Then
$$
           v_\pi(r_n-s_n)=n+v_\pi(r_n),
           \qquad
           [K(r_n,s_n):K]\gg_G\frac{n\log p}{\log(pn)}.
 \tag{1}
$$
In particular the joint absolute degree at the first genuine weight $n=p-1$ is $\gg_G p$, uniformly at every sufficiently large ordinary prime. At $n=(p-1)p^j$ it is $\gg_G n/(j+2)$. At least one of the two zero coordinates has degree at least a constant times the square root of the corresponding lower bound.

## Exact separation on the marked disk

Both integral functions have a unit linear coefficient in the Weber parameter $u=x^{-3}$, as in [the original zero curve](2026-12-14-an-integral-weber-zero-curve-over-the-marked-base-field-and-one-fixed-division-shell-on-the-actual-critical-zeros-converging-to-the-native-quadratic-coefficient.md). Write $Z$ for a point with $u(Z)=r_n$ in that disk. The endomorphism $[\pi]$ strictly contracts the maximal ideal of the formal group. It follows that $v_\pi(u([\pi]Z))>v_\pi(r_n)$. Factoring the raw derivative into $u-r_n$ times an integral analytic unit gives
$$
                    v_\pi((\partial^nG)([\pi]Z))=v_\pi(r_n).
$$
At $Z$ the depleted derivative is $-\pi^n(\partial^nG)([\pi]Z)/(\bar\pi t(\pi))$. Its own factorization at $s_n$ proves the first identity of (1), including distinctness.

## A uniform height estimate for the depleted source

Choose an old simple torsion pole $P$ and a fixed number field $F$ containing all the old data. For every zero $Z$ of $\partial^nH_p$ put $D=[F(Z):\mathbf Q]$. Uniformly for $n\ge p-1$,
$$
                     \widehat h(Z)\le
                  \tfrac12\log D+\tfrac12\log p+O_G(1).
 \tag{2}
$$
The possible old translates $[\pi]P$ belong to a fixed finite set of simple poles. Matching principal coefficients in the original $\pi$-distribution shows $r_{[\pi]P}=t(\pi)r_P$ in the invariant flat parameter. Indeed on the left only the zero kernel translate has a pole at $P$, while the right side is $\pi G([\pi]\,\cdot)/t(\pi)$. Thus the residue of $H_p$ at $P$ is exactly $(1-1/p)r_P$.

At a good $\ell\ne p$ outside the fixed old exceptions, use the exponential disk $|z|<R=\ell^{-1/(\ell^h-1)}$, $h=1$ for split primes and $h=2$ for inert primes, from [the individual height theorem](2026-12-14-a-degree-bound-for-the-height-of-each-genuine-critical-zero-and-finiteness-through-all-weights-near-any-fixed-mordell-weil-span.md). Both $z$ and $\pi z$ have the same radius there. The coefficients of the regular part of $H_p(P+\exp z)$ have absolute values at most $R^{-i-1}$ in degree $i$; all the moving scalars involved are units. The divided derivative of this regular part cannot cancel the polar term when $(|z|/R)^{n+1}<|1-1/p|_\ell$. Consequently at an arbitrary place $w$ over $\ell$ one has
$$
              \lambda_w(Z-P)\le
                  \left(\frac1{\ell^h-1}
                       +\frac{v_\ell(p-1)}{n+1}\right)\log\ell .
$$
Since $n\ge p-1$ the extra summand is at most $\log\ell/(\ell-1)$. At split primes positive contact therefore requires $\ell\le 2D+1$. Over all good primes the extra summands add to at most $\log(p-1)/(n+1)$. At either place above $p$ the same radius with $h=1$ suffices without a loss from the residue. The principal coefficient has absolute value $p$ there, while the regular coefficient bound is at most $p R^{-i-1}$, since $|\pi|\le1$ and $|1/\bar\pi|\le p$. At each fixed exceptional finite place, use a smaller fixed convergence disk for all the finitely many old translates. The loss is $O_G(1)+v_\ell(p-1)\log\ell/(n+1)$ by the same comparison; the scalar $\pi$ is a unit.

At an archimedean place use a disk of radius $c/|\pi|$ about $P$, where $c>0$ is sufficiently small and fixed. The scaled regular derivative errors relative to the principal term are bounded respectively by constants times $(2|z|/R_0)^{n+1}$ and $p^{-1}(2|\pi z|/R_0)^{n+1}$, for a fixed old analytic radius $R_0$. This follows by Cauchy's estimate on the fixed disks at $P$ and $[\pi]P$ separately. Since $1-1/p$ is bounded away from zero, the depleted derivative has no zero in the smaller disk. Thus $\lambda_w(Z-P)\le\frac12\log p+O_G(1)$ there. Sum as in the individual height theorem, using the convergent inert sum and the split Mertens estimate up to $2D+1$. The fixed torsion translation preserves the canonical height. This proves (2).

## The global degree cost of the marked congruence

A raw derivative zero has degree $O_G(n)$ over the old field by the generic polar divisor. A depleted derivative zero has degree $O_G(pn)$ since the depleted source has $O_G(p)$ simple poles. Applying the individual height bound to the former and (2) to the latter gives $h(r_n)+h(s_n)\ll_G\log(pn)$, because $h(x^{-3}(Z))=6\widehat h(Z)+O_E(1)$. The two unequal algebraic numbers are both in $K_\pi$ at the marked embedding. The product formula or Liouville's inequality now gives
$$
 (n+v_\pi(r_n))\log p
       \le [K(r_n,s_n):\mathbf Q]\,\bigl(h(r_n)+h(s_n)+\log2\bigr).
$$
This proves (1). In particular arbitrary-depth agreement of the two marked algebraic rows comes with a growing global field even when the first allowed central coefficient vanishes.
