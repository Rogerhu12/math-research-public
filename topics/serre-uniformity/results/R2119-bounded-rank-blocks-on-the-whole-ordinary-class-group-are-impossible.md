# Bounded-rank blocks on the whole ordinary class group are impossible

**Theorem (proved).** Let $K$ vary over imaginary quadratic fields of absolute discriminant $D\to\infty$ and let $G=\operatorname{Cl}(K)$ have order $h=D^{1/2+o(1)}$. Take any subset $S\subset G$ and for each $x\in S$ an integral ideal $I_x$ representing $x$ with $NI_x\le D^C$ for a fixed $C$. Choose a multiplicative function $\lambda$ on the group of fractional ideals such that
$$
                     \lambda((z))\in\{z,-z\}\qquad(z\in K^\times)
$$
in a fixed complex embedding. For $D>4$ such a choice exists: extend the well-defined homomorphism $(z)\mapsto z^2$ on principal ideals to all ideals by divisibility of $\mathbf C^\times$, then take square roots on the free prime-ideal generators and extend multiplicatively. Put $f(x)=\lambda(I_x)$.

There is no sequence of graphs $E\subset G\times G$ with $|E|\ge h^2 D^{-o(1)}$, $gy\in S$ on $E$, and a fixed finite rank bound $n$ such that on every edge
$$
                   f(gy)=R_g L_y,\quad
                   R_g\in\mathbf C^{1\times n},\
                   L_y\in\mathbf C^{n\times1}.                     \tag{1}
$$
Values off the edge set are unrestricted. The result does not assume a power saving on $h$-group torsion of any specified order.

## 1. An invertible matrix on a dense set of products

Here and below a pattern on a fixed number of variables is called dense if its proportion is $D^{-o(1)}$. Pass to subsequences on which the logarithmic exponents of the finitely many pattern densities used in this step have limits, allowing $-\infty$. Let $N$ be the largest size of a dense set of ordered complete $N$ by $N$ rectangles of edges with invertible matrix of values. It lies between $1$ and $n$. Larger sizes have power-small density or are impossible.

We recall the elementary pivot argument, also valid for different row and column sets. Duplicate each of the $2N$ variables once, requiring every transversal choice of one copy at each position to be a good rectangle. The resulting pattern is dense: at each duplication condition on all other variables and square the conditional density, using Cauchy's inequality. Take the first copies as pivots. Discard patterns where adding any one of the second rows and second columns to this pivot gives an invertible $(N+1)$-square. Such patterns have power-small density by the choice of $N$ and a finite union bound. Some fixed pivot therefore leaves a dense set of invertible second rectangles. Use the subgraph of edges meeting all required pivot edges and having zero bordered determinant. On this subgraph the values have a factorization in dimension $N$ by the Schur complement, using the row of pivot column values and the inverse pivot times the column of pivot row values.

Write the second tuples as $(g g_i)_i,(y y_j)_j$. Averaging independent uniform $g,y$ and the shapes $(g_i),(y_j)$, fix shapes so that on a dense set $E_1$ of $(g,y)$ the whole rectangle is in the subgraph and invertible. Thus
$$
           M_{gy}=(f(g_i y_j gy))_{ij}=A_g B_y
                                   \qquad ((g,y)\in E_1),           \tag{2}
$$
where both matrices on the right are invertible on participating vertices, by stacking the rank-$N$ factors. The left side depends only on the product.

## 2. Commuting shifts on boxes

Set $k=N^2+2$. For variables $(g,w,y_1,\ldots,y_k)$ require $(g,w)$ and all $(g,y_i)$ in $E_1$. This condition has dense indicator $F$ by Jensen on the row degrees. In coordinate $i$ let a shift $d_i\in G$ act by
$$
                     g\mapsto gd_i,\qquad y_i\mapsto y_i/d_i .
$$
These actions commute. The average of the product of $F$ over all $2^k$ corners is at least $(\mathbf EF)^{2^k}$. Indeed for any one action and indicator $H$, the average of $H(x)H(d x)$ over uniform $x,d$ is the mean square of the orbit averages, at least $(\mathbf EH)^2$. Apply this to the product on earlier corners and use Jensen over the earlier shifts. Fix $g,w$ such that at least $h^k D^{-o(1)}$ tuples of shifts admit witnesses $y_i$ for the full box.

For any two distinct positions with shifts $d,e$, the corner equations at $y_i$ and $y_i/d$ give
$$
         A_g^{-1}A_{gd}=B_{y_i}B_{y_i/d}^{-1}
                       =A_{ge}^{-1}A_{gde}
$$
using the position of $d$. The other position gives the swapped identity. Conjugate by $B_w$ and put $t=gw$. Then for each of these tuples the defined matrices
$$
            T_d=M_t^{-1}M_{td},\qquad T_d T_e=T_e T_d=T_{de}         \tag{3}
$$
obey the displayed law for every pair of positions, since all corresponding corners at $w$ occur.

## 3. Keeping the ideal class on one eigenline

Choose integral representatives $U_x$ of every class $x$, of norm $O(\sqrt D)$ by Minkowski, and likewise $B'_i,C'_j$ for $g_i,y_j$. Whenever used in (3) we have
$$
            M_x=\lambda(U_x)\operatorname{diag}(\lambda(B'_i))
                           N_x\operatorname{diag}(\lambda(C'_j))
$$
where entries of $N_x$ are in $K$. They are signed generators of $I_{g_i y_j x}/(B'_i C'_j U_x)$. Their absolute multiplicative Weil heights are $D^{O_C(1)}$: the denominator ideals have polynomial norm and the complex absolute value is the square root of the corresponding ideal norm ratio. It follows that $W_d=N_t^{-1}N_{td}$ has entries of polynomial height with constants depending on the fixed dimensions. Each $T_d$ is the same diagonal conjugation of $\lambda(U_{td})W_d/\lambda(U_t)$. Thus the $W_d$ in each tuple commute and
$$
       W_d W_e=\kappa_{d,e}W_{de},\qquad
       (\kappa_{d,e})=U_{tde}U_t/(U_{td}U_{te}) .                   \tag{4}
$$
Indeed the ideal on the right is principal so its $\lambda$-value is a generator.

In every tuple select positions giving a basis of the $K$-span of its $W$ matrices. After fixing the positions and then the shifts in these positions by pigeonhole, some family still has at least $h^{k-l}D^{-o(1)}$ tuples, where $l\le N^2$ positions were fixed. All remaining matrices belong to the same commuting span. Two unfixed positions give at least $h^2 D^{-o(1)}$ ordered pairs. Choose one common eigenline of the fixed commuting basis over an extension $L/K$ of bounded degree: split their finitely many characteristic polynomials and take successive invariant eigenspaces. The matrices in their span and, by (4), each relevant $W_{de}$ preserve this line. Write $\alpha_d$ for their nonzero eigenvalues there, including product indices. They have polynomial multiplicative height by the characteristic polynomials of the individual matrices. This step uses invertibility, with no semisimplicity hypothesis.

The fractional ideals of $L$
$$
                 J_d=(\alpha_d)(U_{td}/U_t)\mathcal O_L
$$
have numerator and denominator norms $D^{O_{n,C}(1)}$, and (4) gives $J_dJ_e=J_{de}$ on at least $h^2 D^{-o(1)}$ pairs. Their classes are the extensions of $d$. The extension map has bounded kernel uniformly: pass to the Galois closure $L'/K$ of bounded degree. For a capitulating ideal with generator $z$ in $L'$ the cocycle $\sigma z/z$ gives an injection of the kernel into $H^1(\operatorname{Gal}(L'/K),\mathcal O_{L'}^\times)$. A coboundary makes the generator rational over $K$ after division by a unit. This cohomology group is killed by the group order, and is a quotient of a subgroup of a bounded product of unit groups of bounded rank and bounded torsion by Dirichlet's unit theorem and the degree bound. Hence its order is bounded. In particular the list $J_d$ has bounded repetitions.

## 4. Multiplicative energy of fractional ideals

For completeness any set of at most $h$ fractional ideals in bounded degree with numerator and denominator norms $D^{O(1)}$ has at most $h^2D^{o(1)}$ product coincidences $ab=cd$. Identify ideals with integer exponent vectors on prime ideals. At prime ideals of norm $\le\sqrt{\log D}$ there are at most $D^{o(1)}$ possible patterns, since there are $O(\sqrt{\log D})$ primes and each exponent has size $O(\log D)$. Project away these coordinates at subpower multiplicity cost. The remaining vectors have $\ell^1$ norm at most $m=O(\log D/\log\log D)$.

Let $a(x)$ be the indicator of the projected set. In a sum $x+y=z$ write $x=x'+v,y=y'-v$ by cancelling opposite signs coordinate by coordinate as far as possible. Then $x',y'$ have compatible signs and sum to $z$, giving at most $2^{2m}$ choices. Moreover $x',v$ have compatible signs, as do $y',-v$. Square the convolution at $z$ using Cauchy first on the choices of $x',y'$ and then on $v$. Sum over $z$ to get an upper bound
$$
    2^{2m}\left(\sum_{x'}\ \sum_{v:\, x',v\ {\rm compatible}}
                                     a(x'+v)^2\right)^2
                  \le 2^{4m} h^2 .
$$
The last step counts at most $2^m$ compatible decompositions of each vector. This proves the claim, also for the bounded repetitions here. Yet the products in §3 take at most $h$ values on $h^2 D^{-o(1)}$ pairs, giving at least $h^3 D^{-o(1)}$ coincidences by Cauchy. The contradiction proves the theorem.
