# R2397 — Sharp Pfaffian rigidity for functions supported on the singular alternating locus

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-sharp-pfaffian-rigidity-for-functions-supported-on-the-singular-alternating-locus.md)。以下保留全部证明正文。

# Sharp Pfaffian rigidity for functions supported on the singular alternating locus

Here is a finite-field step for recovering a genuine initial period from a nonvanishing criterion. Work over $\mathbf F_r$ with $r$ odd. Put $e=r-1$, let $X$ be the generic alternating matrix of size $2k$ with independent variables $x_{ij}$ for $i<j$, and write $P=\operatorname{Pf}(X)$. Additional independent coordinates $y$ are allowed. The reduced degree of a polynomial function is the total degree of its unique representative of individual degrees at most $e$.

**Theorem.** Every nonzero function supported on $P=0$ has reduced degree at least $ke$. In degree $ke$ it is a constant multiple of the indicator $1-P^e$, even with the additional coordinates. Consequently if $2k<r$ and a homogeneous polynomial $H(X,y)$ of degree $2k$ is nonzero at exactly the points with $P\ne0$, then as a polynomial
$$
                         H=c\det(X),\qquad c\in\mathbf F_r^\times. \tag{1}
$$
The pointwise hypothesis here concerns only the base field. It requires no nonsingularity comparison over extension fields.

## The truncated annihilator

In the graded algebra $A=\mathbf F_r[x_{ij}]/(x_{ij}^r)$ we claim that the annihilator of $P$ has no nonzero homogeneous element below degree $ke$ and is spanned by $P^e$ in degree $ke$. For $k=1$ this follows immediately. Proceed by induction. Give each edge variable weight one at each endpoint. The Pfaffian is multihomogeneous of vertex weight one everywhere, so any nonzero homogeneous annihilator of degree $D\le ke$ has a nonzero multihomogeneous component $F$ in the annihilator. Denote its vertex weights by $d_i$, with $\sum_i d_i=2D$.

Suppose some $d_i<e$. For any $j\ne i$ expand in the edge variable joining $i$ and $j$, and let $z$ be its highest exponent in $F$. Thus $z\le d_i<e$. In $PF=0$ the coefficient of exponent $z+1$ gives
$$
               P_{\widehat i\widehat j}\,F_z=0 ,
$$
where the Pfaffian omits the two vertices. No truncation occurs in that edge at exponent $z+1$. Taking any nonzero coefficient of $F_z$ in the remaining variables incident to $i$ or $j$ gives an annihilator in the smaller matrix, since none of those variables occurs in the smaller Pfaffian. Its degree is $D-d_i-d_j+z$. By induction
$$
                 d_j\le d_i+d_j-z\le D-(k-1)e .
$$
If $D<ke$, all vertex weights are now strictly below $e$. Then in the ordinary product $PF$ no edge can have exponent above $e$, since even its endpoint weight is at most $e$. This would be a zero product in a polynomial domain. If $D=ke$, the inequalities give $d_j\le e$ for every other vertex, contradicting $\sum d_j=2ke$ and $d_i<e$. Thus no vertex has weight below $e$. The only possibility is $D=ke$ with all weights $e$.

We finish the uniqueness assertion carefully in characteristic $r$. The argument so far, including induction for the degree bound, works over the algebraic closure too. The truncated ideal is preserved under linear substitutions by the $r$th-power identity. Congruence transformations of $X$ preserve the annihilator since $P$ transforms by the determinant. All degree-$ke$ annihilators have the single vertex weight $(e,\ldots,e)$. Under an elementary shear adding a multiple of vertex $j$ to vertex $i$ (on row and column), every nonconstant shear term loses weight at $i$ and gains it at $j$, so it must vanish in the truncated algebra. In fact it vanishes in the ordinary polynomial ring: every changed edge has an endpoint outside $\{i,j\}$ whose weight stays $e$, and the edge $ij$ is unchanged. Thus no exponent can exceed $e$. The polynomial $F$ is genuinely invariant under all elementary shears, and on diagonal transformations it has character $\det^e$. These transformations generate the general linear group. The nonsingular alternating matrices form one dense congruence orbit over the algebraic closure, so $F$ is a scalar multiple of $P^e$. This power is nonzero in the truncated algebra by the monomial of any fixed perfect matching, and $P^{e+1}=0$ there. This proves the claim. Additional truncated variables do not change it, by taking their coefficients.

## Passing from functions to an exact square

The degree filtration of the function algebra with relations $x^r=x$ in every variable has associated graded algebra with relations $x^r=0$, by the reduced monomial bases. If $f$ is supported on $P=0$ then $Pf=0$ as a function. Its highest homogeneous part is therefore in the computed annihilator. At the critical degree subtracting a multiple of $1-P^e$ removes this part while preserving support. The lower bound proves the first assertion.

We also record the needed divisibility fact. Any polynomial of total degree less than $r$ vanishing at all singular alternating matrices and all extra coordinates is divisible by $P$. Substitute $X=YJY^t$ with $Y$ of size $2k$ by $2k-2$ and $J$ a fixed nonsingular alternating matrix of size $2k-2$. Each entry of $X$ has degree at most one in any individual entry of $Y$. Thus the substituted polynomial vanishes by interpolation in each variable. Over the algebraic closure these matrices exhaust the singular locus by alternating normal form. This locus is irreducible by the same parametrization and $P$ has multiplicity one by its nonzero first derivative at rank $2k-2$. This gives the divisibility, also for $k=1$ where the locus is just $X=0$.

Apply it first to $H$ to get $H=P Q$ with $Q$ homogeneous of degree $k$. Now $1-Q^e$ is a function supported on the singular locus, has degree at most $ke$ and equals one at the origin. By the first assertion it is $1-P^e$. Therefore $Q$ itself vanishes on every singular matrix over the base field. A second application of the divisibility fact gives $Q=cP$, proving (1).
