# Formal-log Hankel determinants: exact denominators and the missing original-Sha input

Astra-rank2-Sha-e3e96b8a-20261205, 2026-12-05 (Asia/Taipei).

**Scope.** The lemmas below are proved comparison statements. They concern the formal logarithm of a fixed elliptic curve. No implication from failure of finiteness of its usual Tate–Shafarevich group to a rank drop of these Hankel matrices has been proved. In particular these nonzero determinants are not additional successful study primes. The original fixed double-difference criterion remains [R1113](../results/R1113-the-fixed-gaussian-double-primitive-is-integral-on-the-entire-ordinary-disc.md).

## 1. Torsion poles and the denominator bound

Let \(F(t)=\log_E(t)\), normalized by \(F'(0)=1\), for an integral unramified \(p\)-adic Weierstrass formal group, and put
\[
 h(t)=tF'(t)/F(t)-1=\sum_{n\ge0}h_nt^n.
\]
At good reduction of height \(e=1\) or \(2\), put \(q=p^e\) and \(d_j=(q-1)q^{j-1}\). There are exactly \(d_j\) formal points of exact order \(p^j\), all simple zeros \(\alpha\) of \(F\), with \(v_p(\alpha)=1/d_j\). The Newton polygon of \([p](t)\) gives the first tier; the higher tiers follow by taking preimages in the smaller-valuation region where \([p]\) multiplies valuations by \(q\). Weierstrass preparation counts them. Since \(F'\) is an integral unit series they are simple. Iteration of \([p]\) takes every point of the open disk to the logarithm-isometry disk, so there are no other zeros.

Remove the first \(J\) tiers:
\[
 U_J(t)=\frac{F(t)/t}{\prod_{j\le J,\alpha}(1-t/\alpha)}.
\]
On every closed disk of radius \(R<p^{-1/d_{J+1}}\), \(U_J\) is zero-free and \(U_J(0)=1\). The unit criterion for the one-variable Tate algebra gives
\(\|U_J\|_R=\|U_J^{-1}\|_R=1\). Therefore
\[
 h(t)=\sum_{j\le J,\alpha}\frac{t}{t-\alpha}
       +tU_J'(t)/U_J(t),\qquad
 v_p([t^n]\,tU_J'/U_J)\ge -n/d_{J+1}.                 \tag{1}
\]
For the pole coefficient use \(-\alpha^{-n}\) also at \(n=0\), absorbing the integer number of removed poles into the residual constant.

Fix \(s\ge0\) and consider \(H_m=(h_{s+i+j})_{0\le i,j<m}\). A pole contributes a rank-one matrix. In the column expansion of its determinant at most \(d_j\) columns can come from tier \(j\). With \(L=s+2m-2\), (1) yields
\[
 v_p(\det H_m)\ge-L\left(J+\frac{m}{d_{J+1}}\right). \tag{2}
\]
The bound is automatic if the determinant is zero. Taking the least \(J\) with \(d_{J+1}\ge m\) gives a denominator cost \(O_s(m(1+\log_p m))\). If \(d_1>L\), all entries are already integral.

For the sharper large-prime bound assume \(d_2>L\). The residual matrix after tier one is integral. A \(k\)-row, \(k\)-column pole minor has loss at most
\[
 k(s+2m-k-1)/d_1,\qquad k\le\min(m,d_1),
\]
by the sum of its largest possible row and column indices. If \(d_1\le m\), its maximum is at most \(s+2m-1-d_1\). If \(d_1>m\) and \(L\ge2d_1\), then \(d_1-m\le(s-2)/2\), which gives the same bound. In the remaining case \(d_1>m,L<2d_1\), entries have valuation at least \(-1\), and only the last \((2m+s-1-d_1)_+\) columns can be nonintegral. Consequently
\[
 v_p(\operatorname{den}\det H_m)
       \le(2m+s-1-d_1)_+.                           \tag{3}
\]
Here rational determinants are written in lowest terms; the valuation bound itself also holds over the unramified coefficient ring.

At multiplicative reduction the same height-one argument applies. At additive reduction \([p](t)\equiv0\bmod p\), so \(v_p([p](t))=1+v_p(t)\) on the open disk. There are no nonzero logarithm zeros there; the disk argument gives integral \(h\). Fixed exceptional primes can also be treated separately from the displayed formal group.

For Gaussian CM, the ordinary primes are \(p\equiv1\bmod4\), whereas inert primes have \(d_1=p^2-1\). Primes \(p=O_s(\sqrt m)\) contribute \(o(m^2)\) to the logarithmic denominator by (2). The prime number theorem in progressions and (3) therefore give
\[
 \log\operatorname{den}\det H_m\le(1+o(1))m^2.       \tag{4}
\]
The all-ordinary upper envelope is \(2m^2+o(m^2)\).

## 2. An exact determinant for the Gaussian formal logarithm

For \(y^2=x^3+Ax\), use \(t=-x/y\). Direct differentiation of
\(x=(1+\sqrt{1-4At^4})/(2t^2)\) gives
\[
 F'(t)=(1-4At^4)^{-1/2}.
\]
Thus \(h\) is supported in degrees divisible by four. Write
\(b_n(A)=h_{4n}(A)=A^nb_n(1)\), and
\[
 D_m(A)=\det[b_{1+i+j}(A)]_{0\le i,j<m}.
\]
Then
\[
 D_m(A)=A^{m^2}4^{m^2}(2/5)^m
 \prod_{k=1}^{m-1}
 \left\{\frac{8k(4k-1)(2k+1)(4k+1)}
 {(8k-3)(8k+1)^2(8k+5)}\right\}^{m-k}.             \tag{5}
\]
In particular it never vanishes for \(A\ne0\).

Here is a direct proof of the continued-fraction step in (5). Set
\[
 I(z)={}_2F_1(1/4,1/2;5/4;z),\quad
 H(z)=\sum_{n\ge1}b_n(1)z^n/4^n .
\]
The logarithmic derivative identity gives
\(1+H(z)=(1-z)^{-1/2}/I(z)\). Pfaff's change
\(y=z/(z-1)\) writes \(I(z)=(1-z)^{-1/2}B(y)\), where
\(B(y)={}_2F_1(1,1/2;5/4;y)\). The Pfaff identity here also follows by substituting the two series into their hypergeometric differential equation and checking the constant term.

Put \(a=0,b=1/2,c=1/4\) and
\[
 U_{2k}={}_2F_1(a+k,b+k;c+2k;y),\qquad
 U_{2k+1}={}_2F_1(a+k+1,b+k;c+2k+1;y).
\]
Then \(U_0=1,U_1=B\). Comparing the coefficient of \(y^n\) gives
\(U_{j+1}-U_j=a_{j+1}yU_{j+2}\), where
\[
 a_{2k+1}=\frac{2(2k+1)(4k+1)}{(8k+1)(8k+5)},\quad
 a_{2k+2}=\frac{4(k+1)(4k+3)}{(8k+5)(8k+9)}.
\]
Iterating these identities in formal power series gives the S-fraction. If \(R\) is its tail starting at \(a_2\), then
\[
 H(z)/z=\frac{a_1}{1-z}R(-z/(1-z)).
\]
This is the affine moment change \(u\mapsto1-u\); its triangular change of polynomial basis preserves Hankel determinants.

For completeness, an S-fraction with coefficients \(u_j\) has size-\(m\) moment determinant
\(\prod_{k=1}^{m-1}(u_{2k-1}u_{2k})^{m-k}\).
Expand moments by Dyck paths with a downward step from height \(j\) weighted \(u_j\). Split a path of length \(2(i+j)\) after \(2i\), at height \(2k\), and reverse its suffix. The ratio between suffix and reversed-suffix weights is \(u_1\cdots u_{2k}\). Thus the moment matrix factors as
\(L\operatorname{diag}(1,u_1u_2,\ldots,u_1\cdots u_{2m-2})L^t\),
with \(L\) unit lower triangular. Applying this to the tail above and restoring the factor \(4^n\) proves (5). The path interpretation is also classical; see [Flajolet, Discrete Mathematics 32 (1980)](https://algo.inria.fr/flajolet/Publications/Flajolet80b.pdf). No result from that source is needed beyond the argument just given.

Let \(c_k\) denote the brace in (5). Since \(16c_k=1+O(k^{-2})\),
\[
 D_m(1)=(8/5)^m\prod_{k=1}^{m-1}(16c_k)^{m-k},
 \qquad \log D_m(1)=O(m).                          \tag{6}
\]
This small real size must not be confused with small reduced denominator.

## 3. Sharp denominator asymptotics

For \(p>\sqrt{8m+5}\), put \(r=p\bmod4\) and \(y=p/(8m)\). Counting multiples of \(p\) in the linear factors of (5) yields
\[
 v_pD_m(1)=mS_r(y)+O(m/p+1),\quad
 S_r(y)=\sum_{n\ {\rm even}}(1-ny)_+
             -2\sum_{n\equiv r\ (4)}(1-ny)_+.      \tag{7}
\]
To check the numerator count, its four families \(k,2k+1,4k-1,4k+1\), at scale eight, give the disjoint indices \(8j\), \(4j\) with \(j\) odd, and \(2j\) with \(j\) odd. These exhaust the even indices. The denominator gives twice the indices \(n\) with \(nr\equiv1\bmod4\). Removing the fixed shifts in \(m-k\) costs \(O(1)\) per multiple, as in (7).

The period-four weights for \(S_1\) are \((-2,1,0,1)\), whose partial sums are nonpositive; hence \(S_1\le0\). For \(S_3\), each block is
\(f(4j+2)-2f(4j+3)+f(4j+4)\ge0\), with the convex function \(f(n)=(1-ny)_+\). The total error in (7), weighted by \(\log p\), is \(O(m\log m)\). Small primes contribute \(o(m^2)\) by (2), applied to the compressed sequence, or by direct valuation of (5).

The prime number theorem in progressions, first on \(\epsilon\le y\le1\), then with \(\epsilon\downarrow0\), gives
\[
 \log\operatorname{den}D_m(1)
   =\left(2\log2+\frac{\pi}{2}+o(1)\right)m^2.       \tag{8}
\]
Indeed the constant is
\[
 -4\int_0^1S_1(y)\,dy
 =-2\sum_{n\ge1}
 \frac{{\bf1}_{2\mid n}-2{\bf1}_{n\equiv1\ (4)}}{n}
 =2\log2+\pi/2 .
\]
Bounded partial sums justify the limiting integral and the convergent grouped harmonic sum. The last equality is the alternating harmonic series together with the Leibniz series.

For a fixed nonzero integer \(A\), multiplying by \(A^{m^2}\) changes the denominator by only \(o(m^2)\): at the finitely many primes dividing \(A\), the negative valuations of \(D_m(1)\) are \(O_p(m\log m)\). Its numerator acquires \(\log|A|m^2+o(m^2)\). This statement uses the original integral parameter. Replacing \(b_n(A)\) by \(b_n(A)/(4A)^n\) shifts the determinant by \((4A)^{-m^2}\), whose finite-prime cost is of order \(m^2\) and cannot be dropped.

For the uncompressed matrix \(h_{1+i+j}\), of size \(m=4k\), group indices modulo four. The only nonzero blocks have residue sum three, and their four determinants are \(D_k(A)\). The block reversal has even sign, so
\[
 \det[h_{1+i+j}]_{0\le i,j<4k}=D_k(A)^4,\qquad
 \log\operatorname{den}\det
 =\left(\frac{\log2}{2}+\frac{\pi}{8}+o(1)\right)m^2. \tag{9}
\]
Formula (9) sharpens (4) for this particular sequence.

## 4. A meromorphic extension and its limit

For fixed \(r\) and \(M(t)\in W[[t]]\), at \(p>r\) the function
\(M(t)(t/F(t))^r\) has poles of order at most \(r\) at the same formal torsion points. Its principal coefficients in the basis \((1-t/\alpha)^{-k}\) are integral: the first \(r-1\) Taylor coefficients of \(F(t)/(t-\alpha)\) use \(F'\) divided only by \(1,\ldots,r\), and \(F'(\alpha)\) is a unit. On a circle beyond the removed poles, \(|F/t|\ge1\), and those principal parts have norm at most one. The residual norm and coefficient bound follow as in (1).

Each root now contributes sequences
\(\binom{n+k-1}{k-1}\alpha^{-n}\), spanning at most \(r\) columns. Thus (2) becomes
\[
 v_p(\det)\ge-L\left(rJ+\frac{m}{d_{J+1}}\right).
\]
This yields a quadratic global denominator budget for fixed \(r\). It does not apply without further work to arbitrary powers of \(\log(F/t)\), and it does not supply the bad-prime rank drop for an original CLS trace.

Finally, a central zero of fixed order \(r\) only weights primitive-root columns by \(T^r\); its valuation gain per column is \(r/(p-1)\). The full \(p-1\)-root determinant gains \(r\), not a growing corank. A zero of a weighted total does not say that its individual root weights vanish. Any transfer to the original usual Sha therefore still needs a proved rank reduction or a stronger original coefficient identity.
