# A fixed quartic character table for the generalized Jacobian comparison

**Proved geometric formula.** The torus value used in the numerical $137\times1$ comparison is the multiplicative first angular moment of one fixed quartic double cover, up to one fixed element of $\mathbf Q(i)^\times$. This puts it on the same indexing group as the original definite Brandt period. Identifying the two first moments remains open.

Use $E:y^2=x^3-d^2x$ with $d=137$, $K=\mathbf Q(i)$, the two points $P=(x_P,y_P)=(-3136/25,77112/125)$, $P'=(-38025/289,2151240/4913)$, and $T=[i]P'=(u,v)$. Let $J$ be the generalized Jacobian for $[T]+[-T]$. Write $c=\bar\Gamma/\Gamma$ with $\Gamma=1073+840i$; as in the numerical comparison use the lift $\iota(c)+[P]-[O]\in J(\mathbf Q)$. The orientation of the split torus over $K$ is the quotient of the values at $T,-T$. All the following rational functions and scalars are fixed before choosing the auxiliary prime.

Define
$$
 r_\pm=\frac{\pm v-y_P}{u-x_P},\qquad
 d_\pm=\frac{\pm(3u^2-d^2)/(2v)-r_\pm}{u-x_P},
 \quad
 \Delta(r)=r^4-6x_Pr^2+8y_Pr+4d^2-3x_P^2,
$$
$$
 F(a)=(1-a)^4\Delta\!\left(\frac{r_+-ar_-}{1-a}\right),
 \qquad C=-c^4(d_+/d_-)^2.                                           \tag{1}
$$
The displayed $F$ is interpreted as its polynomial homogenization at $a=1$. Exclude the finite set where the curve or these data have bad reduction, two of the displayed branch points coalesce, or a needed marker, slope difference or derivative is zero. In characteristic zero $T,-T$ are distinct, $u\ne x_P$, and $d_\pm\ne0$ since a ramified projection from $P$ at $\pm T$ would give $2(\pm T)=-P$. The independence of the two rational points gives the last exclusion. Thus all these conditions exclude only a fixed finite set.

Let $Q$ be a good odd rational prime split in $K$, choose a place above it, put $N=\#E(\mathbf F_Q)$, and evaluate $K$ in $\mathbf F_Q$. Let $\chi_Q$ be the quadratic character, extended by zero. The true torus value at this place is
$$
 Z_Q=c^N\frac{f_{N,P}(T)}{f_{N,P}(-T)}
     = C\prod_{x\in\mathbf F_Q^\times}x^{\,\chi_Q(F(x/c))}
                   \quad\text{in }\mathbf F_Q^\times.                 \tag{2}
$$
Here $f_{N,P}$ is any function with divisor $N([P]-[O])$ on the reduction; the marked input has precisely this torus value after multiplication by $N$.

**Proof.** For $W\in E(\mathbf F_Q)$ let $g_{P,W}$ be the Miller addition factor with divisor $[P]+[W]-[P+W]-[O]$. Take $g_{P,O}=1$ and use the vertical line for $W=-P$. Multiplying over the entire rational group gives $\mathrm{div}\prod_Wg_{P,W}=N([P]-[O])$ by the permutation $W\mapsto P+W$; no basis or cyclicity assumption is made. For any point $V$ varying close to $T$, the arguments $V,-V$ have the same $x$-coordinate. Consequently the vertical denominators in the ratios $g_{P,W}(V)/g_{P,W}(-V)$ cancel identically, including the vertical case $W=-P$. For the others the numerator is the line of slope $r$ through $P,W$, with the tangent used at $W=P$.

The degree-two slope map from $P$ has the points $O,-P$ over infinity. The remaining two points on the line through $P$ of finite slope $r$, counted with multiplicity, have $x$-coordinates given by
$$
 X^2+(x_P-r^2)X+x_P^2+r^2x_P-d^2-2ry_P=0 .
$$
Its discriminant is $\Delta(r)$. Thus the number of distinct rational $W$ in the fibre is $1+\chi_Q(\Delta(r))$, including the single ramification point when the discriminant is zero. At $r_\pm$ the two points are $\pm T$ and $-P\mp T$; they are distinct by our finite exclusions. Each of these fibres has size two.

Take $t=x(V)-u$ as a parameter at $T$. The slopes to $V,-V$ are $r_\pm(t)=r_\pm+d_\pm t+O(t^2)$. For every $r\ne r_\pm$ the line ratio tends to $a(r)=(r-r_+)/(r-r_-)$. The four remaining factors, paired before evaluating, give exactly
$$
 \lim_{t\to0}
 \left(\frac{(r_+(t)-r_+)(r_+(t)-r_-)}
 {(r_-(t)-r_+)(r_-(t)-r_-)}\right)^2=(d_+/d_-)^2 .
$$
The finite slopes outside $r_\pm$ map bijectively onto $\mathbf F_Q^\times\setminus\{1\}$. The contribution of the $1$ in every fibre size is the product of the nonzero elements, equal to $-1$. At the other slopes multiplication by $(1-a)^4$ leaves the quadratic character unchanged. At $a=1$ the value $F(1)=(r_+-r_-)^4$ has character $1$, and its contribution as a multiplicative base is $1$. We have obtained
$$
 Z_Q=-c^N(d_+/d_-)^2\prod_{a\in\mathbf F_Q^\times}a^{\,\chi_Q(F(a))}.
$$
Counting the rational points on $E$ by their finite slopes gives $\sum_{r\in\mathbf F_Q}\chi_Q(\Delta(r))=N-Q-2$. Removing $r_\pm$ subtracts two units and inserting $a=1$ adds one. Thus $\sum_{a\ne0}\chi_Q(F(a))=N-Q-3$. Replacing $a$ by $x/c$ in the product absorbs $c^{N-4}$ in $\mathbf F_Q^\times$, proving (2).

The quartic splits already over $K$. Its four slope branch roots are
$$
 (17+137i)/5,\quad(-17-25i)/5,\quad(-17+25i)/5,\quad(17-137i)/5.
$$
Indeed they are the four sums of $56i/5,81i/5,17/5$ with an even number of minus signs; expanding gives $\Delta$. The four roots of $F(x/c)$ are consequently $c(\lambda-r_+)/(\lambda-r_-)$ for these four $\lambda$. Its leading coefficient is $\Delta(r_-)/c^4$, a square in $K^\times$ since the fibre above $r_-$ has two distinct $K$-points. Formula (2) can therefore use the monic polynomial with these four fixed roots as well. This last description retains the value at every nonzero $x$, including character zero at the branch roots.

**Comparison left to prove.** On $Q=1\bmod 8$ with $(Q/137)=+1$, if the fixed ray orientation is $\xi_Q=((A+37b)/137)$ for the original CM choice $A+bi$ of norm $Q$, the numerical identity asks for $B_{\mathrm{im},Q}^4=Z_Q^{\xi_Q}$. Thus (2) gives a specific quadratic-character table and fixed factor to compare with the first moment of the original Brandt table. Its entries are defined on the whole $\mathbf F_Q^\times$ before quotienting by $\mu_4$. Although a rank-one eigenspace was isolated in the fixed quaternionic module, this calculation has not placed the quartic character table inside that module.

For the fixed lift and the comparison's exact normalization see the [numerical note](../notes/the-original-137-angular-product-and-a-fixed-generalized-jacobian.md). The independent all-large-study-prime arithmetic supply for this same lift is [R112](R112-auxiliary-primes-detecting-the-fixed-generalized-jacobian-point.md). Formula (2), its finite exclusions and its fixed quartic are proved here; the Brandt identification is not assumed in that proof.
