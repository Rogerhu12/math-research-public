# The entire upper ramification filtration above every noncyclic second projective level

Use the local notation and hypotheses of [the second jump calculation](R2119-the-exact-transverse-ramification-jump-at-the-first-noncyclic-second-level.md). Suppose the second projective level is noncyclic. Thus $n=p+1$, $K=K_0(p^{1/n})$ with $K_0$ sufficiently large unramified, and
$$
    L_i=K(\mathbf P E[p^i]),\qquad L_1=K,\qquad
    j\in\{n/3-1,\ n/2-1,\ 2n/3-1\}
$$
is the plane jump of $L_2/K$. Take any finite height, enlarging $K_0$ to work with inertia throughout. The groups $\operatorname{Gal}(L_i/K)$ are the full first principal projective groups modulo $p^i$. Indeed the first principal layer is full and successive $p$-th powers realize all the higher matrix layers.

**Theorem.** The upper jumps on the layer $L_i/L_{i-1}$ expressed in the upper numbering over $K$ are
$$
             u_i=(i-2)n+j\quad\text{on the plane},\qquad
             v_i=(i-1)n\quad\text{on the axis}\qquad(i\ge2).           \tag{1}
$$
In particular the last lower jump of $L_i/K$ is
$$
           B_i=(j+(n-j)p^2)\sum_{k=0}^{i-2}p^{3k}.                      \tag{2}
$$
The two auxiliary degree-$p$ subfields used below have different breaks. This distinguishes the two transverse candidates even when the original plane jump is smaller than half the axial jump.

## 1. The last jump from a single chain

For a fixed chain let $F_h$ be the field over $K$ of its leaf at distance $h$. The extension $F_h/F_{h-1}$ is cyclic of degree $p$ with break
$$
                         b_h=n\frac{p^{h-1}-1}{p-1}\qquad(h\ge2).
$$
In fact the reverse line is known and the stabilizer acts by translations on the transverse lines since it is a $p$-group. Transitivity follows from the full congruence image, or from the target Hasse order $1/(np^{h-1})$ as in §2 of [the two-block calculation](R2119-two-full-cyclic-blocks-of-actual-points-at-every-depth-of-the-exceptional-prime.md). To check the break, use the formal parameters in the good models over the chain. At the predecessor the Hasse order is $1/(np^{h-2})$. The transverse and reverse point orders in the normalization of $F_h$ are respectively
$$
                      \frac1{p-1},\qquad
                      \frac{np^{h-1}-p}{p-1}.
$$
These are the two slopes in absolute value of the transverse Newton polygon used in §1 of [the first derivative calculation](R2119-actual-cyclic-derivatives-with-maximal-additive-conductor-at-every-auxiliary-depth.md). The product of the nonzero transverse parameters of the chosen line is a uniformizer. A nonidentity translation adds a nonzero reverse point to a generator. Every nonzero multiple changes by the same leading relative term, since in the addition law the derivative at the origin is one and multiplication by a unit acts by its scalar to first order. The product changes by that relative term times $p-1$, so its relative order of change is the difference of the two orders, namely $b_h$.

Starting with $b_1=0$, the last upper change in the action on a leaf occurs at $\varphi_{F_{h-1}/K}(b_h)=(h-1)n$. Here one composes the cyclic Herbrand functions along the chain, by restriction of the absolute upper filtration one step at a time. Indeed $b_h-b_{h-1}=np^{h-2}$ and the slope of the preceding composite beyond $b_{h-1}$ is $p^{2-h}$. Before the last change the earlier vertices are already fixed. All leaf stabilizers at distance $i$ intersect trivially projectively, since a matrix fixing all primitive lines over $\mathbf Z/p^i$ is scalar. This proves that the last upper jump over $K$ is $(i-1)n$.

## 2. The axial subfield at level three

Write the first congruence layer as $\mathbf F_p J\oplus P$ with $J$ a trace-zero nonsplit Cartan generator and $P$ the semilinear plane of maps $z\mapsto b z^p$ on $\mathbf F_{p^2}$. The second congruence layer carries the same decomposition. The commutator from the first layer to the second is the Lie bracket. In particular
$$
                     [P,P]\subset\mathbf F_p J,\qquad
                     [J,V]=2JV\qquad(V\in P).
$$
Let $F_0=L_2^P$, cyclic of degree $p$ over $K$ and jump $n$. Take $\operatorname{Gal}(L_3/F_0)$ modulo the axis of its last layer. This quotient is $(\mathbf Z/p^2)^2$. Indeed the brackets disappear and $p$-th powers identify the first plane with the last.

Let $\chi$ be any character of exact order $p^2$ on this quotient and $\ell$ its jump over $F_0$. The character $p\chi$ has jump $j$ by Herbrand since $j<n$. For a generator $\sigma$ of $\operatorname{Gal}(F_0/K)$, $(\sigma-1)\chi$ is another nonzero character of order $p$ with jump $j$. Indeed we may lift the generator along the axis, and the bracket with $J$ acts invertibly from the first plane to the last.

We use local reciprocity with unit groups $U^d=1+\mathfrak m^d$ over $F_0$. Since $e(F_0)=pn$,
$$
                          pj\le\ell\le\left\lfloor\frac{p^2 n}{p-1}\right\rfloor .
                                                                            \tag{3}
$$
For the lower bound some unit of depth $j$ has nonzero value under $p\chi$, and its $p$-th power has depth at least $pj$. At depths strictly larger than the upper bound, the logarithm gives $p$-th roots of depth strictly greater than $pn/(p-1)>j$, proving the upper bound. The bounds are valid over any base of absolute index $pn$ for an order-$p^2$ character whose multiple by $p$ has jump $j$.

If $p\nmid(\ell-n)$, the map $\sigma-1$ from the unit grade $\ell-n$ to grade $\ell$ is onto. In a uniformizer its leading coefficient is multiplication by $\ell-n$ times the nonzero leading coefficient of the relative change of uniformizer at break $n$. Equivariance of reciprocity now gives $(\sigma-1)\chi$ jump at least $\ell-n>j$, a contradiction for large $p$. Thus $\ell=n+pb$ with $j-1\le b\le n$ by (3).

The tame weights on the last plane are $\pm j$ modulo $n$ by §1 of [the multiplicative calculation](R2119-the-multiplicative-first-differences-in-the-noncyclic-bad-second-field.md). The tame character on a uniformizer of $F_0$ raised to $p$ is the weight-one character of $K$, as $F_0/K$ has index $p$ and trivial residue action. Since $p\equiv-1\bmod n$, this changes a pair of opposite weights only by swapping signs. The unit grade detecting $\chi$ therefore forces $\ell\equiv\pm j\bmod n$. More explicitly the quotient of the character filtration at its highest break is the dual of the last plane, by tame irreducibility and the lower bound in (3) for every primitive character. Reciprocity injects that quotient into the dual of the unit grade. Hence $b$ is $j$ or $n-j$. Returning to upper numbering over $K$, the plane disappears at
$$
                             u_3=n+b.
$$
For $j=2n/3-1$ the smaller candidate $n-j<j-1$ is already impossible.

## 3. The transverse subfield for the other two cases

Let $j\le n/2-1$. Choose $0\ne V\in P$ and let $F_1$ be the degree-$p$ subfield of $L_2$ fixed by $\mathbf F_p J+\mathbf F_p V$. Its jump over $K$ is $j$. In $\operatorname{Gal}(L_3/F_1)$ kill the last-layer line generated by $[J,V]$. Again this gives $(\mathbf Z/p^2)^2$. Indeed $2JV$ is independent of $V$, since $V$ is invertible and $J$ is nonscalar. The brackets have been killed, and the $p$-th powers of the two generators are independent modulo the killed line.

Choose a character $\chi_1$ of this quotient nonzero on the last copy of $V$ and zero on the last axis. Then $p\chi_1$ sees $V$ and kills $J$ in the first layer, so its jump over $F_1$ is $j$. This follows also by intersecting the lower filtration of $L_2/K$ with the subgroup, since only the axis survives after $j$. Inequality (3) thus applies to $\chi_1$ as $e(F_1)=pn$.

Above $n$ the absolute upper groups in $L_3/K$ lie in the last layer and are tame-stable. They contain the full plane whenever they project nontrivially to it. Thus $\chi_1$ sees precisely the transverse jump there and its break over $F_1$ is $j+p(u_3-j)$. If $u_3=2n-j$, this would be
$$
                        j+2p(n-j)\ge j+p(n+2)>\frac{p^2 n}{p-1},
$$
contrary to (3). This proves $u_3=n+j$ in the two remaining cases. The last group after the plane drops must be the last axis up to $2n$ by §1.

## 4. Propagation

For $i\ge4$ the group of $L_i/L_{i-2}$ is abelian of type $(\mathbf Z/p^2)^3$ by the congruence multiplication rule $2(i-2)\ge i$. Multiplication by $p$ on its characters identifies last-layer restrictions with the corresponding characters of $L_{i-1}/L_{i-2}$. Assuming (1) through $i-1$, the smallest jump of the latter in the numbering over $L_{i-2}$ is
$$
        \psi_{L_{i-2}/K}((i-3)n+j)=B_{i-2}+j p^{3(i-3)}
                          > \frac{e(L_{i-2})}{p-1},
$$
since $e(L_{i-2})=n p^{3(i-3)}$. If $p\chi$ has jump $u$ there, then $\chi$ has jump exactly $u+e(L_{i-2})$. Indeed the $p$-th power carries the unit groups at $u,u+1$ onto those at $u+e,u+e+1$ by the logarithm. The layer identification is equivariant for tame conjugation, so the plane and axis may be tested separately. Both preceding jumps are beyond the last break of $L_{i-2}/K$ in the corresponding numbering. Herbrand converts the increment $e(L_{i-2})$ to $n$ over $K$. This proves (1) at all heights. Summing the upper intervals with their indices gives (2).
