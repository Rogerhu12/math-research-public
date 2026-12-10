# A pole-free odd witness for a single actual normalizer coefficient

**Proved.** Let $E/\mathbf Q$ be non-CM, let $p>37$ be an actual exceptional prime with attained nonsplit-normalizer level $W=p^h$, and let $K$ be its actual imaginary quadratic quotient. Let $F$ be the sign field of the permutation of the three nonzero points of $E[2]$, allowing $F=\mathbf Q$. Put $I=\mathbf Q(i)$, $T=FI$, $D=|\operatorname{disc}F|$, with $D=1$ in the trivial case. Write $n$ for the number of distinct denominator primes of $j(E)$.

**Theorem.** If $K\not\subset T$, then effectively
$$
                    W\le 2^{22}(1+n)^2\sqrt D .
$$
For $F=\mathbf Q$ or $I$ one has $W\ll1+n$ if $K\ne I$. All pole orders are allowed. If $n<(W-1)/16$, the witness is an odd rational prime $r\ll (1+n)^4D$ of potentially good reduction, with a good-model Frobenius over $\mathbf F_r$ of nonzero trace divisible by $W$.

Here are the field exceptions precisely. The field $I$ always lies in $T$. For imaginary $F\ne I$, its only other imaginary quadratic subfield is $F$. For real quadratic $F$, the only other one has character $\chi_F\chi_{-4}$. When $T=I$ there is just $I$.

## A detecting ray ideal prime to the poles

At a true pole $q$, the Tate representation up to quadratic twist preserves a primitive line. The coefficient $p$ is potentially supersingular, hence is not a pole. The quotient of inertia in the normalizer is trivial at $q$: scalar twists lie in the Cartan and the pro-$p$ unipotents have trivial quadratic quotient. An outside Frobenius has trace zero and hence $q\equiv-1\bmod W$. A Cartan Frobenius preserving a primitive Tate line is scalar: a primitive generator is a unit of the unramified quadratic coefficient algebra, so multiplication preserving its rational line is by a rational scalar. The eigenvalues $1,q$ up to a common sign give $q\equiv1\bmod W$. Every pole thus has $q\ge W-1$. If $n\ge(W-1)/16$, both claimed estimates follow directly. Assume $n<(W-1)/16$.

By the [original simultaneous field theorem](R2118-effective-simultaneous-Cartan-fields-from-the-original-two-division-sign.md), every odd prime ramifying in $K$ ramifies in $F$. At such a prime the two ramified quadratic characters have unramified product; base change to $T$ kills the common inertia. At a dyadic completion $1+8\mathcal O_{T_v}$ consists of squares. There are no real places. Hence the nontrivial extension $KT/T$ is detected by a character of the ordinary ray class group modulo $8\mathcal O_T$.

Represent the inverse of a negative ray class by an integral ideal $\mathfrak b$ prime to two and to all poles, possible by the prime ideal theorem for ray classes. No size bound for $\mathfrak b$ is used. Choose $\gamma_0\in\mathfrak b$ congruent to one modulo eight, using coprimality at two. For $\gamma\in\gamma_0+8\mathfrak b$, the odd integral ideal $(\gamma)\mathfrak b^{-1}$ stays in the negative class.

For $[T:\mathbf Q]=4$ take the two complex embeddings restricting to the identity on $I$ and the Gaussian basis $\alpha,\beta$ of $\mathfrak b$ from the linked theorem. Here is the bound needed for both coefficients. Write $\Delta=\sqrt{\operatorname{covol}(\mathfrak b)}$ with the ordinary product Lebesgue measure; $\Delta^2\le D\,N\mathfrak b$ by the biquadratic discriminant formula. Minkowski and division by the Gaussian coordinate gcd give a primitive $\beta$ with $|\beta_1\beta_2|\le4\Delta$. Extend to a Gaussian basis (the Gaussian integers are a PID), and subtract a Gaussian multiple of $\beta$ from $\alpha$ in the first embedding to arrange $|\alpha_1|\le|\beta_1|$. The absolute complex determinant is $\Delta$, so $|\beta_1\alpha_2|\le5\Delta$. This also covers lattices with very different successive minima. For $|u|,|v|\le R$, both embeddings together yield
$$
  |(u\alpha_1+v\beta_1)(u\alpha_2+v\beta_2)|\le18 R^2\Delta,\qquad
  N((u\alpha+v\beta)\mathfrak b^{-1})\le324R^4D .
$$

Reduce the two Gaussian coefficients of $\gamma_0$ modulo eight so their absolute values are less than six. Add $8j$ independently to their four rational integer coordinates with $0\le j<M=16(n+1)$. All resulting coefficients have modulus at most $R=200(n+1)$. At a prime ideal above a pole $q$, the linear function of these four choices giving $\gamma\bmod\mathfrak q$ has a nonzero coefficient: $\mathfrak b$ is prime to $q$ and eight is invertible. Fixing the other coordinates leaves at most one residue class of a rational integer modulo $q$, even in residue degree greater than one. Thus the fraction giving zero is at most $1/q+1/M$. The union over the at most four primes over each pole has fraction at most $4n/(W-1)+4n/M<1/2$. Take a remaining $\gamma$, nonzero by its dyadic congruence. Its negative ray ideal is prime to all poles and has norm at most $324(200(n+1))^4D$. For $T=I$ instead write $\mathfrak b=(\beta)$; reducing the two coordinates of $\gamma_0/\beta$ and using the same grid gives an ideal of norm at most $(200(n+1))^2$.

## The good-model Frobenius on the original curve

Some prime ideal of this odd ideal has negative sign. At its underlying rational prime $r$ use $\chi_K$ if unramified, and otherwise the unramified rational local character $\chi_K\chi_F$ having the same restriction to $G_T$. Rational residue degree two would square its value to one; the local residue degrees in $T$ divide two. Thus the prime has degree one, $r\equiv1\bmod4$, $r\ge5$, and $r$ is not a pole. Choose a degree-one Frobenius lift in $G_T$ with the detected negative sign. After adjoining the lift to the kernel of the finite geometric inertia on the good model, the resulting open local subgroup has full residue image and good reduction. Its trace $a$ is the trace of a good fiber over $\mathbf F_r$. The lift fixes $F$; on binary torsion a three-cycle gives odd trace, while the identity gives $4\mid 1+r-a$, hence $a\equiv2\bmod4$. Thus $a\ne0$. The coefficient cannot equal $r$, since the degree-one supersingular trace at $p>3$ is zero. Its negative quotient sign gives $W\mid a$. Hasse and the ideal norm bounds prove the theorem.

Finally the Tate inertia criterion gives $p\mid-v_q(j)$ at every pole. Hence the absolute logarithmic rational height satisfies $h(j)\ge np\log(p-1)$. On any branch with $h(j)\ll_\epsilon p^{1+\epsilon}$, the theorem gives $D\gg_\epsilon p^{2-\epsilon}$ under the stated field condition, by taking a smaller input tolerance.
