# R1974 — Exact supersingular weights and polynomial inversion in the original Hankel test

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-exact-supersingular-weights-and-polynomial-inversion-in-the-original-hankel-test.md)。以下保留全部证明正文。

# Exact supersingular weights and polynomial inversion in the original Hankel test

Use the complete original test of [the fixed Hankel sequence](../notes/2026-12-10-a-fixed-hankel-sequence-and-the-indispensable-corner-at-infinity-in-the-original-inert-test.md). The formulas below compute all its moment weights, including the point at infinity of the old \(z\)-coordinate. They do not change the marked arithmetic column.

Let \(p>11\) be inert in \(\mathbf Q(\sqrt{-3})\), put \(Q=E_4\), \(R=E_6\), \(z=\Delta/Q^3\), and work over \(\mathbf F_p\). Write \(A\) for the Hasse invariant and \(C\) for the weight-\(p+1\) form used in that test. The expansions of \(A,C\) are \(1,E_2\). With \(k=3m+1\), use the two cases

\[
\begin{array}{c|c|c|c|c}
p&b&A&C&W(z)\\
\hline
12m+5&m&Q^kU(z)&R Q^{k-1}V(z)&(1-1728z)V(z)^2/U(z)\\
12m+11&m+1&R Q^kU(z)&Q^{k+2}V(z)&V(z)^2/((1-1728z)U(z)).
\end{array}
\]

The last column gives the reduction of the corresponding fixed series through degree \(p-1\). Here \(U(0)=V(0)=1\), \(\deg U=m\), and \(\deg V=b\). The antecedent proves that all indicated poles are simple and that \(U(1/1728)\ne0\).

Set

\[
P(X)=X^m U(1/X),\qquad
D(X)=
\begin{cases}
X P(X),&p=12m+5,\\
X(X-1728)P(X),&p=12m+11,
\end{cases}
\qquad
f(X)=
\begin{cases}
X-1728,&p=12m+5,\\
1,&p=12m+11.
\end{cases}
\]

Thus \(D\) is monic and separable of degree \(b+1\). Its roots are all supersingular \(j\)-invariants, including zero. For a root \(s\), put \(e_s=3\) at zero, \(e_s=2\) at \(1728\), and \(e_s=1\) otherwise. The value \(1728\) occurs only in the second case.

If \(w_n=[z^n]W\), then for \(0\le i,j\le b\) the original matrix has the exact factorization

\[
L_{ij}=w_{m+1+i+j}=\sum_{D(s)=0}d_s s^{i+j},
\qquad
\boxed{\ d_s=\frac{144 f(s)D'(s)}{e_s^2}\ }.
\tag{1}
\]

As usual, \(0^0=1\) in the evaluation of a polynomial. All \(d_s\) are nonzero. In particular the contribution of \(s=0\) in (1) is the actual upper-left entry supplied by the polynomial part of \(W\).

There is a unique polynomial \(K_b(X)\) of degree at most \(b\) satisfying

\[
K_b(s)=\frac{e_s^2}{144 f(s)D'(s)^2}
\quad\text{for every root }s\text{ of }D.
\tag{2}
\]

For the original marked column \(y=(y_0,\ldots,y_b)^t\), replacement of column \(b\) gives

\[
\boxed{\quad
\frac{\det L[y]}{\det L}
=\sum_{i=0}^b y_i[X^i]K_b(X).
\quad}
\tag{3}
\]

Both (1) and (3) include every supersingular point.

## Computing the residues and the corner

Write \(\vartheta=q\,d/dq\) on expansions. The defining differential expression for \(C\) is

\[
C=12\vartheta A+E_2 A.
\]

The formula has weight \(p+1\) in characteristic \(p\), by the same change-of-frame calculation as in the antecedent. The Ramanujan identities give

\[
\vartheta Q=(E_2Q-R)/3,\qquad
\vartheta R=(E_2R-Q^2)/2,\qquad
\vartheta z=zR/Q.
\]

Substitution into the two displayed expressions for \(A\), using \(4k+1=p\) in the first case and \(4k+7=p\) in the second, yields

\[
V=
\begin{cases}
U+12zU',&p=12m+5,\\
(1-12096z)U+12z(1-1728z)U',&p=12m+11.
\end{cases}
\tag{4}
\]

For a root \(\lambda\) of \(P\), put \(s=1/\lambda\). The pole coefficient \(v_\lambda\) in \(v_\lambda/(1-\lambda z)\) is minus \(\lambda\) times the residue of \(W\) at \(s\). Formula (4) at a root of \(U\) therefore gives, in either case,

\[
v_\lambda
=-144\,\frac{\lambda-1728}{\lambda^2}\,U'(1/\lambda)
=144(\lambda-1728)\lambda^{-m}P'(\lambda).
\tag{5}
\]

Its contribution to \(L_{ij}\) is \(d_\lambda\lambda^{i+j}\), where

\[
d_\lambda=v_\lambda\lambda^{m+1}
=144\lambda(\lambda-1728)P'(\lambda).
\]

This is the claimed formula for all roots other than zero and \(1728\).

In the second case, (4) evaluated at \(z=1/1728\) gives \(V=-6U\). The coefficient of \(1/(1-1728z)\) is consequently \(36U(1/1728)\). Multiplication by \(1728^{m+1}\) gives

\[
d_{1728}=36\cdot1728 P(1728)=36D'(1728),
\]

which is precisely the factor \(e_{1728}^2=4\) in (1).

Finally write \(u_m=[z^m]U=P(0)\). The leading coefficient of \(V\) is \(-4u_m\) in the first case and \(6912u_m\) in the second. These follow from \(12m+1\equiv-4\) and \(12m+7\equiv-4\), respectively. In both cases the coefficient of degree \(m+1\) in the polynomial part of \(W\) is

\[
d_0=-27648u_m.
\tag{6}
\]

Since \(D'(0)=u_m\) in the first case and \(D'(0)=-1728u_m\) in the second, (6) is respectively

\[
d_0=\frac{144}{9}(-1728)D'(0),
\qquad d_0=\frac{144}{9}D'(0).
\]

This proves (1), including its corner. The relevant suffixes never reach \(p\), so the agreement of the fixed series with the rational expression for \(W\) through degree \(p-1\) suffices throughout.

## The inverse polynomial without a choice of roots

Let \(V_0=(s^i)_{0\le i\le b,\ D(s)=0}\). Formula (1) is \(L=V_0\operatorname{diag}(d_s)V_0^t\). The roots are distinct, so \(L\) is invertible. For every \(0\le i\le b\), Lagrange interpolation gives

\[
\sum_{D(s)=0}\frac{s^i}{D'(s)}
=
\begin{cases}0,&i<b,\\1,&i=b.\end{cases}
\]

Thus the coefficient vector of the polynomial in (2) solves \(Lk=e_b\). Since \(L\) is symmetric, Cramer's rule proves (3).

The polynomial in (2) can be computed wholly over \(\mathbf F_p\). Define

\[
E_b(X)=
\begin{cases}
1+\displaystyle\frac{8P(X)}{P(0)},&p=12m+5,\\[6pt]
1+\displaystyle\frac{8D(X)}{X D'(0)}
+\displaystyle\frac{3D(X)}{(X-1728)D'(1728)},&p=12m+11.
\end{cases}
\]

These are polynomials of degree at most \(b\), with \(E_b(s)=e_s^2\) at every root of \(D\). Therefore \(K_b\) is the remainder of degree at most \(b\) determined by

\[
144 f(X)D'(X)^2K_b(X)\equiv E_b(X)\pmod{D(X)}.
\tag{7}
\]

The factor being inverted is relatively prime to \(D\). Formula (7) supplies an exact inverse for the original scalar test, with the elliptic moduli retained. For the column from the fixed two-variable array, the division by \(p\) in that array's formula is still required. Neither (3) nor (7) establishes nonvanishing for infinitely many study primes.
