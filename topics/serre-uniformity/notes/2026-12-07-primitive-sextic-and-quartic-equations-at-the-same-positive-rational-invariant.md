# Two primitive generalized Fermat equations for a positive rational invariant

Assume $E/\mathbf Q$ is non-CM, $p>37$ is exceptional, $0<J=j(E)=m/n<1728$ with $n>0$ and $\gcd(m,n)=1$. Put $m'=1728n-m$, let $k$ be the sign field of the original two-torsion, and let $K$ be the imaginary quadratic quotient of the original $p$-Cartan normalizer. All fields in the hypotheses refer to this same $E$. Write $[a]$ for the rational square class of $a\ne0$. R2 gives $n=B^p$ for a positive integer $B$ prime to $6p$. Also $[k]=[-m'n]$, where a quadratic field is represented by its defining square class.

## 1. The sextic equation and the exact original quotient at two

Suppose $[k]=[-3n]$, and for a positive squarefree integer $d$, suppose $m/(27d)$ is a rational sixth power. Then there are positive integers $x,y,B$ satisfying
$$
m=1728d y^6,\qquad m'=1728x^2,\qquad x^2+d y^6=B^p.
\tag{1}
$$
Here $x,dy,B$ are pairwise coprime, $B>1$, and $(B,6p)=1$. The two possibilities for the actual field $K$ are as follows.

* If $d$ and $y$ are odd, then $4\mid x$, $K=\mathbf Q(i)$ and $p\equiv3\bmod4$.
* In every other surviving case $K=\mathbf Q(\sqrt{-3})$. For even $d$, $2\mid y$. For odd $d$ in this second case, $4\mid y$.

Also $d>1$ forces $p\equiv2\bmod3$. This last condition follows from the actual numerator cube theorem R15 and $[m]$ modulo cubes in (1).

Indeed $m'=3v^2$ and $m=27d w^6$ with $v,w$ integral: all prime valuations of $27d$ are less than six. Substituting gives $3\mid v$ and $64n=(v/3)^2+dw^6$. The odd ramification of $K$ is contained in that of the two-torsion sign by R1318. Each $q\mid n$ is potentially multiplicative and unramified in $K$ by R2, and $p$ is unramified in $K$ by R15. Thus $K$ is one of the four imaginary quadratic fields of square class $-1,-2,-3,-6$. None splits at 2. If $w$ were odd, $v_2(J)$ would be zero when $d$ is odd, which forces 2 to split by R20, or one when $d$ is even, excluded by R2102. Hence $w=2y$ and $8\mid v/3$, giving (1). If a prime divides both $x$ and $dy$, then it divides $B$ and $m$, a contradiction. Likewise primes dividing $B$ divide neither $x$ nor $dy$. Both summands are positive.

For even $d$, $v_2(J)=7+6v_2(y)$. Valuation 7 is excluded; each remaining possibility is at least 13 and is not divisible by three. The dyadic table R2102 makes $K_2$ unramified in this row. The only unramified completion among the four fields is that of $\mathbf Q(\sqrt{-3})$. For odd $d$ and $2\mid y$, valuation 12 forces 2 to split and is impossible. The surviving valuations $6+6v_2(y)\ge18$ are in the unramified row. For $d,y$ odd we have $2\mid x$, $v_2(J)=6$. Set $u=\sqrt[3]{J}/4$ in $\mathbf Q_2$. The cube map on the odd classes modulo 8 is the identity. Thus $u\equiv 3d/(x^2+d)\bmod8$, equal to $3$ if $4\mid x$ and to $7$ otherwise. R2102 gives the local class $[-3(u^2+3u+9)]$. The two residues are respectively $7,3\bmod8$. Of the four global fields only $\mathbf Q(i)$ has either local class, namely $7$. As $p$ is inert in $K$, the claimed congruence follows.

The identity $[c_4(E)]=[(J-1728)/J]=[-d]$ follows from $J=c_4^3/\Delta$ and $J-1728=c_6^2/\Delta$. The hypotheses in this section concern the numerator as well as this square class. They allow arbitrary prime support in $x,y$ and in the original denominator.

## 2. A fourth-power condition on the same curve

Suppose instead that $m'/108$ is a rational fourth power. Put $d=\operatorname{sf}(m/108)>0$, the squarefree integer representing this square class. Then
$$
m'=1728v^4,\qquad m=1728d u^2,\qquad v^4+d u^2=B^p,
\tag{2}
$$
with positive integers $v,u,B$, $B>1$, $(B,6p)=1$, and $v,du,B$ pairwise coprime. In particular the four-field list before the dyadic analysis in §1 still applies.

All prime valuations of 108 are smaller than four, so $m'=108w^4$ for an integer $w$. Now $m/108=16n-w^4$ is an integer and equals $dt^2$. Also $[k]=[-3n]$. If $w$ were odd then $d,t$ would both be odd, so $v_2(J)=2$, which is excluded by R2102. Hence $w=2v$ and $16\mid dt^2$ forces $4\mid t$ since $d$ is squarefree. Substitution with $t=4u$ gives (2). The coprimality follows directly from $(m,n)=1$, as in (1). This construction uses the original $p$-exception to force $n=B^p$ and $v_2(J)\ne2$. It requires no Galois-image assertion about an elliptic curve with invariant $1728-J$.

## 3. Exclusions valid for the original invariant

The following entries give sufficient conditions for excluding (1), throughout with $p>37$.

| $d$ | Additional condition sufficient for exclusion |
|---|---|
| $1,2,3$ | every $p>37$ |
| $5$ | $p>499$ |
| $6$ | $p>563$ |
| $7$ | $p\ge337$ and $p\equiv5\bmod12$ |
| $11$ | $p\ge557$ |
| $13$ | $p\ge3491$ |
| $15$ | $p\ge743$ |
| $19$ | $p\ge1031$ |
| prime $d\equiv19\bmod24$ and $(h(\mathbf Q(\sqrt{-d})),6)=1$ | $p$ sufficiently large for that $d$ |

For $d=1$ use Bennett–Chen, *Multi-Frey $\mathbf Q$-curves and the Diophantine equation $a^2+b^6=c^n$*, Algebra Number Theory 6 (2012), Theorem 1. For $d=2$ and $6$ use [Pacetti–Villagra Torcomian, final author version, Theorems 8.1–8.2, pp. 33–34](https://arxiv.org/pdf/2007.11486#page=33). Their thresholds are $p>5$ and $p>563$ respectively. For $d=3$ the only nontrivial primitive solutions with exponent at least three are $(\pm47,\pm2,\pm7,4)$ by [Koutsianas, Theorem 1, p. 1, final v4](https://arxiv.org/abs/1805.07127).

For the other explicit rows use [Golfieri Madriaga–Pacetti–Villagra Torcomian, §§3.2, 3.4, 3.6–3.11, pp. 9–14](https://arxiv.org/pdf/2109.07291#page=9). For $d=11$, both $x,y$ units at 3 would give $3\mid B$, since $11\equiv-1\bmod3$. Thus their condition $3\mid xy$ is automatic. For $d=15$, $B$ odd forces $2\mid xy$, which is one of the alternatives of Theorem 3.7. Theorem 3.4 for 7 allows $p\equiv5,7\bmod12$; R15 leaves only the first. Theorems 3.6 and 3.8 give the rows for 13 and 19.

For 5, the equation treated in that paper is (1) of its introduction with exponent six, and the proof in §3.2 eliminates all the non-CM systems of its sixth-power Frey curve for $p>37$. The displayed statement Theorem 3.3 in that preprint prints $y^5$; here the input is the sixth-power calculation in the proof. To remove the CM systems, use [Pacetti–Villagra Torcomian, Theorem 5.2, p. 28](https://arxiv.org/pdf/2007.11486#page=28) with their final value $N_5=499$. A prime $q\mid B$ exists and satisfies $q\nmid6dxy$. In $\mathbf Q(\sqrt{-d})$ the factors $x\pm y^3\sqrt{-d}$ have product $B^p$ and have disjoint support over $q$. At a prime of the factor $x+y^3\sqrt{-d}$ the Frey model of that paper has $a_1=6y\sqrt{-d}$ a unit and $a_3=-4d(x+y^3\sqrt{-d})$ in the maximal ideal, with $a_2=a_4=a_6=0$. Its discriminant vanishes and $c_4=a_1^4-24a_1a_3$ is a unit. This is genuine multiplicative reduction at a prime of residue characteristic greater than three, as required in Theorem 5.2. A CM newform has projectively dihedral or abelian residual image there, incompatible with the resulting large projective image for $p>499$. The same multiplicative place is available for every $d$ in (1). The last row of the table uses the final statement [Golfieri Madriaga–Pacetti–Villagra Torcomian, Rev. Mat. Iberoam. 41 (2025), Theorem 3.24, p. 1920](https://ems.press/content/serial-article-files/51080#page=24). Its class number belongs to the auxiliary field $\mathbf Q(\sqrt{-d})$.

For (2) the corresponding fixed-coefficient exclusions are:

| $d$ | Additional condition sufficient for exclusion |
|---|---|
| $1,2,3$ | every $p>37$ |
| $5,6,7$ | respectively $p>499,\ p>563,\ p>349$ |
| prime $d\equiv3\bmod8$ with $3\nmid h(\mathbf Q(\sqrt{-d}))$ | $p$ sufficiently large for that $d$ |

For $d=1,2$ use [Bennett–Ellenberg–Ng, Theorem 1, p. 1](https://www.cs.uleth.ca/~nathanng/RESEARCH/BeElNgdraftFINAL.pdf): the possible exponent 5 for $d=2$ does not occur here. For $d=3$ use [Pacetti–Villagra Torcomian, §7.0.1, p. 30](https://arxiv.org/pdf/2007.11486#page=30), which deduces nonexistence for $p>17$ from the Dieulefait–Jiménez Urroz calculation and Koutsianas, Proposition 5.4. For $5,6,7$ use Theorems 7.1–7.3 of the same paper, pp. 31–33. The asymptotic row follows from [Golfieri Madriaga–Pacetti–Villagra Torcomian, Theorem 3.23, pp. 1919–1920](https://ems.press/content/serial-article-files/51080#page=23).

The two asymptotic bounds depend on the chosen squarefree coefficient. The two exact primitive reductions and the local field classification were proved without bounding $d$. The $d=1$ sextic row also follows from the earlier negative-square $c_4$ result with cube numerator. Neither reduction requires a chosen integral Weierstrass model with coprime short coefficients.
