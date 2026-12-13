# Uniform projective height for all short CM multipliers at once and the fourth-power growth of their distinct pole divisor

Keep the curve, original source $G$, point $P$, and notation of the [fixed projective pencil](2026-12-13-the-exact-linear-projective-height-and-local-distance-of-the-original-ordinary-mass-vector-on-one-fixed-rational-line.md). Fix two nonassociate nonzero multipliers $a_1,a_2$ such that $(G([a_1]P),G([a_2]P))\ne(0,0)$. Let $\mathcal B$ be any finite set of nonassociate nonzero CM integers including these two; put $R=\max(1,\max_{a\in\mathcal B}|a|)$ and
$$
 D=\left|\bigcup_{a\in\mathcal B}[a]^{-1}\operatorname{Supp}
                    (\operatorname{div}_\infty G)\right|.
$$
For every sufficiently large split study prime, **uniformly in the whole set $\mathcal B$**, the algebraic first-kernel readings satisfy
$$
 h\big([m_{[a]P}(\pi)]_{a\in\mathcal B}\big)
             =D p\hat h_{(O)}(P)+O_P\big(D\log(2R)+\log p\big).       \tag{1}
$$
The threshold for $p$ depends only on the two fixed rows and $P$. In particular the main term holds relatively whenever $\log(2R)=o(p)$, allowing the entire family of multipliers to vary with $p$. No reference coordinate is appended to the vector in (1). Here the reading is always the exact trace difference in formula (3) of the ordinary-order theorem, evaluated as a rational function. When a moving center reduces onto an old pole, its translated Taylor series need not define an integral ordinary measure there. For any prescribed $\eta>0$ one can choose one fixed integer multiple of $P$ such that at relative density greater than $1-\eta$ the readings for **all** $a\ne0$ simultaneously are masses of integral translated measures. The choice precedes $p,R$ and can retain nonzero fixed row data.

For the full set $0<|a|\le R$ modulo units, once it contains the two fixed rows,
$$
 \begin{split}
 D&=\sum_{N\mathfrak k\le R^2}\varphi_{\mathcal O}((f)\mathfrak k)
       =c_f R^4+O_f(R^3),\\
 c_f&=\frac{\operatorname{Res}_{s=1}\zeta_K(s)}{2}
       \varphi_{\mathcal O}((f))
       \prod_{\mathfrak l\nmid(f)}(1-N\mathfrak l^{-2})>0.            \tag{2}
 \end{split}
$$
Here $f=90$ and $\varphi_{\mathcal O}$ is ideal Euler phi. Thus the raw projective vector for the complete radius $\sqrt p$ has height asymptotic to $c_f\hat h_{(O)}(P)p^3$. The same argument permits the constant multiple of $\sqrt H$ in the [original finite jet quotients](2026-12-13-a-sharp-square-root-set-of-actual-endomorphisms-and-the-exact-exponential-growth-of-the-global-original-jet-class.md).

## All places with one common error bound

Write $\mathcal D=\operatorname{Supp}(\operatorname{div}_\infty G)$, $\mathcal D_a=[a]^{-1}\mathcal D$ and $\mathcal U=\bigcup_a\mathcal D_a$. All these are reduced. We first prove, for every algebraic $X$ outside $\mathcal U$,
$$
       h\big([1:(G([a]X))_{a\in\mathcal B}]\big)
                   = D\hat h_{(O)}(X)+O(D\log(2R)).                 \tag{3}
$$
Pass to a fixed finite extension of everywhere good reduction, possible by potential good reduction and finite local base change at the finitely many bad places. It can be enlarged for $X$ and the torsion points without changing any absolute height. At a nonarchimedean place use the normalized local height $\ell_v(Y)$ for $(O)$ which is zero off the residue disk of $O$ and equals $-\log|t_v(Y)|_v$ in that disk for a parameter on a good minimal model. At complex places use the mean-zero Green function with singularity $-\log\operatorname{dist}(Y,O)+O(1)$. These normalized local functions sum with absolute local weights to $\hat h_{(O)}$. They satisfy
$$
       \ell_v([a]X-T)=\sum_{[a]W=T}\ell_v(X-W).
$$
Indeed both sides give the same Green singularities under the isogeny. The constant is zero by Haar mean at infinity, or on the good model by evaluating at a point with reduction outside both finite supports over a residue extension. Equivalently the finite-place identity follows by factoring the formal isogeny at each connected fiber.

The difference between $\log^+|G(Y)|_v$ and $\sum_{T\in\mathcal D}\ell_v(Y-T)$ is bounded by a constant depending only on $G,v$ and equal to zero at almost all places. This is the local height comparison for the pole divisor of the fixed rational function. It follows directly by removing the principal parts near each pole and using the good integral function and distinct pole sections outside a finite set. Hence the local quantity in (3) is, up to that single fixed error at $v$,
$$
                 \max_{a\in\mathcal B}
                        \sum_{T\in\mathcal D_a}\ell_v(X-T).           \tag{4}
$$
We compare (4) with the sum over $\mathcal U$.

At infinity distinct points $T,T'\in\mathcal U$ differ on the lattice by a nonzero class of denominator dividing $faa'$ for some $|a|,|a'|\le R$. Their torus distance is at least $c_f'/R^2$. Take a row containing a closest pole. All other pole contributions apart from that one closest point are bounded in absolute value by $O_f(\log(2R))$, and every contribution is bounded below by a fixed constant. The difference of the sum over $\mathcal U$ and (4) is bounded in absolute value by $O(D\log(2R))$.

At a finite place above $l$, all local contributions are nonnegative. Choose $T$ attaining the largest local contribution and a row containing it. The ultrametric inequality gives $\ell_v(X-T')\le\ell_v(T-T')$ for every $T'\ne T$ (the assertion is automatic if the left side is zero). Thus the difference between the total and (4) lies between zero and
$$
          \sum_{\substack{T'\in\mathcal U,\ T'\ne T\\
                              T'-T\ {\rm in\ the\ formal\ group}}}
                                      \ell_v(T'-T).                   \tag{5}
$$
Every formal torsion point here has $l$-power order. Both $T$ and $T'$ are killed by positive integers of the form $fNa$ of size $\le fR^2$. The $l$-part of their lcm is at most the largest $l$-power $\le fR^2$, say $l^{e_l}$. With $T$ fixed, the differences in (5) are distinct. The sum of the local heights of **all** nonzero formal $l^{e_l}$-torsion is $e_l\log l$, independently of the formal height. To see this, apply Weierstrass preparation to $[l^{e_l}](t_v)/t_v$ on the good formal group. Its distinguished polynomial has precisely those roots and the accompanying series has unit constant. The constant term of the original series is $l^{e_l}$, proving the product identity for the parameters, with $|l|_v=l^{-1}$. The bound persists over extensions with normalized local weights. Summed over all places the finite-place errors are consequently at most
$$
             \sum_l e_l\log l\ =\sum_{l^k\le fR^2}\log l
                                        \ll_f R^2.
$$
This is the Chebyshev bound for prime powers. Since $\mathcal U$ contains a row of cardinality $|\mathcal D|R^2$, the error is $O(D)$. Summing the true local heights over all distinct torsion poles gives $\sum_{T\in\mathcal U}\hat h_{(O)}(X-T)=D\hat h_{(O)}(X)$. This proves (3).

## Subtracting the actual reference readings and removing the constant coordinate

Take $X=[\pi]P$ and write $c_a=G([a]P)$ and $\lambda=\bar\pi t_f(\pi)$. On affine coordinates the translation $G([a]X)\mapsto G([a]X)-\lambda c_a$ changes the projective height with a first coordinate $1$ by at most
$$
          h([1:(c_a)_a])+h(\lambda)+O(1)
                 \ll_P D\log(2R)+\log p .
$$
This follows at each place from the maximum norm triangle inequality in both directions, whose archimedean factor is only two in any dimension. The last bound follows by (3) at $P$. Thus (1) holds with a first coordinate $1$ for the translated coordinates.

Put $y_a=G([a]X)-\lambda c_a$. The loss in deleting the constant coordinate is the sum of $\log^+(1/\max_a|y_a|_v)$ with absolute local weights. It is nonnegative and bounded by the loss for $a_1,a_2$ alone. That fixed loss is $O(1+h(\lambda))$, uniformly in $X$ away from poles, outside a fixed finite set of $\lambda$. In fact both $[y_{a_1}:y_{a_2}]$ and $[1:y_{a_1}:y_{a_2}]$ give morphisms of the same degree on the $x$-line. For the second, adjoining the common pole denominator as a coordinate produces no base point, and for the first use the fixed pencil theorem. The resultant argument there bounds both height errors by $O(1+h(\lambda))$. Since $|\lambda|=\sqrt p$, all sufficiently large $p$ avoid the exceptional set. The genuine vector $(m_{[a]P}(\pi))_a$ differs from $(y_a)_a$ by just the common scalar $-1/\lambda$. Finally $\hat h_{(O)}([\pi]P)=p\hat h_{(O)}(P)$, which completes (1).

## A fixed choice of point giving integral measures in every row

The old pole points have exact order $f$ as points of the underlying group and distinct prime-to-$p$ reductions at the eligible primes. It suffices for a center and all its CM multiples to reduce to points of order prime to $f$. The reduced group of the CM curve at a degree-one ordinary prime has cardinality $N(1-\xi_\pi)$, with $\xi_\pi$ the Frobenius lift. For each fixed prime ideal $\mathfrak l\mid(f)$ the relative upper density of $v_{\mathfrak l}(1-\xi_\pi)\ge h$ tends to zero as $h\to\infty$. Indeed $\xi_\pi$ is the Hecke-character generator of $(\pi)$, equal to $\pi$ times a unit depending on a fixed ray class of a normalized generator. On each such class, the prime ideal theorem for fixed ray moduli bounds the proportion with $\xi_\pi\equiv1\bmod\mathfrak l^h$ by $O_{A,f}((N\mathfrak l)^{-h})$ for all sufficiently large $h$. This is a statement for each fixed $h$ as the study-prime bound tends to infinity. Select $h$ so the sum of these exceptional densities is smaller than $\eta$. The valuations of the rational integer $N(1-\xi_\pi)$ at primes dividing $f$ are now bounded on the retained set. Multiply $P$ by one fixed integer killing this entire part of the reduction group there. All its subsequent CM multiples avoid the reduction of the old pole sections. Any further fixed positive multiple keeps the property and one can avoid the finitely many points where the two fixed readings would both have zero reference value. Outside the old bad places each translated rational function is now regular on the entire formal residue disk and gives an integral power series, hence a bounded measure in the ordinary integral coordinate. This proves the simultaneous assertion.

## Counting the distinct poles

A point in $\mathcal D_a$ has exact annihilator $(f)\mathfrak k$ with $\mathfrak k\mid(a)$: the valuations follow by taking the exact annihilator after multiplying by $a$. Conversely for every $\mathfrak k$ with $N\mathfrak k\le R^2$ choose a generator $a$, possible since the field has class number one. Every point of exact annihilator $(f)\mathfrak k$ belongs to $\mathcal D_a$. These disjoint exact-annihilator sets prove the first equality in (2).

For the asymptotic put $Y=R^2$. One has
$$
 \varphi_{\mathcal O}((f)\mathfrak k)=
 \varphi_{\mathcal O}((f))\,N\mathfrak k
 \sum_{\substack{\mathfrak d\mid\mathfrak k\\(\mathfrak d,(f))=1}}
                    \frac{\mu(\mathfrak d)}{N\mathfrak d}.
$$
The elementary Eisenstein-lattice count gives $\sum_{N\mathfrak b\le u}N\mathfrak b=\tfrac12\operatorname{Res}_{s=1}\zeta_K(s)\,u^2+O(u^{3/2})$ for $u\ge1$, by partial summation of the disk count modulo the six units. Apply it with $u=Y/N\mathfrak d$. The errors sum absolutely at exponent $3/2$ and the omitted part of the Euler product at two costs $O_f(Y)$. This proves (2).

The estimate is uniform for the actual affine masses at nontorsion centers and their bare projective normalization. The pole divisor and the positive Néron–Tate height control their size. At $P=O$ the unshifted mass vanishes, so (1) does not produce an order bound for the central logarithmic moment of $G$.
