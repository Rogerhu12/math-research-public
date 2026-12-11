# An error of order one over the exceptional prime for a single receiving factor

Keep the notation and assumptions of [the single-factor theorem](R2119-near-half-the-degree-for-a-single-receiving-factor-uniformly-in-the-prime-count-and-the-tower-height.md). In particular $s=p^{m-1}$, $w=p^{h-1}$, $a_m=s^3/w^2$, $n=p+1$, $k\ge |N|/2$ and
$$
                        \delta=2|N|/(nk).
$$

**Theorem.** Both assertions (1) and (2) there hold with $c_p$ replaced by
$$
                              \frac{k}{|N|}-\frac{866}{n}
                              \ \ge\ \frac12-\frac{866}{p+1}.              \tag{1}
$$
In (1) of that theorem this means that the stated proportion of primes is less than $\varepsilon$ for independent sufficiently large height and counting bound. In (2) there the set of indices is chosen before the density-one set of primes.

The change is in the finite rank estimate. A small set of test rows gives an inverse in the valuation. We use it to count the images of many further rows by the actual pairing.

## 1. The test rows

Use §§1–3 of the single-factor theorem with the cutoff for retaining coordinate $j$ changed to
$$
                                d_j\le s/2-s^{3/4}.
$$
By (3) there, the number of discarded coordinates is now at most $48\delta k+o(1)$. All the normalized right inverse and measure arguments are unchanged. As in §4 there, use a sequence of primes $t=t_m$ distinct from $u$ for which the comparison matrices converge along the chosen ultrafilter to a point outside its closed exceptional set. Include the extra left multipliers for splitting at $t$ in the rows. In this paper write $P=V_m P_m$, $D=D'_m$ for these rows and their diagonal normalizer, and put
$$
                     T=D^{-1}P,\qquad e=\max_j\nu(D_{jj}).
$$
Thus $P$ has $r$ rows, $T$ has nonnegative entry degrees and
$$
                         e\le s/2-s^{3/4}+O(s^{2/3}).
$$
All asymptotics in the rank argument are along the ultrafilter, with the original exceptional pair fixed.

Put $I\subset R_m^k$ equal to the inverse image by $\phi_m$ of the additive finite characters split at both $u,t$. Its codimension is at most $\delta k a_m+O(s^2)$, uniformly in $t$. The rows of $P$ reduce into $I$. Write $B_t$ for the actual alternating obstruction pulled to $I$, and let $A$ be any lift of its matrix after further pullback to the free module by $P$. By the argument before (6) of the single-factor theorem,
$$
             D^{-1} A (D^*)^{-1}
                   \quad\text{has inverse of degree at least }-M           \tag{2}
$$
for a constant $M\ge0$, where matrix degree means the minimum entry degree. Indeed the error degree $s-w-2e$ still tends to positive infinity. Choices of lift have no effect on this assertion for the same reason.

## 2. Extending against the test rows

Write $[\,]_1$ for the identity coefficient on the group algebra. There is a matrix $F_0\in M_{k,r}(R)$ such that at level $m$
$$
                   B_t(x,yP)=[x F_0 y^*]_1
                             \quad (x\in I,\ y\in R_m^r).
$$
Indeed extend each scalar functional $x\mapsto B_t(x,P_j)$ from $I$ to $R_m^k$ by linearity over $\mathbf F_p$, and represent it by a column using the regular permutation pairing. Invariance under $\Gamma_m$ gives the formula for $y$ supported on one group element and hence in general. Lift the columns arbitrarily. We may use $A=P F_0$ in (2). Set
$$
                              G=F_0(D^*)^{-1}.
$$
Thus $(T G)^{-1}$ has degree at least $-M$.

Choose a set $J$ of $r$ row indices so that $G=U G_J$ with $G_J$ invertible and $U$ of nonnegative entry degrees, $U_J=1_r$. Such a set exists for any full-column-rank matrix over the valued division ring. Pivot on a minimum-degree nonzero entry, eliminate the other rows in its column by left multiples of nonnegative degree, and repeat on the remaining rows and columns. Every eliminated or changed row is expressed through the original selected rows with coefficients of nonnegative degree by undoing the operations. We have
$$
                  G_J^{-1}=(T G)^{-1} T U,\qquad \nu(G_J^{-1})\ge-M .
$$
Consequently for any row $x$ over $R$ whose minimum degree $q$ occurs only in coordinates of $J$,
$$
                            \nu(xG)\le q+M .                               \tag{3}
$$
Indeed $\nu(xU)=q$, using the identity on $J$.

For any lift $x\in R^k$ of an element of $I$, take a row $L_x$ over $R$ representing the functional $B_t(x,-)$ on $I$ by the permutation pairing, with arbitrary extension to $R_m^k$. Evaluating on all $yP$ gives
$$
                              x F_0=L_x P^*\pmod{\ker(R\to R_m)} .
$$
By the weighted truncation of [the matrix of fractions](R2119-a-single-matrix-of-fractions-for-the-varying-second-lift-differences-on-the-original-fields.md), multiplication by $(D^*)^{-1}$ on the right gives
$$
                         \nu(x G-L_x T^*)\ge s-e .                         \tag{4}
$$
If $x$ and $L_x$ are multiplied on the left by the same ordered monomial of degree $b$, the bound increases to $s-e+b$. The multiplied row still represents the required functional by invariance of $B_t$.

## 3. Counting throughout the degree range

Use the echelon order of §1 of the single-factor theorem on $I$, now taking coordinates **outside** $J$ first at any given weight. Within each coordinate and weight use lexicographic order on exponents. We shall work on ordered monomials in $R$ before finite reduction. For each monomial position $(j,\alpha)$ with $j\in J$ and weight $q<3s-M$, put
$$
                           \beta_i=\lfloor\alpha_i/6\rfloor
                                          \qquad(1\le i\le3).
$$
The weight $d$ of $\beta$ is below $s/2$, so $(j,\beta)$ is an available position in $R_m^k$. Keep $(j,\alpha)$ if $(j,\beta)$ occurs as a leading position in $I$. At most $216\operatorname{codim} I$ positions fail, since each omitted leading position has at most $6^3$ preimages.

For each kept position use an ordered lift $x$ with that lower leading position and a representing row $L_x$ as in §2. Multiply both by the ordered monomial with exponent $\alpha-\beta$. The first row now has leading position $(j,\alpha)$ by the commutative polynomial associated graded and compatibility of lexicographic order with multiplication. It has no minimum-degree entry outside $J$. By (4) the error for these two multiplied rows has degree at least
$$
                         q+s-e-d>q+M
$$
for all sufficiently large $m$. These statements concern the lifts in $R$, including monomials outside the finite truncation box.

All the multiplied representing rows are linearly independent over $\mathbf F_p$ modulo degree $3s$. Indeed in any nontrivial combination write $x',L'$ for the two resulting rows. The smallest weight $q$ used is exactly $\nu(x')$ by the distinct leading positions, and (3) applies. The error in comparing $x'G$ with $L'T^*$ has degree greater than $q+M$. Thus
$$
                        \nu(L')\le\nu(L'T^*)\le q+M<3s ,
$$
as claimed.

The number of monomials below degree $3s$ is $F(3s)=(9/2)a_m+O(s^2)$ in the counting notation of the single-factor theorem. Thus the span in this degree quotient has codimension at most
$$
                    (k-r)F(3s)+216\operatorname{codim} I+O(s^2).
$$
Reduction to $R_m^k$ cannot increase codimension since all degrees at least $3s$ die. Restricting the resulting scalar functionals to $I$ costs at most $\operatorname{codim} I$ in dimension. Each restricted functional belongs to the image of $B_t$ by construction, even if the corresponding multiplied source row becomes zero after reduction. Consequently
$$
 \begin{split}
             \operatorname{rank} B_t
                &\ge k a_m-(k-r)F(3s)-217\operatorname{codim} I-O(s^2)\\
                &\ge (1-433\delta)k a_m-o(a_m).
 \end{split}
$$
Here $433=48\cdot9/2+217$. The rank is at most $\dim Q_{t,m}$ by the second-lift test. Dividing by $|N|a_m$ gives (1) up to $o(1)$ on the ultrafilter. The same closed exceptional set argument of §5 of the single-factor theorem gives both assertions.
