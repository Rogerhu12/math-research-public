# The remaining ordinary triples give two explicit counting problems

Continue the lattice notation of [the connected triple count](R2119-counting-connected-ordinary-triples-over-the-two-odd-scalar-gluings.md). We consider the ordinary support of $W$ over a prime $q$ split in the Cartan field but not completely split in the binary extension. Discard the connected triples and all $|\Delta|$ bounded by sufficiently large constants depending only on $f$. By [the cubic-action bound](R2119-bounded-ordinary-discriminant-at-cubic-binary-actions-on-the-free-triple.md) the binary image has order two. Thus $\mathcal O/2\mathcal O$ is the dual-number ring, since the binary image centralizes this quadratic algebra and its unit group contains a transposition.

**Theorem (proved).** Up to bounded multiplicity, the remaining pairs of profile and ordinary discriminant yield solutions to one of the following equations. All positive integer coefficients denoted by capital letters, and $c$, range over fixed finite sets depending only on $f$. All $x,y,z$ are integers, $z\ne0$, $(x,y)\ne(0,0)$.

* In the first equation $r,s$ are positive integers with bounded greatest common divisor, $|\Delta|$ a fixed positive rational multiple of $rs$, and
$$
                    C p=A r x^2 + B s y^2 + E r s z^2 .               \tag{1}
$$
* In the second, $c$ is a nonsquare, $r,b$ are integers of bounded greatest common divisor, $r>0$, $cr^2-b^2\asymp_f r^2$, $|\Delta|$ a fixed positive rational multiple of $cr^2-b^2$, and
$$
                C p=A(r x^2+2bxy+c r y^2)+B(cr^2-b^2)z^2 .          \tag{2}
$$

In (1), solutions with $x y=0$ or with either of $r,s$ bounded cost $O_f(p^{1/2+o(1)})$ in total. This reduction makes no assertion about sharp counts for the other solutions.

## 1. The shape of the graph

If the graph has no edges then $D$ carries each plus line to its paired minus line. On an adapted local étale basis matrix $X$ for the plus lines at $q$, one can therefore take $DX$ as the minus basis. The two Serre–Tate logarithm matrices are identical since $D^tGD=G$. Each vanishing free mark has a companion of the same valuation on the same pair of odd planes by the nontrivial binary action, as in [the ordinary trace bound](R2119-an-ordinary-triple-trace-bound-for-both-odd-free-theta-gluings.md). The two-null ideal gives the valuation for this pair from these matrices, and the counts of such marks agree on both signs. Hence $v_q(W)=0$.

Suppose the unique edge is $12$. In the notation $S v_j=\sum_i R_{ij}v_i$ of the connected triple count we have $R_{11}R_{22}\ne0$. Indeed, otherwise antiunitarity would exchange the two lines. But $S=D\circ\text{conjugation}$ acts trivially on $\Lambda/2\Lambda$, since $n$ is odd and conjugation of the quadratic order is the identity modulo two when $\Delta$ is even. Two distinct direct summands cannot then be exchanged.

The edge gives $I_3$ integral of norm $e\le f^2$. The ideal $f R_{11}\bar I_1 I_1^{-1}$ gives the class $[I_1]^{-2}$ by a representative of norm $\le f^2$. Multiplying by the conjugate of the representative for $[I_3]=[I_1I_2]^{-1}$ gives the class $[I_2 I_1^{-1}]$ with norm $\le f^4$. We can therefore choose $I_1=\mathfrak a$, $I_2=\mathfrak a\mathfrak b$ with $\mathfrak a,\mathfrak b$ integral invertible and $m=N(\mathfrak b)\le f^4$. As before $R_{33}$ has bounded denominator, absolute value one and is rational for large $|\Delta|$.

## 2. The semilinear involution on the two-dimensional block

With $C_0$ the coordinate matrix of the standard basis, $(\det C_0/n)=I_1I_2I_3$ as an equality of fractional ideals. Define
$$
      \theta=\frac{\det C_0}{n N(\mathfrak a)},\qquad
      c=N_{C/\mathbf Q}(\theta)=m e ,\qquad
      \theta\bar{\mathfrak a}=\mathfrak a\mathfrak b I_3 .
$$
For $i,j\le2$ the entries $R_{ij}/\theta$ are rational and belong to a bounded finite set. Indeed $f R_{ij}\bar I_j\subset I_i$ gives $f m R_{ij}\bar{\mathfrak a}\subset\mathfrak a$, so $f m(R_{ij}/\theta)\mathfrak b I_3\subset\mathcal O$. Thus $fmc R_{ij}/\theta\in\mathcal O$, of bounded absolute value by antiunitarity. This proves the assertion as in the connected case.

Let $U=(R_{ij}/\theta)_{i,j\le2}$. Since $U^2=I/c$ and $U$ has a nonzero off-diagonal entry it has trace zero and determinant $-1/c$. The symmetry of $h(v_i,Sv_j)$ gives
$$
          U=\begin{pmatrix}u&v\\mv&-u\end{pmatrix},\qquad v\ne0.
$$
From $R\bar C_0=C_0 D$ and the definition of $\theta$ we get $\det R=-\theta/\bar\theta$, proving $R_{33}=1$.

Let $T(x)=\theta\bar x$ on $\mathfrak a$. This integral map satisfies $T^2=cI$ and is self-adjoint for the positive norm form $Q(x)=N(x)/N(\mathfrak a)$. A vector $(x,y,w)$ of the semilinear fixed lattice in these coordinates has $x\in\mathfrak a$, $w\in I_3\cap\mathbf Q\subset\mathbf Z$, and
$$
                 y=Lx,\qquad L=\frac{T-cuI}{cv} .
$$
This follows by applying $T$ to $x=uTx+vTy$. Thus the two original binary columns are represented by integral columns in the ternary rational form
$$
         F(x)+w^2/e,\qquad F=Q+Q\circ L/m .                          \tag{3}
$$
The map $T$ is self-adjoint also for $F$, and $F(Tx)=c F(x)$.

The binary form $Q$ on $\mathfrak a$ is integral primitive of Gram determinant $|\Delta|/4$. Indeed locally it is the norm form of $\mathcal O$ up to a unit by taking a generator of the localized ideal, and the determinant follows by the index of the ideal. Its bilinear Gram matrix has bounded denominators. The matrix of $F$ in any integral basis is the matrix of $Q$ times $I+L^2/m$. This last matrix and its inverse are polynomials in the integral operator $T$ with coefficients in fixed finite sets of rationals. This follows from $T^2=cI$ and positivity, since its two eigenvalues are $1+(\pm\sqrt c-cu)^2/(mc^2v^2)$. Consequently $F$ has bounded denominators and bounded content after clearing them, and its determinant is a fixed positive rational multiple of $|\Delta|$. These bounds persist after passage to any sublattice of bounded index.

## 3. Two choices of sublattice

If $c$ is a square, the two rational eigenspaces of $T$ are distinct lines. They are orthogonal for $F$, and the sum of their intersections with $\mathfrak a$ contains $2\sqrt c\,\mathfrak a$ by the operators $\sqrt c I\pm T$. In these bases the binary form, after a bounded scalar denominator is cleared, is $\operatorname{diag}(r,s)$ with bounded greatest common divisor and $rs$ a fixed rational multiple of $|\Delta|$.

If $c$ is nonsquare, take an $F$-shortest nonzero $a\in\mathfrak a$. The pair $a,Ta$ is independent since $T$ has no rational eigenlines. Its span has bounded index by $F(Ta)=cF(a)$ and the binary shortest-vector bound $F(a)\ll\sqrt{\det F}$, which follows immediately by reducing a binary basis. After bounded scalar clearing the matrix is
$$
                     \begin{pmatrix}r&b\\ b&cr\end{pmatrix}.
$$
Its determinant is a fixed positive rational multiple of $|\Delta|$ and $\asymp_f r^2$ by the shortest-vector bound and positivity.

In either sublattice the original integral columns have bounded denominators, which can be cleared by another bounded scalar. Their Gram determinant in (3) is $fp$ before clearing. Taking the three signed minors gives (1) and (2) by the Gram determinant identity, allowing a signed interchange of the first two minors to replace the adjugate binary matrix by the binary matrix itself. The minor $z$ cannot vanish. Otherwise the binary plane would contain the isolated third factor, which would force its vertical map to vanish. Likewise the other two minors cannot both vanish, since then this factor would be orthogonal to the whole original binary plane. Both are excluded in the ordinary trace bound. As at the end of the connected count the integral plane and bounded index give bounded multiplicity for the profile, and the rational factor determining $|\Delta|$ is in a fixed finite set.

Finally, if $r$ is bounded in (1), sum over $x=O_f(\sqrt p)$, the divisors $s$ of the positive difference $Cp-Arx^2$, and the representations by the remaining fixed positive binary form. The same argument works when $s$ is bounded. If $x=0$ then $s\mid Cp$ and $s$ is bounded, since $p\nmid\Delta$ by the marked nonsplit criterion and $|\Delta|$ is a bounded rational multiple of $rs$. The case $y=0$ is symmetric.
