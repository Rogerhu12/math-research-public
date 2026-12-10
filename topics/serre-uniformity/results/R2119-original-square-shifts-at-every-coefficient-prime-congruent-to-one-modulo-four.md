# Original square shifts at every coefficient prime congruent to one modulo four

Status: **Proved**.

Let $E/\mathbf Q$ be non-CM, with $J=A/D$ reduced, $D>0$. Every assertion about a proposed exceptional $p>37$ concerns the actual nonsplit-normalizer representation of this same curve. First we give pointwise exclusions without a condition on the factorization of $A$.

## 1. A signed shift using a principal ideal at the true poles

Fix a rational $a=r/s\ne1728$ in lowest terms with $s>0$. Suppose $J$ lies strictly between $a$ and $1728$. Put $\epsilon=\operatorname{sgn}(1728-a)$ and assume

$$
  X^2=\epsilon s(sA-rD),\qquad c=s|1728s-r|\text{ is an integer square},
  \qquad \frac{4(sA-rD)}{(1728s-r)D}\in\mathbf Z[1/D].
  \tag{1}

$$
Here $X$ is an integer. For any exceptional $p\equiv1\bmod4$ prime to $s$ put $j_*=(3a+1728)/4$. A prime $p\equiv1\bmod12$ is impossible. One with $p\equiv5\bmod12$ requires $J\equiv j_*\bmod p$, with $j_*$ supersingular modulo $p$. This also holds at every attained layer $p^h$ as a congruence $J\equiv j_*\bmod p^h$.

In fact [R1927 (1)](R1927-original-denominator-squareclass-law-and-integral-entanglement.md) gives the actual field $K=\mathbf Q(\sqrt{-|A-1728D|})$. Choose $Z=s\sqrt{-|A-1728D|}$ and $\alpha=X+Z$. Its norm is $X^2-Z^2=cD$. Write $w=-\alpha/\bar\alpha$, which satisfies

$$
      w+w^{-1}=2-\frac{4(J-a)}{1728-a}.

$$
The last condition of (1) makes $w$ a unit at every nonpole. In the fractional ideal of $\alpha$ the exponents of the two places of a split nonpole therefore agree. An inert nonpole contributes a rational ideal. At a ramified nonpole $\ell$, the exponent is $v_\ell(N\alpha)=v_\ell(c)$, which is even. Choose a positive rational $k$ with precisely these rational ideal factors away from the true poles, so $\beta=\alpha/k$ has principal ideal supported entirely at true poles. Neither $\alpha$ nor $k$ needs to be a unit at $p$ separately, but $\beta$ is a $p$-unit by construction.

The actual character of [R2118 (2)](R2118-full-depth-inertia-and-principal-ideals.md) has $\lambda_h^{12}((\beta))=\beta^{12}\bmod p^h$ for a single coefficient embedding. The character at every pole ideal is trivial: after the Tate quadratic twist the local image inside the Cartan fixes a primitive rational line and acts by scalars; the Tate quotient forces these to be one. For a pole inert in $K$ apply this over its degree-two local extension. Thus $\beta^{12}\equiv1\bmod p^h$. Also $N\beta\equiv1\bmod p^h$. Indeed its rational prime factors are true poles; a split pole satisfies $q\equiv1\bmod p^h$, and at an inert pole the norm uses $q^2\equiv1\bmod p^h$, by the [full Tate criterion](R35-prime-power-tate-criterion.md). The kernel of reduction of the unramified norm-one torus modulo $p^h$ is a $p$-group. Inside it the twelfth roots of unity are exactly the lifts of the roots of order dividing $\gcd(12,p+1)$. Hence $w=-\beta/\bar\beta=-\beta^2\bmod p^h$ is $-1$ if $p=1\bmod12$, and belongs to $-\mu_3$ if $p=5\bmod12$. Substitution in $J=a+(1728-a)(2-w-w^{-1})/4$ gives only $1728$ or $j_*$, and the former is ordinary since $p=1\bmod4$. This contradiction uses required potential supersingularity at the coefficient prime. It does not require $a$ itself to be ordinary.

## 2. An infinite family of ordinary quarter-position values

For rational $t\ne\pm2$ use $C_t:y^2=x^3+tx^2+x$. At the two points over $x=1$ the duplication formula gives $x(2P)=0$, and hence $2P=(0,0)$. These two points, $(0,0)$, and the origin give a rationally stable cyclic four-subgroup. Its invariant is

$$
       j_t=\frac{256(t^2-3)^3}{t^2-4},\qquad
       j_t-1728=\frac{64t^2(2t^2-9)^2}{t^2-4}.

$$
For $p>37,\ p=1\bmod4$, a $p$-integral $j_t$ is the invariant of good ordinary reduction of this model. Indeed $v_p(t)<0$ would give $v_p(j_t)=4v_p(t)<0$, while $v_p(t)\ge0$ and $p\mid t^2-4$ would give a unit numerator and a nonunit denominator in the formula for $j_t$. Thus $16(t^2-4)=\Delta(C_t)$ is a unit. On a stable cyclic four-subgroup Frobenius acts by a unit $e\bmod4$. The second diagonal character is $p/e=e\bmod4$, giving trace two modulo four, whereas supersingularity at a rational prime $p>3$ has trace zero.

Choose $t^2-4=\pm3u^2$ with nonzero rational $u$ and $j_t\ne1728$. The two conics have rational parametrizations from $(t,u)=(2,0)$; taking all rational slopes gives infinitely many distinct $j_t$. Put $a=(4j_t-1728)/3$. Then $|1728-a|$ is a rational square and so $s|1728s-r|=s^2|1728-a|$ is an integer square. Section 1 excludes every $p>37,\ p=1\bmod4,\ p\nmid s$, since $p\nmid s$ implies $j_t=(3a+1728)/4$ is $p$-integral, simultaneously for every original $J$ satisfying (1). Two instances with no exceptional coefficient primes removed are

$$
\begin{array}{c|c|c|l}
t& j_t&a&\text{original sufficient data}\\ \hline
1&2048/3&3008/9&3008/9<J<1728,\quad 9A-3008D=(56n)^2\\
4&140608/3&557248/9&1728<J<557248/9,\quad 557248D-9A=(368n)^2 .
\end{array}

$$
Indeed $\Delta(C_t)=16(t^2-4)$ and $|1728s-r|$ is $112^2$ or $736^2$ respectively. The displayed square conditions give the last condition of (1). The numerators $A$ and the positive contacts can have arbitrary support. Also $a=1727,1729$ gives examples of (1) with consecutive integral endpoints and no divisibility condition on the shifted square, unconditionally excluding all $p=1\bmod12$.

## 3. Lower powers of the actual ideal character

Now assume that the nonzero reduced numerator $A$ is an integer cube and that the inertia image on the original $E[2]$ at three has order prime to three. No sign, denominator, class-number or auxiliary-curve restriction applies here. At every exceptional $p>37$, every attained nonsplit-normalizer layer $p^h$, and every $p$-unit $\gamma\in K^\times$, one has, with the coefficient embedding of R2118,

$$
 \lambda_h^{4}((\gamma))=\gamma^{4}\pmod {p^h}.
 \tag{2}

$$
If $p=1\bmod4$ both exponents may be replaced by two. Each power in (2) is a genuine ideal character away from $p$, trivial on each true pole ideal. For $p=1\bmod12$ the square identity even holds without either extra hypothesis on $A$ or on three.

To check the finite inertia take any potentially good rational $q\ne3,p$. The four three-lines have the quartic from a short equation $y^2=x^3+bx+c_0$,

$$
 x^4+2b x^2+4c_0x-b^2/3.

$$
Its cubic resolvent on the three pair partitions is $(Y-2b/3)^3+\Delta/27$, by the symmetric root identities; $\Delta=-16(4b^3+27c_0^2)$. Since $3\mid v_qJ$, also $3\mid v_q\Delta$. The maximal unramified extension contains the cube roots of unity, and every rational $q$-adic unit is a cube there. The inertia action on the three pair partitions is trivial. An order-three element in the finite geometric inertia would act on $T_3E$ with order three, and would retain order three in $\mathrm{PGL}_2(\mathbf F_3)$, since $1+3M_2(\mathbf Z_3)$ is torsion-free and the scalar residue subgroup has order two. Its action on the four three-lines cannot belong to the kernel $V_4$ of the permutation action on the three pair partitions. This includes $q=2$. At $3$ the assumption rules out order three because the reduction kernel on $T_2E$ is pro-two. Any remaining element in a potentially good inertia image has order dividing four: the special-fibre automorphism groups in characteristics $2,3$ have two-parts of exponent at most four, including $Q_8$ in characteristic two. At true poles the Cartan restriction of the local Tate representation is scalar of sign type. These statements persist at every given layer.

At $p$ the minimal exponent $\delta=v_p(\Delta_{\min})$ is divisible by three since $3\mid v_pJ$. The actual residual correction in [R294 (294.4)–(294.5)](R294-cartan-scalars-hasse-vanishing-and-exact-inertia.md) therefore has order dividing four, and its Teichmüller lift is exactly the correction at the stated layer by R2118 (1). Global reciprocity now proves (2) just as for twelfth powers. At $p=1\bmod4$, reduction at the coefficient prime cannot have $j=1728$, whence $2v_p(c_6)=\delta$, so $\delta=0,6$ and its correction is a sign. At the other potentially good primes the Cartan inertia reduction lies in the determinant-one Cartan of order $p+1=2\bmod4$. It has no element of order three by the preceding argument, leaving only the scalars $\{\pm1\}$. The analogous argument needs no cube assumption at $p=1\bmod12$: the determinant-one Cartan order already has neither a factor three nor a factor four, and both $j=0,1728$ are ordinary at $p$, so $\delta=0,6$ without the cube assumption. This proves the square law.

## 4. The exact test at three and two consumers

Because a true pole cannot be three, write $v_3J\ge0$. For a cubic numerator the inertia hypothesis in §3 is exactly the following list:

$$
\begin{array}{c|l}
v_3J&\text{condition}\\ \hline
0&\text{all}\\
3,\quad U=J/27& U=2\bmod9\quad\text{or}\quad U=64\bmod27\\
3+3k,\ k\ge1,\quad U=J/3^{3+3k}&U=4\text{ or }-4\bmod9.
\end{array}

$$
At $v_3J=0$ there is a good quadratic twist by [R20 §6](R20-exact-quotient-field-and-small-unit-tests.md). Otherwise set $T=J/(J-1728)$. The two-torsion cubic can be taken as $f(x)=x^3-3Tx-2T$; the curve with this model has invariant $J$ and quadratic twist does not change its two-torsion. The inertia on its three roots has order prime to three precisely when one root belongs to the maximal unramified extension. An inertia subgroup of $S_3$ of order prime to three fixes a root, and such a fixed root suffices. For $k\ge1$, $x=3^k y$ gives $y^3-3^{k+1}ty-2t$ with $t=U/(3^{3k}U-64)\equiv-U\bmod9$. The unique possible residue root is $y_0=\pm1$, taken in $\mathbf Z$. Its derivative has valuation one. An unramified integral lift therefore requires $f_k(y_0)=0\bmod9$, equivalent to $2t=\pm1\bmod9$. This suffices already over $\mathbf Q_3$: replacing $y_0$ by $y_0+3z$ varies $f_k(y_0)/9\bmod3$ by a unit multiple of $z$, so it can be made zero modulo 27 and Hensel's lemma applies. For $k=0,\ U=-1\bmod3$, $T=-1\bmod3$ and the same proof at $y_0=1$ gives $1-5T=0\bmod9$, equivalent to $U=2\bmod9$. Finally if $k=0,\ U=1\bmod3$, put $e=v_3(U-64)>0$. The Newton polygon of $f$ for $e=1,2$ has a single length-three edge of nonintegral slope, ruling out an unramified root. For $e=3$ the polynomial in $y=3x$ is $y^3-27Ty-54T$ with separable reduction, and for $e\ge4$ the first edge has length one and gives a rational root. This exhausts the table.

If the hypotheses of §3 hold, every $p=1\bmod4$ is excluded in §1 when (1) holds, even if no information about $j_*$ is available: the square law already gives $\beta^2=1\bmod p^h$ and forces $J=1728\bmod p$. Another original application takes $0<J<1728$, $A$ a positive sixth power divisible by six, and $D=\pm2\bmod9$. Then $v_3J\ge6$ and $U=D^{-1}=\pm4\bmod9$, so the square law applies. Here $K=\mathbf Q(\sqrt{J(J-1728)})$; the root $u+u^{-1}=2-J/432$ is an $S$-unit supported only above true poles because $v_2J,v_3J\ge6$. Its reduction is a sign at every attained layer; the minus sign gives the ordinary invariant $1728$, hence $u=1\bmod p^h$ and $v_p(A)=v_p(J)\ge2h$ by $J=-432(u-1)^2/u$. In particular if $A=2^{6b}3^{6d}$, $b,d\ge1$, the entire family has surjective mod-$p$ representation for all $p>37,\ p=1\bmod4$. Nothing here bounds coefficients in all congruence classes or on all rational curves.
