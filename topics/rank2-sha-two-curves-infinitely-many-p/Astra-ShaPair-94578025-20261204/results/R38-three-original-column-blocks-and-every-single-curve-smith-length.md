# R38 — Three consecutive blocks of original columns bound every single-curve Smith length

**Status: proved intermediate result.** The upper bounds apply to the displayed original rectangular array and a nearby actual square with specified column replacements. They do not bound the predetermined R4 determinant or prove usual primary finiteness. Use [R34](R34-paired-digits-and-actual-nonunit-lifts-on-all-even-boxes.md), [R27](R27-all-even-digit-boxes-of-the-original-kronecker-kernels.md), [R33](R33-the-full-original-tame-projection-and-nine-primitive-coefficients.md) and the same true quadratic coefficients of [R7](R7-original-pair-of-inert-blocks-with-four-dimensional-cokernel.md).

Fix \(d=137\) or \(219\), a sufficiently large inert \(p\), \(M=p^2-1\), \(\lambda=p/M\), and \(N=p^h\) with even \(h=2e\ge2\). Write \(C_{kl}=[u^kz^l]\xi H_d(\xi u,\xi z)\) with \(v_p(\xi)=\lambda\). All \(N\) Smith valuations of the single original \(N\)-by-\(3N\) rectangle with rows \(0,\ldots,N-1\) and columns \(0,\ldots,3N-1\) satisfy
\[
                         e_i\le H=h+\lambda+2/(p+1)+2/M.                 \tag{1}
\]
Consequently its total length is \(O(N\log_p N)\), independently of the usual-primary group of this curve. The estimate also holds with the genuine positive rows \(1,\ldots,N-1\) after zero-row deletion.

For these \(N-1\) positive rows, consider the **particular original R4 square** whose columns are the first independent columns. There is a genuine individual square on the same rows, obtained by changing at most
\[
        b\le (2\sqrt{8p}+5)N/p^2+O_d(\sqrt N+1)                         \tag{2}
\]
of its columns, whose Smith exponents are all at most \(2H\). Its replacement columns are among the first \(3N\) original columns and the increase in its sum of indices is at most \(3Nb\). Formula (2) locates how few original pivot choices must account for any larger maximum of the specified R4 minor. No change in the original measures, marks or source coordinates occurs.

## The next two digits in the actual rectangular exponential

Use R34's paired weight \(w'(k)=s_{p^2}(k)/M\), its true diagonal \(D_{kk}\) of this valuation on all nonnegative indices, and \(t'=\xi/\pi^{1/(p+1)}\) of valuation \(1/(p+1)\). Divide entry \((k,l)\) by \(D_{kk}D_{ll}\xi(t')^2\). R34's coefficientwise proof of integrality works on the rectangle: the no-cost internal \(p\)-carries and unit-cost \(p^2\)-digit-boundary carries depend on the indices themselves, and the weighted estimate for the primitive is independent of the box. After reduction only the three actual quadratic Taylor monomials of \(B^\circ_d\) survive among its primitive terms. Denote their normally ordered operator on the first square by
\[
                  Q=c_{20}X^2+c_{11}XY+c_{02}Y^2 .
\]
Here \(X\) multiplies by the first target digit and \(Y\) is first-source lowering conjugated by the original invertible paired exponential \(E'\), as in R34. The genuine axial coefficient \(c_{02}\) is a unit by R7.

Write \(q=p^2\) and \(V=\kappa[x_0,\ldots,x_{e-1}]/(x_j^q)\) for the target after reduction. Let \(U\) be multiplication by \(x_{e-1}^{p}\). Label a source in block \(m=0,1,2\) by \(l=mN+l'\), \(0\le l'<N\). In addition to the \(e\) original source variables \(y_0,\ldots,y_{e-1}\), use a new \(y_e\) for the base-\(q\) digit \(m\). With all target indices \(<N\), the reduced exponential polynomial is R34 (2) times the single additional factor
\[
                          e_p(x_{e-1}^p y_e),\qquad
                e_p(s)=\sum_{n=0}^{p-1}s^n/n! .                       \tag{3}
\]
Indeed obtaining the low digit of \(y_e\) with no new target digit is possible precisely by pairing it with the preceding last high target digit; the other adjacent target digit would lie out of range. Equivalently take R34 (2) with \(e+1\) pairs, then discard all terms with a positive power of \(x_e\). This specialization gives (3) inside the truncated algebra. The coefficient of \(y_e^m\) is \(U^m/m!\). For the primitive monomial multiplying this exponential on the right, a shift \(z^j,\ j\le2\), acts in the first low pair of source digits. A crossing out of that pair has positive cost in the paired normalization and disappears modulo the maximal ideal, including a crossing into \(y_e\) when \(e=1\). Thus the reduced block has image
\[
                               U^m Q(V)/m! .                            \tag{4}
\]
To see the operator ordering explicitly, on block \(m\) the three maps are row shifts \(X^i\) followed by the exponential \(U^m E'/m!\) on the first \(e\) source digits composed with the same low source lowering \(L_0^j\). The target multiplications \(X\) and \(U\) commute. Right change by \(E'^{-1}\) on these source digits gives \(U^m X^iY^j/m!\). In particular the three factors in (4) are realized by the original successive sets of columns. No target multipliers are supplied separately.

## The second commutator on the actual fiber

R34 proves \(V\) free over the finite local algebra generated by \(A_j=x_j^p+x_{j-1}^p\), \(B_j=\partial_{x_j}\) for \(1\le j<e\), with each generator's \(p\)th power zero. They centralize \(X,Y\). They also commute with \(U\), since a derivative kills a \(p\)th power in characteristic \(p\). Thus the sum of the three images in (4) is a submodule over this algebra. In its residue fiber R34 identifies \(x_j^p=(-1)^j x_0^p\) and identifies \(X,Y\) with their genuine \(e=1\) action. In particular \(U=(-1)^{e-1}X^p\) on that fiber. In the plane coordinates of R34,
\[
              X=x-\partial_y C_x,\qquad Y=y+\partial_x C_y .
\]
Here \(C_x,C_y\) extract the top \(x^{p-1},y^{p-1}\) coefficients. The first operator represents multiplication by the full \(q\)-length target digit; its \(p\)th power is \(-\partial_y\). Directly, the plane monomial \(x^i y^v\) represents \(x_0^{i+p(p-1-v)}/(p-1-v)!\), and multiplication by \(x_0^p\) lowers \(v\) with factor \(-v\), including zero at \(v=0\). Both \(C_y\partial_y\) and \(\partial_y C_y\) vanish, so that \([Y,X^p]=[y,-\partial_y]=1\). Also \([X,X^p]=0\). Therefore in this actual residue fiber
\[
            [[Q,U],U]=2c_{02}\operatorname{Id}.                       \tag{5}
\]
This computation uses the ordered \(XY\); it needs no commutativity of \(X\) and \(Y\). Expanding (5) as \(QU^2-2UQU+U^2Q\) shows that \(Q(V)+UQ(V)+U^2Q(V)\) maps onto the entire fiber. Since all three are submodule images as above, Nakayama's lemma gives surjectivity on the whole \(V\). For \(e=1\) there are no extra generators and the same proof applies directly.

The integrally normalized rectangular matrix has a unit full-size minor over the valuation ring. Restoring the common scalar and diagonals costs at most \(\lambda+2/(p+1)\), \(h/2\) on the rows, and \(h/2+2/M\) on the columns, since the new digit is \(m\le2\). This proves (1). An integral right inverse after scaling projects to any subset of the rows. Valuations of the original elementary divisors are unchanged on passing to the finite coefficient extension with the paired scalars.

## Exchanging few of the genuine R4 positive-row pivots

Write \(n=N-1\), \(H_0=h+\lambda+2/(p+1)\). By R34 the number of valuations of the first \(N\) square columns above \(H_0\) is bounded by the first term on the right of (2). Deleting the row zero cannot increase this count. Restricting to the common column indices with the R4 square on the \(n\) positive rows loses at most \(O_d(\sqrt N+1)\) in truncated rank: R4's bound on the total displacement from the consecutive first \(n\) columns gives at most that many differing indices. Adding the remaining true first-independent columns cannot lower the rank at the threshold. The same elementary-divisor inequality handles a weak threshold by using the next value in the value group. Thus the \(n\)-row true R4 matrix has at least \(r=n-b\) valuations at most \(H_0\), with \(b\) as in (2).

Choose \(r\) genuine columns of the R4 square and \(r\) rows minimizing the valuation of a nonzero \(r\)-minor. Equivalently the chosen minor generates the \(r\)th determinantal ideal over the DVR. The column submatrix \(D_0\) made of those \(r\) columns in all \(n\) rows has its first \(r\) elementary valuations exactly the \(r\) smallest of the R4 matrix: each is bounded below by the corresponding one for the full square by the quotient/Smith inequality, and the sum equals the minimum just attained. In particular each is \(\le H_0\). An integral change of row basis identifies the saturation of its column span with the first \(r\) coordinate directions of \(\mathcal O^n\). On that summand its square matrix has inverse valuation loss at most \(H_0\).

On the complementary free quotient, the projected first \(3N\) genuine columns generate a lattice containing the ideal of valuation \(H\) times the full quotient by (1). Among these columns choose a basis of that lattice by Nakayama over the DVR; its inverse loses at most \(H\). Adjoining those \(b\) columns to the selected \(r\) first-independent columns gives a block upper triangular full square, with integral off-diagonal block because the original \(C\) is integral. The block inverse loses at most \(H_0+H\le2H\). All newly chosen indices are below \(3N\), so their total excess displacement is at most \(3Nb\). This proves the second assertion including the cases \(r=0\) or \(b=0\) with their empty blocks. R4's minimality gives the lower bound zero for the change in total sum of indices.

Thus for these original adjacent matrices, even the single marked divisor has no direction of depth proportional to \(N/p\) after the displayed column extension at fixed \(p\). The estimate for the neighboring square allows the listed replacements. Its inverse does not bound the inverse or the determinant of the predetermined R4 square, since the linear transformations expressing the extra columns in that specific pivot basis may have denominators. None of these local conclusions establishes infinitude of the required ordinary Tate--Shafarevich finiteness places.
