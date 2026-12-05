# A fixed one-sided calibration and a minimal border at the original fourth digit

Let $E:y^2=x^3+17$, let $w$ be the Abelian coordinate with $dw=dx/(2y)$ and $w(O)=0$, and put $D=d/dw$. The original Weber function $g$ is regular at $O$, satisfies $g(O)=0$, and has expansion $g(w)=\sum_{n\ge0} b_n w^{6n}$. At an ordinary prime the construction below expresses one additional central divisibility as divisibility of a bordered determinant. Its auxiliary germ is fixed on the complex uniformizing plane. The determinant and its five-term shifts still depend on the prime.

## Integral entries of the original block

Take a sufficiently large good prime $p\equiv1\pmod{24}$, write $e=p-1=24H$, and choose the original CM Frobenius generator $\pi$ at the selected place, so $\bar\pi$ is a unit. We use $v(p)=1$. For an analytic germ $a$, set $G_n(a)=D^n a(O)$ for $n\ge0$. For $d\in24\mathbb Z$, $-e+4\le d\le e-4$, define the finite stencil
$$
 S_p(a;d)=\sum_{j=0}^4(-1)^{4-j}{4\choose j}\bar\pi^{-j}
 \frac{(jp)!}{(jp+d-4)!}\,G_{d+je}(a).
$$
An unavailable derivative or a negative denominator factorial means the whole term is zero. For $d=24r$ this is a linear combination of five fixed coefficient rows
$$
 n\longmapsto(24n)_{\underline{4-j}}[w^{24n}]a(w)
$$
at $n=r+jH$, with respective multipliers $(-1)^{4-j}{4\choose j}\bar\pi^{-j}(jp)!$. Here $(x)_{\underline{k}}=x(x-1)\cdots(x-k+1)$. The formula continues to hold when $d+je$ is present but smaller than $4-j$.

For the original $g$ the whole stencil lies in $p^4$ throughout this range. We include the integrality argument because the upper-left block below uses the quotient by $p^4$. The [five-row stencil](2026-12-05-five-fixed-hankel-rows-and-a-two-sided-fourth-difference.md) also admits [nested integral full minors](2026-12-05-integral-full-minors-for-a-common-five-row-window.md). The [raw moment formula](2026-12-05-raw-original-hankel-operations-and-their-conditional-blocks.md) gives
$$
 G_n(g)=b^n\int_{\mathbb Z_p}x^n\,d\mu(x)
 \qquad(6\mid n,\ n\ge0),
$$
where $b$ is the ordinary formal period and $b^e/\bar\pi\in1+p\mathcal O$ in the unramified coefficient ring. For $d>0$ set $k=d-4$. The factorial quotient is
$$
 \frac1{k!}\prod_{t=1}^k(1+jp/t)^{-1}.
$$
Every $t$ is a unit. Modulo $p^4$ this expression is a polynomial in $j$ whose degree-$i$ coefficient is divisible by $p^i$. For a unit $x$, the same statement holds for $(b^e x^e/\bar\pi)^j$ on $j=0,\ldots,4$ by its binomial expansion through degree three. Their product has zero fourth difference modulo $p^4$. Nonunits contribute zero modulo $p^4$ because $d\ge24$. For $d\le0$ the factorial quotient is the integral polynomial $(jp)_{\underline{4-d}}$; its value at $j=0$ vanishes. The same fourth-difference argument applies to the units after factoring out $b^d x^d$. The remaining nonunit moments have exponent $d+je\ge4$ for $j\ge1$.

If the whole usual $p$-primary Tate–Shafarevich group over $\mathbb Q$ is infinite, the [original rank, parity and Mellin comparison](../results/R1138-the-original-fourth-digit-as-a-self-dual-etale-torsion-sum.md) gives $G_{je}(g)\in p^4\mathbb Z_p$ for $1\le j\le4$. At $d=0$ each of their factorial multipliers contains $jp$. Thus
$$
 S_p(g;0)/p^4\equiv0\pmod p.
$$

## A fixed one-sided block

Use the rational local parameter $t=-x/y=w+O(w^2)$, choose $f=t^{24}$ and put
$$
 F(w)=w^4D^4f(w).
$$
This is a fixed meromorphic germ on the uniformizing plane, with poles over a fixed finite set on $E$. The factor $w^4$ is kept as an ordinary polynomial on the plane. For every $N\ge0$,
$$
 G_N(F)=(N)_{\underline4}G_N(f).
$$
All $G_N(f)$ are integral at a good prime where $f$ is regular along the identity section. In the special fibre $D^p=\bar\pi D$ for the chosen ordinary Frobenius scalar modulo $p$. Therefore for every $d>0$ and $j=0,\ldots,4$,
$$
 G_{d+je}(f)\equiv\bar\pi^jG_d(f)\pmod p.
$$
The factorial multiplier at $d>0$ is congruent to $1/(d-4)!$. The factor $(d+je)_{\underline4}$ reduces to $(d-j)_{\underline4}$. Its fourth difference in $j$ is $4!$, since it is monic of degree four. For $d\le0$ every nonzero factorial quotient is divisible by $p$. This proves
$$
 S_p(F;d)\equiv
 \begin{cases}
 4!G_d(f)/(d-4)! & d>0,\\
 0 & d\le0
 \end{cases}\pmod p.
$$
The first positive value is the reduction of the fixed nonzero rational integer
$$
 u=4!\,\frac{24!}{20!}.
$$
In particular $u$ is a unit for all the primes in question. If $L$ denotes the lower shift matrix, the strictly lower triangular square Toeplitz matrix with symbol $S_p(F;24r)$ is $L$ times an invertible lower triangular Toeplitz matrix over the residue field. Its lower shifts consequently generate every positive-offset coefficient string of the same length. The border below implements the desired extraction without choosing any of those strings.

## Exact cofactor and minimal size

Take $s\ge2$ such that $24(s-1)\le e-4$. Use the integral $s$ by $s$ matrix
$$
 G_{ij}=S_p(g;24(i-j))/p^4\qquad(0\le i,j<s)
$$
and the integral $s$ by $s-1$ matrix
$$
 U_{ij}=S_p(F;24(i-j))\qquad(0\le i<s,\ 0\le j<s-1).
$$
Modulo $p$ the first row of $U$ is zero, and the submatrix on rows $1,\ldots,s-1$ is lower triangular with diagonal $u$. Set
$$
 \mathcal M=\begin{pmatrix}G&U\\ U^{\mathsf T}&0\end{pmatrix},
 \qquad \ell_i=(-1)^i\det U_{\widehat i},
$$
where $U_{\widehat i}$ is obtained by deleting row $i$, indexing from zero. Expanding first along the last $s-1$ columns and then along the last $s-1$ rows gives the identity over the integral coefficient ring
$$
 \det\mathcal M=(-1)^{s-1}\sum_{i,j=0}^{s-1}\ell_i G_{ij}\ell_j .
$$
Since $\ell_0\equiv u^{s-1}$ and $\ell_i\equiv0$ for $i>0$ modulo $p$, it follows that
$$
 \det\mathcal M\equiv
 (-1)^{s-1}u^{2(s-1)}\,S_p(g;0)/p^4\pmod p.
$$
In particular the true whole-primary infinitude hypothesis supplies one extra factor of $p$ in this determinant. All positive and negative off-diagonal entries of the normalized original block are allowed to take their actual values.

Among borders of the form $\left(\begin{smallmatrix}G&U\\V&0\end{smallmatrix}\right)$ with $r$ auxiliary rows and $r$ auxiliary columns, a universal extraction of a nonzero linear coordinate of unrestricted $G$ requires $r=s-1$. Indeed for $r\le s$ the determinant is homogeneous of degree $s-r$ in the entries of $G$, as follows by expanding in the auxiliary rows and columns. If $r>s$ it is identically zero. The construction attains the required size with a single auxiliary germ used on both sides.

The common objects supplied here are $g$, $F$, and their five coefficient rows. The center alignment, the five shifts by $H$, and the factorial row weights enter the determinant at the individual prime. A horizontal argument would need to realize enough of these extra factors in one nonzero rational minor and pay its full height.
