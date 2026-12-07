# Full split-unit trace at 7 and nonzero evaluations beyond each fixed angular conductor

Use the [opposite primitive-angle mark](2026-12-07-opposite-sextic-angles-and-a-tame-trivial-nonzero-derivative.md). Let $q=7$ and $\chi$ be the primitive sextic character of $\mathbf F_q^\times$ on the first split coordinate; the second has its inverse. The choice of inverse convention simultaneously inverts the constant below. Normalize the multiplicative Haar measure of $\mathbf Z_q^\times$ to one. Put $M=q^d$ and take the integers $A,B$ of that marking, $A^2+34B^2=M^2$, both prime to $q$. In the particular sequence there, $d=2n$.

## Local trace through all compact units

In coordinates scaled to place both input shells on the units, put
$$
 \Phi(X,Y)=\chi(X)\chi^{-1}(Y)
       \mathbf1_{\mathbf Z_q^\times}(X)\mathbf1_{\mathbf Z_q^\times}(Y),\quad
 g=\frac1M\begin{pmatrix} A&-2B\\17B&A\end{pmatrix}.
$$
The mean of $\Phi(g(tx,y))$ over $t\in\mathbf Z_q^\times$ depends just on $s=v_q(x),r=v_q(y)$ (allow $\infty$ at zero). Write $C=\chi(A/(17B))$. Its complete table is

| Valuations | Mean |
|---|---:|
| $s=r=-d$ | $-Cq^{-2d}/(q-1)$ |
| $-d<s=r<d$ | $Cq^{s-d}$ |
| $s=r=d$ | $C(q-2)/(q-1)$ |
| $s=d<r$ or $r=d<s$ | $C$ |
| All other pairs | $0$ |

To check it, $g^{-1}$ bounds $x,y$ below by valuation $-d$. For $\min(s,r)<d$ the first row of $g$ forces $s=r$. In that case write $z=(Atx-2By)/M$; the other argument is $(17B/A)z+My/A$. On the required ball all $t$ are units, and the change of measure is $q^{s-d}/(1-1/q)$ times additive measure in $z$. For $s>-d$ the additive shift in the second argument is a multiple of $q$, so the integral in $z$ is $(1-1/q)C$. For $s=-d$ the shift is a unit. Here $\sum_{z\in\mathbf F_q}\chi(z/(z+a))=-1$ for $a\ne0$, with the pole and zero omitted. This follows from the bijection onto $\mathbf F_q^\times\setminus\{1\}$. For $s,r\ge d$ the two arguments modulo $q$ are proportional, with ratio $A/(17B)=-2B/A\bmod q$ when nonzero. The single disappearing multiplicative residue when $s=r=d$ gives the indicated fraction. Scaling both input radial windows by a common uniformizer simply reindexes the table.

Thus the full compact-unit projection is an explicit finite linear combination of products of ball indicators (write each shell as the difference of two balls). It is distinct from the tame average that retains the nonzero derivative. In the first variable the balls are old radial translates under the split Cartan. After descent they recover the prime-to-$7$ vector; evaluation in the second slot on its unramified radial translates sees only the weight-zero line of $V_4$. In the original four-term expansion this has first factor $S$. The other three second-slot characters are nontrivial and their values at zero vanish, also after CM dilations. Accordingly an infinite usual $\Sha(E/\mathbf Q)[p^\infty]$ kills the reading on each such native first line via $J_p(S)=0$ and zero unit mass. No such arithmetic implication has been established for arbitrary deeper angular characters.

## A true difference supported on arbitrarily deep angles

Fix any good split $p>7$ and any desired $r_0\ge1$. In the chosen embedding take
$$
 c=2\cdot3\cdot17\cdot p\cdot7^{r_0},\qquad
 u=\frac{1+c\delta}{1-c\delta},\qquad D=1+3c^2 .
$$
Thus $u\in K^1$, $u\equiv1\bmod7^{r_0}$, and its $p$-adic value is a unit different from $1$. Each of $u,\bar u$ is made integral by $D$, which is prime to $2\cdot3\cdot7\cdot17p$. Take $n=n_0p^j$ in the [single-prime sequence](2026-12-07-opposite-sextic-angles-and-a-tame-trivial-nonzero-derivative.md), with $n_0$ sufficiently divisible that $B$ is a multiple of $D^2$ and of any required fixed tame congruence, and $A,M$ are $1$ in these tame congruences. This is possible by periodicity of the units $15+8\sqrt{-34}$ and $49$ modulo every integer prime to $7$. As before take $A/M\to1$, $h_n=17B/M\to0$ at $p$. The two physical endomorphisms
$$
 G_1=\begin{pmatrix}A&-2B\\17B&A\end{pmatrix},
 \qquad G_u=\begin{pmatrix}A&-2\bar uB\\17uB&A\end{pmatrix}
$$
are both integral with identical Hermitian similitude factor $M^2$. No auxiliary degree is introduced at a denominator of $u$.

On the actual fixed low section $F^\sharp$, the finite local operator $C_7(u)$ in the first slot obeys
$$
 C_7^{(z)}(u)G_1^* F^\sharp=G_u^* F^\sharp .
 \tag{1}
$$
One must check the finite places here since $u$ need not be an integral global CM unit. In the theta representation write $g_i=G_i/M\in\operatorname{SU}(\operatorname{diag}(34,4))(\mathbf Q)$. Rational invariance of the adelic theta distribution moves each $g_i$ from the translated archimedean Gaussian to the finite Schwartz vector. The archimedean multiplier is one: the Fock vacuum character on the unitary stabilizer factors through its determinant, and both determinants are one. This identity for all Heisenberg translates is the identity of the holomorphic theta functions, including their common sigma Gaussian. At $7$ the group is split, the two-dimensional oscillator is the linear change of variables of Yang, Corollary 2.10(ii), and $G_1\operatorname{diag}(u,1)=\operatorname{diag}(u,1)G_u$. The input unit-shell character is trivial on $u\in1+7^{r_0}\mathbf Z_7$, and the operator is normalized to fix the unramified vector. At every other place both $g_i$ are integral (including all primes dividing $D$). At unramified odd good places the integral stabilizer fixes the spherical Schwartz function. At the finitely many remaining places choose the period $n_0$ so $g_i$ both belong to a fixed principal congruence subgroup fixing the actual locally constant starting Schwartz vector and its theta structure. This verifies (1) with the same scalar for both functions. The rational theta invariance used here is the Poisson summation identity defining the global Weil representation; the split local action in this normalization is [Yang, §2.2](https://people.math.wisc.edu/~tonghaiyang/thetashort.pdf).

Let $P_6$ be the exact $\mu_6$-average at $7$ on the first slot. Restrict the true high-level difference
$$
 W_n=(C_7^{(z)}(u)-1)P_6G_1^*F^\sharp
$$
to $w=0$. It is supported only on tame-trivial angular characters that are **nontrivial** on $1+7^{r_0}\mathbf Z_7$. Indeed all the compact-unit character projectors commute and every character trivial there evaluates the prefactor as zero. Write
$$
 b_p=\frac{\Omega_p c_1}{\log_p(1+p)}N_p(L_{-1}S)\ne0 .
$$
By (1) and the six-term formula for $P_6$, the first mark is now multiplied by the ordinary $p$-adic value of $u$. The underlying first marginal at $w=0$ of $F^\sharp$ is identically zero. The unit condition is constant on the resulting small $p$-adic disk, and division by the common $[M]$ does not change $J_p$. Hence the actual full-depth unit reading satisfies
$$
 \lim_{j\to\infty}\frac{J_p(W_n|_{w=0})}{h_n}=(u-1)b_p\ne0.
$$
In particular these are nonzero for all sufficiently large $j$, for every fixed choice of $p,r_0$. This gives a nonzero angular contribution beyond any prescribed bounded conductor from a genuine globally holomorphic difference of two single-prime isogenies. It supplies no implication that the original unramified derivative is nonzero.
