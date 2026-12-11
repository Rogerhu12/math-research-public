# The fixed small-prime class test in degree at most forty-eight and a simultaneous projective image criterion at five, seven and eleven

For all but finitely many rational invariants of elliptic curves over $\mathbf Q$, either the projective image at five is full, or **both** projective images at seven and eleven are full.

Consequently, for a non-CM $E/\mathbf Q$ with a sufficiently large actual nonsplit-normalizer prime $p$ and arbitrary rotation field $K$, the degree bound $96$ of [the small-nonpole class test](R2119-a-quadratic-class-extension-with-every-small-nonpole-split-for-arbitrary-rotation-field.md) can be replaced by $48$. In detail let $L_r$ be the projective $r$-division field, $D_r$ any line field. The following choices give a quadratic everywhere unramified extension $FK/F$ with every prime above every rational $q<p^2/4$ that is not a true pole split completely.

* If the projective image at five is full, take $F=L_5^U(\sqrt2)$ for any order-five subgroup $U$. Its degree is $48$.
* Otherwise take $r=7$ or $11$ with $K$ different from both $\mathbf Q(\sqrt{-r})$ and $\mathbf Q(\sqrt{-6r})$, and take $F=D_r(\sqrt{-r},\sqrt6)$. Its degree is $4(r+1)$.

The ordinary ideal class group of $F$ therefore has an order-two quotient even after deleting all prime classes above these small nonpoles. The threshold on $p$ is ineffective.

## 1. The simultaneous projective image criterion

For clarity consider the finite list of possible projective subgroup conditions at $r=5,7,11$. Write $H$ for the projective group used in a condition, $H^+=H\cap\mathrm{PSL}_2(\mathbf F_r)$. For a nonfull image one can take a containing group from the table. Here $B$ is the point stabilizer on the projective line, $N_s,N_n$ are the split and nonsplit Cartan normalizers, $\mu$ is the index of $H^+$ in the projective special linear group, $e_2,e_3$ count fixed cosets of the elliptic generators, and $c$ counts cycles of the cusp generator.
$$
\begin{array}{c|c|r|r|r|r}
 r&H&\mu&e_2&e_3&c\\ \hline
5&B&6&2&0&2\\
5&S_4&5&1&2&1\\
5&S_3\times S_2&10&2&1&2\\ \hline
7&B&8&0&2&2\\
7&N_s&28&4&1&4\\
7&N_n&21&5&0&3\\ \hline
11&B&12&0&0&2\\
11&N_s&66&6&0&6\\
11&N_n&55&7&1&5\\
11&S_4&55&3&4&5
\end{array}
$$

Here are details for the completeness and counts. The determinant modulo squares is surjective. A subgroup containing a nonidentity unipotent either stabilizes its unique fixed point or contains two distinct unipotent groups, which in coordinates adapted to their fixed points generate the whole projective special linear group by elementary matrices. The latter gives the full projective group by determinant. At five use $\mathrm{PGL}_2(\mathbf F_5)=S_5$. If the image has no five-cycle then on the five letters it is intransitive, giving either $S_4$ or $S_3\times S_2$. At seven and eleven a subgroup of order prime to $r$ is cyclic, dihedral, $A_4,S_4$ or $A_5$ by the prime-to-characteristic classification of finite projective linear groups. Cyclic and dihedral groups lie in the normalizer of one of the two types of torus, using the eigenvalue pair of a generator of their cyclic subgroup. The groups $A_4,A_5$ have no quotient of order two. At seven $S_4$ is also impossible with surjective determinant. Its four-cycles would have nonsquare determinant class, whereas every projective element of order four at seven belongs to a nonsplit Cartan of order eight and hence is a square.

For $B$ the counts follow from the projective line, with the cusp generator acting by translation. In the remaining rows each cusp width is $r$. At five the two remaining actions are those of $A_5$ on letters and unordered pairs, evaluated at a double transposition and a three-cycle. At seven and eleven the centralizers in the projective special linear group have sizes $r+1$ for an involution, $(r-1)/2$ or $(r+1)/2$ for an element of order three at seven or eleven respectively. Indeed an involution preserves its eigenline pair up to interchange, and has nonsplit pair since $-1$ is nonsquare. A three-cycle has centralizer the corresponding torus. There is one class for each order, since any two such projective elements are conjugate in the full group and their full centralizers contain nonsquare determinant classes. Thus a fixed-coset count is the indicated centralizer order times the number of elements of that order in $H^+$, divided by $|H^+|$. For $N_s,N_n$ these intersections are dihedral of orders $r-1,r+1$, while for $S_4$ at eleven the intersection is $A_4$. This gives the table.

Combine any row at five with any row at seven or eleven. The corresponding modular curve over $\mathbf Q$ is obtained by taking the full inverse images of the projective subgroups at the two primes. It is geometrically connected since the determinants range independently over all units. The geometric coset action is the product of the two displayed actions by surjectivity of the simultaneous reduction of $\mathrm{SL}_2(\mathbf Z)$. Each elliptic fixed count multiplies, and the cusp counts multiply too since the two cusp cycle lengths are pairwise coprime between levels. Therefore its genus is
$$
                 1+\frac{\mu\mu'}{12}
                    -\frac{e_2e'_2}{4}-\frac{e_3e'_3}{3}
                    -\frac{cc'}2 .
$$
For the three rows at five, the minimum over all second rows is respectively $3,2,5$. Thus each of the finitely many such curves has finitely many rational points by Faltings. An elliptic curve over $\mathbf Q$ with both nonfull images gives a rational point on one of these modular curves by its pair of subgroup conditions. This proves the simultaneous criterion. Each fixed non-CM invariant has only finitely many exceptional primes by Serre's open image theorem and invariance of projective representations under quadratic twist away from the two exceptional invariants. Thus the criterion applies at a sufficiently large actual $p$.

## 2. The two choices of base field

At five the projective group has order $120$. Its sole quadratic subfield corresponds to determinant modulo squares, giving $\mathbf Q(\sqrt5)$. The fixed field of $U$ has degree $24$ and contains that quadratic field. All quadratic subfields of $L_5(\sqrt2)$ are real, so the imaginary $K$ stays nontrivial over the stated $F$, which has degree $48$. The local field at five contains both the ramified quadratic from $\sqrt5$ and the unramified quadratic from $\sqrt2$. Thus $K$ splits locally after the base change. There is no real embedding of $F$, since complex conjugation has projective order two and cannot belong to any conjugate of $U$.

At seven and eleven the argument of §1 of the small-nonpole class test applies as written with the new auxiliary primes and $6$ in place of $10$. Indeed $6$ is nonsquare modulo each prime, the two excluded pairs of imaginary quadratic fields are disjoint, and $r(r-1)/2$ is odd in both cases.

In all cases the projective image of $G_F$ at the chosen auxiliary prime has odd order. Hence §§2–3 of the small-nonpole class test give the claimed complete splitting and unramifiedness at every remaining prime. The argument uses only the trace-zero obstruction to odd order at an auxiliary prime different from the place in question and the already proved local splitting at the auxiliary prime.
