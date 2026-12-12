# R2269 — A determinant formula for the full reduced primary and its minimal growth over abelian fields

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-a-determinant-formula-for-the-full-reduced-primary-and-its-minimal-growth-over-abelian-fields.md)。以下保留全部证明正文。

# A determinant formula for the full reduced primary and its minimal growth over abelian fields

Take $E:y^2=x^3+225$, $F=\mathbf Q(\sqrt{-71})$ or $\mathbf Q(\sqrt{-239})$, and $p$ sufficiently large split in both $F$ and the CM field. Let $D/F$ be any nontrivial finite abelian acyclic split ring class $p$-extension with **full spectrum** in the [actual Heegner point theorem](../notes/2026-12-10-the-actual-heegner-point-is-a-unit-times-the-integral-pfaffian-over-every-acyclic-split-field.md). Thus the conductor trace has nonzero projection at every nontrivial character. For any number field $L$ write
$$
   T_L=\Sha(E/L)[p^\infty],\qquad \bar T_L=T_L/(T_L)_{\rm div}.
$$
Set $T=T_F=T_{\mathbf Q}$,
$$
 \bar T=\bigoplus_{i=1}^h(\mathbf Z/p^{a_i})^2,\quad
  1\le a_1\le\cdots\le a_h,\quad
 s_i=\sum_{j=1}^i a_j,\quad w=\sum_i a_i,\quad
 \delta=\operatorname{corank}T.
$$
Let $G=\operatorname{Gal}(D/F)$, $|G|=q=p^m$, $\Lambda=\mathbf Z_p[G]$, $I$ its augmentation ideal. Use the alternating graph matrix at wild augmentation and write $\mathfrak f$ for the ideal of the components of its signed submaximal Pfaffian vector. These are also the ideal generators given by the actual point up to a unit. Define
$$
             c_D=\ell\operatorname{im}\big(
                   \ker(T\longrightarrow T_D)\longrightarrow\bar T\big),
$$
where $\ell$ is $\mathbf Z_p$-length. This is the image of the kernel, which need not be the kernel on reduced groups.

**Theorem.** The full usual reduced primary over $D$ satisfies
$$
       \boxed{\displaystyle
       \ell\bar T_D=2w+2\ell\big(I/I\mathfrak f\big)
                           -(\delta+2)m-2c_D.}                       \tag{1}
$$
In particular the ideal here is $I\mathfrak f$, even for a noncyclic group. The length minima over full-spectrum fields with the indicated group are
$$
 \begin{array}{ll}
 G=C_{p^B}:&
 \displaystyle\min_D\ell\bar T_D
       =2w+\delta B+4\sum_{i=1}^h\min(B,s_i)-2\min(B,w),\\[3pt]
 G=C_{p^B}^2:&
 \displaystyle\min_D\ell\bar T_D=\delta(\delta+3)B+O_p(1).
 \end{array}                                                        \tag{2}
$$
There is no inequality required between the Selmer dimension and $p$. In particular for large $B$ the first minimum is exactly $\delta B+4\sum_i s_i$. For any fixed $k\ge1$, every full-spectrum field with $G=C_{p^B}^k$ has
$$
          \ell\bar T_D\ \ge\
           \left(2\binom{k+\delta+1}{k}-2-k(\delta+2)\right)B
                      - O_{p,k}(1).                                \tag{3}
$$
This last estimate requires no existence claim for $k>2$.

## The integral gluing at the trivial character

Write $s=d+1$ for the size of the alternating matrix $A$, where $d=\delta+2+2h$. The graph presents compact Selmer by the kernel and the dual of discrete Selmer by the cokernel, up to the duality convention. Equivalently, at each precision $p^a$ the kernel of $A\bmod p^a$ presents finite Selmer. The torsion elementary lengths in the integral cokernel therefore give precisely $\bar T_D$. Indeed there is no invariant $p$-torsion over $D$, by the $p$-group fixed-vector property and the base vanishing. The finite Selmer groups are the torsion layers of the infinite group; their divisible contribution comes from points and the divisible usual group. Comparing all truncations with the Smith form proves the assertion. The same reasoning applies at the base.

Let $N$ be the full group sum, $R=\Lambda/(N)$, and $R_{\mathbf Q}=R[1/p]$. The augmentation modulo $q$ on $R$ is denoted by $\epsilon$. There is a fiber product
$$
               \Lambda=\mathbf Z_p\times_{\mathbf Z/q} R ,
$$
since a lift from $R$ can have its augmentation changed by arbitrary multiples of $q$ using $N$. Put $M=\Lambda^s,\ M'=\mathbf Z_p^s\oplus R^s$ and
$$
       K_0=\ker(A(1):\mathbf Z_p^s\to\mathbf Z_p^s),\qquad
       L=\ker(A:R^s\to R^s),\qquad Y=\epsilon L .
$$
Here $A(1)$ means trivial character evaluation. The ranks over $\mathbf Z_p$ of $K_0$ and $L$ are $\delta+3$ and $q-1$ respectively, using fullness. The kernel on $M$ is the intersection with $K_0\oplus L$.

The group $Y$ lies in $\operatorname{Sel}_q(E/F)$ and its usual image is exactly the restriction kernel. For one containment lift $l\in L$ to a free parameter $\tilde l$ on $\Lambda$. Then $(N-q)\tilde l$ lies in the graph kernel since $A\tilde l$ is a norm multiple. Its trace is zero, so it is a point by the full-spectrum argument of [the trace-zero lattice calculation](../notes/2026-12-12-a-full-bicyclic-heegner-spectrum-and-the-triangular-growth-of-the-actual-point-index.md). Its reduction modulo $q$ is restriction of $\epsilon l$. Conversely a usual class dying in $D$ is killed by $q$. Lift it to an old finite Selmer parameter $v\bmod q$ with an integral coordinate lift $v$. Its restriction $Nv\bmod q$ is the parameter of a point $P$ modulo $q$. For the integral graph parameter $X$ of $P$ write
$$
                          Nv-X=qZ,\qquad Z\in M.
$$
Then $Z\bmod N$ is in $L$, since $R$ is torsion-free. Its image in $Y$ differs from $v\bmod q$ by $\operatorname{Tr}P/q$. This quotient is an old point: the trace is coordinatewise divisible by $q$ and the old point lattice is saturated in the free parameter module by the compact Kummer sequence and kernel saturation. Thus the same usual class comes from $Y$. Finally the image of $K_0\bmod q$ in usual torsion is precisely $T_{\rm div}[q]$. We have proved
$$
                    \ell\big(Y/(Y\cap(K_0\bmod q))\big)=c_D .       \tag{4}
$$

Pass to the lattices $U=M/\ker A$ and $U'=M'/(K_0\oplus L)$ in the same rational space. The length of $M'/M$ is $s m$ and the image of $K_0\oplus L$ in this quotient has length $(\delta+3)m+c_D$ by (4). Hence
$$
                         \ell(U'/U)=2hm-c_D .                       \tag{5}
$$

## Determinant on the nontrivial part

Use the coefficient at the identity, denoted by $\lambda$, to pair elements by multiplication on $\mathbf Q_p[G]$. It is perfect on $\Lambda$. The rational trivial and nontrivial summands are orthogonal. On the first $\lambda$ is division by $q$. Denote its restriction on the second by $\lambda_R$, via the rational idempotent $1-N/q$. For this pairing the dual of $R$ is $I$, viewed inside $R$ by projection. Indeed the lift of a nontrivial-component element pairs integrally with $R$ exactly when it pairs integrally with $\Lambda$, hence belongs to $\Lambda$ and has zero augmentation. In particular the determinant valuation of the scalar pairing on $R$ is $-m$, since $[R:I]=p^m$. This use of the dual lattice avoids a Gorenstein assumption on $R$.

Let $f$ be the signed Pfaffian vector over $R$. Write $j'=\ell(L/R f)$. The index is finite by fullness. Duality for the saturated inclusion $L\subset R^s$ gives
$$
                              j'=\ell(I/I\mathfrak f).              \tag{6}
$$
Indeed every integral functional on $L$ extends to $R^s$ and is represented there by an element of $I^s$. Its restriction to $R f\simeq R$ has image under this dual map exactly $I\mathfrak f\subset I=R^\vee$. The quotient has length $j'$.

Let $D_1$ be the determinant valuation of the alternating pairing induced by $\lambda_R(X^{\rm t}A Y)$ on $R^s/L$. Choose a row $b$ over $R$ such that $bf$ is invertible in $R_{\mathbf Q}$. Such a row exists by avoiding finitely many proper rational subspaces and clearing denominators. Border the alternating matrix by $b$ and $-b^{\rm t}$ to an even-size matrix. Its determinant over $R$ is $(bf)^2$ by Pfaffian expansion. With $n=v_p\det_{\mathbf Q_p}(bf\mid R_{\mathbf Q})$, the scalar-paired determinant on $R^{s+1}$ thus has valuation
$$
                               -(s+1)m+2n.
$$
Alternatively, choose a $\mathbf Z_p$-basis adapted to $L\subset R^s$. The last copy of $R$ pairs perfectly over $\mathbf Q_p$ with the kernel $L$, and $L$ pairs to zero with all of $R^s$. The determinant is the determinant on the quotient times the square of the cross determinant. The latter cross determinant has valuation $-m+n-j'$: with $R f$ instead of $L$ it is $-m+n$, and the enlargement of the first lattice has length $j'$. Consequently
$$
                            D_1=2j'-(s-1)m .                        \tag{7}
$$

The determinant on $\mathbf Z_p^s/K_0$ at the trivial character is $2w-2hm$ in valuation: the nonzero constant pairs give $2w$ and the scalar pairing is divided by $q$ on a lattice of rank $2h$. Adding this to (7) gives the determinant on $U'$. Passing to $U$ adds twice (5). The pairing on the ambient $\Lambda^s$ is perfect before application of $A$, and its induced determinant after quotient by the saturated kernel has valuation equal to the torsion length of the cokernel of $A$. This follows by a basis adapted to the kernel and the dual basis for the ambient pairing. We get
$$
      \ell\bar T_D=2w-2hm+2j'-(s-1)m+2(2hm-c_D),
$$
which gives (1).

## The two minima

In the cyclic case $m=B$ and $I=(\sigma-1)R$ inside the nontrivial rational component. The element $\sigma-1$ is invertible in that component. Hence
$$
     \ell(I/I\mathfrak f)=\ell(R/\mathfrak f R)=B+\ell J_D,
     \qquad J_D=\ker(\operatorname{Tr}_{D/F}:M_D\to M_F)/\Lambda P_D ,
$$
where $M_L=E(L)^\wedge_p$. The last equality follows either from the trace-zero duality $J_D^\vee=I/\mathfrak f$ and $[R:I]=p^B$, or from the cyclic trace-kernel parameter theorem. By the [cyclotomic filtration theorem](../notes/2026-12-10-the-cyclotomic-filtration-of-the-minimum-orbit-index-and-every-cyclic-capitulation-factor.md),
$$
                   \min_D\ell J_D=\delta B+2\sum_i\min(B,s_i).
$$

For clarity $c_D\le\min(B,w)$ even when $\delta>0$. The bound by $B$ follows from $\ell Y=B$ in the [cyclic trace comparison](../notes/2026-12-10-exact-largest-cyclic-capitulation-and-smallest-point-norm-at-every-depth.md). For the other bound use its norm-polynomial square argument: for lifts $u,u'$ of any two elements of $L$ to the formal cyclic ring, the alternating product $u^{\rm t} A u'$ is divisible by the square of the cyclic norm polynomial. This argument uses only off-trivial rank one. Evaluating at zero gives divisibility by $p^{2B}$. On the nonzero constant block $A_*$ this makes the image of $p^{-B}Y$ in
$$
                   A_*^{-1}\mathbf Z_p^{2h}/\mathbf Z_p^{2h}
$$
isotropic for the perfect pairing induced by $A_*$. The kernel is reduction of the compact block intersected with $Y$, so this image has length $c_D$ by (4). Its length is at most $w$.

The [simultaneous cyclic construction](../notes/2026-12-12-simultaneous-optimal-cyclic-point-norms-and-a-permutation-of-all-divisible-directions.md) attains the minimum of $J_D$ and $c_D=\min(B,w)$ at the same time. For $\delta=0$ this is its full usual kernel length. For $\delta>0$ subtract its length $\max(B-w,0)$ on the divisible part from the total $B$. Substitution proves the first line of (2).

For any $k$, the matching filtration of the Pfaffian gives $\mathfrak f\subseteq I^{\delta+1}$, and $c_D\le 2w$. In $k$ variables,
$$
            \ell(I/I^{\delta+2})
                  =B\left(\binom{k+\delta+1}{k}-1\right)+O_{p,k}(1).
$$
Indeed truncate the augmentation variables in degrees one through $\delta+1$. The group relations $(1+X_i)^{p^B}-1$ and their multiples have coefficients divisible by $p^{B-\lfloor\log_p(\delta+1)\rfloor}$ when this exponent is positive. For each nonconstant monomial replace one factor by the corresponding relation. These columns are triangular with diagonal $p^B$. This proves the estimate by counting monomials and hence (3).

For $k=2$ the tridiagonal construction cited above gives $\ell(I^{\delta+1}/\mathfrak f)=O_p(1)$. Multiplication by the two augmentation generators gives a surjection from two copies of that quotient to $I^{\delta+2}/I\mathfrak f$. Hence (3) is attained up to bounded error. The coefficient is $2\binom{\delta+3}2-2-2(\delta+2)=\delta(\delta+3)$. This proves (2).

A positive original corank, necessarily even, therefore forces at least slope two in the cyclic minimum and slope ten in the bicyclic minimum. An independent upper bound beating either threshold at infinitely many different study primes would suffice for the original goal. These are lengths of the finite reduced groups even when the original group itself has positive corank.