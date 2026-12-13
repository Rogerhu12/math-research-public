# R3089 — Exact orders of the original sixfold projection on moving projective frames, including the entire forward CM residue class

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-exact-orders-of-the-original-sixfold-projection-on-moving-projective-frames-including-the-entire-forward-cm-residue-class.md)。以下保留全部证明正文。

# Exact orders of the original sixfold projection on moving projective frames, including the entire forward CM residue class

Use $A:y^2=x^3+225$, $K=\mathbf Q(\sqrt{-3})$. At a sufficiently large split prime $p$, set $N=p^b$. Take the [fixed traced points on all projective lines](../notes/2026-12-13-a-saturated-lattice-of-all-full-level-isogeny-maps-and-detection-of-every-affine-weight-on-the-actual-cm-frames.md) $P_b[t]$ with the [all-split normalization](../notes/2026-12-13-the-original-integer-point-formula-and-the-full-global-orbit-square-for-every-sufficiently-large-split-prime.md) on $L_b=K((\psi_A/\bar\psi_A)\bmod\pi^b)$. Thus $P_b[t]=\sigma_t X_b$ for unit $t$, and $\sigma_u$ acts on the whole table by $t\mapsto ut$. We consider the following small projection of an actual point, with coefficients taken modulo $N$:
$$
           D(P)=\frac16\sum_{\eta\in\mu_6(\mathbf Z_p)}
                             \eta^{-1}\sigma_\eta P .
$$
It retains exactly the tame field exponents $j\equiv1\bmod6$. In particular it fixes the complete original first moment modulo $N$. The six coefficients can all be taken as ordinary integer residues.

Consider any projective frame. Equivalently take a fractional linear coordinate $w$ over $\mathbf Z/N$ with unit determinant, up to a scalar unit, pole $a$ and zero $z$ with distinct reductions. Take **all** lines, with the original rule of resetting the weight to zero unless its value is a unit. Denote the resulting point by
$$
              W(w)=\sum_{w(t)\in(\mathbf Z/N)^\times}
                              [w(t)] P_b[t]\pmod N .
$$
With
$$
                k_p=e_p+\tfrac12\ell\Sha(A/\mathbf Q)[p^\infty]
$$
as in the all-split formula, possibly infinite, the order of $D W(w)$ is $p^{b-d}$ in each row below. The same orders hold over $K^{\rm ab}$. In the third row put $s=\min(b,v_p(a))$.

| reduced pole | reduced zero | $d$ |
|---|---|---|
| any nonzero finite direction | any other direction | $0$ |
| $0$ | nonzero finite | $\min(1,k_p)$ |
| $0$ | $\infty$ | $\min(b,k_p,6s)$ |
| $\infty$ | nonzero finite | $1$ |

This covers every residue frame except the reversed CM pair $(\infty,0)$. The formula concerns the specified orientation of $D$. It does not require a reflection sign for $X_b$.

In particular for $b\ge2$, excluding the reversed residue pair, zero is possible **only** above the original ordered CM pair. Among all lifts of this original pair the exact fraction giving zero is
$$
            {\bf1}_{b\le k_p}\,p^{1-\lceil b/6\rceil}.
$$
The nontrivial displacement in the second row, even when the original always vanishes, comes from a first wild digit in a deleted residue class, not from the polar expansion. At inert $p$ we also give a first-level assertion without an auxiliary reduction prime: every projective frame outside the normalizer of the nonsplit Cartan has primitive complete angular moment.

## Two unit readings

Write $\theta$ for the tame character and $e_j$ for the idempotent of $\theta^j$. There are two distinct fixed positive integers $j=7,m$, both $1\bmod6$, $m>7$, such that
$$
      \big\{\sigma_v e_j X_b\bmod p:v\in\Gamma_b=1+p\mathbf Z/p^b\big\}
                  \quad\text{is linearly independent over }\mathbf F_p .
                                                                        \tag{1}
$$
Here we only ever use the independence for one $j$ at a time. Recall the [two readings for a translated moment](../notes/2026-12-13-one-translated-first-moment-detects-every-projective-ray-digit-and-the-exact-additive-fourier-denominator-of-the-complete-inverse-weights.md) and the [seventh moment calculation](../notes/2026-12-13-maximal-order-of-every-singly-punctured-original-stickelberger-point-and-the-full-seventh-moment-on-all-wild-layers.md). To check the absence of a ray restriction, the fixed nonvanishing coefficients $J_7,J_m$ are taken in the same algebraic horizontal parameter of the original old primitive. At both exponents the old graph projector is unchanged, since the old projective values have order dividing six. Identification of the étale-axis quotient by the actual CM generator acts by one on this projector and changes the source frame by a unit, as in the [ray-free local comparison](../notes/2026-12-13-the-direct-ordinary-heegner-logarithm-generates-the-half-katz-ideal-on-every-sufficiently-large-split-prime-without-an-old-ray.md). In the integral tame-linear parameter the horizontal coordinate has a unit linear term and no terms of degrees $2,\ldots,p-1$ by tame equivariance. Thus the term of degree $j$ in the projected primitive has unit coefficient. At a first neighbor it has valuation $j/(p-1)$. Terms of degree $j+h(p-1)$ with $h>0$ have strictly greater valuation, since the integral differential costs at most $v_p(j+h(p-1))<h$ for fixed $j>1$ and large $p$. On the connected formal line the tame character first allows order $j/(p-1)$, in the logarithm isometry range, proving primitivity there. The wild trace modulo $p$ is $a_p^{b-1}e_j X_1$, by the direct point relation on either character. It stays nonzero at the top, by the absence of $p$-torsion in $A(L_b)$. Every nonzero ideal of the cyclic group ring $\mathbf F_p[\Gamma_b]$ contains the trace. This proves (1).

For weights depending modulo $p$ only on the first direction, the $e_j$ projection modulo $p$ is
$$
      \left(\sum_{r\in\mathbf F_p^\times} w_{\rm reset}(r)r^j\right)
                    \operatorname{Tr}_{b/1}e_jX_b .
$$
Indeed each axis fiber sum is tame invariant. If the pole reduces to a unit $a_0$, the coordinate in the finite chart away from this pole is $C+H/(t-a_0)$ modulo $p$ with $H\ne0$. Resetting at the zero does not affect this first digit. The scalar is
$$
                 -C a_0^j-j H a_0^{j-1}.
$$
This follows by summing the difference quotient of $t^j$ and removing its value at $a_0$. These scalars cannot vanish for both $7$ and $m$. This proves the first row.

## The forward CM class and the deleted fiber

For reduced pair $(0,\infty)$, only the units occur and there the coordinate is $C+H/(t-a)$ with $H$ a unit. The constant term makes no contribution under $D$. With $Y_{j,b}=\sum_{t\ {\rm unit}}t^{-j}P_b[t]$, reindexing by any tame element shows that this sum is in exponent $j$ modulo $N$. Hence
$$
           D W(w)=H\sum_{h\ge0} a^{6h}Y_{1+6h,b}\pmod N.
$$
The first summand inside has order $p^{(b-k_p)_+}$ by the original integer formula. The second has order $p^{(b-6s)_+}$ by (1), since its unscaled reduction is a nonzero trace. The rest are multiples of $p^{12s}$. The first two are in distinct tame parts, proving row three. Counting poles divisible by $p^{\lceil b/6\rceil}$ among all multiples of $p$ proves the fraction, since there is no further condition on the zero or common scale.

For a pole reducing to zero and a finite unit zero $z$, first extend the sum to **all** lines off the pole residue, without resetting the zero residue. There $w=C+H/(t-a)$ and $H$ is a unit. On the units the same expansion applies. On the other admitted residue, that of infinity, write $y=1/t\in p\mathbf Z/N$. The expansion is
$$
                        C+H\sum_{i\ge1} a^{i-1}y^i.
$$
Under the sum against $P_b[t]$ the degree $i$ term has tame exponent $i$, since $y$ scales inversely to $t$. The constant is killed and the positive terms are divisible by $p$. For $b\ge2$ the extended sum after $D$ is therefore $H Y_{1,b}$ modulo $p$, and **its seventh part is zero modulo $p^2$**, since only indices $i\ge7$ can contribute there. These computations modulo $p$ also apply at $b=1$.

For a pole reducing to infinity and a finite unit zero $z$, the extended sum is on the affine chart. Its coordinate can be written $C+Ht/(1-\alpha t)$ with $\alpha\equiv0\bmod p$ and $H$ a unit. The degree $i\ge1$ terms give exponents $-i$, and their coefficients are multiples of $p^{i-1}$. The first possible degree retained by $D$ is five. Thus the extended sum has zero $D$ projection modulo $p^{\min(2,b)}$.

For **both** extensions the omitted fiber is precisely $t\equiv z\bmod p$. Its weights are divisible by $p$ and, when $b\ge2$,
$$
           w(t)/p\equiv w'(z)\,(t-z)/p\bmod p,\qquad
                                     w'(z)\not\equiv0\bmod p .
$$
The derivative is a unit by the determinant and denominator. The coefficients after division are not all zero. The labels on this fiber are $t=[\bar z]_{\rm Teich}v$ with $v$ running once through $\Gamma_b$. After $e_7$ projection they multiply exactly the vectors in (1), up to the common tame unit $\bar z^7$. Thus the omitted point has **exact** content one in the seventh part. It cannot cancel with the extended seventh part. At depth one the omitted point is zero modulo $p$. Together with the extended first digits this proves rows two and four. The abelian assertion follows from the injection modulo $p^b$ for the projective field in the original integer formula, applied to these integral weights.

## The nonsplit first sphere

Take any sufficiently large inert $p$ and the first sphere with the [original simultaneous old and seventh projections](../notes/2026-12-10-the-seventh-angular-differential-and-the-primitive-seventh-power-heegner-point-of-the-original-curve.md). Use the coefficient orientation of the holomorphic logarithm and take CM residues in $\mathbf F_{p^2}$. In a torus eigenbasis the actual directions form
$$
                        U=\{t:t^{p+1}=1\}.
$$
The first angular coordinate or its inverse, after changing the rational frame, is a fractional linear function mapping $U$ onto $U$. Its pole lies outside $U$. Outside the normalizer of the original nonsplit Cartan this pole $a$ is finite and nonzero: in the eigenbasis the two lines at zero and infinity are exchanged by rational Frobenius, so preserving even one of them up to the pair preserves the pair. Write the coordinate as $C+H/(t-a)$ with $H\ne0$.

The seventh point projection is primitive by the cited calculation. More explicitly one takes the old trace on the graph of the inverse old action as on the split side, using now the full norm-one projective quotient at $p$. The local unit ratio surjects onto $U$ with scalar kernel. Thus on the seventh tame part the bounded old sum weights the old translates by the corresponding seventh character, which equals the required old character. The full old proof gives the same point up to units. Writing $n=p+1$, the projected reading modulo $p$ is the primitive projection of a base point times
$$
               \sum_{t\in U}t^j\left(C+\frac{H}{t-a}\right)
                         =\frac{nH a^{j-1}}{1-a^n}\ne0 ,
$$
where $1\le j<n$ represents the seventh character in the chosen coordinates (inversion only changes the exponent). The identity follows by expanding $1/(t-a)$ as the finite geometric numerator divided by $1-a^n$. This also proves primitivity over $K^{\rm ab}$: a scalar $-1$ on the torsion fixing the marked projective field exists by the CM unit quotient with old congruences, and summing a putative division point with its translate descends a division of twice the original point.

The exceptional unordered pair at inert primes and the original ordered pair at split primes include the required CM frames. The order laws leave open the finiteness of $k_p$ at infinitely many split primes.
