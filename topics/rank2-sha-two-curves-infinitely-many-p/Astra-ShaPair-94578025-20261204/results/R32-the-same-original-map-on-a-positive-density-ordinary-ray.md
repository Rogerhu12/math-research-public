# R32. The same conductor-800 map on a positive-density ordinary ray

**已证明（中间结果）；主目标尚未证明。**

Keep the two actual numerator maps of [the conductor-800 comparison](../../Astra-TwoSha-421b40c0-20261203/results/R67-supplement-both-original-secondary-periods-on-the-curve-of-conductor-800.md), with their original contracted CM action and marked based logarithms. On the common source let $J_1,J_2$ denote the logarithms for $137,219$, and $f_{i,m}=[X^m]J_i$ in the common $X=X_1$ of [R6 supplement (2)](R6-supplement-the-same-fixed-map-at-every-central-weight.md). Thus $f_{2,m}$ includes the factor $3^{3m}$ from the second original chart. Write $I=\mathbf Q(i)$, $D=137\cdot219=30003$ and $c=f_{1,4}/f_{2,4}\ne0$. Then
$$
                           c\in\sqrt D\,I^\times .                            \tag{1}
$$
At every sufficiently large split rational prime $p$ with $(D/p)=-1$, the *same* Gaussian integer $u$ and genuine map $F=F_1+[u]F_2$ as in [R6](R6-single-original-secondary-reading-with-minimum-valuation.md) have all the following properties. Every fixed nonzero $u\in\mathbf Z[i]$ in fact works at these split primes after deleting the prime divisors of its norm.

* For every $m>0$, the valuation of $f_{1,m}+u f_{2,m}$ is the minimum of the two individual valuations.
* Write $H_{i,a}(T)$, $H_{F,a}(T)$ for the Mellin functions of [R12 (1)](R12-the-ordinary-first-shell-of-the-same-original-elliptic-germs.md) constructed in the same paired ordinary bases, on any branch $a\bmod(p-1)$. At each $T_0\in p\mathbf Z_p$,
$$
 v_p H_{F,a}(T_0)=\min_i v_p H_{i,a}(T_0),\qquad
 \operatorname{ord}_{T_0}H_{F,a}=\min_i\operatorname{ord}_{T_0}H_{i,a}.         \tag{2}
$$
 If the latter minimum is finite and equals $n$, the valuation of the degree-$n$ Taylor coefficient of $H_{F,a}$ is also the minimum of the corresponding two coefficient valuations.
* In particular the central derivatives satisfy
$$
            v_p H'_{F,0}(0)=\min_i v_p H'_{i,0}(0).                         \tag{3}
$$
 Thus this one actual ordinary derivative is nonzero precisely when at least one of the two constituent derivatives is nonzero. A nonzero value suffices for finiteness of at least one original rational usual-primary group by R12's original implication. The argument does not use a converse Selmer statement.

The valuation of a zero value and the order of an identically zero analytic function are understood to be $+\infty$.

## The exact relative character of the original numerators

Choose one fixed full level $N$ divisible by both test levels and by the conductors of their compact torus characters. For $\sigma\in G_I$, the Galois action on the full $N$-torsion of $E_1$ is a Gaussian unit $g_\sigma$ modulo $N$ since it commutes with the Gaussian action. On $E_3$ the unit under the Gaussian identification is $\varepsilon_3(\sigma)g_\sigma$, $\varepsilon_3(\sigma)=\sigma(\sqrt3)/\sqrt3$. Indeed the chosen square isomorphism is $(x,y)\mapsto(3x,3\sqrt3y)$, its only descent defect is $[-1]$, and it commutes with $[i]$. A different Gaussian generator changes the basis by a commuting Gaussian unit. A switch to the local diagonalizing bases of R67 conjugates the matrices and torus embeddings together.

The action of these units on the markings scales the *entire based differential*. Both raw primitive charts are rational, and $t_3=3^3t_1$ too. The transported full torsion sections agree on the formal disk when they agree at the center because they are finite étale. The actual numerator vector on each row transforms under all compact torus units by its fixed inverse character, including at its quadratic-Gauss-test place. The contracted modular map and invariant differential are defined over $I$; contraction commutes with $G_I$. Cusp shifts are constants removed in the based primitive. This is the jet descent of R6 supplement (2), which also gives $f_{i,m}/f_{i,4}\in I$ at every $m$.

The two compact torus characters are the restrictions of $\xi_{d,0}=\chi_d\theta_5^{-1}$, with each rational quadratic character pulled back by Gaussian norm. Their local restrictions to the rational center are trivial: the quadratic sees a square and $\theta_5$ has trivial central restriction. Thus $\varepsilon_3(\sigma)$ has no effect. The common $\theta_5$ factors cancel. In either common deck/Artin orientation,
$$
       \sigma(c)/c=(\chi_{137}\chi_{219})(N_{I/\mathbf Q}g_\sigma)
                   =(\chi_{137}\chi_{219})(\det g_\sigma).
$$
The determinant is the mod-$N$ cyclotomic character by the Weil pairing. Its quadratic Dirichlet image on the right acts on $\sqrt{137\cdot219}$ over $I$; a change of rational squareclass by $-1$ gives the same character there. Thus $c/\sqrt D$ is fixed by $G_I$, proving (1).

For each split $p$ in the stated ray, $I$ embeds in $\mathbf Q_p$, and $c$ is a unit in the unramified quadratic extension with residue outside $\mathbf F_p$ at all sufficiently large $p$. This holds in every simultaneous conjugate marking. It holds equally for $c/u$, since $u\in I^\times$ is a unit there. By the jet descent just recalled, whenever $f_{2,m}\ne0$ one has $f_{1,m}/f_{2,m}\in cI\subset c\mathbf Q_p$. If the two valuations agree and are finite, the residue of $(f_{1,m}/f_{2,m})/u$ cannot be $-1$. This proves the raw assertion including the easy cases of unequal valuations or zero components.

## Defining the branch over the common ordinary disk

Choose the étale Tate generator and the compatible dual generator defining the ordinary Serre–Tate coordinate $q$ at the common square. The isomorphism to the $E_3$ source transports the two generators and principal polarization, hence gives the *same* pairing parameter there. With $X_3=3^3 X$, write $X=C\log q$ by R12. $C$ is a unit of the possibly completed unramified marking ring, and need not be in $\mathbf Q_p$. Write $D_q=q\,d/dq$. For $\mu_i$ the bounded Amice measure of $D_qJ_i$ one has
$$
 H_{i,a}(T)=\int_{\mathbf Z_p^\times}\omega(x)^a x^{-1}
             (1+T)^{\log_p(x)/\log_p(1+p)}d\mu_i(x).
$$
For the same marking and deformation parameter, linearity gives $H_{F,a}=H_{1,a}+uH_{2,a}$. If a fixed integer is used to clear quasi-map denominators, divide its logarithm by that same integer, or discard its prime divisors when taking valuations.

For positive integers $m\equiv a\bmod(p-1)$ and $T_m=(1+p)^m-1$ equation (1) of R12 now reads
$$
               m!C^m f_{i,m}=H_{i,a}(T_m)+O(p^{m-1}).                    \tag{4}
$$
The *identical* factor on the two left sides cancels at each finite $m$; no limit or rationality of the period factor is needed. If $4\nmid a$, the degree-four symmetry and (4) give $H_{i,a}=0$ identically. Otherwise, for every $s\in\mathbf Z_p$, the Chinese remainder theorem gives positive integers $m\equiv a\bmod(p-1)$ tending to $s$ $p$-adically and to infinity as integers. This gives every $T=(1+p)^s-1\in p\mathbf Z_p$ as a limit. If $H_{2,a}(T)\ne0$, its approximants on the left in (4) are nonzero eventually and converge to it. The exact ratio of the two left sides belongs to $c\mathbf Q_p$, a closed subspace of $\mathbf C_p$. Hence
$$
                       H_{1,a}(T)/H_{2,a}(T)\in c\mathbf Q_p.            \tag{5}
$$

When $H_{2,a}$ is not identically zero, the Laurent expansion of $c^{-1}H_{1,a}/H_{2,a}$ at every rational $T_0\in p\mathbf Z_p$ has coefficients in $\mathbf Q_p$. Multiply by $(T-T_0)^e$ for $e=\operatorname{ord}_{T_0}H_{2,a}$. On a punctured rational neighborhood avoiding other denominator zeros this analytic germ has values in $\mathbf Q_p$ by (5). Its constant is the limit of these values in the closed field. Inductively subtract the rational Taylor polynomial already obtained, divide by the next power of $T-T_0$, and take the same limit. This includes the case $H_{1,a}=0$ identically. If the denominator series vanishes identically the assertions directly reduce to those for $H_{1,a}$.

Equation (5) and the residue of $c/u$ give (2) for valuations. At equal finite orders, the ratio of leading nonzero coefficients belongs to $c\mathbf Q_p^\times$ by the Laurent statement. The same separation proves (2) for orders and leading valuations. At unequal orders only the term of smaller order contributes to the first nonzero coefficient. By R12 (2) the two original central constants vanish. Thus (3) holds when either has order one, and if neither does then both derivatives and their sum vanish.

Changing paired bases amounts to $q'=q^v$ for $v\in\mathbf Z_p^\times$. The measure of $D_q(J(q^v))$ is $v[v]_*\mu_{D_{q'}J}$, and $x^{-1}$ cancels the prefactor $v$ in its Mellin transform. A change of basis therefore multiplies the branch by $\omega(v)^a(1+T)^{\log_p(v)/\log_p(1+p)}$, a $\mathbf Z_p[[T]]$ unit with unit values on $p\mathbf Z_p$. At a zero constant on the central branch even the value of its first derivative is unchanged. Consequently the constituent valuations, orders, and usual-primary interpretation of (3) agree with the separately chosen original paired bases. The identity defining the transform of the sum itself is taken on the common bases.

The split condition together with $(D/p)=-1$ selects one element of the biquadratic Galois group of $I(\sqrt D)/\mathbf Q$, giving density $1/4$. Together with R6 the same fixed map therefore reads the true inert secondary minimum at every sufficiently large inert prime and the true ordinary derivative minimum on this split subfamily. Neither minimum has been shown finite at infinitely many primes.


The [Frobenius supplement](R32-supplement-frobenius-projection-of-the-genuine-ordinary-mellin-function.md) extends the separation to all finite totally ramified character points, gives the common rational integral factorization, and proves equality of the corresponding Gauss norms and genuine angular-inverse radii.
