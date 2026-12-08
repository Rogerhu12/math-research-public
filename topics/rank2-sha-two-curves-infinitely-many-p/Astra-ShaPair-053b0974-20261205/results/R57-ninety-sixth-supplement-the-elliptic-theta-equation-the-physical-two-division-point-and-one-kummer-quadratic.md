# The elliptic equation of the marked theta divisor and the original four colours at one two-division point

Use $E=E_{219}$, $C,W,Z,r_0,\phi_1,\phi_2$ from the ninety-first supplement, with $D=[Z-W]$ in $J=\operatorname{Jac}(C)$. Put $L=(\phi_{1,*},\phi_{2,*})$ and $p=L^\dagger:E^2\to J$. Thus $Lp=[2]$. Write $T_0=(0,0)$, $T_\pm=(\pm d,0)$, $d=219$. The kernel of $p$ is the graph of $F:T_0\mapsto T_+\mapsto T_-\mapsto T_0$ on $E[2]$. In particular the map $p(E^2[2])\longrightarrow E[2]$ given by $p(x,y)\mapsto y-Fx$ is an isomorphism. Denote this subgroup of $J[2]$ by $L_0$. It is the kernel of $L$.

**The elliptic model of the theta section.** Put $\Theta=[C-W]$ and $t_\pm(X)=y(X)/(x(X)\mp d)$. The divisor $p^*\Theta$ on $E^2$ is the zero divisor of the section
$$
                  t_+(U)+t_-(V)
       \quad\text{of}\quad
 \mathcal O_E(O+T_+)\boxtimes \mathcal O_E(O+T_-).                 \tag{1}
$$
The statement uses the actual theta characteristic $W$. Let $A_0,B_0,C_0$ be the three degree-two divisors consisting of the two Weierstrass points with $r^2=1,-1/2,-2$, respectively. Write $K_C$ for the hyperelliptic moving degree-two class, and $e_A=[A_0-K_C]$, with $e_B,e_C$ defined likewise. These three order-two classes sum to zero by the divisor of $s$. The two points above $r=\infty$, and also those over $r=0$, have sum $K_C$. Thus
$$
 p(T_+,0)=[B_0-C_0]=e_A=p(0,T_-),\qquad
 p(T_-,0)=[K_C-C_0]=e_C=p(0,T_0).
$$
On the first elliptic axis the only points of $p^*\Theta$ are $O,T_+$. Indeed $p(U,0)=[R-W]$ implies $\phi_2(R)=T_+$, so $R=W$ or $W'=(-1,0)$, and $[W'-W]=e_A$. The degree on this axis is two. Similarly the other axis has divisor $[O]+[T_-]$ since $\phi_1(R)=T_0$ precisely at $W,W'$. The polarization pullback is $2I$, so the line bundle has no mixed component and the two restrictions give the external product in (1). Each of its degree-two factors has basis $1,t_\pm$. In the bilinear expression for the section the coefficient of $t_+t_-$ vanishes since the zero divisor contains $(O,O)$, where both $t_\pm$ have a simple pole. There is a linear term since $p$ is étale and $\Theta$ is smooth there. Symmetry under simultaneous negation now kills the constant term: the section is an eigenvector and both linear terms are odd. In invariant local parameters $u,v$ the functions $t_\pm$ start with $-1/u,-1/v$. The tangent of the lifted theta curve satisfies $dv/du=-1$ at $(O,O)$ by $Lp=[2]$ and $\phi_2^*\omega/\phi_1^*\omega=-1/r$. The two linear coefficients are therefore equal. This proves (1).

Write $\partial$ for the invariant vector field dual to $dx/(2y)$. Direct differentiation gives
$$
 \partial t_\pm=2x\pm d-t_\pm^2,\qquad
 (\partial t_\pm)^2=t_\pm^4\mp6d t_\pm^2+d^2.                     \tag{2}
$$
On (1) put $z=t_+(U)=-t_-(V)$. Above a point $R$ with $p(U,V)=[R-W]$ the tangent gives
$r=(\partial t_-)(V)/(\partial t_+)(U)$ wherever these are defined. At $Z$ choose $s_0=\sqrt{73}$ and
$$
 z=(73+11s_0)/4,\qquad
 (\partial t_+)(A)=5s_0z/2,\quad (\partial t_-)(B)=13s_0z/2.
$$
These solve (2), and determine the physical positive lift
$$
 A=(584+73s_0,\ 21316+2336s_0),\qquad
 B=((2409+219s_0)/2,\ -47961-5913s_0).
 \tag{3}
$$
In fact $2A=(5329/16,293095/64)$ and $2B=(8833/16,-762047/64)$, so $2A+T_0=P$ and $2B+T_+=Q$, with both original signs. By (1), $p(A,B)=[R-W]$ for some $R$. Its projected coordinates are $(P,Q)$, which determine $R=Z$ by the affine formulas on $C$. Moreover $\bar z z=-d$, and translation by $T_0$ on $t_+$ or by $T_+$ on $t_-$ sends $t$ to $-d/t$. The derivative is sent to $d(\partial t)/t^2$, which fixes the other coordinate as well by (2). Thus the conjugate of the actual pair (3) is $(A+T_0,B+T_+)$.

**The four physical colours.** Let $q$ be a sufficiently large original split prime, $(3/q)=1$, $(219/q)=-1$, and impose the original subray $q=1\bmod8$. Orient $\pi=a+bi$ as in the ninety-fourth supplement. Then $4\mid b$ and $a=1\bmod4$, so $\gamma=(\pi+1)/2$ is a Gaussian integer congruent to $1\bmod2$. Diagonal multiplication by $\gamma$ on $E^2$ preserves $\ker p$, descends to $J$, and commutes with each of the original Hamilton matrices. In characteristic $q$ Frobenius on $E$ acts by $-\pi$. Since $(73/q)=-1$, (3) gives
$$
 (\pi+1)(A,B)=(T_0,T_+),\qquad
 \eta=\gamma D\in J[2],\qquad L\eta=(T_0,T_+).                     \tag{4}
$$
Here $N(\gamma)=\#E(\mathbf F_q)/4$ is odd. The integer multiple $N(\gamma)D$ is the two-primary component of $D$, since $2N(\gamma)D=0$. In the subgroup coordinates above, its difference from $\eta$ is $(b/4\bmod2)T_0$. Indeed $(\bar\gamma-1)\eta$ is represented by applying $(\bar\gamma-1)/2$ diagonally to $(T_0,T_+)$; its integer scalar part preserves the graph and its $i$-part has image $sT_+-FsT_0=T_0$ for $s=[i]$.

For each of the $q+1$ original normalized $\beta=a_\beta+b_\beta i+c_\beta j+e_\beta k$, write $b'=b_\beta/2,c'=c_\beta/2,e'=e_\beta/2$ modulo two. In the identification of $L_0$ above the exact formula at the same marked point is
$$
              \gamma(\beta D-D)=\beta\eta-\eta
                        =b'T_0+c'T_+.                              \tag{5}
$$
Indeed it is represented in $E^2[2]$ by $(\beta-1)(T_0,T_+)/2$, where the integral matrix $(\beta-1)/2$ is applied before passing to the two-torsion. Write $s=[i]$ on $E[2]$, fixing $T_0$ and exchanging $T_\pm$. The two output coordinates modulo two are $b'sT_0+(c'+e's)T_+$ and $(c'+e's)T_0+b'sT_+$; the real diagonal part vanishes since $a_\beta=1\bmod4$. Taking their difference under $y-Fx$ gives (5). The norm of $\beta$ gives $b'+c'+e'=0$ modulo two. Therefore (5) recovers exactly the R3 label $(b',c',e')\bmod\langle(1,1,1)\rangle$, including its zero label.

All four points of the fibre $L\eta=(T_0,T_+)$ can be specified on the curve itself. They are $[W_{a_1}-W_{c_1}]$ with $a_1=\pm1$, $c_1=\pm i\sqrt2$, where $W_t=(t,0)$. These are distinct nonzero classes, since unordered pairs of distinct Weierstrass points give the fifteen distinct nonzero two-torsion classes. Adding $e_C$ exchanges the $C_0$ endpoint, and adding $e_A$ exchanges the $A_0$ endpoint. Thus (5) exchanges these endpoints with bits $b'+c'$ and $c'$ respectively.

Here is an optional fixed-field recipe for the actual $\eta$. Choose $b_0=i/\sqrt2$ and $c_0=2b_0$ in $\mathbf F_q$. Then
$$
 \begin{aligned}
 c_1=c_0
 &\ \Longleftrightarrow\
 \left(\frac{(r_0-b_0)(1-c_0)/((r_0-c_0)(1-b_0))}{q}\right)=-1,\\
 a_1=-1
 &\ \Longleftrightarrow\
 \left(\frac{(r_0+1)(1-b_0)/(2(r_0-b_0))}{q}\right)=-1.
 \end{aligned}                                                      \tag{6}
$$
Indeed the Kummer cocycle of $D$ at arithmetic Frobenius is $(\mathrm{Fr}_q-1)\widetilde D=-\gamma D=\eta$, for any $2\widetilde D=D$; the Frobenius equality descends from $E^2$, and the full two-torsion is rational here. For $e=[W_x-W_y]$ with $x,y\ne1$, its Weil pairing with this cocycle is the quadratic character of $((r-x)/(r-y))(D)$, by the elementary divisor formula for the Tate pairing. The fixed divisors are disjoint. For two Weierstrass differences, their Weil pairing equals $(-1)$ raised to the size of the intersection of their two unordered pairs. For disjoint pairs this follows by direct substitution of $(r-x)/(r-y)$ in the Weil pairing; for overlapping distinct pairs it follows by bilinearity and nondegeneracy, since all classes represented by disjoint pairs are perpendicular and span the orthogonal plane modulo the original line. Taking $(x,y)=(b_0,c_0),(-1,b_0)$ gives (6).

**The whole marked functions on the two elliptic coordinates.** This also identifies the divisors used by the original two-variable Mumford reading on $J$, with their scalars. Recall $F_J(1,r)=-(B_J+iC_J)-2A_Jir-(B_J-iC_J)r^2$ and $w_h(J)=4{\bf1}_{c(J)=h}-1$. For $R_h=\prod_JF_J^{w_h(J)}$, let $G_h([R_1+R_2-K_C])=R_h(1,r(R_1))R_h(1,r(R_2))$. For each root $t$ of $F_J(1,t)=0$ choose either $R_t$ above $t$, and any lift $(A_t,B_t)$ of $[R_t-W]$ under $p$. Write
$$
 \begin{aligned}
 S_t(U,V)={}&\prod_{\epsilon=\pm1}
 [t_+(U+\epsilon A_t)+t_-(V+\epsilon B_t)]\\
 &{}\cdot\prod_{e=O,T_+}(x(U)-x(A_t+e))
       \prod_{e=O,T_-}(x(V)-x(B_t+e)),\\
 S_t^0(U,V)={}&S_t(U,V)/(\partial t_+(A_t))^2 .
 \end{aligned}
$$
The roots of the old quadratics avoid $0,\infty$ and the six Weierstrass points, including after deleting finitely many auxiliary primes. Thus $t_\pm,\partial t_\pm$ are finite at the indicated lifts and the derivatives do not vanish: a zero derivative would give a horizontal or vertical tangent on (1), whereas $r=t$ is finite nonzero. The whole identity with the original polynomial convention is
$$
        p^*G_h=\prod_J
       \left[(B_J-iC_J)^2\prod_{F_J(1,t)=0}S_t^0\right]^{w_h(J)}.
 \tag{7}
$$
To see this, the two translated factors in $S_t$ cut the sum of the two theta translates associated to $R_t$ and $\iota R_t$. Their translated elliptic poles are cancelled by the two abscissa products; the remaining poles are four times each zero axis, independent of $t$. On taking the signed product in (7) those poles cancel since $\sum_J w_h(J)=0$. Under $\operatorname{Sym}^2 C\to J$ the divisors just obtained are exactly the zeros and poles of the displayed definition of $G_h$. For the constant take invariant parameters $u,v$ at $(O,O)$. After removing the common axis factors, $u^4v^4 S_t^0$ has quadratic initial $(u+tv)^2$, by (1), (2) and oddness of $t_\pm$. In the blowup of $J$ at zero the exceptional point in this direction corresponds to the hyperelliptic pair with $r=-u/v$. Indeed the tangent of the Abel curve at $[R-W]$ has ratio $-1/r$, and the exceptional direction for $R+\iota R$ is this tangent line. Thus the leading value of $p^*G_h$ is $R_h(1,-u/v)^2$; substituting the exact leading coefficient $-(B_J-iC_J)$ of every quadratic recovers (7) with constant one. The same divisor and initial-term argument shows independence of each $S_t^0$ from the half lift and the sign above $t$.

Equations (3)–(7) retain the original point, the actual labels on every norm-$q$ branch, and the whole rational functions on the two elliptic coordinates. A comparison of the complete norm with the Miller coordinate of the ninety-fourth supplement requires an additional evaluation.

**A single quadratic and the based Miller coordinate.** In (7) put $p_+=t_+(U)$, $w=t_-(V)$, $p_1=\partial t_+(U)$, $w_1=\partial t_-(V)$ and write
$$
 a_0=(p_+^2+w^2)/2,\quad b_0=p_+w,\quad
 d_0=(p_1w_1-p_+^2w^2-d^2)/(6d),\qquad
 \mathcal K(T)=(a_0-d_0)+2b_0T+(a_0+d_0)T^2.
$$
Then the exact functions on the elliptic square are
$$
 S_t^0=(x(U)-d)(x(V)+d)\mathcal K(t),\qquad
 p^*G_h=\prod_J\operatorname{Res}_T(F_J(1,T),\mathcal K(T))^{w_h(J)}.
 \tag{8}
$$
Here the resultant takes the old quadratic as its first argument. All expressions are identities of rational functions before any evaluation at a pole.

For either of $t_\pm$, use the addition formula
$$
 t(U+A)=\frac{t(A)\partial t(U)-t(U)\partial t(A)}
                 {t(U)^2-t(A)^2}.
$$
For generic $A$ the four potential poles of the quotient are at $U=\pm A,T_\pm\pm A$. Translation by $T_\pm$ negates both $t$ and $\partial t$, so the quotient changes sign. It suffices to check at $-A$ and $A$: at $-A$, the denominator derivative is $-2t(A)\partial t(A)$ and the numerator is its negative, while at $A$ the numerator vanishes. The same symmetry gives the two remaining assertions. Thus the translated function and the quotient have identical poles and leading parts. Their limiting value at $U=O$ is $t(A)$ on both sides.

On the theta curve write $z=t_+(A_t)=-t_-(B_t)$, $a=\partial t_+(A_t)$ and $\partial t_-(B_t)=ta$. Put $J_1=p_+^2-z^2,J_2=w^2-z^2$ and $h=z^2/a^2=(t^2-1)/(12d)$ by (2). The two abscissa corrections in the first coordinate give $(x(U)-d)J_1$: this follows from the quadratic with roots $x(A_t)$ and $x(A_t+T_+)$ obtained by fixing $t_+^2=z^2$. Likewise the other correction is $(x(V)+d)J_2$. Apply the addition formula to the two signed factors in $S_t$. After removing $(x(U)-d)(x(V)+d)$ their normalized product becomes
$$
 \frac{(p_+J_2+t wJ_1)^2-h(p_1J_2-w_1J_1)^2}{J_1J_2}.
$$
Now $p_+^2-hp_1^2=-h(p_+^2-z^2)(p_+^2-d^2/z^2)$, and $t^2w^2-hw_1^2=-h(w^2-z^2)(w^2-d^2/z^2)$. Using $z^2+d^2/z^2=6d(t^2+1)/(t^2-1)$ in the two squared terms leaves precisely $\mathcal K(t)$. The common abscissa factors cancel in (7), and the leading coefficient in the quadratic resultant supplies the required $(B_J-iC_J)^2$.

The same old translations have an exact effect on the ninety-fourth supplement's full Miller coordinate. Keep its $n=q-1,m=-2b,\alpha=n+mi$. For $\alpha Y=O$ put $C(X,Y)=f_{n,m,Y}(X)/f_{n,m,Y}(-X)$ with the divisor (1) there and $Q$ replaced by $Y$. For a nonzero two-torsion $T$, set
$$
 u_T(X,Y)=\frac{t_T(X)-t_T(Y)}{t_T(X)+t_T(Y)},\qquad
 t_T(X)=y(X)/(x(X)-x(T)).
$$
The deck involution of $t_T$ is $X\mapsto T-X$. Therefore $\operatorname{div}_X u_T(X,Y)=\Delta(Y)-\Delta(Y+T)$, with $\Delta(Y)=[Y]-[-Y]$. Translating $Y$ by $T$ multiplies $C(X,Y)$ by $u_T(X,Y)^{-n}u_{iT}(X,iY)^{-m}$. Translating $X$ by $T$ multiplies it by $u_T(X,Y)^{-n}u_T(X,iY)^{-m}$. These identities follow from the specified divisors. In the first, evaluation at $X=O$ gives constant one; in the second the same evaluation gives one since $C(T,Y)=1$ and $C(O,Y)=1$ (even pole order $n+m$). It suffices that the marked supports be disjoint, as they are here away from fixed primes.

With $X=2A,Y=2B$ the two points are rational over $\mathbf F_q$ and $\alpha Y=O$. First translate $X$ by $T_0$ and then $Y$ by $T_+$. All $n$th powers disappear in the residue field. From the coordinates in (3) the surviving bases are
$$
 u_{T_0}(2A,i\,2B)=\frac{605-949i}{605+949i},\qquad
 u_{T_-}(P,i\,2B)=\frac{528-715i}{528+715i}.
$$
Their product equals $(5+13i)/(5-13i)=-g_i(Z)^{-1}$ for the actual based function $g_i(r)=(r+i)/(r-i)$ of the ninety-first supplement. As $m$ is even, this gives
$$
             \mathcal C_q=C(P,Q)=g_i(Z)^{-2b}C(2A,2B).
 \tag{9}
$$
Here $x(2B)-x(2A)=d$. More generally the image of $C$ under the two based projections satisfies $x(\phi_2-T_+)-x(\phi_1-T_0)=d$, by the translations of the normalized abscissas in the ninety-first supplement.


## Source and normalization record

The marked maps and based graph functions are proved in the [ninety-first supplement](R57-ninety-first-supplement-one-genus-two-point-for-the-original-219-pair-and-its-two-poincare-divisors.md). The exact isogeny, subgroup coordinates and symmetric-square functions used here are those of the [ninety-second supplement](R57-ninety-second-supplement-the-normalized-quaternion-isogenies-and-the-complete-219-product-on-its-fixed-genus-two-jacobian.md). The Miller coordinate is the normalized coordinate of the [ninety-fourth supplement](R57-ninety-fourth-supplement-a-normalized-miller-function-on-the-marked-genus-two-curve-for-the-original-219-pair.md). The old factor and colour convention is [R3](../../Astra-ShaPair-c9c9d1e4-20261205/results/R3-the-four-colours-and-original-219-brandt-product.md), blob `b2a8401aa948a99272f2eebbaead7b1e9072ee65`. The functions $G_h$ in (7)–(8) are the symmetric-square functions on $J$; the distinct theta-pencil functions on the old type-$(1,2)$ surface are not identified with them.
