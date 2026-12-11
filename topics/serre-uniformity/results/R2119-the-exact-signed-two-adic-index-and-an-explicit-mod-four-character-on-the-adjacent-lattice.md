# The exact signed two-adic index and an explicit mod-four character on the adjacent lattice

**Proved.** Let $p>37,\ p\equiv5\bmod8$. On the distinguished integral lattice of the signed level-$4p$ system $g$, the twist by any rational squareclass $D$ has image $G_D$ of exact index
$$
 [\mathrm{GL}_2(\mathbf Z_2):G_D]=
 \begin{cases}
 12,&D\in\langle-1,2,p\rangle\subset\mathbf Q^\times/\mathbf Q^{\times2},\\
 6,&\text{otherwise}.
 \end{cases}
$$
Both groups are determined modulo eight.

Choose a primitive generator of the saturated local Steinberg line at $p$ as the first vector and extend it to a basis of the source lattice. The residue of that line is the rational two-point, since tame inertia acts through a primitive transvection. A source matrix is $g_0=\left(\begin{smallmatrix}a&b\\2c&d\end{smallmatrix}\right)$, with $a,d$ odd. On the adjacent lattice, dividing the first basis vector by two gives $g'_0=\left(\begin{smallmatrix}a&2b\\c&d\end{smallmatrix}\right)$. Write $e_2$ for the second basis vector on that lattice; it gives its rational kernel point $P_B$ modulo two. Since the adjacent residual quadratic field is $\mathbf Q(i)$,
$$
                 c\equiv(\det g_0-1)/2\pmod2.
$$
Define $G^{\max}$ by this relation within the subgroup preserving the first line modulo two. It has absolute index six. The line has stabilizer of index three, and the further equality of two characters is a genuine index-two condition, violated by $\operatorname{diag}(-1,1)$. By the [universal four-torsion calculation](R2119-a-hasse-principle-for-the-full-four-torsion-module-of-every-signed-quadratic-twist.md), this is the full inverse image of the mod-four source group.

Use binary variables
$$
 A=(a-1)/2\bmod2,\quad E=b\bmod2,\quad \delta=c\bmod2,\quad C=(c-\delta)/2\bmod2.
$$
There is a character of $G^{\max}$ given by $\theta=C+(1+\delta)A$. It depends only on the adjacent matrix modulo four and $\theta(-I)=1$. Indeed $H=(d-1)/2\bmod2=A+\delta+E\delta$ by the determinant relation. For additive cochain coboundaries, matrix multiplication gives $dA(g,h)=E_g\delta_h$. The rule $c(gh)=c(g)a(h)+d(g)c(h)$ and the carry in $\delta_g+\delta_h$ give
$$
 dC(g,h)=\delta_g A_h+A_g\delta_h+E_g\delta_g\delta_h .
$$
Expanding $d(\delta A)$ gives the last expression plus $E_g\delta_h$, proving $d\theta=0$.

Choose the sign of the first basis vector so that $\theta$ is zero on complex conjugation for the untwisted lattice. This is possible because $\delta=1$ there, and negating odd $c$ toggles $C$. In this basis $\theta\circ\rho_g=\chi_2$, the character of $\mathbf Q(\sqrt2)$. Indeed all untwisted two-power division fields are unramified outside $2,p$, and the real normalization excludes the factor $-1$. A primitive inertia element at $p$ is positive upper unipotent, with $\theta=0$ and nontrivial action on $\sqrt p$, excluding $p$. The untwisted Steinberg sign at $p$ is unramified nontrivial. Kill the upper entry of a Frobenius lift using the full tame parameter to obtain $-\operatorname{diag}(p,1)$, as in [the Steinberg calculation](R2119-uniform-level-eight-openness-and-a-hasse-principle-at-every-two-power-level-of-the-actual-signed-twist.md). Its $\theta$ is one since $-p=3\bmod4$, proving the claim.

Thus the untwisted image lies in the index-two subgroup of $G^{\max}$ cut out by $\theta=\chi_2(\det)$, where $\chi_2(\det)$ uses the cyclotomic determinant modulo eight. The scalar $-I$ fails this relation. The index bound in [the universal tower theorem](R2119-removing-the-own-prime-inertness-hypothesis-from-uniform-level-eight-openness-and-the-entire-two-power-hasse-principle.md) makes the inclusion equality. Twisting changes the evaluated character to $\theta\circ\rho_{g\otimes\chi_D}=\chi_{2D}$. If $D$ is supported on $2,p,\infty$, its character comes from the determinant and the residual permutation character, hence extends to $G^{\max}$ and kills $-I$. Scalar twisting by it is an automorphism of $G^{\max}$, preserving the index. Otherwise $\mathbf Q(\sqrt D)$ is disjoint from the entire untwisted tower by outside odd ramification. The twisted image is $G_1\cup(-G_1)=G^{\max}$.

Finally the adjacent cocycle $\theta P_B$ is trivial on every cyclic subgroup at level four. If $\delta=1$, the image of $g'_0-I$ modulo two contains $e_2$. If $\delta=0,\ \theta=1$, then
$$
 (g'_0-I)/2\bmod2=\begin{pmatrix}A&E\\C&A\end{pmatrix},\qquad C+A=1 .
$$
For $C=1$ its first column is $e_2$; for $A=1$ it is invertible. Hence $P_B=2e_2$ is always in $(g'_0-I)B[4]_\lambda$ when $\theta(g_0)=1$. Noncyclic decomposition groups require their own local test.
