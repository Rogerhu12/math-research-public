# R2897 — The nonscalar curvature at inert study primes and a uniformly bounded residual defect at arbitrary angular depth

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-the-nonscalar-curvature-at-inert-study-primes-and-a-uniformly-bounded-residual-defect-at-arbitrary-angular-depth.md)。以下保留全部证明正文。

# The nonscalar curvature at inert study primes and a uniformly bounded residual defect at arbitrary angular depth

Let $p>3$ be sufficiently large and inert in $K=\mathbf Q(\sqrt{-3})$. Use a regular split conductor $q$, an order $n=p^a\mid q-1$ and a surjective index $\ell$ as in the [integral one-line calculation](../notes/2026-12-13-integral-diagonalization-of-the-one-line-transformation-and-its-complete-list-of-precision-losses.md). Let $k$ be an algebraic residue field in characteristic $p$. Write all coefficients below in $k$ unless otherwise noted. Put
$$
   \mathcal A=k[C_n]=k[X]/X^n,\qquad X=[1]-[0],\qquad
   \mathcal S=k[X^p]\subset\mathcal A,\qquad h=n/p .
$$
Thus $\mathcal S$ is the group ring on multiples of $p$, of length $h$. Retain the actual Eisenstein parameters $\lambda=C/u$ and $\eta=(e_0-e_\infty)/u$, $u=e_0+e_\infty\ne0$, after mean subtraction. With $\bar\ell=\ell\bmod p$ put
$$
        K_0=\sum_{x\ne0}\bar\ell(1-x)[-\ell(x)],\qquad
        \partial[i]=\bar i[i],\qquad
        \nabla=\partial+\lambda+\eta K_0 .
$$
Define the following element of $\mathcal S$, where the last term may be nonconstant:
$$
      Z=(\lambda^p-\lambda+\eta\bar\ell(p))[0]+
                                      (\eta^p-\eta)K_0^p .                \tag{1}
$$
For $Z\ne0$ write $r$ for its order in $X^p$.

**Theorem.** The linear transformation of the true Artin list $G$ of zero augmentation into the list $D$ obtained by moving just one of the two original horizontal lines has residual kernel of dimension
$$
                \begin{cases}
                     r,& Z\ne0,\\
                     h-1,& Z=0 .
                 \end{cases}                                              \tag{2}
$$
In the first case this kernel is supported in the ideal $(X^{n-pr})$ in augmentation coordinates. In particular, if
$$
                      \eta^p\ne\eta,\qquad \bar\ell(p)\ne0 ,                \tag{3}
$$
then the defect is at most $p-1$ **independently of depth**, and at every $a\ge2$ the measured data recover the whole residual Artin projection to order $p^{a-1}$. On the integral ring modulo $p^a$, the kernel under (3) has length at most $a(p-1)$ over the unramified valuation ring. At each depth a positive-density set of regular split $q$ satisfies (3).

## The central operator and its eigenspaces

The integral equation $u\nabla G=D+A(E+d e_0N)$, $2uA=\operatorname{aug}D$, with $d=(q-1)/n$, does not use ordinarity. Division by the augmentation unit and these identities show that the kernel on the augmentation ideal is the intersection of that ideal with $\ker\nabla$. The [derivation and coset identities](../notes/2026-12-13-a-scalar-curvature-formula-at-every-angular-depth-and-lossless-recovery-from-one-moving-line-on-a-positive-density-set.md) likewise hold for either type:
$$
           \partial^p=\partial,\qquad K_0^p-P K_0=\bar\ell(p)[0],
$$
where $P$ retains multiples of $p$. The characteristic-$p$ power formula for a derivation plus multiplication therefore gives
$$
                                \nabla^p-\nabla=Z .
$$
Here $\partial$ vanishes on $\mathcal S$, so multiplication by $Z$ is central for this operator. No equality of $\eta$ and its $p$th power has been used.

Choose $z\in\mathcal S$ with $z^p-z=Z$. Such a root exists by solving over $k$ and then lifting through the nilpotent ideal; the derivative is $-1$. For nonunit $Z$ choose $z$ of zero augmentation. The operator $\nabla-z$ is $\mathcal S$-linear and killed by $T^p-T$. Its $p$ eigenspaces are direct summands over the local ring $\mathcal S$ and multiplication by $[1]$ shifts their eigenvalues by one. As $\mathcal A$ has rank $p$ over $\mathcal S$, every eigenspace is free of rank one. One eigenvector has nonzero augmentation because the eigenspaces span the entire ring. Shifting gives a unit vector in each, hence a generator over $\mathcal S$ in each.

For unit $Z$ the entire operator is invertible since $\nabla(\nabla^{p-1}-1)=Z$. For nonzero nonunit $Z$, the order of $z$ is $r$ because $z^p-z=z(z^{p-1}-1)$. The only possible kernel is in the zero eigenspace of $\nabla-z$. With a unit generator there, the kernel is its product with $(X^p)^{h-r}\mathcal S$. This gives exactly $r$ dimensions already of zero augmentation. If $Z=0$ the whole zero eigenspace is killed and the augmentation removes one dimension. This proves (2).

## A single rational power residue suffices once the two horizontal multipliers differ

At depth one (2) gives zero defect in all cases. For $a\ge2$ project $\mathcal S$ to the cyclic group ring of order $p$ by $[pi]\mapsto[i\bmod p]$. The image of $K_0^p$ is the order-$p$ kernel multiplier with the same residual logarithm. It has augmentation zero, and its identity coefficient is
$$
        \sum_{\bar\ell(x)=0}\bar\ell(1-x)
            =\bar\ell((q-1)/p)=-\bar\ell(p).
$$
Indeed the product of $1-x$ over nonidentity elements of this kernel equals the kernel order modulo $q$. This also follows from the coefficient computation of the coset identity. Thus under (3) the image of $K_0^p$ is nonzero and not scalar. It follows that $Z$ has nonzero image on this same order-$p$ quotient, regardless of the constant in (1). Therefore $r\le p-1$. Now $n-pr\ge n-p(p-1)\ge n/p$, proving the asserted determination of the lower projection. Over a finite unramified coefficient ring modulo $p^a$ containing the values, any nonzero full-rank minor of the residual map on a complement of its kernel stays invertible on those pivot coordinates. The remaining at most $p-1$ free coordinates each cost at most $a$ in length. Equivalently use Smith reduction on the zero-augmentation domain. This proves the integral bound.

To realize (3), impose the trivial fixed old twisting conditions and choose a CM action $v$ modulo $p$ of norm one, $v\ne\pm1$, lifting with norm one at depth $a$. These conditions are compatible by the CM unit image at the inert prime. The three curves are then regular. Before mean subtraction the two horizontal Eisenstein values are proportional to $\psi_C(\mathfrak q),\psi_C(\bar{\mathfrak q})$ with the same nonzero empty value factor, and the full sum in that normalization is $2q$ times the factor. Thus modulo $p$, up to choice of horizontal order,
$$
                \eta=\frac{v-v^{-1}}{v+v^{-1}-2}.
$$
Its $p$th power is its negative, distinct from itself. The extra radical $p^{1/p}$ gives an independent translation over the abelian CM torsion and old twist data over $K$. In fact its valuation over $K(\mu_p)$ is tested by $v_{\mathfrak P}(p)=p-1$ with normalized integral valuation, and the full translation group is generated by commutators with cyclotomic scalars. A nonzero translation gives $\bar\ell(p)\ne0$ since $q$ fixes $\mu_p$. Chebotarev proves the last assertion.

The bound is a loss estimate for the actual one-line equations. It does not force the total augmentation of the measured list to be nonzero.
