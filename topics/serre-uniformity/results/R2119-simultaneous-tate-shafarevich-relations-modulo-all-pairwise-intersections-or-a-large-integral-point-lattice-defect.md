# Simultaneous Tate–Shafarevich relations modulo all pairwise intersections or a large integral point lattice defect

Use the joint setup of §5 of [the intersection theorem](R2119-the-exact-common-field-of-two-omitted-directions-and-a-joint-mordell-weil-lattice-obstruction.md). Thus the second local level is noncyclic, $m=b+r$, $1\le r\le b$, $A=P_b/P_m\simeq\mathfrak{sl}_2(\mathbf Z/p^r)$, $H\subset A$ is a plane reducing to the transverse plane, and $\mathcal U$ consists of lines in $H$ pairwise distinct modulo $p^s$ for $1\le s\le r$. Take an admissible receiver of infinite-order projective Frobenius with $b\ge e+1$ and $b\ge2$. Put
$$
                   N=|\mathcal U|-1\ge1,\qquad
                   a=\lfloor(r-s+1)/2\rfloor>0.
$$
Write $E_U=K_m^U$ and $E_{UV}=E_U\cap E_V$. Denote the localized $p$-primary Tate–Shafarevich groups by $\mathcal A(F)$. Consider the complex
$$
           \bigoplus_{\{U,V\}}\mathcal A(E_{UV})
            \xrightarrow{\partial}
           \bigoplus_U\mathcal A(E_U)
            \xrightarrow{\Sigma}
                              \mathcal A(K_m),
$$
where $\partial$ gives opposite restrictions in the two components for an arbitrary orientation of each pair and $\Sigma$ sums restrictions. Use a generator $z$ of $\mathscr L[p^{m-2}]$. Its restriction to each $E_U$ is Selmer by [the omitted-direction theorem](R2119-full-rational-selmer-height-after-removing-a-transverse-direction-throughout-the-noncyclic-upper-half.md). Write $\alpha_U$ for its image in $\mathcal A(E_U)$. Take the finite subgroup
$$
                 R_0=\left\{\big[(c_U\alpha_U)_U\big]:
                          c_U\in\mathbf Z_p,\quad\sum_U c_U=0\right\}
                          \subset \ker\Sigma/\operatorname{im}\partial.
$$
Write $Q=Q(\mathcal U)$ for the saturation quotient of the sum of the fixed Mordell–Weil lattices as in the intersection theorem.

**Theorem.** Without any hypothesis on the individual $\alpha_U$ or finiteness of the full Tate–Shafarevich groups, we have
$$
                |R_0|\,|Q|\ge p^{aN},\qquad
                R_0\oplus Q\ \text{contains}\
                               (\mathbf Z/p^{\lceil a/2\rceil})^N .         \tag{1}
$$
In fact, if the $N$ elementary exponents of $R_0$ with zeros appended are $t_1,\ldots,t_N$, then $Q$ contains
$$
                            \bigoplus_{i=1}^N
                                \mathbf Z/p^{\max(0,a-t_i)}.               \tag{2}
$$
The point lattice defect is measured after allowing **all** integral fixed vectors for each line. The Tate–Shafarevich defect is measured after allowing every class from each pairwise intersection.

There is a separate rank cost for relations. If a tuple $(c_U)$ of sum zero gives zero in $R_0$ and some $U$ has nonsplit semisimple reduction and $d=v_p(c_U)<a$, then, for $l=r-2d-1$,
$$
                   \dim V(m)\ \ge\
                     p^{2(l-1)}\varphi(p^{b+l-1})
                       =(1-1/p)p^{b+3l-3}.                               \tag{3}
$$
For example at $m=2b$ take $s=\lfloor b/2\rfloor$ and $(p+1)p^{s-1}/2$ nonsplit lines distinct modulo $p^s$. Along any sequence with $\dim V(2b)\ll p^{(4-\varepsilon)b}$ for fixed $\varepsilon>0$, the subgroup $R_0$ contains $N$ independent cyclic groups of order at least
$$
                           p^{\,\min(1/4,\varepsilon/6)b-O(1)}.             \tag{4}
$$
These are simultaneous relations over the full level which cannot be obtained by assembling relations from pairwise intersections.

## 1. Lifts of a relation

Let $F\subset\mathbf Z_p^{\mathcal U}$ be the free rank-$N$ sum-zero lattice and let $F_0$ be the kernel of its map onto $R_0$. Fix $c\in F_0$. By definition there exist classes $\gamma_{UV}\in\mathcal A(E_{UV})$ with $\gamma_{VU}=-\gamma_{UV}$ and
$$
                   c_U\alpha_U=\sum_{V\ne U}
                                 \operatorname{res}_{E_U/E_{UV}}\gamma_{UV}.
                                                                            \tag{5}
$$
Lift each to a localized $p^\infty$ Selmer class $\widetilde\gamma_{UV}$ over the intersection by the Kummer exact sequence, still choosing opposite lifts. Thus the classes
$$
                    x_U=c_U z|_{E_U}
                                 -\sum_{V\ne U}\widetilde\gamma_{UV}|_{E_U}
$$
belong to the point terms over the individual fields. Choose rationalized Mordell–Weil vectors over those fields representing them and write $v_U\in V(m)^U$ for their images. The restrictions of $x_U$ to $K_m$ sum to zero by antisymmetry. In particular $\sum_U v_U$ is in the free localized lattice $\Lambda$ and represents a class in $Q$.

We will use local descent for individual $v_U$. Write
$$
                     H_k=p^k H,\qquad L_k=K_m^{H_k}
                                     \qquad(s-1\le k\le r-1).
$$
Every pairwise intersection $E_{UV}$ lies in $L_k$. Indeed the matrix of two primitive generators of $U,V$ in $H$ has determinant valuation at most $s-1$ by distinctness modulo $p^s$. Its adjugate shows $H_{s-1}\subset U+V$.

Suppose the restriction of $x_U$ to $K_m$ is represented by **any** vector fixed by $H_k$. Then
$$
                                 v_p(c_U)\ge\lfloor(r-k)/2\rfloor .         \tag{6}
$$
In fact the expression defining $x_U$ can be evaluated over $L_k$ because all terms come from fields in $L_k$, even when $E_U$ itself is larger. The fixed vector descends to rationalized points over $L_k$ by averaging. At a completion above $p$ the difference of the two classes before restriction to $K_m$ is an inflation from $H^1(H_k,C)$ by the torsion bound, with $C$ the rational order-$p$ line. Modulo local Kummer classes its image equals that of the rational $c_U z$, since the $\widetilde\gamma_{UV}$ are Selmer. It is therefore fixed under the tame rotation normalizing $H_k$ in §5 of the intersection theorem, whose proof applies with $k+1$ in place of $s$. This rotation has no trivial quotient on $H^1(H_k,C)$, so the difference is Kummer. The rational local exponent over $L_k$ is
$$
                          (b+k)-2+\lceil(r-k)/2\rceil
                                  =m-2-\lfloor(r-k)/2\rfloor
$$
by (1) of that theorem applied from level $b+k$. This proves (6).

## 2. From relations to the integral defect

Choose the lifts above for a basis of $F_0$ and extend them $\mathbf Z_p$-linearly on $F_0$. This gives a homomorphism
$$
                          \theta:F_0\longrightarrow Q,\qquad
                               c\longmapsto\big[\sum_U v_U\big].
$$
It may depend on the choices, but every such map satisfies
$$
                                    \ker\theta\subset p^a F.              \tag{7}
$$
Indeed if $\sum v_U=\sum\lambda_U$ with $\lambda_U\in\Lambda^U$, decompose $\sum(v_U-\lambda_U)=0$ into characters of $H$. A character of order at least $p^s$ can be trivial on at most one $U$: its power of order $p^s$ has one primitive kernel line modulo $p^s$. Thus every $v_U-\lambda_U$ is fixed by $H_{s-1}$ and still represents the restriction of $x_U$. Apply (6) to each.

Diagonalize $F_0\subset F$, obtaining the $N$ exponents $t_i$ in the statement. By (7) the image of $\theta$ surjects onto $F_0/(F_0\cap p^a F)$, with the elementary divisors on the right of (2). A finite abelian group contains a subgroup isomorphic to any of its quotients by duality. This proves (2). Pairing each $t_i$ with the corresponding $\max(0,a-t_i)$ gives both parts of (1). The argument uses only the finite subgroup $R_0$ and the finite lattice quotient $Q$.

## 3. High character order forced by a single coefficient

If $v_p(c_U)=d<a$ then $l=r-2d-1\ge s$. Apply (6) with $k=l-1$. The vector $v_U$ cannot be fixed by $H_{l-1}$ since the lower bound there is $d+1$. Hence an $A$-character in its span has restriction to $H$ of order at least $p^l$, and is trivial on $U$. Its primitive parameter for the trace pairing is orthogonal modulo $p$ to the generator of $U$. If that generator is nonsplit semisimple, the parameter has unit determinant by the nilpotent exclusion of §4 of the omitted-direction theorem. The same centralizer and cyclotomic argument there gives (3).

For the final example the residual transverse plane consists of semilinear maps $z\mapsto c z^p$ in the nonsplit quadratic model, squaring to $\operatorname{Norm}(c)$. Exactly half its projective lines have nonsquare norm by surjectivity of the norm and the square factor on scalar rescaling. Each has $p^{s-1}$ lifts to lines in $H$ modulo $p^s$. Under the rank hypothesis, (3) forces $d\ge\varepsilon b/6-O(1)$ whenever $d<a$. Thus $F_0$ lies in the corresponding power of $p$ times $F$, with the exponent truncated at $a=b/4+O(1)$. The $N$ elementary divisors of $F/F_0$ prove (4).
