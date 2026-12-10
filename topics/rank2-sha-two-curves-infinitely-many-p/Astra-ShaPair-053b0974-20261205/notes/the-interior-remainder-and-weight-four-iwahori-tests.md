# The interior logarithm and the weight-four Iwahori tests

Fix a split target at a good odd study prime on the ray of the two-sphere calculation. Let K=GL₂(Z_p), let T be the split diagonal torus, and write W=Sym² det⁻¹. For a matrix g with unit determinant put R=AD/det(g). The old rows and their complete branch weights are those of the two rational products. The local comparisons below use the same left and right eigenaxes in each row.

**The two branch contributions.** Write H₀(x)=x log_p x+(1−x)log_p(1−x), using log_p(p)=0 and the zero-input convention. Put U(x)=x ord_p(x)+(1−x)ord_p(1−x), and H_b=H₀+bU, the branch of the entropy for which log(p)=b. If L_p(r)=−Σ_{j=1}^{p−1}r^j/j, the integral branch calculation gives
\[
 p^{-1}H_b(R)=-L_p(R\bmod p)+(b-1)p^{-1}U(R)\pmod p
\]
for p-integral b. The first summand has support on r≠0,1, since the sum of the reciprocals of the nonzero field elements is zero. The second has support on r=0,1. At r=0 its value before multiplication by b−1 is R/p when ord_p R=1 and zero otherwise, with the symmetric formula at r=1. Weighted sums with the three actual Hecke operators consequently give an explicit interior sum over the proper subset of the sphere branches and an endpoint term computed by the negative Atkin–Lehner weight-four packet. The distinction of supports is made before the class sum. The complete class sum may impose an arithmetic relation between them.

**The characteristic-zero test.** On
\[
 g_x=\begin{pmatrix}x&x-1\\1&1\end{pmatrix}
\]
one has det=1 and R=x. On a unit residue disc with x and 1−x units, every matrix coefficient of W tensored with the permutation representation on P¹(F_p) is a polynomial of degree at most two in x. Indeed the action on all finite flags is constant on the disc and the entries of Sym²(g_x) are quadratic. The same is true for any linear combination with coefficients in Q_p, including one with denominators. In contrast, for each integral branch b on this disc,
\[
 H_b'''(x)=(2x-1)/(x^2(1-x)^2).
\]
This identifies the actual third derivative of the local difference with every such matrix coefficient. In particular the characteristic-zero difference cannot vanish identically on the disc.

**The reduced, bi-torus-invariant test.** Work now entirely over F_p. The restrictions to g_r, r≠0,1, of all functions in the span of matrix coefficients of W⊗F_p[P¹(F_p)] invariant under left and right T(F_p) are rational functions in r of bounded numerator and denominator degree, uniformly in p. Linear combinations from either target or from both retain a uniform bound. To verify uniformity apply the two normalized T-averages, since T modulo the center has order p−1. Each invariant vector or covector is described independently on the three flag orbits {0}, {∞} and F_p^×. For a pair of open orbits put y=g_r x=(r(x+1)−1)/(x+1). The matrix acting on the two fixed fibers is diag(y,1)⁻¹g_r diag(x,1). A W coefficient is an F_p-linear combination of degree-two entry monomials divided by its determinant. A resulting contribution has the shape
\[
 r^i(r-1)^j\sum_{x\notin\{0,-1,r^{-1}-1\}}
       x^{i+k-1}y^{1-i-j},\qquad i+j+k+l=2.
\]
Both exponents in the sum lie in {−1,0,1}. In the rational function of x each possible pole is simple, belongs to the three displayed values, and these values are distinct for r≠0,1. Its polynomial part has degree at most one. Partial fractions therefore evaluate the sum as a fixed rational function of r, using Σ_x 1=Σ_x x=0 and Σ_{x≠s}(x−s)⁻¹=0, with the contributions at the other omitted points subtracted. Its only possible r-poles are at 0,1 and infinity. The orbit pairs involving a fixed flag have at most one contributing flag or its preimage, and the same fixed-degree bound follows by direct substitution. There are finitely many formulas independent of p. Taking a common denominator before an arbitrary F_p-linear combination proves the assertion.

For every fixed D and all sufficiently large p, the function L_p(r) on F_p outside 0,1 cannot equal P(r)/Q(r) with P,Q of degrees at most D and Q nonvanishing on this set. Otherwise
\[
 Q(X)L_p(X)-P(X)=H(X)(1+X+\cdots+X^{p-2}),\quad \deg H\le D+1 .
\]
For D+2≤m≤p−2 the right-hand coefficient is independent of m. On the left the same coefficient is −Σ_{i=0}^D Q_i/(m−i). For p>2D+5 this rational function takes a constant value at more than D+1 regular arguments. Its numerator after subtraction of that constant and clearing the denominator has degree at most D+1. Hence the rational function is constant identically, and its residues at the distinct i force every Q_i=0. This contradiction shows that the interior term has a genuine component outside the ordinary reduced two-sided Iwahori coefficient functions.

The reduced assertion concerns coefficients and linear operations defined over F_p. It imposes no bound on the new constituents created by dividing integral characteristic-zero combinations that have zero reduction. Neither local assertion identifies or distinguishes two group cohomology classes. In particular the Teitelbaum formula on a true closed apartment cycle evaluates a Coleman integral of a harmonic distribution. Identifying that integral with the actual weighted rational-product logarithm after the full class sum requires a global comparison.


## Verification

The root read the complete 5,357-byte draft and checked the endpoint reduction, third derivative, double torus averaging formula and finite-field coefficient argument. This companion to R57 Supplement 293 uses Supplement 292's original full branch weights. Its final scope paragraph is part of the statement: the tests do not decide the global closed-cycle comparison and do not bound new constituents obtained by divided integral operations.
