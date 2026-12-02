# A thick closed input with one exact waist resonance and a polynomial all-frequency Green bound

The [bounded physical turn](R938-a-thick-slow-entrance-and-bounded-negative-turn-with-an-exact-regular-waist-mode.md) supplies a rotational reference with a positive entrance, a genuine flat cone, a negative lens, one true round end, and its regular \(k=2\) Neumann waist column. A small change of **two real segment lengths**, on a new input, gives more than the [qualitative removal of extra integer zeros](R938-removing-every-other-integer-planar-waist-resonance-on-a-thick-closed-material.md). For almost every sufficiently small added length, all integer \(k\ge1,\ k\ne2\) have nonzero irregular coefficient, and the entire half-line inhomogeneous radial Green kernels have at most polynomial growth in \(k\) in the scaled position/derivative coordinates. This controls the actual propagation, including both positive intervals and the intervening negative region. It is a finite loss of angular derivatives for this *linear* normal operator. There is still a real twofold resonant equation (cosine and sine), no nonlinear inverse theorem, and no construction here of a finite bending or a single nonaxisymmetric closed embedding.

## Two physical lengths, one exact Robin condition

Use the dimensionless canonical \(s\) of that cap, with \(q=1\) on its actual spherical tail. For data \(y''=k^2 q y\), use the pair \(v=(y,y'/k)\) and unit Neumann inlet \((1,0)\). Past the finite core end \(e\) regularity for the homogeneous mode means precisely \(v_1(e)+v_2(e)=0\), the decaying round mode. Choose any interior point in the strictly negative constant-*physical-curvature* part of the lens. Write the original dimensionless potential at this point as \(-c^2,\ c>0\). Cut the profile there and insert a segment of variable length \(h\) with the *constant dimensionless potential* \(-c^2\). The two joins preserve continuity of \(q\). Independently vary the length \(\ell\) of the preceding true zero-potential cone, without changing any other transfer segment. Segments retain their own local coordinates. The signed length extension in the two transfer matrices at zero permits an ordinary implicit-function argument; the actual inserted lengths will be positive.

For each \(k\), the regularity residual has the exact form
\[
 f_k(\ell,h)=(A_k+B_k\ell)\cos(kch)+(C_k+D_k\ell)\sin(kch).
 \tag{1}
\]
The cone matrix in the scaled coordinates is \(\bigl(\begin{smallmatrix}1&k\ell\\0&1\end{smallmatrix}\bigr)\), and the inserted matrix is \(\bigl(\begin{smallmatrix}\cos&\sin/c\\-c\sin&\cos\end{smallmatrix}\bigr)\). All other real transfer matrices have determinant one. For every \(k\ge1\) the two coefficient columns \((A_k,C_k)\) and \((B_k,D_k)\) are independent. Indeed at the cone inlet \(v=(a,b)\) has \(a>0,b>0\) from the nonnegative nonconstant positive shoulder. The two vectors \((a,b),(kb,0)\) have nonzero determinant. The transfer to the insertion is invertible. From its far end to the Robin evaluation there is a nonzero row \(r\). The map from a vector \(v\) there to the cosine/sine coefficients \((r v,r J_c v)\), \(J_c=\bigl(\begin{smallmatrix}0&1/c\\-c&0\end{smallmatrix}\bigr)\), is invertible, with smallest singular value at least a positive constant depending on \(c\) times \(|r|\). This follows also by conjugating \(J_c\) to an orthogonal quarter turn.

At \(k=2,\ h=0\) the actual original length \(\ell_0>0\) solves (1). Since \(A_2+B_2\ell_0=0\), independence gives \(B_2\ne0\), \(C_2+D_2\ell_0\ne0\). Therefore there is a real analytic \(\ell(h)>0,\ell(0)=\ell_0\) keeping the true \(k=2\) residual zero, with
\[
 \ell'(0)=-2c(C_2+D_2\ell_0)/B_2\ne0 .
\]
Shrink to a compact positive-length interval \(I\) with \(\ell'\) bounded away from zero. Such intervals can be chosen arbitrarily close to zero. Denote by \(F_k(h)\) equation (1) along this one curve.

For each integer \(k\ne2\), \(F_k\) is not identically zero on any open interval. The unique projective choice of \(\ell\in\mathbb RP^1\) solving \(f_k(\ell,h)=0\) is an invertible real projective transformation of \([\cos(kch):\sin(kch)]\). Its least positive period is exactly \(\pi/(kc)\). If its graph agreed with that for \(k=2\) on an interval, clearing denominators and analytic continuation gives equality as projective maps of \(h\) on the whole real line. Their least periods differ. This proves the finite-frequency assertion without any presumed asymptotic separation.

## A quantitative exceptional-set estimate

Write \(N_k=(A_k^2+B_k^2+C_k^2+D_k^2)^{1/2}>0\). Constants below can depend on the compact length interval and on \(c\). For all sufficiently large \(k\) and \(0<k\tau<1\),
\[
 {\rm meas}\{h\in I:|F_k(h)|<\tau N_k\}\ \le C(k\tau)^{1/3}.
 \tag{2}
\]
Partition \(I\) into intervals of lengths in \([1/(2k),1/k]\), and on a cell with left endpoint \(h_j\) put \(u=k(h-h_j)\). Use the four local basis functions \(\cos(cu),\sin(cu),L_j(u)\cos(cu),L_j(u)\sin(cu)\), where \(L_j=k(\ell(h_j+u/k)-\ell(h_j))\). The coefficient vector has norm
\[
 N_{k,j}=\bigl((A_k+B_k\ell_j)^2+(C_k+D_k\ell_j)^2
                    +(B_k/k)^2+(D_k/k)^2\bigr)^{1/2}\ge c_I N_k/k .
\]
The phase \(kch_j\) only rotates the two pairs, and the inequality follows by recovering the original four numbers using bounded \(\ell_j\).

In \(C^4\) on the cell, \(L_j\) tends uniformly to \(\ell'(h_j)u\), in the sense that their difference is \(O(1/k)\); use the bounded higher derivatives on a slightly larger interval. The zeroth through third derivative matrix of the limiting four functions is invertible everywhere, uniformly for \(|\ell'(h_j)|\) bounded above and below. Indeed \(\cos cu,\sin cu,u\cos cu,u\sin cu\) are a fundamental system of \((\partial_u^2+c^2)^2y=0\), and the last two columns are multiplied by the nonzero \(\ell'(h_j)\). For every unit combination at least one derivative of order \(0,\ldots,3\) thus has magnitude bounded below at every point, for all sufficiently large \(k\). Uniform fourth-derivative bounds give a cover by a bounded number of subintervals, each with one of these derivative bounds throughout. If the order is \(p=1,2,3\), the length on which the function has absolute value at most \(z\le1\) is \(O(z^{1/p})\): in a set of measure \(m\) one can choose \(p+1\) points separated by at least \(m/(3p+3)\), e.g. by discarding small neighborhoods successively; their divided difference, multiplied by \(p!\), equals a \(p\)-th derivative and is bounded above by \(C_p z/m^p\). Order zero gives an empty small sublevel set. Apply this with \(z\le C k\tau\) after normalizing by \(N_{k,j}\), and sum the lengths \(du/k\) of \(O(k)\) cells. Increasing the constant covers the range \(Ck\tau\ge1\), proving (2).

For any \(P>4\) put \(\tau=k^{-P}\). The right sides are summable, so almost every \(h\in I\) belongs to only finitely many bad sets. Discard also the countable union of the isolated zero sets of the nonidentically-zero \(F_k,\ k\ne2\). Absorbing finitely many frequencies into a constant yields
\[
 |F_k(h)|\ge c(h,P)\,k^{-P}N_k,\qquad k\ge1,\ k\ne2 .
 \tag{3}
\]
One can obtain every \(P>4\) on a common full-measure set by first using rational \(P>4\). No explicit certified decimal \(h\) is being selected.

## Passing from relative denominators to the actual Green kernels

On the finite material core split at \(a,b\) so \(q\ge0\) on \([0,a]\), \(q\le0\) on \([a,b]\), \(q\ge0\) on \([b,e]\); take \(a\) to be the inlet of the flat cone. The sign pattern follows from the original lens formula. On its exit the quantity \(l_0=\sin\beta/p\) is nondecreasing, since \( (l_0)_t=\cos\beta\, (1-S)(4p+\sin\beta)/p^2\). Thus \(4-S(4+l_0)=\beta_t\) changes sign exactly once. On each original closed piece the formulas are analytic in a neighborhood in its local variable, and \(p,\sin\beta\) are strictly positive; thus \(|q|\) on the negative block has a finite number of monotone pieces, allowing also constant pieces. The added segment and the varying cone preserve a common finite bound on this count.

Every partial transfer and inverse within the middle block has norm at most \(C k^m\) for some fixed finite \(m\), including endpoints where \(q=0\). To prove this write \(d=-q\ge0\), \(w=y'/k\), \(E=(d+k^{-2})y^2+w^2\). Then \(E'=d'y^2+2yw/k\), giving
\[
 |E'|\le\bigl(|d'|/(d+k^{-2})+1\bigr)E .
\]
On each monotone piece the first integral is bounded by \(\log(1+k^2\|d\|_\infty)\). The energy and Euclidean state norm squared differ by at most fixed constants and a factor \(k^2\). Gronwall in either direction proves the assertion. Only polynomial control is needed here.

Let \(u_L\) be the scaled vector from the Neumann inlet and \(u_R\) the vector from \((1,-1)\) at \(e\) propagated backwards. The true determinant \(|\det(u_L,u_R)|\) is \(|F_k(h)|\). The coefficient norm \(N_k\) is bounded below by
\[
 N_k\ \ge c k^{-m_1}|u_L(a)|\,|u_R(b)|.
 \tag{4}
\]
In fact evaluate just the sine/cosine coefficient pair at one fixed positive reference cone length \(\ell_0\); its norm is at most \((1+\ell_0)N_k\). The cone sends the positive inlet \((a_1,a_2)\) to \((a_1+k\ell_0 a_2,a_2)\) with norm at least the inlet norm. Partial negative transfer up to the insertion can lose only a polynomial factor. The output covector propagated backwards from the spherical Robin row to the insertion has norm at least \(c k^{-m}|u_R(b)|\): the row equals, up to sign, the determinant pairing with the corresponding backward vector, and the remaining negative partial transfer has polynomially bounded inverse. The singular-value bound in the proof of (1) gives (4).

For **all** \(0\le x\le y\le e\) one also has
\[
 |u_L(x)|\,|u_R(y)|\ \le C k^{m_2}|u_L(a)|\,|u_R(b)|.
 \tag{5}
\]
On the middle block this follows from the energy bound, while both components of the left state increase in absolute value along the first positive block; the right state has the same property in the reverse coordinate on the last positive block. The only additional estimates needed when both points lie in the same positive block are as follows. For any partial nonnegative interval \([x_1,x_2]\) let \(T\) be the forward matrix in the direction of positive propagation. Its entries are nonnegative and
\(\|T\|\le C(1+k(e+1))\|T(1,0)\|\). Indeed if its unit first position column is \(C_0\ge1\), the second position column is \(kC_0\int_{x_1}^x C_0^{-2}\), whose scaled velocity is \(C_0^{-1}+(\int k C_0^{-2})C_0'/k\). Also the ratio of scaled velocity to position for \(u_L\) in the first positive block is bounded above by \(\max(1,\sqrt{\|q\|_\infty})\), by the Riccati equation \(r'=k(q-r^2)\); the analogous claim holds for the reversed right state starting at \((1,1)\). Positivity therefore gives
\[
 \|T_{y\leftarrow x}\|\le C(1+k(e+1))\,|u_L(y)|/|u_L(x)|
\]
on the first block, and analogously in the reversed direction on the last block. For \(x\le y\le a\), bound \(|u_R(y)|\) using \(T_{a\leftarrow y}^{-1}\) and \(|u_R(a)|\le C k^m|u_R(b)|\); determinant one makes its inverse have the same Euclidean operator norm. The ratio \(|u_L(x)|/|u_L(y)|\le1\) supplies (5). The argument for \(b\le x\le y\le e\) is the reversed one. All other orderings follow by monotonicity on the two outer blocks and the middle energy bound.

Equations (3)–(5) prove a polynomial estimate for the **actual ordered quotient** \(|u_L(x)||u_R(y)|/|\det(u_L,u_R)|\), not merely for a normalized endpoint determinant. For the first-order system with an additive source in its scaled state coordinates, variation of constants gives exactly an outer product of the left and right columns divided by their determinant on each ordered half of the square, with the symplectic quarter-turn acting on the source covector. Thus its matrix Green norm on the finite core is at most \(C_h k^M\) for one finite \(M\) (take any fixed \(P>4\)). Neumann and regular Robin boundary forcing have the same type of bound by taking one ordered argument at an endpoint. Derivatives in the physical annular coordinate introduce only the displayed first-order coefficient \(O(k)\), or the explicitly prescribed source. The resonant \(k=2\) column requires its own exact compatibility and is omitted throughout.

The actual normalized sphere continues to \(s=\infty\) with \(q=1\). There \(u_R(y)=e^{-k(y-e)}(1,-1)\) and \(|u_L(x)|\le C e^{k(x-e)}|u_L(e)|\) for \(x\ge e\). For \(e\le x\le y\) the same quotient has the polynomial bound times \(e^{-k(y-x)}\); across the interface it has the factor \(e^{-k(y-e)}\) for \(x\le e\le y\). This proves the claimed half-line estimate with the genuine decaying spherical boundary condition, for example for compactly supported sources, or bounded sources with the resulting bounded solution at infinity. Additional weighted regularity of nonlinear pole tensors and the zero-frequency conditions must be proved in the chosen nonlinear spaces. The linear estimate alone does not establish them.

## Geometric scope of the new material

At \(h=0\) this is the actual thick original input. The profile stays continuous under the insertion and the changed positive cone length, with the same core pieces in translated local coordinates. The geometry columns \(Y,U\) solve \(Y''=qY,\ U''=qU\) with the original identity initial matrix, \(\chi=(Y_e^2-Y_e'^2)^{1/2}>0\). The [physical inverse formulas](R938-a-functional-inverse-construction-of-closed-inputs-with-an-exact-waist-mode.md) give \(p=1/Y,\ z=h_{\rm waist}+\chi U/Y\) and the true round tail of radius \(1/\chi\). In this paragraph \(h_{\rm waist}=1/200\). Uniform positive lower bounds for the original \(Y\), the true first waist column on the finite core and the seam radicand persist. On compact core intervals both the continuous potential and the geometry column data converge to the original ones as the lengths return to their original values (extend with the constant spherical potential on a common end interval); the matching true round caps vary continuously as well. Consequently the actual centered radius stays strictly below \(1.19\), both physical principal curvatures stay in absolute value below \(4.1\), and the meridian still increases in physical height away from the poles. This last property also follows directly from the positive \(\chi\) in the inverse formulas. The global fixed-height parallel-radius ordering of the [signed-normal proof](R938-a-dyadic-certificate-for-the-full-normal-tube-of-signed-inverse-materials.md) applies through both reflected halves, including the cylinder. The new actual closed rotational reference has \(D<2.38,\ {\rm reach}\ge1/4.1>.1D\), and the unit twofold Neumann column extends regularly over its true polar disk. Its true low temporal nonlinear residuals have not been evaluated. This is a new selectable input, and the computation on the *uninserted* old turn does not measure those residuals here.
