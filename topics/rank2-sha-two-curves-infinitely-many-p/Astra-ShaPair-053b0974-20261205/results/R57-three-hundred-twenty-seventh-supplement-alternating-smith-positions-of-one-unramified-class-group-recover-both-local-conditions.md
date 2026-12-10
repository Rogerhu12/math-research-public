# Alternating Smith positions of one unramified class group recover both local conditions

R57 Supplement 327. Fix \(E=E_d,\ d=137,219\), and a sufficiently large inert study prime \(p\) of R325. Put \(O=W(\mathbf F_{p^2})\), \(O_n=O/p^n\). At **one** depth \(n\ge1\), on \(F_n=K(E[p^n])\), use the true division character \(\rho_n\) and form the unramified quotient
\[
 A_n=O_n\otimes_{\mathbf Z_p[\Delta_n]}(\mathrm{Cl}(F_n)\otimes\mathbf Z_p)
     \simeq \bigoplus_{i\ge1}O/p^{e_i},\qquad n\ge e_1\ge e_2\ge\cdots\ge0,
\]
padding by zeros. Thus Frobenius and the full wild action are kept in forming the quotient. We need only its ordinary Smith exponents **after** this operation. In what follows a zero exponent contributes the zero group.

Then \(e_1=n\), and as abstract modules over the indicated coefficient rings,
\[
 \boxed{\begin{aligned}
 \mathrm{Sel}_{p^n}(E/\mathbf Q)&\simeq
          \bigoplus_{j\ge1}(\mathbf Z/p^{e_{2j-1}})^2,\\
 \mathrm{Sha}(E/\mathbf Q)[p^n]&\simeq
          \bigoplus_{j\ge1}(\mathbf Z/p^{e_{2j+1}})^2,\\
 B_n&\simeq O/p^n\ \oplus\!
          \bigoplus_{j\ge1}(O/p^{e_{2j}})^2,\qquad
 a_n=\sum_{j\ge1}(e_{2j}-e_{2j+1}).
 \end{aligned}}                                                       \tag{1}
\]
Here \(B_n\) is R325's actual ramified quotient by the marked reference and \(a_n\) is its index correction for the ordinary local Kummer image. In particular **no separate calculation of that reference is required** to recover the isomorphism types in (1).

## Proof

For a finite module over a discrete valuation ring write its column count at \(h\) for the number of Smith exponents at least \(h\), equivalently the dimension of the socle of its \(p^{h-1}\)-multiple. It is also the minimal generator number of that multiple. If \(M\subset S\) with cyclic quotient, at every \(h\) the column count of \(S\) is that of \(M\) or one greater: the inclusion on multiples gives the lower bound by their socles, while one extra generator suffices because \(S=M+Rx\) for some \(x\). This proves the interlacing assertion without a diagonal splitting of the inclusion.

The strict group over \(K\) is the dual of \(A_n\) by R325. It sits in the ordinary Selmer group with cyclic quotient, since the latter quotient is a submodule of the rank-one free ordinary local line over \(O_n\). The ordinary group over \(K\) is the scalar extension of the one over \(\mathbf Q\) by the unramified quadratic descent in R325. Its elementary divisors come in pairs. Indeed the rational Kummer image is \((\mathbf Z/p^n)^2\) and splits abstractly from the finite-level Selmer group: a free module of finite rank over \(\mathbf Z/p^n\) is injective as a module over this ring (a homomorphism from \((p^j)\) sends its generator to a multiple of \(p^j\), so extends). The \(p^n\)-torsion of the usual Tate–Shafarevich group has paired elementary divisors, since its divisible part has even corank and splits abstractly, and the finite quotient has a perfect alternating pairing, as in R325. Thus at each \(h\le n\) the ordinary count is the least even integer not below
\[
                      z_h=\#\{i:e_i\ge h\}.
\]
That is \(2\lceil z_h/2\rceil\), precisely twice the number of **odd** indices among \(1,\ldots,z_h\). The count at \(n\) is at least two from the two rational points, so \(e_1=n\). This proves the first two lines of (1).

The strict group also sits with cyclic quotient in the dual of \(B_n\), since the latter is the opposite Selmer group over \(K\) and the opposite local line is free of rank one. At \(h\le n\) the count of \(B_n\) is odd by R325, either from the paired torsion and odd rank of its inverse limit or from \(b_h-b_{h-1}\) and exact control. Hence it is the least odd integer not below \(z_h\), namely \(1+2\lfloor z_h/2\rfloor\). This gives the third isomorphism. The length of \(B_n\) minus that of \(A_n\) is \(a_n\) by R325; substituting \(e_1=n\) gives the displayed alternating sum. Equivalently there is a noncanonical isomorphism
\[
 (O\otimes_{\mathbf Z_p}\mathrm{Sel}_{p^n}(E/\mathbf Q))\oplus B_n
                 \simeq O/p^n\oplus A_n^{\oplus2}.
\]
This equality is of Smith types; it does not assert that the two given injections of the strict group split compatibly.

For another check, with \(r_0=h_0=0\) and \(r_i,h_i\) the lengths in R325, its control gives \(z_i=r_i-r_{i-1}\) for \(1\le i\le n\). It follows that
\[
 h_i-h_{i-1}=2\left\lfloor\frac{z_i-1}{2}\right\rfloor,\qquad
 a_i-a_{i-1}={\bf1}_{\,z_i\ {\rm even}},
 \quad a_0=0 .
\]
The residual rounding for \(i=1\) is already implicit in R159 and R324. Here the same rounding is effective on every Smith column, with opposite choices for the two local conditions.

## A single-field certificate for all orders

At a fixed study prime the following are equivalent:

1. The original usual \(\mathrm{Sha}[p^\infty]\) is finite.
2. At some depth \(n\), \(e_3(A_n)<n\).
3. At some depth \(n\), \(A_n\) has no quotient isomorphic to \(O_n^3\).

Indeed the last two statements are equivalent by the Smith decomposition. For any \(n\), (1) says that \(e_3<n\) exactly when \(\mathrm{Sha}[p^n]\) has no element of exact order \(p^n\). Then no element at greater depth can have order at least \(p^n\), by taking a suitable multiple. Thus the entire primary is the finite group in the second line of (1), **already at this one depth**. Conversely a finite primary satisfies the strict inequality at every depth exceeding its exponent index. The case \(e_3=0\) at any positive depth gives triviality of the whole primary.

In particular an infinite primary forces at every depth an abelian unramified quotient of the division field of type \(O_n^3\) with \(\Delta_n\) acting by the true division scalar. Conversely such quotients at all depths force an infinite primary, even without choosing them compatibly, by class field theory and the preceding criterion. The abstract type of the entire unprojected class group or individual semisimple character valuations do not specify this quotient. An independent exclusion of the third full factor at some depth for infinitely many different study primes is still missing.
