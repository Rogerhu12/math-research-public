# The order of a differential equation for the complete compressed supersingular coefficients

Fix either original curve, and use R286 and R287 at a sufficiently large prime \(p\equiv3\bmod4\). The supersingular marked short Weierstrass family and its Gross–Hopkins frame give the actual series \(Y(Z)=\sum_{n\ge1}y_n Z^n\in O[[Z]]\), where \(O\) denotes the completed unramified coefficient ring. With \(\tau\in -p(1+pO)\) the nearest root in the \(Z\)-coordinate, the original faithful valuation is \(w=v_p(Y(\tau))\). Write \(N=p+1\), \(k=O/p\), \(X=\kappa^N\), and
\[
 {\cal H}(x)=\sum_{j\ge1}(-pX)^j H^\natural_{1+jN,d}\,x^j .
\]
The \(H^\natural\) are the common-variable coefficients of R287. All statements below apply to the complete series with this normalization. An order bound for its reduction concerns scalar linear differential equations over \(k(x)\), in this specified variable.

**An equivalence at fourth precision.** R287 (5), (6) on the genuine input give
\[
 {\cal H}\!\left(s(E(-ps)/D(-ps))^N\right)=D(-ps)Y(-ps),\quad
 D(-ps)\equiv1-s,\quad E(-ps)\equiv1 .
\]
For any fixed precision the last two congruences hold at that precision for large \(p\). Both the substitution, tangent to one, and multiplication by \(D(-ps)\), with constant one, are invertible over \(O[[s]]\). Write \(a=-X A_d\), \(c=-py_3\); R287 has proved \(y_1\in pO\). Before making any depth-four hypothesis the left member, evaluated at \(s/(1-s)^N\) and divided by \(p^2\), is therefore
\[
                 (1-s)(a s+y_2s^2+c s^3)\pmod{p^2 O[[s]]}.
\]
Indeed each term of order \(n\ge4\) in \(Y(-ps)/p^2\) vanishes at this precision. The change of coordinate is valid on the entire integral series after division. Subtracting R287 (9)'s prescribed expression \(s(1-s)^2(a-cs)\) gives \((1-s)s^2(a+y_2+c)\). The coefficient of \(s^2\) reads that scalar exactly. Since \(\tau/(-p)\equiv1\bmod p^2\), \(Y(\tau)/p^2\equiv a+y_2+c\bmod p^2\). Thus the infinite list in (9), on these actual inputs, is equivalent to one condition \(w\ge4\). This computation uses neither the evaluation of a power series with a pole at \(s=1\) nor a formal independence of its high coefficients.

**A lower bound without an individual leading-unit assumption.** For a nonzero scaled series define its content valuation \(\nu\) as the minimum of its coefficient valuations. From the integral automorphism in (5) one has
\[
 \nu=\operatorname{cont}_p{\cal H}
   =\operatorname{cont}_p Y(-ps)
   =\min_{n\ge1}\bigl(n+v_p(y_n)\bigr)\le w .
\]
The inequality follows by evaluating the restricted series \(Y(-ps)\) at the unit \(\tau/(-p)\). If \(w<\infty\), all these contents are finite. The polynomial
\[
 Q(s)=p^{-\nu}Y(-ps)\bmod p\in k[s]
\]
is nonzero, has no constant term, and has degree \(1\le e\le\nu\). Each nonzero term of degree \(n\) has \(n+v_p(y_n)=\nu\). Dividing the exact identity by \(p^\nu\) before reducing requires only the reductions of the two units and the coordinate modulo \(p\), irrespective of the size of \(\nu\). Let \(f(x)=p^{-\nu}{\cal H}(x)\bmod p\). With \(y=s/(1-s)\) one obtains an actual identity in \(k[[y]]\):
\[
 x=y(1+y)^p,\qquad
 f(x)=\frac{1}{1+y}\,Q\!\left(\frac{y}{1+y}\right).
\]
The power series inverse in the branch \(y(0)=0\) exists because the derivative of \(x(y)\) there is one. On that branch this expresses \(f\) as a rational function of \(y\). Its pole at \(y=-1\) has exact order \(m=e+1\), since the highest term of \(Q\) has nonzero lead and \(y=-1\) is a unit. The point has ramification index \(p\) over \(x=0\); the map has degree \(p+1\) and is generically separable. Consequently the valuation at \(y=-1\) of any nonzero scalar in \(k(x)\) is a multiple of \(p\).

Suppose \(1\le e<p\). The derivation \(D_x=x\,d/dx\) extends as \(y\,d/dy\) because \(dx/dy=(1+y)^p\). For \(0\le h\le p-m\), the function \(D_x^h f\) has pole order exactly \(m+h\) at \(-1\). The initial pole is nonzero, and each differentiation before the last indicated pole multiplies its coefficient by a unit times \(m+h\not\equiv0\bmod p\). These \(p-e\) functions have distinct valuations modulo \(p\), hence are linearly independent over \(k(x)\). If \(m=p\) only \(h=0\) is used. Since powers of \(D_x\) and powers of \(d/dx\) are related by an invertible triangular change over \(k(x)\), every nonzero scalar linear differential operator over \(k(x)\) annihilating \(f\) has order at least \(p-e\). In particular a horizontal solution of a differential module of rank \(r\) over \(k(x)\), evaluated by a rational linear coordinate, can give this \(f\) only if \(r\ge p-e\): covariant derivatives of a dual vector span a space of dimension at most \(r\). A fixed finite algebraic extension of degree \(b\) in making such a comparison would give the corresponding bound \(br\ge p-e\) by restriction of scalars when separable.

For example under \(w\ge3\) and \(A_d\not\equiv0\bmod p\), the reduction divided by \(p^2\) is \(a y/(1+y)^3\), giving order at least \(p-2\). The general primitive calculation also applies when all three visible leading coefficients vanish.

The norm accounting that leads to R282's original residual upper bound already bounds the actual \(w\). To spell this out, put \({\cal U}=\{1\le u<N:(u,N)=1,\ u\equiv1\bmod4\}\) and \(D_0=|{\cal U}|=\varphi(N)/2\). At the one fixed study place \(v_p(V_{1,d})=1/N+w\); every \(v_p(V_{u,d})\ge u/N\). The characteristic-zero norm identity in R282 and its bound for the product of complex absolute values of the conjugate \(CV_u\), with a fixed clearing integer \(C\) prime to the study prime, imply
\[
 w+\sum_{u\in{\cal U}}u/N
 \ \le\ N^{-1}v_p\!\left(\mathrm N_{K(\mu_N)/K}((CV_{1,d})^N)\right)
 \ \le\ D_0\bigl(1+O(\log\log p/\log p)\bigr)
\]
whenever \(V_{1,d}\ne0\). For the upper inequality the norm is a nonzero Gaussian integer and \(p\) is inert. Its \(p\)-valuation is bounded by the logarithm to base \(p\) of its complex absolute value. R282 gives \(\sum u/N=D_0/2+O(2^{\omega(N)})\); the error is \(o(D_0)\). Thus \(w\le(1/4+o(1))\varphi(p+1)\le(1/8+o(1))(p+1)\). This estimate uses the faithful valuation before the substitution of the Selmer lower bound. R286 bounds the union of zero exceptions on the two curves by \(O((1+\log\log X)^2)\) up to \(X\). At every remaining sufficiently large inert prime, both primitively reduced genuine series require order at least \((7/8-o(1))p\). No assumption on either original \(p\)-primary group enters this conclusion.

**Curvature of the two geometric objects.** The varying degree-\(p+1\) separable extension \(k(y)/k(x)\) itself has a natural connection, extending derivations, of zero \(p\)-curvature. The \(p\)-th iterate of a lifted derivation and the lift of its \(p\)-th iterate on the base agree because derivations extend uniquely to a separable extension. The increasing ranks above explain why such equations and their zero \(p\)-curvature do not yield a single linear differential module of fixed rank realizing these primitive series over the rational \(x\)-line across primes.

The actual fixed elliptic Gauss–Manin connection instead has nonzero \(p\)-curvature even at the supersingular marked point. Katz, *Algebraic solutions of differential equations (\(p\)-curvature and the Hodge filtration)*, Invent. Math. 18 (1972), Th. 3.2, diagram (3.2.0), printed p.40, identifies the associated graded of curvature for the conjugate filtration with Frobenius pullback of cup product with the Kodaira–Spencer class, up to sign. The rank-two elliptic family has locally free Hodge terms and \(E_1\)-degeneration as required there. At this marked smooth versal deformation the Kodaira–Spencer map between the two one-dimensional Hodge terms for a nonzero tangent is nonzero. One can read this directly from R286: at \(B=0\) the coefficient of \(\eta\) in \(\nabla_{\partial_B}\omega\) is \(-3/(4A^2)\), a unit. Thus the two-step conjugate filtration gives a rank-one nilpotent curvature at the point. Any fixed extension with that connection as a subquotient keeps nonzero curvature, by functoriality. For each fixed \(1\le m<p\), the symmetric-power action is likewise nonzero, since the induced operator takes the \(m\)-th power of a vector outside the nilpotent kernel to \(m\) times a nonzero mixed monomial.

These statements leave open a comparison with a particular subquotient or one evaluation that uses further arithmetic of the two curves. They give no independent bound on their entire usual Selmer excess and no lower bound on the number of study primes passing R287 (8a).

Primary reference: https://web.math.princeton.edu/~nmk/old/algsoln.pdf (Th. 3.2, printed p. 40).

## Registration and review

This route-boundary note accompanies R57 Supplements 287 and 289. The root and global reviewer read the complete note and checked that Supplement 282's norm accounting bounds the actual faithful valuation before substituting the residual lower bound. Both read Katz Theorem 3.2; the root inspected the primary printed pp.40–41. This concerns the specified complete primitive series and compressed variable, not an unspecified subquotient or selected coefficient.
