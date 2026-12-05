# A common nonzero minor with four original columns and sixteen conditional local factors

Let $E:y^2=x^3+17$, $w=\int_O^P dx/(2y)$ and $g$ be the normalized original elliptic primitive. Write $F=t^{24}$ for $t=-x/y$. For a function $v$ on the formal group put
$$
 f^v_j(n)=(24n)_{\underline{4-j}}[w^{24n}]v(w)\quad(n\ge0),\qquad
 f^v_j(n)=0\quad(n<0),\qquad 0\le j\le4 .
$$
The four main functions throughout are $g(2^q w)$ for $q=0,1,2,3$, the pullbacks under the fixed endomorphisms $[2^q]$.

## The fixed rational matrix

Fix $M,\Delta\in\mathbb Z_{>0}$ with $8\Delta+2<M$ and set
$$
 S_j=[-4\Delta+j(M+\Delta),\,4\Delta+jM]\cap\mathbb Z .
$$
The physical row labels $(j,a)$, $a\in S_j$, have distinct second coordinates. Remove $(0,0)$, and write $R=30\Delta+4$ for the number of remaining rows. Set
$$
 L(j,a)=24a+j,\qquad C=\mathop{\rm lcm}_{(j,a)} |L(j,a)| .
$$
All remaining labels $L$ are nonzero. Use four main columns
$$
 U_{(j,a),q}=(C/L(j,a))^5 f^{g(2^q\,\cdot)}_j(a)
$$
and the $R$ auxiliary columns $V_{(j,a),a'}=f^F_j(a+1-a')$, one for each remaining physical position $a'$. For $\Delta$ sufficiently large, **there exists a choice of $R-4$ auxiliary columns which, with the four specified main columns, gives a nonzero rational determinant $D$**. Every such choice, including the same single nonzero choice, satisfies for all sufficiently large $p=24H+1$ with $M\le H\le M+\Delta$
$$
 v_p(D)\ge8,\qquad
 \Sha(E/\mathbb Q)[p^\infty]\ \text{infinite}\ \Longrightarrow\ v_p(D)\ge16 .
 \tag{1}
$$
The four extra integer multipliers in the main columns have combined logarithmic archimedean cost $O(M)$ across any determinant monomial. We give lower bounds in (1); the chosen nonzero minor can have further unconditional divisors.

For existence take four distinct fixed positive $n$ with $[w^{24n}]g\ne0$, available by [the infinite poles of the fourth subsequence](2026-12-05-nonzero-principal-hankel-minors-of-the-pure-fourth-subsequence.md). They belong to $S_0$ for all sufficiently large $\Delta$. On these rows the four main columns give a Vandermonde matrix at the distinct numbers $2^{24n}$ times nonzero row scalars. Meanwhile, ordering all second coordinates increasingly makes the auxiliary matrix lower triangular. Its diagonal at type $j$ is $(24)_{\underline{4-j}}$, since $t=w+O(w^2)$ and $F$ starts with $w^{24}$. Its columns span the full row space over $\mathbb Q$, so the four independent main columns can be completed with auxiliary columns. Both the matrix and the choice can be made before any splitting place is used.

## Integral row operations throughout the window

For the proof first use a rationally rescaled matrix with bare main columns $f^{g(2^q\,\cdot)}_j(a)$ and auxiliary columns $L(j,a)^5 f^F_j(a+k)$ with $k=1-a'$. The determinant of the displayed matrix defining $D$ is its rescaled determinant times $C^{20}/\prod L(j,a)^5$. For any window prime the four divisible labels are precisely $L(j,jH)=jp$ for $1\le j\le4$. Indeed each $jH$ belongs to $S_j$, the type-zero absolute labels are $<p$, and for $j>0$ one has $0<L<5p$ and $L\equiv j\bmod24$. A multiple of $p\equiv1\bmod24$ in that range with this residue must be $jp$. Thus $v_p(C)=1$, $\sum v_p(L)=4$ and the displayed determinant multiplier is a local unit.

Use $e=p-1$ and the ordinary CM Frobenius generator $\pi$, with $\pi\bar\pi=p$. At fine position $i$, for an untagged source $v$ and a column shift $k$ write
$$
 X_j^v(i,k)=\bar\pi^{-j}(jp)!\,f_j^v(i+jH+k),\qquad
 E_m^v(i,k)=p^{-m}\sum_{j=0}^m(-1)^{m-j}\binom mj X_j^v(i,k).
$$
For $d=24(i+k)<p$, the values $X_j$ at $j=0,\ldots,4$ are represented modulo $p^4$ by a polynomial in $j$ whose degree-$b$ terms have a factor $p^b$. In particular all prefixes $E_m$ are integral. This holds for each of the four main pullbacks and $F$. Here is the verification for arbitrary negative $d$ as well. All five sources are integral formal functions at $O$ away from fixed primes. In the integral formal multiplicative coordinate their bounded measures satisfy $D^Nv(O)=\mathfrak b^N\int_{\mathbb Z_p}x^N\,d\mu_v$ and the [finite-period identity](2026-12-05-the-finite-weil-pairing-and-the-original-log-lattice.md) gives $\mathfrak b^e/\bar\pi\in1+p\widehat{\mathcal O}^{\rm nr}$. On units, the expansion of $(\mathfrak b^e x^e/\bar\pi)^j$ in powers of $(\mathfrak b^e x^e/\bar\pi-1)$ gives the stated filtration for the unit integrals, with the additional factor $\mathfrak b^d x^d$ allowed also for negative $d$. At $N=d+je\ge4-j$ the factorial multiplier converting the moment to $X_j$ is $(jp)!/(jp+d-4)!$. If $d\ge4$, this is the inverse of $\prod_{u=1}^{d-4}(jp+u)$, and $d<p$ makes every constant $u$ a unit. If $d\le0$, it is the polynomial $(jp)_{\underline{4-d}}$, which also vanishes on the physical zero entries $N<4-j$. For $N>0$ one has $N\ge24$ and omitting nonunits costs at least $p^4$. At $N=0,j=4$ the multiplier $(4p)!$ already absorbs $p^4$, without a requirement on the unit mass of $F$. This proves the claim. See [the two-sided difference](2026-12-05-five-fixed-hankel-rows-and-a-two-sided-fourth-difference.md) and [the common prefix window](2026-12-05-integral-full-minors-for-a-common-five-row-window.md).

For a row $(m,a)$ put $i=a-mH$ and take the prefix on its five or fewer physical predecessors $(j,i+jH)$. They lie in their required $S_j$, since $M\le H\le M+\Delta$. The removed row contributes identically zero in the rescaled matrix, by its tag and the zero main entries. The shift condition holds since $i\le4\Delta$, $k\le1+4\Delta$. The same prefixes for the tagged source are integral: at the $j$th predecessor its tag is $(24i+jp)^5$, another polynomial whose degree-$b$ term has a factor $p^b$. The triangular left transformation taking raw rows to prefixes has diagonal $\bar\pi^{-m}(mp)!/p^m$, a unit at every remaining row. Hence it preserves the determinant valuation. All transformed rows are integral.

## The four central rows

The rows $(m,mH)$ for $1\le m\le4$ have $i=0$. Under an infinite whole usual primary group the original shifted Mellin branch $\mathcal M(k)$ vanishes at $k=0$ to order at least four. Unconditionally its order is at least two. These are the actual ordinary base Selmer comparisons in Coates–Liang–Sujatha, *The Tate–Shafarevich group for elliptic curves with complex multiplication* (2009), Theorem 2.5, Proposition 2.6 and equations (31)–(33), (37), with the rank and parity of this particular curve. The analytic branch and the comparison at positive multiples of $e$ are those of [the four original samples](2026-12-05-four-original-elliptic-samples-for-the-complete-test.md) and [R1142](../results/R1142-the-original-fourth-digit-is-a-ramified-elliptic-unit-logarithm.md). [CLS, pp. 7–10](https://arxiv.org/pdf/0901.3832)

At $i=0$, all the tagged auxiliary entries of prefix $m$ belong to $p^{5-m}$ by the integral $X_j$ and $L(j,jH)^5=(jp)^5$. The physical scaled main summands are
$$
 \bar\pi^{-j}(jp)_{\underline4}\,2^{qje}D^{je}g(O)\quad(1\le j\le4).
$$
In the infinite-primary case the original moments $D^{je}g(O)$ are all in $p^4$, so each main entry also lies in $p^{5-m}$. These four row factors already give $4+3+2+1=10$.

To keep the additional information, divide these same four prefix rows by $p^{5-m}$ and undo the signed binomial difference matrix on $j,m=1,\ldots,4$; the $j=0$ summands were zero. This last matrix is unit lower triangular. Divide the resulting $j$th row by the unit $j^5$. The four rows now consist of the bare auxiliary values $X_j^F(0,k)$ and main values
$$
 Y_{j,q}=
 \prod_{u=1}^3(jp-u)\,
 (\mathfrak b^e/\bar\pi)^j\,2^{qje}\,
 \frac{\mathcal M(je)}{(pj)^4}\,(1-\pi^{je+1}/p)^{-1}.
 \tag{2}
$$
The valuation of the original determinant equals ten plus the valuation of this new determinant. All other rows remain integral.

Call a column on these four rows filtered to precision three if modulo $p^3$ it has the form $\sum_{b=0}^2 p^b Q_b(j)$ with $\deg Q_b\le b$ and integral coefficients. For $r\le4$, every $r$-row minor of $r$ such columns is divisible by $p^{r(r-1)/2}$. Indeed expand using the integral basis of monomials $1,j,j^2$ and the $p^3$ remainders. At most one independent vector comes from degree zero, at most two from degrees up to one, and at most three from degrees up to two. A nonzero wedge therefore costs at least $0+1+\cdots+(r-1)$. The same argument applies if other columns in the determinant are only integral. The auxiliary columns are filtered by the proof of prefix integrality.

For $s=2$ unconditionally, and $s=4$ under the infinite-primary hypothesis, $\mathcal M(je)/(pj)^s$ is filtered. In fact $\mathcal M(k)=\int_{\mathbb Z_p^\times}\langle x\rangle^k\,d\mu$, so the coefficient of $k^n$ has valuation at least $n-v_p(n!)$ and all coefficients of degree $<s$ vanish. Division by $(pj)^s$ at $k=je$ leaves degree $n-s$ with coefficient divisible by $p^{n-s}$ for $n=s,\ldots,s+2$. For $n\ge s+3$ one has $n-v_p(n!)\ge s+3$ for all sufficiently large $p$, by the factorial valuation formula. All factors outside this quotient in (2) are filtered: the exponential bases belong to $1+p\widehat{\mathcal O}^{\rm nr}$, the polynomial product has the required degrees, and the Euler factor is one modulo arbitrarily prescribed fixed precision for $p$ sufficiently large. We can work in this unramified completion without changing valuations of the rational determinant.

For $s=4$ all columns satisfy the filtration on the four rows. Expanding the determinant on these rows gives the extra six factors and hence the second bound in (1). For $s=2$, first replace the four columns indexed by $q$ by their successive differences in $q$ starting at zero, a unit triangular column change. The resulting column numbered $d$ in (2) contains $(2^{je}-1)^d$. The quotient $(2^{je}-1)/(pj)$ is filtered, by expanding $\exp(j\log(2^e))$ and using the same factorial bound. Thus columns $d=0,1$ have valuations at least $-2,-1$ on the four rows, respectively, and columns $d=2,3$ are filtered there. The other rows stay integral. A four-row minor involving both exceptional columns gains at least one factor from its other two filtered columns and so has valuation at least $-2$. A minor involving just one exceptional column gains at least three factors from its other three columns. One involving neither gains at least six. Laplace expansion on the four rows now gives the first bound in (1).

## Arithmetic size of the multipliers

All $|L|$ are $O(M)$, so $\log C\le\log\operatorname{lcm}(1,\ldots,\lfloor cM\rfloor)=O(M)$ by the classical Chebyshev bound. Each multiplier $(C/L)^5$ is an integer of absolute value at most $C^5$. In every term of the determinant their combined absolute value is at most $C^{20}$. Positive indices governing the four dilations are also $O(M)$; thus their total archimedean contribution is at most $\exp(O(M))$. The auxiliary entries have no integer tag in the displayed matrix.

For a coarse absolute bound, the original and auxiliary germs are analytic on a fixed disc about $w=0$, so their Taylor coefficients through degree $O(M)$ are bounded in absolute value by $\exp(O(M))$ by Cauchy's formula. The falling factorials are $O(M^4)$. Thus $\log^+|D|=O(RM+R\log(R+1))$. At the finite places one may clear the unnormalized Taylor coefficients by $N!$ times fixed exponential factors up to $N=O(M)$: the integral Weierstrass parameter at $O$ makes $D_\varpi$ an integral derivation outside a fixed denominator, and a fixed rescaling of the parameter and derivation handles those finitely many primes. Explicitly, for either rational germ choose $A\ge1$ such that its expansion in $t=A u$ and that of $D_\varpi t$ there have integral coefficients after a fixed scalar. Then $A' D_\varpi$ preserves $\mathbb Z[[u]]$ for a fixed $A'$, and the derivatives through degree $N$ have common denominator at most a fixed constant times $(A')^N$. Division by the factorials adds at most $N!$. This gives the coarse determinant logarithmic denominator bound $O(RM\log(M+2))$.

The rank argument selects one actual minor but gives no upper bound on its unconditional local valuation below twenty. For instance, retaining auxiliary pivots away from suitably chosen early rows can leave all four central tags in the determinant. Even the sixteen local factors established here supply no strict common product-formula budget. Producing an appropriate nonzero minor with sufficiently small archimedean size and controlled remaining denominators is open.