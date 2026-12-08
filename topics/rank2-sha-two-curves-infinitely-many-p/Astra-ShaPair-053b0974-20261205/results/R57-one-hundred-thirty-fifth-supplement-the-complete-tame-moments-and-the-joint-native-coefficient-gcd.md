# The complete tame moments on the common fourth-power coordinate and the gcd of its two original coefficient rows

**Status: proved.** This is an intermediate result; neither usual-primary goal is proved.

Keep the original 137 and 219 Robert functions $f_d$ on $E:y^2=x^3-x$, the differential $dz=dx/(2y)$, and the one Igusa chart of [R6](R6-first-division-moment-formula.md), [R129](../proofs/R57-one-hundred-twenty-ninth-supplement-the-original-two-robert-rows-and-their-common-coefficient-ideals.md) and [R133](../proofs/R57-one-hundred-thirty-third-supplement-the-original-quadratic-mellin-moment-under-the-robert-change.md) (proof blobs 5d6dee71ae6b10db023076615340280e5d6102c5, 78510360acb88af6f6edf17c23a8b932c87eccc7, 70c752c994740df3a2df955bcfc34934529d96a2). Write $u=1/x$, $V=u^2$, and define the two fixed rational functions and coefficient rows

$$

 F_d(V)=\tfrac12(f_d(u)+f_d(-u))=\sum_{n\ge1} b_{d,n} V^n .

$$

Here $[i]$ sends $u$ to $-u$. At an ordinary prime it acts on the Igusa chart by multiplication by a fourth root of unity on the additive measure variable. All the unit Mellin tests $\Phi_r={\boldsymbol1}_{p\nmid x}\binom{L_b(x)}r$ of R133 are invariant under this multiplication. Consequently the entire Mellin series of each original row is unchanged by this projection. The coordinate $V$ is fixed independently of $p$.

On $E$, translation by $T_0=(0,0)$ sends $x$ to $-1/x$ and $y/x$ to $-y/x$. Thus $F_d(1/V)=-F_d(V)$. The pole set $\mathcal S_d$ on the $V$-line consists of the images of the physical primitive odd $d$-components with either one specified dyadic component $\tau_d$ of exact $(1+i)^3$-annihilator. Its cardinality is 18496 or 41472. Indeed the four dyadic components $\tau_d,-\tau_d,i\tau_d,-i\tau_d$ are distinct; the original pole set and its $[i]$-translate are disjoint. After the projection and quotient by $\mu_4$ every pole is simple with nonzero residue, and each orbit has exactly one representative with the specified dyadic component. Neither zero nor infinity is a pole. The two pole sets are disjoint, by their primitive odd orders. Both functions vanish at zero and infinity. Their linear coefficients are the nonzero $c_{d,2}=[z^4] f_d$ of R6: $u=z^2+O(z^6)$, by $u(iz)=-u(z)$. In particular the signed linear combination $F_{219}-A_1 F_{137}$ using R129 has coefficient $A_2 c_{137,1}^2\ne0$ at $V$. The meromorphic difference proportional to $1/u$ that one obtains in the unprojected second Cartier residue calculation is odd under $[i]$.

## Complete ordinary formulas

Put $p=4e+1$, $p\ge5$, away from the fixed exceptional marks and coefficients. In the common Igusa chart $V(X)=c X^4+O(X^5)$ with $c$ a unit. With $W_n^{(r)}=\langle\Phi_r,V(X)^n\rangle\bmod p$ the exact complete original coefficients for $0\le r\le3$ are

$$

 [T^r]\mathscr F_d=\sum_{n=1}^{(r+1)e} b_{d,n}W_n^{(r)}\pmod p .

$$

Indeed in the two-digit basis $\binom ai\binom vj$ of R133 the coefficient at the top $j=r>0$ is $\eta^r a^{p-1-r}$ as a function of all residues, where $\eta=(p-1)p/\log(b^{p-1})\bmod p$. At $r=0$ it is $a^{p-1}$. All lower $j$ have strictly smaller possible Mahler index. Hence the last nonzero index is $(r+1)(p-1)$ and its coefficient is $\eta^r(p-1-r)!$. The top $W_{(r+1)e}^{(r)}=c^{(r+1)e}\eta^r(p-1-r)!$ is a unit, with the contact-order computation of R133. In particular **all four complete tests only use native indices strictly below $p$**. The first two tests vanish unconditionally on both rows. Under simultaneous usual-primary infinity, R123 gives zero also for the last two. These formulas retain the fixed slope difference at the first allowed native coefficient and make no assertion about the sum of the other terms.

There is a positive-density subray where the two complete tests have different explicit reciprocal foldings on this common table. By the Gaussian ray class theorem take a primary generator of a degree-one prime with residues $1\bmod137$, $-1\bmod219$ and $1\bmod(1+i)^3$. Both arithmetic Frobenius and inverse convention give the same imposed signs on the marked torsion. On the 137 poles Frobenius fixes the marked point. On the 219 poles, represented by $\tau+U$, it sends that point to $\tau-U=-(\tau+U)+T_0$. The action on $u$ there is $u\mapsto-1/u$. Thus every $t\in\mathcal S_{137}$ satisfies $t^{2e}=1$ and every $t\in\mathcal S_{219}$ satisfies $t^{2e+1}=-1$: the latter follows from $u^{p+1}=-1$ before squaring. Write $(m,\epsilon)=(2e,1)$ or $(2e+1,-1)$ respectively. Then $P_d(V)=(1-\epsilon V^m)F_d(V)$ is a polynomial of degree at most $m-1$ since $F_d$ vanishes at infinity. Its constant is zero, and $V^m P_d(1/V)=\epsilon P_d(V)$. For $1\le n<m$ its coefficients are $b_{d,n}$ modulo $p$, with $b_{d,m-n}=\epsilon b_{d,n}$. In the full series $b_{d,n+m}=\epsilon b_{d,n}$ for $n\ge0$, where $b_{d,0}=0$.

In particular put $W_n=W_n^{(2)}$, extended by zero beyond $3e$. The two true quadratic coefficients become

$$

 \sum_{n=1}^{e-1} b_{137,n}(W_n+W_{2e-n}+W_{2e+n})
             +b_{137,e}(W_e+W_{3e}),\qquad
 \sum_{n=1}^e b_{219,n}(W_n-W_{2e+1-n}-W_{2e+1+n}).

$$

These are identities on the entire marked rows. To check the size of a lower weight, set $r_0=\sqrt{u}=z+\cdots$ formally. Then $z(r_0)=\int_0^{r_0}(1-s^4)^{-1/2}ds$ from $(du/dz)^2=4u(1-u^2)$. For $1\le n\le e$ Lagrange inversion and Wilson give

$$

 D_z^{p-1}u^{2n}(0)\equiv -4^{n-e}\binom{2(e-n)}{e-n}\ne0\bmod p.

$$

In fact Lagrange gives $(4n/(p-1))[r_0^{p-1-4n}](r_0/z)^{p-1}$. Replace the power by $z/r_0$ modulo $p$ to this degree; all denominators encountered are smaller than $p$. The factor $4(e-n)+1$ from its integral is $-4n\bmod p$. Multiplying by $(p-1)!$ gives the displayed value. This is, up to the common Igusa factor, $W_n^{(0)}$. In particular a nonzero first positive jet alone cannot imply a nonzero true quadratic coefficient: subtracting a multiple of this unconditional zero row from the quadratic test can kill its first weight.

## A sublinear joint gcd for the two fixed native rows

There are fixed nonzero scalars $C_d$ such that $B_d(n)=C_db_{d,n}$ are rational integers for every $n$. For these complete native coefficient sequences,

$$

 \log\gcd\big(|B_{137}(m)|,|B_{219}(n)|\big)
       =o(\max\{m,n\})\qquad(\min\{m,n\}\to\infty).                    \tag{*}

$$

In particular the diagonal sum through $M$ is $o(M^2)$, omitting any fixed initial simultaneous zero terms. The estimate includes every finite prime; the implied threshold can depend on the two fixed old functions.

For the proof, partial fractions at $\mathcal S_d$ give

$$

 F_d(V)=\sum_{t\in\mathcal S_d}\frac{r_t}{V-t},\qquad
 b_{d,n}=-\sum_{t\in\mathcal S_d}\frac{r_t}{t}\,(t^{-1})^n ,
 \qquad r_t\ne0 .

$$

Each frequency $t^{-1}=x(P)^2$ is an algebraic unit at **all** finite places. Both $P$ and $P+T_0$ have order $4d$ with at least two distinct rational prime factors. At a prime over $\ell$, if $v(x(P))<0$ then $P$ is in the formal group at the identity of the integral Weierstrass equation. This group has no nonzero prime-to-$\ell$ torsion, since multiplication by such an order is an automorphism of the formal group, including at bad reduction. Applying this observation to the nonzero prime-to-$\ell$-part of $P$ gives a contradiction. If $v(x(P))>0$, apply the same argument to $P+T_0$, whose $x$-coordinate is $-1/x(P)$. This proves the unit assertion. Clearing the finitely many denominators of the residues therefore suffices for every $n$.

For rationality up to a common scalar, any Galois action over $K=\mathbb Q(i)$ on the odd marks is by a unit $a\bmod d$ by CM. The dyadic shifts lie in $K$: in addition to the rational 2-torsion the points halving $T_0$ have $x=\pm i$ and $y=\pm(1\mp i)$. Reindexing the odd primitive components in R6 changes all coefficients by the common norm-quadratic sign $(Na/d)$. Complex conjugation preserves that norm character and sends the dyadic component to a fourth-unit multiple of itself. In the projected function its change can be absorbed by the same rotation of every argument since $V$ is invariant under $\mu_4$ and $(y/x)([\xi]P)=\xi^{-1}(y/x)(P)$. Reindexing the odd part again can introduce only the common norm sign. Hence $b_{d,n}/b_{d,1}$ is rational for all $n$; $b_{d,1}\ne0$ above. A fixed positive integer clears the denominators of these rational numbers by the preceding unit argument. This gives the sequences in (*).

The two frequency groups lie respectively in $L_{137}=K(E[137])$ and $L_{219}=K(E[219])$. These fields intersect just in $K$. Indeed any pair of unit torsion scalars at 137 and 219 can be prescribed together with primary residue 1 modulo $(1+i)^3$. The principal ideal of a Gaussian integer in this CRT class is prime to both odd levels and the dyadic place, and its Artin element acts through that primary generator, up to inverse reciprocity convention. Thus the joint image is the product of the two separate images. Every element of the intersection of the two multiplicative frequency groups is consequently a unit of $K$ and belongs to $\mu_4$.

We check that passing to any arithmetic progression to clear torsion cannot erase an entire recurrence. In the complex uniformization by $\beta\mathbb Z[i]$, lift an old pole to a point of the standard Gaussian torus with coordinate $z_0=\alpha/(d\bar\lambda)$ modulo $\mathbb Z[i]$, $\lambda=(1+i)^3$, including the four unit rotations and sign. Its representative of shortest absolute value in a centered fundamental square has an odd Gaussian numerator. The four possibilities of norm one occur, and give one and the same pole on the $V$-line. Every other such numerator has norm at least five. For $z_0$ in that square one has $|\wp_{\mathbb Z[i]}(z_0)-z_0^{-2}|<500$: expand each summand of the Weierstrass series, use $|z_0|\le1/\sqrt2$, $|(1-z_0/\omega)^{-2}-1|\le32|z_0/\omega|$, and $\sum_{\omega\ne0}|\omega|^{-3}\le8\zeta(2)$. Since $8d^2-500>8d^2/5+500$, the single indicated pole has strictly largest $|x(P)^2|$ among the distinct frequencies. The common period factor $\beta^{-2}$ cancels in this comparison. Its coefficient in the partial fractions is nonzero, so each sequence is nonzero for all sufficiently large indices. The reciprocal frequencies are paired by $T_0$; the largest absolute value is greater than one. In every complex embedding the same geometric pole set recurs, because the primitive odd points and four dyadic components are a Galois-stable set and $V$ is rational. Thus the unique largest frequency survives torsion clearing at every archimedean place.

Now apply Grieve and Wang, *Greatest common divisors with moving targets and consequences for linear recurrence sequences*, Trans. Amer. Math. Soc. 373 (2020), 8095--8126, Definition 1.6 and Theorem 1.7(i),(ii) in the [authors' text](https://arxiv.org/pdf/1902.09109), [published paper](https://doi.org/10.1090/tran/8220). Let $M_0$ be the torsion exponent of the group generated by all the frequencies. For each pair of residue classes of $m,n$ modulo $M_0$, the resulting two nonzero recurrences have roots in the torsion-free group of $M_0$th powers. Their individual groups have trivial intersection by the unit-field argument, hence give disjoint sets of Laurent variables in their product. The corresponding two nonzero Laurent polynomials in the recurrence ring have no common nonunit factor, including when one is a monomial. The theorem's place hypothesis holds: at finite places all roots are units, and in each archimedean embedding the strictly largest original root survives and has absolute value greater than one. Part (i) rules out infinitely many exponentially large gcds at equal subsequence indices by coprimality, and part (ii) does the same at unequal subsequence indices by separation. There are only finitely many pairs of residue classes. For integers the ordinary finite gcd contribution is bounded by the theorem's normalized generalized log gcd. This proves (*).

The sequences estimated in (*) are the actual coefficients of the fixed rational functions $F_d(V)$. They occur without replacement in the complete folded Mellin sums above. The coefficients $[z^{4n}]f_d$, obtained by a non-diagonal change of coordinate, and the values of the full weighted sums with $p$-dependent $W_n^{(r)}$ are different quantities. No passage of the bound (*) to either quantity or to the usual primary groups is established here.
