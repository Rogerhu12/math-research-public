# A nontriple valuation away from six and all matched Eisenstein levels

**Proved, with a finite certified class-group computation.** Keep the [actual three-line character and common Eisenstein marking](R2119-the-actual-three-line-character-excludes-all-coefficient-supported-noncube-classes.md). In particular the original $E/\mathbf Q$ is non-CM, the sign of its full two-division field and the rotation field of the marked primes are both $\mathbf Q(\sqrt{-3})$, and the comparison with a single $A_c$ is on $2P$, where $P>1$ is the product of the marked powers at primes $p>37$, $p\equiv2\bmod3$. For $J=j(E)\notin\mathbf Q^{\times3}$ one has
$$
                    \exists\,l\nmid6P:\quad 3\nmid v_lJ.                \tag{1}
$$
In particular the required additional prime of the preceding theorem cannot be supplied by two and three alone. As there, one may use all individually matched powers together under the stated companion uniqueness hypotheses.

## Reducing the original data

Suppose instead that $S=\prod_{3\nmid v_l J}l$ divides $6\operatorname{rad}(P)$. The previous theorem already rules out $S\mid6$ and $S\mid\operatorname{rad}(P)$. Put $F=\mathbf Q(\sqrt[3]J)$ and use the nontrivial block character $\chi$ of the four original three-lines as in that theorem. For $v_3y\le0$, its ordinary case gives $P^2<24S$, hence $P<144$. For $v_3y>0$, its ramified case has $3\nmid S$ because $1-y^2$ is a local cube, so $S\le2P$. Formula (6) of the preceding theorem implies
$$
  1\le\sqrt{24}\left(\frac{3}{2P}+
              \frac{2^{2/3}P^{-1/3}+2^{1/3}P^{-2/3}}{\sqrt3}\right).
$$
For $P\ge216$ the right side is strictly less than one, by substitution of 216 and monotonicity. Thus $P<216$ in both cases. Since its prime factors exceed 37, $P$ is a single prime $p$.

We must have $p\mid S$, and at least one of $2,3$ divides $S$. Replacing the defining cube class by its square if needed, write $F=\mathbf Q(\sqrt[3]b)$ with $b=2^i3^jp$, $0\le i,j\le2$, $i+j>0$. Both complementary classes give the same field and the following tests depend only on this field, $p$ and the conductor case. In the ordinary case retain only $p<24\cdot 2^{[i>0]}3^{[j>0]}$. In the ramified case require $j=0$, $b\equiv\pm1\bmod9$ for the linear completion at three. This covers every possibility, allowing overlap between the cases.

## Classes that must be killed

Use the ordinary class group in the first case and the finite ray class group modulo $3\mathcal O_F$ in the second. No real place is included because the real character is trivial. The latter modulus is a multiple of the conductor $\mathfrak t_1\mathfrak t_2$ of the second case. We give sufficient tests for $\chi$ to be positive at **all** primes above a rational prime $q$ outside the modulus.

* The primes over two and every $q\mid b$ are split by the preceding local calculation, as is three in the ordinary case.
* At any negative prime above a remaining $q$, that same proof gives $q\ge5$, good models for the common twist, a rational three-point on the target, no Frobenius-fixed three-line on the source, and a nonzero difference of the two integral traces divisible by $p$. Each trace has absolute value at most $B_q=\lfloor2\sqrt q\rfloor$. Thus $2B_q\ge p+1$ by parity, so $16q\ge(p+1)^2$ is necessary.
* If $q\equiv2\bmod3$, the target trace is zero by bijectivity of cubing. Thus $4q\ge p^2$ is necessary.
* If $q\equiv1\bmod3$, projective Frobenius on the four three-lines is even since its determinant is a square modulo three. With no fixed line it is a double transposition. Its matrix has projective order two and is nonscalar, hence has trace zero modulo three by Cayley–Hamilton. The target coefficient $W^{4s}$ in the common twist is a unit square. For a primitive root $g\bmod q$ all unit square sextic classes are represented by $1,g^2,g^4$. For at least one of the three curves $Y^2=X^3+g^{2e}$, $e=0,1,2$, the trace must therefore agree modulo $p$ with a multiple of three in $[-B_q,B_q]$.

The script takes primes $q\le\lfloor p^2/4\rfloor$, omitting three for the ray case, and uses only primes forced positive by these tests. This cutoff need not capture every forced prime. In any cyclic decomposition of the chosen class group, the vector of coordinate parities on the even-order factors represents exactly the class modulo twice the group. A nonzero quadratic character cannot kill a spanning set of these vectors. In particular, when the initial dimension is zero the case is already impossible.

## Reproduction

The source is [serre-three-line-small-support.gp](../scripts/serre-three-line-small-support.gp) at commit `4d4c91c3d9b45af742e8edbe5af8cf8c3f9fd00c`. Run with PARI/GP 2.17.3 via `gp -q -f topics/serre-uniformity/scripts/serre-three-line-small-support.gp` (no further arguments). For each surviving field the script calls bnfinit and requires bnfcertify to return one. The ordinary class coordinates are obtained with bnfisprincipal; the ray groups and coordinates use bnrinit and bnrisprincipal. All indicated rational primes are decomposed by idealprimedec until the selected vectors span. Ranks are over the field of two elements.

[Public Actions run 48519186018, job 149057123104](https://github.com/Rogerhu12/math-research-public/actions/runs/48519186018/job/149057123104) certified 72 fields, covering 74 field/conductor cases. Every case had full span; none remained unresolved. The SHA-256 of the script's standard output is `e733aa036eda70a5b7d203c3d3bf4c9d06be1d3e136e3afd57c0a31ef5e91c5f`. Thus all possibilities contradict nontriviality of the actual character, proving (1). This finite calculation does not impose a bound on the original denominator or search over original curves.
