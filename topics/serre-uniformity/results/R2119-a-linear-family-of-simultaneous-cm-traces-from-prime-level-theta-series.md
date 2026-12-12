# A linear family of maximal-order CM traces from the prime-level Gross theta map

Use $X_{\rm ns}^+(p)$, $Z_D$, $z_D$, the inertia orders $d\in\mathcal D_s$ for $s^v\Vert p-1$, and the weights $c_d$ of [the weighted inertia inequality](R2119-nearly-linear-simultaneous-cm-rank-and-a-weighted-inertia-inequality.md). Count normalized complex systems, with different coefficient embeddings counted separately. All discriminants here are **fundamental** $-D$, with $(-D/p)=-1$. The curves used for the final conclusions have level $p$ with the nonsplit normalizer marking. Their newforms have level $p^2$.

**Theorem (proved).** There is an absolute $c>0$ such that for all sufficiently large primes $p$ there exists a family $\mathcal A$ of at least $cp$ different such $D$ in
$$
                           cp\le D\le 3(p+1)/4 .
$$
Its columns $v_D$ of geometric supersingular reductions of maximal-order CM classes, counting multiplicity, are independent over $\mathbf Q$ even after restricting to differences of nonspecial coordinates. They have no special entries and satisfy $\|v_D\|_2\ll p^{1/4}$. For **every** nonempty subfamily $\mathcal B$ of size $r$ let $t_d$ be the rank of its $z_D$ after projection to a single inertia label of order $d$. Then
$$
  \sum_{s^v\Vert p-1}(\log s)\sum_{d\in\mathcal D_s}c_d(r-t_d)
      \le r\big(\tfrac14\log p+O(1)\big)+2\log(p-1).                 \tag{1}
$$
In particular some label supports $\gg p$ different systems $f$ with pairwise different $D$ in the family satisfying
$$
                         L'(f,1)L(f\otimes\chi_{-D},1)\ne0 .          \tag{2}
$$
The same holds for some label of the list for any prescribed prime power $s^v\Vert p-1$ with $s^v\ge p^{1/4+\delta}$, with the constant depending on $\delta>0$. For $s\ge p^{1/4+\delta}$ it holds for every label on that list.

After removing at most seven family members, **each** remaining $D$ can be assigned $\gg (\log p)^2/\log\log p$ systems satisfying (2), with no system used twice, and all their inertia orders $\gg\log p$. Thus the rational Hecke quotient and single bounded-coefficient CM generator in [the disjoint assignment theorem](R2119-a-disjoint-allocation-of-simple-central-zeros-and-a-common-cm-generated-quotient.md) can be taken with
$$
           \operatorname{rank} A(\mathbf Q)=\dim A
                      \gg p(\log p)^2/\log\log p .
$$

## 1. The theta series and the length of the coefficient test

Let $i$ run over the geometric supersingular invariants in characteristic $p$, let $R_i=\operatorname{End}(E_i)$ and put $w_i=|R_i^\times|/2$. Use the definite algebra ramified at $p,\infty$. Set
$$
 L_i=(\mathbf Z+2R_i)\cap\ker\operatorname{trd},\qquad
 \Theta_i=\sum_{v\in L_i}q^{\operatorname{nrd}(v)} .
$$
These are the ternary series in B. H. Gross, *Heights and the special values of L-series*, CMS Conference Proceedings **7** (1987), 115–187. We use two specific published inputs.

* The prime-level Gross lift on the definite module at maximal level, on the eigenline of $g\in S_2(\Gamma_0(p))$, is a combination of these series of weight $3/2$ on $\Gamma_0(4p)$ with the standard theta multiplier. It intertwines the Hecke operators $T_l$ with $T_{l^2}$ for $l\nmid 2p$, and is nonzero when $L(g,1)\ne0$. See Gross, loc. cit., and [N. Sirolli and G. Tornaría, *Effective construction of Hilbert modular forms of half-integral weight* (2021), p. 3](https://arxiv.org/pdf/2107.04483#page=3). Fixed diagonal weights or a factor $1/2$ in the definition of the map do not affect the span.
* The number of these prime-level normalized forms with $L(g,1)\ne0$ is $\gg p$. For the ordinary count, use E. Kowalski and P. Michel, [*Sur les zéros des fonctions L automorphes* (1997), Theorem 1.4, formula (4) and §6](https://arxiv.org/pdf/math/9707238#page=4). This gives at least a proportion $1/6-o(1)$ of all normalized newforms of weight two, trivial character and prime level $p$. In their normalization the central point is $1/2$. The genus formula gives $p/12+O(1)$ forms in total, as level one has no oldforms in weight two. The root number of each form with nonzero central value is **plus**, hence its Fricke eigenvalue is **minus**.

By multiplicity one at the primes off $2p$, the nonzero lifts are independent. Each is cuspidal. Hence the coefficient matrix of the $\Theta_i$ at
$$
                        1\le n\le B=\lfloor 3(p+1)/4\rfloor
$$
has rank $\gg p$. Indeed if any combination of the lifted cusp forms had all these coefficients zero, its fourth power would have weight six on $\Gamma_0(4p)$ with trivial character and vanish to order greater than $3(p+1)$ at infinity, which is impossible for a nonzero form by the valence bound. Here $[\mathrm{SL}_2(\mathbf Z):\Gamma_0(4p)]=6(p+1)$. The coefficient matrix is integral, so its ranks over $\mathbf C$ and $\mathbf Q$ agree.

## 2. Optimal embeddings and removal of the square factors

Every nonzero column has $n\equiv0,3\bmod4$ and $-n=-Dm^2$ for a unique fundamental $-D$. Since $B<p$, the quadratic field embeds locally at $p$ only if $p$ is inert. Put $v_{D,a}(i)$ equal to the number of CM elliptic invariants of order $\mathcal O_{D,a}=\mathbf Z+a\mathcal O_{\mathbf Q(\sqrt{-D})}$ reducing to $i$, using one fixed embedding into $\overline{\mathbf Q}_p$, and put $w_{D,a}=|\mathcal O_{D,a}^\times|/2$. In particular $v_{D,1}=v_D$. We have
$$
            [q^{Dm^2}]\Theta_i
                        =\sum_{a\mid m}\frac{2w_i}{w_{D,a}}v_{D,a}(i).        \tag{3}
$$
In fact $v$ of norm $n$ in $L_i$ is equivalent to an embedding of the order of discriminant $-n$ into $R_i$, by mapping $\sqrt{-n}$ to $v$. Its integral generator maps to $(b+v)/2$ with $b=0$ or 1 according as $n$ is even or odd. Intersecting the resulting field with $R_i$ gives the unique optimal enlargement to some $\mathcal O_{D,a}$ with $a\mid m$.

Here is the multiplicity justification for (3). A CM lift with fixed special curve $E_i$ gives an optimal embedding. An extra overorder on reduction would enlarge the order at a prime other than $p$. Divisibility of an endomorphism by such a prime is detected on its torsion, which is finite étale and unchanged on specialization. The enlargement would therefore already exist on the lift. Conversely an optimal embedding gives a unique marked lift on which its pure generator lifts. Indeed the endomorphism of norm $Da^2$ acts on deformations by quotient by its prime-to-$p$ kernel and the specified special identification. Its tangent action is $-1$ since the two eigenvalues on de Rham cohomology are opposite and nonzero. Thus there is a unique fixed lift by Hensel, as in §1 of [the individual CM trace estimate](R2119-many-disjoint-simple-central-zeros-at-each-individual-inertia-label.md). The parity condition on the generator lifts by finite étaleness at two, and optimality precludes any larger endomorphism ring. All these lifts are CM and have algebraic invariant. For a given geometric CM class there are two choices of the isomorphism of its endomorphism order with the specified order and $2w_i$ identifications of its special fibre. The $2w_{D,a}$ lift automorphisms act freely on those identifications. The fixed-lift uniqueness identifies no further choices, giving (3).

Fix an absolute lower bound $\rho p$ for the matrix rank in §1. The number of tested positive integers whose square factor $m$ is larger than $M$ is at most $B\sum_{m>M}m^{-2}\le B/M$. Choose $M$ sufficiently large in terms of $\rho$. Among the rest, $D<\eta p$ costs at most $M\eta p$ columns. Choose $\eta>0$ sufficiently small. There remains rank $\gg p$ with $m\le M$, $D\ge\eta p$, and all $w_{D,a}=1$ for large $p$.

Partition these columns by the fixed value $m$ and the tuple $(\chi_{-D}(l))_{l\mid m}$. Some part has rank $\gg p$ because there are only a bounded number of parts. In this part the columns in (3) are the images of the **maximal-order** columns $v_D$ under a single linear operator independent of $D$. We give the details so that passing from arbitrary theta indices to fundamental discriminants does not require a squarefree Sturm bound.

On point columns let $T_l$ count the $l+1$ cyclic isogenies with multiplicity, for $l\ne p$. Write $\chi=\chi_{-D}(l)$. The conductor recurrences are
$$
 T_l v_{D,a}=v_{D,al}+
 \begin{cases}
 (1+\chi)v_{D,a},& l\nmid a,\\
 (l-\chi)v_{D,a/l},& l\Vert a,\\
 l v_{D,a/l},& l^2\mid a .
 \end{cases}                                                           \tag{4}
$$
Indeed in the quadratic lattice at $l$ the maximal order has $1+\chi$ invariant lines, the horizontal kernels. Each horizontal ideal permutes the classes. From positive conductor exponent there is one ascending subgroup, with the other $l$ descending. This follows directly from the local order basis $(1,l^e\omega)$, where $1,\omega$ is a maximal-order basis. For $e>0$ the action modulo $l$ of $l^e\omega$ is nonzero nilpotent, with its invariant line giving the overorder of exponent $e-1$. Each other neighbour has exponent $e+1$, since the multiplier order changes by at most one and does not contain the original order. Duality therefore counts each class at the next conductor once from the descending kernels, and the number above a given parent is $l-\chi$ at exponent zero and $l$ thereafter. Only scalar automorphisms occur in characteristic zero for the retained fields. Reduction preserves the kernel list and the quotients, proving (4) also on the geometric point module, including at $l=2$.

Consequently every $v_{D,a}$ with $a\mid m$ is a fixed Hecke polynomial applied to $v_D$. Summing and applying the fixed row diagonal $2w_i$ proves the assertion about (3). Since $m$ is fixed, different columns in the part correspond to different $D$. Thus the $v_D$ themselves have rank $\gg p$.

## 3. Simultaneous assignment at prime level

In fact the family may be chosen so that each $D$ has **also** a distinct normalized newform $g$ of level $p$, trivial character and Fricke sign minus, with
$$
                            L(g,1)L(g\otimes\chi_{-D},1)\ne0 .                \tag{5}
$$
Here these $g$ are additional to the forms in (2).

To see that the row normalizations cause no loss, on functions $\varphi$ on the supersingular points use
$$
                   \mathcal T(\varphi)=\sum_i\varphi(i)\Theta_i/(2w_i).
$$
This is the Gross map up to the common normalization, using functions rather than point columns. We recall directly the Hecke compatibility that fixes the weights. If $A_l$ is the point matrix in (4), then $A_l^t$ acts on functions. Duality of isogenies gives $w_j A_l(j,i)=w_i A_l(i,j)$. For odd $l\ne p$ one has
$$
       \sum_j A_l(j,i)\Theta_j=\Theta_i\mid T_{l^2}.
$$
Indeed at norm $n$ count an $l$-neighbour lattice and its pure element of norm $n$, transporting to the source algebra. On multiplication by $l$ this is a pure element $w$ of norm $l^2 n$ in $L_i$. Locally at $l$ a neighbour lattice $M$ of index $l$ in the source lattice must satisfy $wM\subset lM$. All other local conditions, including the parity at two, are unchanged. If $w$ is primitive at $l$, its nonzero nilpotent reduction forces the unique line which is its kernel. This line works since in an adapted basis the diagonal entries are divisible by $l$, the upper right is a unit and the lower left is divisible by $l^2$ from the determinant. If $w=lx$, the number of lines stable under $x$ is $1+(-n/l)$ for nonscalar reduction and $l+1$ for scalar reduction, the latter being precisely $l\mid x$ by trace zero. Here $(-n/l)$ is the Legendre symbol. The count is therefore
$$
 [q^{l^2 n}]\Theta_i+(-n/l)[q^n]\Theta_i+l[q^{n/l^2}]\Theta_i ,
$$
with the usual zero convention, also giving the correct constant term. The weight relation now gives $\mathcal T(A_l^t\varphi)=\mathcal T(\varphi)\mid T_{l^2}$.

In particular even knowing only that the nonzero lifts of §1 lie in the theta span, one may take them to be $\mathcal T(\varphi_g)$ for the Brandt eigenfunctions of $g$, up to nonzero scalars. Indeed the functions decompose into the constant and the prime-level eigensystems by Jacquet–Langlands and multiplicity one. The away-from-$2p$ eigenvalues separate them. These functions are also eigenfunctions of $A_2^t$. Use exactly these $\gg p$ nonzero lifts as the rows before truncation in §1. They have full row rank after truncation, and the column deletions and partition in §2 retain rank $\gg p$ on these rows. In the retained part (3)–(4) give
$$
          [q^{Dm^2}]\mathcal T(\varphi_g)=b_g\,\varphi_g^t v_D
$$
for scalars $b_g$ independent of $D$. Thus the matrix $(\varphi_g^t v_D)_{g,D}$ has rank $\gg p$.

The entry $\varphi_g^t v_D$ is the trivial-character toric sum of the definite newvector on the maximal order CM classes. This identification follows by reducing the action of prime-to-$p$ ideals on a single CM class, as in [the marked definite period application](R2119-an-extra-weight-half-prime-in-the-actual-imaginary-character.md). More explicitly the kernels are finite étale and reduce to the kernels of the same ideals in the special CM embedding, giving the definite class orbit with multiplicity. The local torus at $p$ is unramified quadratic and $p$ itself is a rational uniformizer, so no additional valuation coset occurs. Thus a nonzero entry gives (5) by the trivial-class-character case of Gross's special-value formula, or by Waldspurger's period formula. Equivalently (3) identifies this entry with the fundamental coefficient of the Gross lift.

## 4. Size, special coordinates, and the nonsplit normalizer

Discard fields meeting the supersingular elliptic invariants. By the collision argument in §1 of the individual CM trace estimate this requires $eD-t^2=pz$ with $e=3$ or $4$, $t\in\mathbf Z$, $|t|\ll\sqrt p$ and $1\le z\ll1$. This costs only $O(\sqrt p)$ columns. Distinct classes of a retained field reducing to the same invariant require
$$
                |t|<D,\qquad t\equiv\pm D\pmod p .
$$
Since $D<p$, there are $O(1)$ possibilities. For each, the bound (8) of that estimate at $a=b=1$ gives $p^{o(1)}$ ordered pairs. Thus
$$
                       \|v_D\|_2^2=h_D+O(p^{o(1)}).
$$
We may also discard the fields with $h_D>K\sqrt p$ for a sufficiently large absolute $K$. Indeed $\sum_{D\le p}h_D\ll p^{3/2}$, summing over negative fundamental discriminants. Count reduced forms $[a,b,c]$ with $a\ll\sqrt p$, $|b|\le a$ and $c\le(p+b^2)/(4a)$, giving $O(p)$ possibilities at each $a$. Choosing $K$ large leaves rank $\gg p$ in the prime-level evaluation matrix. Select that many independent columns there. They are independent as point columns, have zero special entries and norm $\ll p^{1/4}$. A determinant term matches them with distinct $g$ as in (5). Passing to differences of nonspecial coordinates costs at most one dimension, so remove at most one more column.

For every subfamily of the resulting family the integer determinant of a nonzero minor with a column of ones adjoined on nonspecial rows satisfies
$$
                      \log|\Delta|\le r(\tfrac14\log p+O(1))
$$
by Hadamard. This is exactly the input of §§4–5 of the weighted inertia inequality. Indeed restricting to degree-zero combinations and then quotienting the cyclic rational torsion costs at most $2v$ in specialization length at $s^v\Vert p-1$. The component relation vanishes on differences of nonspecial coordinates. The tame trace operator on the span of the projected combinations bounds the resulting length above by $\sum_{d\in\mathcal D_s}c_dt_d$. Thus
$$
           vr-v_s(\Delta)-2v\le\sum_{d\in\mathcal D_s}c_dt_d .
$$
Multiplication by $\log s$ and summation give (1). The upper bound on the norm and avoidance of special coordinates are the only geometric restrictions needed here. In particular even fundamental discriminants are allowed.

A nonzero projected coordinate of $z_D$ gives (2) by the Gross–Zagier argument of the individual CM trace estimate. Since $\sum_{d\in\mathcal D_s}c_d=v$, the weighted average rank on the full family is at least $(3/4-o(1))r$. Restricting the deficit to a single prime power or to a single large prime gives the two further assertions by the same determinant estimate. Finally, for each subfamily of size $r\ge8$, (1) leaves $\gg r\log p$ weighted rank on orders $d>c_0\log p$ for a small absolute $c_0$, by Chebyshev's estimate exactly as in the disjoint assignment theorem. Multiplication by the number $\varphi(d)/2$ of labels per such order gives $\gg r(\log p)^2/\log\log p$ neighbours in the system graph. Hall's argument there discards at most seven members and proves the simultaneous assignment. Its Hecke-generator proof applies unchanged with this linear family.
