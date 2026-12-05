# The exact inert denominator of a non-norm-one scaling of the compact Hodge germ

Work on the marked compact Shimura curve of discriminant $6$ with the algebraic smooth frame and parameter $z$ of R65/R70. The scalar substitution $T_b$ means $F(u)\mapsto F(bu)$ in the horizontal Hodge frame and Schwarz parameter. For the **original** section $f$, and any fixed $b\in\mathbf Q(i)^\times$ with $N(b)\ne1$, let $d_H(T_b f)$ be the least rational integer clearing its first $H$ smooth coefficients over the fixed coefficient field. Then unconditionally
$$
             \log d_H(T_b f)=\tfrac12 H\log H+O_b(H).                       \tag{1}
$$
All good ordinary places outside the finite support of $b$ are integral. Every archimedean expansion has positive radius. In particular $T_b f$ is transcendental over the compact curve's algebraic function field in an algebraic frame and parameter. This conclusion follows from the common denominators of one and the same algebraic-coefficient germ. For comparison, the level-preserving Gaussian norm-one directions of R72 are genuine algebraic Hecke branches.

The same formula, with error depending on the input, holds for each nonzero rescaled physical germ $Z_i=T_{\bar\alpha_i^{-r}}Y_i$ in the common-analytic-raw-source result, under its R77 hypothesis. In that family, all $Z_i$ have a common archimedean disk, and their whole family through degree $H$ admits an ordinary-place denominator $e^{O_S(H)}$. The lower bound in (1) holds for each fixed nonzero $Z_i$ by itself. In particular the common complex radius of the raw inputs and their exponential arithmetic bound do not transfer together to these physical rescalings.

## The first closed shell

Here are sufficient hypotheses on an input $Y$ for the inert lower bound. Its smooth coefficients are algebraic, its first nonzero degree $n$ is fixed, and for all sufficiently large inert primes, apart from a set $\mathcal B$ with $\sum_{p\in\mathcal B}\log p/p<\infty$, its component in the tame sector of degree $n\bmod(p+1)$ is integral. The latter means the bounded integral smooth series in the true local linearized parameter and frame. Its leading degree-$n$ coefficient is a unit outside finitely many primes, since the global first coefficient is fixed and the local smooth changes have unit diagonal. The original $Y=f$ has these properties at all sufficiently large inert primes and $n=4$. For $Y_i$ the sector is nonprincipal for $p>n+1$, and the complete nonprincipal component is integral at every nonexceptional inert prime by the R77 local pivot proof. The sparse exceptions have the asserted convergent weight.

Use Yu's parameter $s$ and the integral unit frame adjustment from [R70 (5), §§2–3](R70-euler-primitives-on-the-actual-ordinary-and-supersingular-disks.md). In these conventions the horizontal scalar is $\Phi_0(s)$ times the smooth scalar, and $u=c_p\Phi_1(s)/\Phi_0(s)$ with $c_p$ a unit. For any local unit $b$, let $y_{\rm full}=y_{\rm full}(s)$ be the formal branch with zero constant satisfying $u(y_{\rm full})=b u(s)$. Then
$$
  (T_bY)_{\rm sm}(s)=\frac{\Phi_0(y_{\rm full}(s))}{\Phi_0(s)}
                                    Y_{\rm sm}(y_{\rm full}(s)).            \tag{2}
$$
For the tame roots $\xi\in\mu_{p+1}$, Yu §11's ordered-partition expansion has $\Phi_0(\xi s)=\Phi_0(s)$ and $\Phi_1(\xi s)=\xi\Phi_1(s)$. Indeed each omitted length-two block in the exponent sum has $p^j+p^{j+1}\equiv0\bmod p+1$, and the full sum has residue zero or one. Thus the degree-$n$ tame summand is a true integral projector and it commutes with $T_b$ as a formal operator. Passing to or from any of the indicated smooth integral frames and parameters, or applying an integral tame projector, never increases a finite prefix's common denominator.

Choose $\eta^{p+1}=p$ in a finite local extension, and write $s=\eta x$. The two initial Newton edges of Yu §13, Example 1 (as given in R70), and the unramified coefficients give
$$
  \overline{\Phi_0(\eta x)}=1+c x^{p+1},\qquad
  \overline{\Phi_1(\eta x)/\eta}=x,\qquad c\ne0                             \tag{3}
$$
over the residue field. The next vertex of $\Phi_1/s$ is on the strictly larger second shell. There are no interior lattice points of the first edge of $\Phi_0$, which has height one. These are reductions of integral formal coefficient series. Formal inversion about zero and composition preserve this ring; no analytic inversion at a pole on the circle is asserted.

Put $a=\bar b$, $\kappa=a^{p+1}$. For inert $p$ outside a fixed finite set, $\kappa=N(b)\bmod p\in\mathbf F_p^\times$ and $\kappa\ne1$. Let $y$ denote the reduction of $y_{\rm full}(\eta x)/\eta$. Equation (3) gives
$$
      \frac{y}{1+c y^{p+1}}=\frac{a x}{1+c x^{p+1}}.
$$
Write $t=c x^{p+1}$ and $y=a x h(t)$. Formal uniqueness gives $h(0)=1$ and
$$
    h(1+t)=1+\kappa t h^{p+1},\qquad h=(1+t(1-\kappa h^p))^{-1}.            \tag{4}
$$
In particular $h$ has coefficients in $\mathbf F_p$. Divide the integral degree-$n$ tame summand of $Y(\eta x)$ by $\eta^n$ and its leading coefficient; its reduction is $x^n$, since all higher terms are integral before this rescaling. Equation (2) now shows that the corresponding normalized reduction for $T_b Y$ is exactly
$$
      \frac{1+c y^{p+1}}{1+c x^{p+1}}\,y^n
                    =a^n x^n h(t)^{n+1}.                                  \tag{5}
$$
Hence whenever $[t^k]h^{n+1}\ne0$, the coefficient of degree $n+(p+1)k$ of the projected output in the $s$ frame has exact valuation $-k$. The same lower bound on the denominator applies to the full output prefix in the one fixed algebraic frame, regardless of the other tame sectors.

## Nonzero coefficients at every scale

Take $p>2n+5$ and set $b_0=n+1$. Write $W_m(d)=[t^m]h^d$, for $1\le d\le p$, and define $c_0=1$ in the following digit recursion (independent of the initial-form constant $c$). For $0\le j<p$ set
$$ c_{pL+j}=[t^L]h(1-\kappa h)^j,\qquad
       W_{pL+j}(d)=\binom{p-d}{j}c_{pL+j}.                                 \tag{6}
$$
The latter identity follows by taking residue class $j$ of exponents in
$h^d=(1+t(1-\kappa h^p))^{p-d}h^p$ and applying Frobenius. If $L$ has last digit $k$, expanding $h(1-\kappa h)^j$ in powers $h,\ldots,h^{j+1}$ in (6) yields
$$
   c_{pL+j}=c_L K_{j,k},\qquad
   K_{j,k}=[X^k](1+X)^{p-1-j}(1+X-\kappa)^j.                               \tag{7}
$$
This includes the top digit $c_j=(1-\kappa)^j$. Also $K_{0,k}=(-1)^k$ is always nonzero. For fixed $0\le k<p$, the function $j\mapsto K_{j,k}/(1-\kappa)^j$ is the restriction of a polynomial of **exact degree $k$** over $\mathbf F_p$. In fact factor $(1+X)^{p-1}$ and raise $(1+X/(1-\kappa))/(1+X)=1+(\kappa/(1-\kappa))X+\cdots$ to the exponent $j$. Extracting degree $k$, the leading coefficient in $j$ is $(\kappa/(1-\kappa))^k/k!$. It therefore has at most $k$ roots.

For every integer $M\ge0$ one can choose $M'\le M$ with $W_{M'}(b_0)\ne0$ and
$$              M-M'\le C_n(M/p+1).                                         \tag{8}
$$
When $M<p$, take $\min(M,p-b_0)$: (6) at a single digit proves nonvanishing. Otherwise write the leading two digits of $M$ as $a_0,a_1$, with $a_0\ge1$ at digit $e\ge1$. Retain $a_0$. Choose the next digit $j\le a_1$ as large as possible subject to $K_{j,a_0}\ne0$. If $e=1$ additionally start the search at $\min(a_1,p-b_0)$. Zero is an allowed digit by (7), and at most $a_0$ consecutive digits can fail the polynomial test. Fill all lower digits by zeros. All transitions then succeed by $K_{0,k}\ne0$, and the final factor $\binom{p-b_0}{j_{\rm last}}$ is nonzero. The decrease is bounded by $(a_0+b_0+1)p^{e-1}\le(b_0+2)M/p$, proving (8).

For $M=\lfloor(H-n)/(p+1)\rfloor$ when $H\ge n$, (5)–(8) give for the single common denominator in the fixed frame
$$
 v_p d_H(T_bY)\ \ge\ H/(p+1)-O_n(H/p^2+1).                                \tag{9}
$$
This holds simultaneously for every eligible $p\le H$, at every sufficiently large inert prime outside the indicated sparse set. Summing (9), the $H/p^2$ and floor losses cost $O_n(H)$. The sparse set omits $O(H)$ more because its weighted sum converges. The prime-number theorem in the fixed class $3\bmod4$ and partial summation of its standard error give the inert main term $\tfrac12 H\log H+O(H)$.

## Matching upper bound for the same fixed coefficients

In the ring of formal expansions on the scaled shell, $\Phi_0(\eta x)$ is invertible as a power series with unit constant, and $u(\eta x)/(\eta c_p)$ has integral compositional inverse with unit linear term. Equation (2) therefore defines a bounded-coefficient triangular operator in this scaled formal ring for all inert good $p$ with $b$ a unit. It follows on every prefix, by rescaling rows and columns back, that
$$ v_p d_H(T_b Y)\le v_p d_H(Y)+\lfloor H/(p+1)\rfloor                    \tag{10}$$
at all unramified good coefficient primes. Passing through the two smooth local unit changes preserves the asserted prefix inequality. Unlike a convergent automorphism of the closed disk, this argument uses only bounded formal coefficient series in its scaled variable. At ordinary good primes where $b$ is a unit the ST pullback is integral, hence adds nothing. At the finitely many exceptional places the horizontal frame and parameter have positive analytic radius, as do their inverses, and a fixed scalar pullback costs $O_b(H)$ in the logarithm of the denominator.

For the original $f$ use its fixed integral smooth expansions at good primes. Its archimedean radius after a fixed scaling remains positive. At each fixed bad place it is still an algebraic analytic germ before the change of frame. Summing (10) and the fixed-place costs yields the upper half of (1). For the compatible inputs $Y_i$ of the optimal one-sided normalization, R77's retained full denominator bound $\log d_H(Y_i)\le C_S H$ suffices in (10). At the input's own split prime the normalized output $Z_i$ equals $(T_{1+\ell_i}-1)^rV_{i,v}w_i$ in the integral ST frame, so also stays bounded there. At every other good ordinary place its extra $T_{\bar\alpha_i^{-r}}$ is integral; this gives the stated family-wide ordinary bound. For fixed exceptional places and fixed $i$, the earlier local bound on the coefficients of $Y_i$ together with the fixed analytic frame changes gives the required exponential estimate. This proves (1) for the same $Z_i$ and proves the distinction between its archimedean and inert costs.

Source for the period functions and their Newton edges: J.-K. Yu, [*On the moduli of quasi-canonical liftings*, §§11–13](https://www.numdam.org/item/CM_1995__96_3_293_0/). The absolute Hodge multiplier is as in the linked R70 proof, using Yu §11, Proposition 9.

## The common physical disk and the algebraicity consequence

The common disk here is for the actual covariant horizontal operators, not just for a numerical rescaling of a smooth scalar. The R82 bound is $|[u^n]Y_{i,\rm hor}|\le C^n\ell_i^{rn/2}$ at every embedding. Multiplication of $u$ by $\bar\alpha_i^{-r}$ cancels exactly the factor $\ell_i^{rn/2}$. The resulting horizontal series therefore all have coefficients bounded by $C^n$. Passing back through the single fixed analytic horizontal-to-smooth coordinate and nonzero Hodge frame gives a common positive complex radius for the true $Z_i$. Their activation orders make the family locally finite coefficientwise and normally summable on a smaller disk. Equations (5)–(10) concern these same physical germs and show why that complex conclusion retains the inert factorial cost.

For clarity, the needed algebraic-series denominator bound has an elementary proof. If $y\in E[[t]]$ is algebraic, choose a polynomial $F(t,X)\in\mathcal O_E[t,X]$ with $F(t,y)=0$ and $s=\operatorname{ord}_tF_X(t,y)<\infty$. Choose $N>s$ and write $y=P+t^Nz$, where $P$ is the truncation in degrees below $N$. Taylor expansion shows
$$
 G(t,X)=t^{-N-s}F(t,P+t^NX)\in E[t,X],\qquad G_X(0,z(0))\ne0.
$$
Indeed the constant term has order at least $N+s$, the linear coefficient has order exactly $N+s$, and every higher coefficient has order at least $2N>N+s$. Shift $X=z(0)+Z$ and divide by the nonzero derivative. The resulting equation is
$$
 Z+\sum_{(i,j)\ne(0,1)}a_{ij}t^iZ^j=0,
$$
with no constant term at $(t,Z)=(0,0)$. Take a nonzero rational integer $C$ clearing the finitely many $a_{ij}$. Substituting $t=C^2u$, $Z=Cv$ and dividing by $C$ makes every other coefficient integral, since all permitted terms have $2i+j\ge2$. Coefficient recursion with derivative one gives $v\in\mathcal O_E[[u]]$. The finitely many coefficients of $P$ and the constant $z(0)$ cost only a fixed factor; the first $H$ coefficients of $y$ consequently have one rational denominator at most $C^{2H+O(1)}$. Formula (1) contradicts this for $T_bf$, and proves the asserted transcendence without a differential-finiteness assumption.
