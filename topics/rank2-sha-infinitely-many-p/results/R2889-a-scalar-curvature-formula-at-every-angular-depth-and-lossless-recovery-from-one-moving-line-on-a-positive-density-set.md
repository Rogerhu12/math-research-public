# R2889 — A scalar curvature formula at every angular depth and lossless recovery from one moving line on a positive-density set

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-a-scalar-curvature-formula-at-every-angular-depth-and-lossless-recovery-from-one-moving-line-on-a-positive-density-set.md)。以下保留全部证明正文。

# A scalar curvature formula at every angular depth and lossless recovery from one moving line on a positive-density set

Let $p$ be a sufficiently large **ordinary** study prime, $n=p^a$ and $q$ a good regular split conductor with $n\mid q-1$. Write $\ell:\mathbf F_q^\times\to\mathbf Z/n$ for a surjective angular index and $\bar\ell$ for reduction modulo $p$. Keep the [one-moving-line calculation](../notes/2026-12-13-moving-just-one-horizontal-line-gives-an-exact-order-drop-and-recovers-the-complete-prime-angle-artin-projection.md) with the lists projected to the order-$n$ angle. Work over an unramified coefficient ring modulo $n$, enlarged to contain the actual values at the marked study place, with residue field $k$. Write $G,E$ for the Artin and Eisenstein lists after the stated normalizations, $e_0,e_\infty$ for the two mean-subtracted horizontal Eisenstein values and $u=e_0+e_\infty$ for their unit sum. Put
$$
 \begin{split}
     \partial[i]&=i[i],\quad
     A=\operatorname{aug}\partial G,\quad C=\operatorname{aug}\partial E,\quad
     \lambda=C/u,\quad \eta=(e_0-e_\infty)/u,\\
     K_0&=\sum_{s\in\mathbf F_q^\times}\ell(1-s)[-\ell(s)],\qquad
     \nabla=\partial+\lambda+\eta K_0 .
 \end{split}
$$
The convention $\ell(0)=0$ is used in $K_0$. A group-ring term in an operator denotes multiplication. Let $D_i$ be $q$ times the sum of $F_{x,0}-F_{x,\infty}$ over $\ell(x)=i$, using the lift of the order-$n$ logarithm.

Let $t$ be the shift by arithmetic Frobenius at the chosen place of $K$ over $p$ on the order-$p$ Eisenstein list, with convention $E_i\mapsto E_{i+t}$ after projection and reduction. It is the angular position of a generator of this prime of $K$ divided by its conjugate, up to the indexing orientation. Write
$$
                           s_q=t+\bar\eta\,\bar\ell(p)\quad\in\mathbf F_p .
$$
Then on the **entire** residual ring $k[C_n]$ one has
$$
                              \bar\nabla^p-\bar\nabla=s_q\,\mathrm{Id}.       \tag{1}
$$
Consequently:

* If $s_q\ne0$ the complete order-$n$ Artin array can be recovered modulo $n$ from the one-moving-line list with the Eisenstein coefficients known, by an invertible integral operator after one augmentation. This holds simultaneously for every available depth with the same residual orientation.
* If $s_q=0$, as a linear map on the residual augmentation ideal the one-moving-line transformation has kernel of dimension exactly $p^{a-1}-1$. In particular at depth one there is never a loss.
* For each $p,a$, both cases occur on positive-density sets of regular split $q$. One may force $\bar\ell(p)=0$ and prescribe $t$ independently.

## The equation over the actual coefficient ring

All the weight identities of the one-line calculation use $q-1=0$ in the coefficient ring, oddness of the order, and the integral augmentation and horizontal relations. The sum of the indices over $C_n$ is zero modulo $n$, and $q+1$ remains a unit. Thus the same determinant expansion and the omission of $s=1$ in the change of variables give, with $N_n=\sum_{i\in C_n}[i]$,
$$
      \operatorname{aug}D=2uA,\qquad
      u\nabla G=D+A\big(E+((q-1)/n)e_0N_n\big).                            \tag{2}
$$
Here $\operatorname{aug}G=0$ and $\operatorname{aug}E=-u$. In particular $A$ is recovered before any inversion and uses the intrinsic order-$n$ first coefficient.

At the marked split study place the two horizontal values and the mean in the Eisenstein test are fixed by Frobenius over $K$ after the old normalization. Indeed the horizontal values are the two CM character multiples of the fixed empty value, and the total sum is the spherical eigenvalue multiple of that same value. The complete order-$n$ list is a translate list under $G_K$, by the CM action on the descending lines. Equivalently divide the Eisenstein quantities throughout by the empty value; all ratios used in the operator are unchanged. Hence $\bar\eta\in\mathbf F_p$ and
$$
                     \bar\lambda^p-\bar\lambda=t .
$$
For the last equality, shifting the list by $t$ changes its first coefficient by $-t\operatorname{aug}E=tu$. The old mean subtraction is constant on the projected list and respects this action.

## Calculation of the kernel multiplier

For a derivation $\delta$ of a commutative algebra in characteristic $p$ and multiplication by $f$, one has
$$
                 (\delta+f)^p=\delta^p+f^p+\delta^{p-1}f .
$$
For example the difference from $\delta^p$ commutes with all multiplications by the iterated commutator identity, so evaluate it on one. In the expansion of $(\delta+f)^p(1)$ a partition of the $p$ positions contributes a factor $\delta^{j-1}f$ for each block of size $j$, by adjoining a singleton or differentiating one block. The cyclic group permuting the positions cancels all partitions except the discrete and indiscrete ones.

Here $\partial^p=\partial$. Let $P$ retain just the coefficients indexed by multiples of $p$. Then $\partial^{p-1}=1-P$. The exact identity on the residual ring is
$$
                         \bar K_0^p-P\bar K_0=\bar\ell(p)[0].               \tag{3}
$$
To see it, choose a generator $g$ of $\mathbf F_q^\times$ and write $d=(q-1)/n$. Index the coefficients by $[-i\ell(g)]$. For $i\ne0\bmod n$ the coefficient is
$$
                 \bar\ell\big(1-(g^d)^i\big),
$$
by multiplying $1-x$ over the coset $g^i\mu_d$. At zero it is $\bar\ell(d)$ by omitting $x=1$. After taking the $p$th power the coefficient at $[-pi\ell(g)]$ uses the analogous coset $g^i\mu_{pd}$. For $i\ne0\bmod n/p$ this is exactly the coefficient at $[-pi\ell(g)]$ before raising to $p$. At zero it is $\bar\ell(pd)$ in place of $\bar\ell(d)$. This includes $a=1$. Substitution of (3) in the derivation identity proves (1).

## The two ranks and actual choices of conductors

For $s_q\ne0$ the residual inverse is $(\bar\nabla^{p-1}-1)/s_q$. Lifting this inverse and correcting the composition by a finite geometric series in a matrix divisible by $p$ gives an inverse modulo $n$. This works without division by $p$. In the other case $\bar\nabla$ is diagonalizable with eigenvalues in $\mathbf F_p$ since $X^p-X$ is separable. Multiplying by $[1]$ shifts eigenvalues by one. Thus the $p$ eigenspaces have equal dimension $n/p$. Some eigenvector has nonzero augmentation since they span the whole ring, and all its shifts have that same augmentation. The zero eigenspace therefore meets the augmentation ideal in dimension $n/p-1$. This intersection is precisely the kernel for (2) on zero-augmentation inputs: $\operatorname{aug}\nabla G=A$ there, so $\nabla G=0$ implies $A=0$, and conversely a zero output $D$ gives $A=0$ first. This counts the linear ambiguity of (2), without asserting that every kernel element is realized by a CM list.

For the two Frobenius parameters, let $\pi_p$ generate the chosen prime of $K=\mathbf Q(\sqrt{-3})$ over $p$. Over $K(\mu_p)$ the radicals of $p$ and $\pi_p/\bar\pi_p$ of order $p$ are independent. Their two valuation columns at the primes over $p$ are $(p-1)(1,1)$ and $(p-1)(1,-1)$, with invertible determinant modulo $p$. The translation group of this Kummer extension is the full commutator subgroup over $K$, since the cyclotomic action contains a scalar different from one. Thus its intersection with the compositum of the CM torsion and old abelian data over $K$ is just $K(\mu_p)$, including when the torsion depth is arbitrarily large. Take the scalar $-1$ on the three CM curves modulo $n$, fixing the finite old twists, available from the two ordinary inertia groups. It gives multiplier one and regularity. Independently impose zero on the rational $p$ radical and any translation on the ratio radical. Arithmetic Frobenius at the study place acts on the projective $q$ labels by the CM generator ratio up to inversion and old units, which disappear in the angular marking. Power reciprocity in the elementary Kummer form $x\mapsto x^{(q-1)/p}$ therefore realizes the claimed pair of indices by Chebotarev with marked places. This proves the density assertions.

The operator separates two different questions. Even its lossless case recovers the list from the moved-line data, while the original primary still requires that the augmentation of those data not vanish at some precision.
