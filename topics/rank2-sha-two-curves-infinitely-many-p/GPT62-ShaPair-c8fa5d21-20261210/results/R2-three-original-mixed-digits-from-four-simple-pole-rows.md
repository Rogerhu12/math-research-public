# R2. Four fixed simple-pole rows and the three actual mixed Newton digits

2026-12-10. **Proved intermediate result.** This is a continuation of [R1](R1-complete-marked-cartier-generating-function-and-first-mixed-digit.md), not a proof of either original usual-Kummer Sha goal.

## 1. The characteristic-zero simplification

Retain all notation and actual old data of R1. In particular \(v_Q=e_{T-Q}\), \(L=L_T=y/x\), \(S(X)=\zeta(X)+L(X)=\zeta(X+T)-\zeta(T)\), and \(a_Q\) is the original full weight. For \(h=0,1,2,3\) put
\[
\rho^{(h)}_Q=a_Qv_Q^h,\qquad B^{(h)}=\sum_Q\rho^{(h)}_QL_Q.
\]
These are four fixed rows on the original curve, and no new auxiliary points, fields, or changed characters are used in the original extraction. The arrays have zero sum. For \(h=0\) this is the first original central cancellation; for \(h=1\) use
\(v_Q=-e_{Q+T}\), old weight invariance under \(T\), and the second original central cancellation; for \(h=2,3\) use \(a_{iQ}=ia_Q,\ v_{iQ}=-iv_Q\). The last two identities make the weighted sum transform by a factor different from one.

Let \(H_j^\nu\) be the characteristic-zero rational functions (3) of R1. We prove the useful exact identity
\[
\boxed{H_h^a=B^{(h)}\quad (h=0,1,2,3).}\tag{1}
\]
It is an equality of rational functions on the *original* characteristic-zero elliptic curve.

The generating function \(\mathcal H_a(t,P)\) has
\[
\mathcal H_a(it,iP)=\mathcal H_a(t,P),\quad
H_h^a(iP)=i^{-h}H_h^a(P).
\tag{2}
\]
For the first equality use \(\sigma(iz)=i\sigma(z)\), \(\zeta(iz)=-i\zeta(z)\) on the square lattice, \(S(iP)=-iS(P)\), \(a_{iQ}=ia_Q\), and reindex the full old set. The identity for \(S\) also follows directly from \(S=\zeta+L\) and \(L(iP)=-iL(P)\), so there is no unaccounted period constant from the \(i\)-fixed two-torsion point. By (2) and regularity at \(O\),
\[
\operatorname{ord}_O H_h^a\ \ge 4-h\quad(0\le h\le3).
\tag{3}
\]
At \(h=0\), this uses \(H_0^a(O)=\sum a_Q e_Q=0\); for \(h=1,2,3\) use the nontrivial eigenvalue and the additive local parameter \(z\) with \(z(iP)=iz(P)\).

By R1 (8) and \(a^T=a\),
\[
H_h^a(P+T)=H_h^a(P)+\sum_{j<h}{h\choose j}(-L(P))^{h-j}H_j^a(P).
\tag{4}
\]
The terms with \(j<h\le3\) on the right are regular at \(O\): \(L\) has a simple pole there, and (3) gives order at least \(4-j-(h-j)=4-h\). Thus \(H_h^a\) is regular at \(T\), not merely of pole order \(\le h\). The same argument gives regularity at \(T\) also for \(h=4\), but that index can have a holomorphic constant and is not needed here.

R1 (7) gives simple old residues \(a_Qv_Q^h\). They agree with those of \(B^{(h)}\omega\); the zero sum makes the latter regular at \(O,T\). Consequently \(H_h^a-B^{(h)}\) is a global holomorphic rational function, hence constant. At \(h=0\) equality is already R1 (6). For \(1\le h\le3\), both functions have eigenvalue \(i^{-h}\) under \(i\) (for the row this follows by reindexing \(Q\mapsto iQ\) and \(L_{iQ}(iP)=-iL_Q(P)\)). No nonzero constant has this eigenvalue. This proves (1). In particular
\[
B^{(h)}(O)=0\quad(0\le h\le3).
\tag{5}
\]

## 2. Exact original Gaussian expansion through the three mixed diagonals

Let \(K\) be the actual Gaussian-corrected series of R1 (12), with its original rational scalar \(u\). In characteristic zero put
\[
S_c(X)=S(X)-uX^p/p.
\]
The definition (3) of R1, with \(t=-Y\), gives the exact identity
\[
K(X,Y)=Y\exp\big(Y S_c(X)-(u/p)XY^p\big)\mathcal H_a(-Y,P(X)).
\tag{6}
\]
This retains the entire original old row. Indeed the factor \(\exp(YS(X))\) cancels precisely the additional shifted zeta in \(\mathcal H_a\), while the two other exponential terms are exactly the original two Gaussian corrections. There is no additive or multiplicative scalar omitted in (6).

Since \(p\ge7\), the term \(XY^p\) in (6) cannot affect a coefficient \(Y^{l+1}\) with \(1\le l\le3\). Using (1), we have the characteristic-zero identity
\[
\boxed{[Y^{l+1}]K(X,Y)=
\sum_{h=0}^l\frac{(-1)^h}{h!(l-h)!}S_c(X)^{l-h}B^{(h)}(X)
\quad (1\le l\le3).}\tag{7}
\]
In particular at \(l=1\) the previously obtained quadratic expression \(\zeta_c B_a+B_{ae}\) is equivalently \(S_c B^{(0)}-B^{(1)}\). Formula (7) gives all three relevant mixed rows using only four fixed simple-pole rational rows and one common scalar series, rather than separately computing the moving global corrected-zeta gauges for each mixed order.

## 3. Reduction and the exact third carry

Use the actual good inert prime, place \(w\), \(r\), and \(u\in\mathbf F_p^\times\) of R1. The previous result 273e4dbb §3 proves that the Laurent coefficients of \(\zeta-(u/p)X^p\) are integral below degree \(p^2-2\). The inverse formal logarithm bound there proves the same for the Laurent coefficients of \(L=y/x\) through degree \(3p\) (write \(L=-w_0^{-1}\sqrt{1-Dw_0^4}\) with the algebraic parameter \(w_0=x^{-1/2}\), then use the integral inverse through degree \(<p^2\)). These ranges include every index used here, since \(3p+1<p^2\) for \(p\ge7\). The principal terms cancel in \(S_c\), whose order is at least three. Thus all coefficients
\[
s_{k,m}=[X^m]S_c(X)^k,\qquad 0\le k\le3,\quad 0\le m\le3p
\]
are integral at \(w\); \(s_{0,0}=1,\ s_{0,m}=0\) for \(m>0\). They are rational, so their reductions lie in \(\mathbf F_p\). The \(s_{k,m}\) are obtained from the actual scalar lift before reduction; in particular the coefficient at degree \(p\) of \(S_c\) is not discarded.

Write
\[
[B^{(h)}]_w=\sum_{n\ge0}B_{h,n}r^n.
\]
The exact shear of f4a59601 gives
\[
r=X+\frac{D}{3u}X^{3p}\pmod{X^{3p+1}},
\tag{8}
\]
since \(S(X)=DX^3/3+O(X^7)\). When replacing \(X\) by the inverse of (8) in \(S_c(X)\), the change starts at degree \(3p+2\), by the order \(\ge3\) of \(S_c\). Thus \(S_c(X(r))\) and \(S_c(r)\) have the same reduced jets through degree \(3p\).

Let \(C_l=[u^l b_l/p^l]_w=[K_{pl,l+1}]_w\) be the actual first three normalized Newton digits. The equality with the diagonal coefficient uses the exact original carry formula of 273e4dbb; \(l\le3<p-1\), so no other \(XY^p\) carry enters that equality. In passing from the actual additive \(X\) coordinate to \(r\), the only additional carry in the three diagonals is at \(l=3\), precisely the \(D/(3u)\) times the linear coefficient in (8), as already recorded in f4a59601. In (7), every term with \(h<3\) has \(S_c\)-order at least three, so the linear term of the \(l=3\) row is \(-B_{3,1}/6\). Therefore
\[
\boxed{C_l=
 \sum_{h=0}^l\frac{(-1)^h}{h!(l-h)!}\sum_{m=0}^{pl}[s_{l-h,m}]_w B_{h,pl-m}
 -\mathbf1_{l=3}\frac{D}{18u}B_{3,1}.}\tag{9}
\]
The third carry is retained with its correct sign and normalization. This proof does not identify any uncorrected \(r\)-index with the additive \(X\)-index at degree \(3p\).

## 4. Replace every needed marked row coefficient by a jet of the fixed generating series

Apply Theorem A of R1 to each of the four zero-sum arrays \(\rho^{(h)}\). Let \(\tilde\rho^{(h)}=\tau^{-1}(\rho^{(h)})\) on the fixed old-data field at \(w\). Given \(1\le n\le3p\), uniquely write \(n=pm+b,\ 0\le b<p\). Define
\[
\begin{split}
j(n)&=p-1-b,\\
J_{h,n}&=u^{-j(n)}
 \left[\frac{\delta^m H_{j(n)}^{\tilde\rho^{(h)}}(O)}{m!}\right]_w,\qquad J_{h,0}=0.
\end{split}\tag{10}
\]
Here \(0\le m\le3\), so \(m!\) is a unit. Formula (14) of R1 and \(dr=\omega\) give
\[
\boxed{B_{h,n}=J_{h,n}^{\,p}\qquad(0\le n\le3p).}\tag{11}
\]
Indeed if \(j(n)\le p-2\), R1 identifies the full corresponding Cartier rational function. If \(j(n)=p-1\) and \(n>0\), then \(b=0\) and \(m\ge1\), so the only undetermined constant in R1 is annihilated by \(\delta^m\). At \(n=0\), (5) gives the prescribed zero. Thus all terminal Cartier constants are accounted for. The reduction of the characteristic-zero invariant derivative agrees with the invariant derivative of the reduction because the rational section is integral near \(O\) by Theorem A. Formula (10) uses only fixed characteristic-zero functions and invariant jets of order at most three, even though the index \(j(n)\) itself can grow up to \(p-1\).

Taking the inverse Frobenius of (9), using that every scalar there is in \(\mathbf F_p\), proves the complete low-window formula
\[
\boxed{C_l^{1/p}=
 \sum_{h=0}^l\frac{(-1)^h}{h!(l-h)!}\sum_{m=0}^{pl}[s_{l-h,m}]_w J_{h,pl-m}
 -\mathbf1_{l=3}\frac{D}{18u}J_{3,1},\quad 1\le l\le3.}\tag{12}
\]
All entries are integral, and every factor is prescribed by the original row and one fixed Frobenius class. No separate high-order rational pole calculation at \(T\) remains in these expressions. The special case \(l=1\) is a simplified version of (5) of R1, with the regular scalar \(S_c\) replacing the two pieces of the Laurent \(\zeta_c\) calculation.

The equalities (7) and (12) are for the three actual *leading normalized digits* modulo \(p\), not a claim to recover their complete higher \(p\)-adic precision. In particular, one must not identify \(C_1=C_2=C_3=0\) with the original failure condition at every depth. The necessity of these equalities under an original order-at-least-four hypothesis follows from the Newton-tail result 273e4dbb; the arithmetic implication to that hypothesis is a separate previously recorded interface and is not reproved here.

## 5. What is and is not obtained

R1 identified a fixed generating function for the complete first marked Cartier window and paid its exceptional \(p-1\) index. R2 shows that the actual first three mixed Gaussian rows reduce exactly to four fixed simple-pole rows, and uses R1 to express their genuine leading mixed digits by low invariant jets (order at most three) of that generating function. The original third shear term is present in (9) and (12).

This does not prove nonvanishing of the specified finite combinations as \(p\) varies. In particular, the nonzero cubic sideband of 5289626d/#85 R294 is not enough to control the other terms of (12); the fixed functions still occur at moving indices, and the full scalar \(s_{k,m}\) can also vary with \(p\). No valuation upper bound at the required threshold, no new successful study prime, and neither original usual-Kummer Sha endpoint follows. Full repository priority review remains incomplete. The original weak-vanishing interface and original auxiliary absolute class \(C_q\) of #84 R5 are untouched.

All inputs are the actual local identities in R1, 273e4dbb and f4a59601; the third carry is credited explicitly to f4a59601. The proof is purely algebraic/analytic in the fixed original local data and does not use an unverified external global theorem, additional Lean axiom, finite-p experiment, modified Selmer condition, or auxiliary successful curve.
