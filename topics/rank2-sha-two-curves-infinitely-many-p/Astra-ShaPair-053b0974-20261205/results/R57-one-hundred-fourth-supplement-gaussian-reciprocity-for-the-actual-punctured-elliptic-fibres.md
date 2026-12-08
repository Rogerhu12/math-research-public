# Exact evaluation of the non-two-torsion part of a primitive marked elliptic fibre

Use the hyperelliptic curve $C$, $d=219$, the graph isogeny $\psi:E^2\to J$, the four-element graph $G=\ker\psi=\{(e,Fe):e\in E[2]\}$, and the connected cover $C'\subset E^2$ of R57.96. Let $R=(t,s)$ be a geometric old point, so
$$
     d s^2=3(t^2-1)(2t^2+1)(t^2+2).
$$
Take $X_R=(A_R,B_R)$ on $C'$ with $\psi X_R=j(R)$, and write $X=C'-X_R$. Thus $2X_R=(\phi_1(R)-T_0,\phi_2(R)-T_+)$. The translated curve $X$ is independent of the choice of this lift, since $C'$ is stable by $G$. Its intersection with $E^2[2]$ consists of the four elements of $G$. Indeed a further point would give $2S\sim2R$ on $C$ for distinct $S,R$, impossible since $R$ is not Weierstrass. The tangent at every one of these four points is the translate of the tangent at $0$; in elliptic invariant coordinates its slope is $dy/dz=-1/t$. In characteristic zero each old quadratic has discriminant $-4d$ and nonzero leading coefficient, so its roots lie outside $\mathbf Q(i)$. Every primitive Gaussian row thus has nonzero differential on this tangent. At a good original auxiliary prime as in R57.102, $t\notin\mathbf F_q$ and the reduction of a primitive Gaussian row at the designated Gaussian prime is a nonzero row over $\mathbf F_q$. This gives the same conclusion in characteristic $q$.

Write $\lambda:E[2]\to\{\pm1\}$ for the character with kernel $\{0,T_-\}$. On $E^2[2]$ use $\chi(x,y)=\lambda(y-Fx)$. This is the nontrivial old character used in R57.101, inflated from the quotient by $G$. Use the signed curve
$$
                 Z_\chi=\sum_{\delta\in E^2[2]/G}\chi(\delta)(X+\delta).
$$
All fibre products below interpret a negative coefficient as a reciprocal, taking the full scheme multiplicity on each smooth curve.

Let $k,l\in\mathbf Z[i]$ be coprime with $k=1,\ l=0\bmod2$ (the notation means $k\equiv1,\ l\equiv0$ separately). This includes each non-Gaussian first column in R57.102. Choose a Gaussian Bézout solution $uk+vl=1$ with $v=0\bmod2$; one exists by changing an arbitrary solution by $(ml,-mk)$. Define the two rows $f=l z-k y,\ g=u z+v y$ on $E^2$. Their determinant is $1$. In the $f=0$ fibre, $g$ is the actual parameter of the embedding $T\mapsto(kT,lT)$. Form the following punctured product, omitting all *two*-torsion and keeping all other points, including torsion of any other order:
$$
   A_{k,l}(R)=
     \prod_{\substack{P\in Z_\chi,\ fP=O\\P\notin E^2[2]}}
                    \big(x(gP)+d\big)^{\mathrm{weight}(P)} .
$$
The convention in this display includes the order of the intersection with $f=O$. No factor is zero or infinite, since a point with $fP=0,\ gP\in E[2]$ is two-torsion by unimodularity. Then
$$
 \boxed{\displaystyle
      A_{k,l}(R)^4=
     \left(\frac{(t^2+2)(2t^2+1)}
                   {3(t^2-1)(k+t l)^2}\right)^8 .}                \tag{1}
$$
This evaluates the character-projected non-two-torsion fibres themselves before combining different quaternions or different old points. It leaves the actual Gaussian line factors $k+tl$. The pure Gaussian lines at the auxiliary prime are already handled by the horizontal axis in R57.102.

## Reciprocity for two unimodular rows

For a nontrivial character $\rho$ of $E[2]$, let $e_\rho$ be the abscissa of its nonzero kernel point. Put
$$
    L_\rho(P)=\frac{x(P)-e_\rho}{y(P)},\qquad
    \operatorname{div}L_\rho=\sum_{e\in E[2]}\rho(e)[e].
$$
Normalize a local parameter at each $e$ by translating the same parameter with Néron differential at $O$. Write $b_\rho(e)$ for its leading coefficient, and $D_\rho=\prod_e b_\rho(e)^{\rho(e)}$. If $e_1,e_2$ are the abscissas of the two points where $\rho=-1$, then $D_\rho=(e_1-e_2)^2$. In fact the leading coefficients at $O$ and at the nonzero kernel point are $-1,1$. At the other points they are $1/(e_1-e_2),1/(e_2-e_1)$, as follows from $dy/dz=3e^2-d^2$ at a point of abscissa $e$ in the chosen elliptic parameter.

For any determinant-one pair of rows $(F_1,F_2)$, factor $\chi=\rho_1(F_1)\rho_2(F_2)$ on $E^2[2]$. Suppose $\rho_2\ne1$, and set
$$
 S(F_1,F_2)=
 \prod_{\substack{P\in Z_\chi,\ F_1P=O\\P\notin E^2[2]}}
             L_{\rho_2}(F_2P)^{\mathrm{weight}(P)} .
$$
This is independent of the chosen determinant-one complement: replacing $F_2$ by $F_2+mF_1$ changes neither its coordinate on the fibre nor the character $\rho_2$. Write $S(F_1)$ for this value and $D(F_1)=D_{\rho_2}$. The signed degree of the punctured fibre is zero: the four component degrees cancel, and the four removed points have signs $\rho_2(e)$ whose sum is zero. In particular replacing a coordinate and its function by their sign changes introduces no residual scalar; also $L_\rho(-P)=-L_\rho(P)$.

If both $\rho_1,\rho_2$ are nontrivial, with $a=dF_1$, $b=dF_2$ on the common marked tangent in one local parameter, then
$$
       \frac{S(F_1)^4 D(F_1)^4}{a^{16}}
       =\frac{S(F_2)^4 D(F_2)^4}{b^{16}} .                         \tag{2}
$$
Apply Weil reciprocity to $L_{\rho_1}(F_1)$ and $L_{\rho_2}(F_2)$ on every signed curve. For the points with $F_1P\in E[2]$, $F_2P\notin E[2]$, translate each fibre by the unique two-torsion point with coordinates $(F_1P,0)$ in the row basis. The character of this translation cancels the order $\rho_1(F_1P)$. The product of the tame symbols on these fibres is $S(F_1)^{-4}$. The other one-sided fibres give $S(F_2)^4$, with the signed-degree observation handling the change to a determinant-one complement. At each of the 16 remaining points exactly one signed curve passes, with weight $\rho_1(e_1)\rho_2(e_2)$ and the same translated tangent. Its two leading factors are $b_{\rho_1}(e_1)a^{\rho_1(e_1)}$ and $b_{\rho_2}(e_2)b^{\rho_2(e_2)}$. Their combined symbol over all 16 is $(a/b)^{16}(D_{\rho_1}/D_{\rho_2})^4$; the 16 negative signs cancel. This proves (2).

## Reaching a fixed elliptic axis

Call a primitive row admissible here if the restriction of $\chi$ to its two-torsion kernel is nontrivial. In a determinant-one basis, admissibility of both rows is exactly the hypothesis on the two $\rho_i$ in (2). Every admissible row connects by such bases to a row of squared norm one. To verify this in the Gaussian lattice, start with an admissible row $F$ of squared norm $n>1$ and any determinant-one complement $G_1$. Among the rows $G_1-m F$, the ones failing admissibility impose $\rho_1=\rho_2\circ[m]$ on $E[2]$; here $\rho_2\ne1$. The forbidden $m$ form either no residue class, one class modulo $2\mathbf Z[i]$, or one class modulo $(1+i)$. Indeed $\rho_2$ and its $i$-translate either span the dual plane or agree. In any nonempty forbidden class the four nearest Gaussian neighbours are allowed.

Let $c$ be the complex orthogonal projection coefficient of $G_1$ on $F$. Its coordinates lie in $n^{-1}\mathbf Z$ and $c\notin\mathbf Z[i]$: otherwise a Gaussian orthogonal remainder would have squared norm $1/n$ by unimodularity. If a nearest Gaussian integer is allowed, choose it. Otherwise write the larger absolute coordinate of the displacement from that integer as $t_0\in[1/n,1/2]$. A nearest allowed adjacent integer satisfies $|m-c|^2\le1-2t_0+2t_0^2\le1-1/n$. In the already allowed case the bound $1/2\le1-1/n$ suffices. Hence the new row has squared norm $n|m-c|^2+1/n<n$. Swapping the rows gives descent to a coordinate axis. All norm-one rows are connected to each other through another coordinate axis: the original two coordinate characters $\lambda$ and $\lambda\circ F$ (with $F$ now the graph permutation) are both nontrivial, and orientation can be corrected by a Gaussian unit. More explicitly the determinant-one partners of $(\epsilon,0)$ include $(0,\epsilon^{-1})$; multiplication by $i$ interchanges $T_+$ and $T_-$, both giving $D_\rho=d^2$, and fixes $T_0$, which gives $D_\rho=4d^2$. In the transported character, $L_{\rho\circ[i]^{-1}}([i]U)=iL_\rho(U)$, by $[i](x,y)=(-x,iy)$. The factor $i$ disappears from the signed punctured product because its signed degree is zero. The derivative also changes by a Gaussian unit, whose sixteenth power is one. Thus the norm-one rows on either axis give the same invariant in (2), equal to the value for the ordered coordinate pair.

For the first coordinate axis, $F_1=z,F_2=y$, the four punctured fibre points have second coordinates $K_R+e$ with weights $\lambda(e)$, where $K_R=T_0-\phi_2(R)$. They are distinct and are not two-torsion since the old $R$ is not a branch point of the elliptic projection. They follow from the involution $B\mapsto T_- -B$ and the four translates. The addition formula for $L_\lambda$ gives
$$
       S(z)=\prod_{e\in E[2]} L_\lambda(K_R+e)^{\lambda(e)}
           =D_\lambda L_\lambda(K_R)^4 .
$$
For instance the nonzero kernel translation negates $L_\lambda$, and the other two multiply its inverse by the opposite constants $1/(e_1-e_2)$ and $-1/(e_1-e_2)$. Formula (2) now evaluates $S(f)^4$ from this one fixed point and the differential ratio $df/dz=(k+tl)/t$. In the chosen Bézout basis $\rho_2=\lambda\circ F$ has kernel $T_+$, so $D(f)=D_\lambda=d^2$.

Finally for $\rho_2(T_-)=-1$, the character projection of $x+d$ on the elliptic two-torsion has divisor $-4\operatorname{div}L_{\rho_2}$; this follows immediately from $2[T_-]-2[O]$. The two functions thus differ by a fixed scalar after taking the product over translations with their character powers. The scalar cancels on the signed punctured fibre of degree zero. Translating its factors shows $A_{k,l}(R)^4=S(f)^{-4}$. Directly on the old mark,
$$
 L_\lambda(K_R)=-\frac{t\,s}{(t^2+2)(2t^2+1)} .
$$
This follows by the formula for $\phi_2$ and $t_-(T_0-U)=-d/t_-(U)$. Substituting these fixed quantities in (2) gives (1).

The formula is for the stated nontrivial character projection. It explains exactly which slope factor survives evaluation of all moving punctured fibres. It gives no identification of their signed product with the untwisted graph-Miller reading $C_q$.

## Registered inputs and scope

The geometric cover, graph permutation, old marks and invariant differentials are the actual objects in [R57.96](R57-ninety-sixth-supplement-the-elliptic-theta-equation-the-physical-two-division-point-and-one-kummer-quadratic.md), [R57.101](R57-one-hundred-first-supplement-elliptic-and-rational-line-descent-of-the-entire-original-marked-hecke-product.md) and [R57.102](R57-one-hundred-second-supplement-the-original-marked-hecke-product-on-a-single-gaussian-elliptic-line.md). All auxiliary-prime hypotheses and removal of bad denominators are retained from those registered inputs. The reciprocity and Euclidean argument above is proved here, rather than cited as an external nonvanishing assertion. The non-two-torsion convention removes the full sixteen-point locus of the signed translates only where it meets the chosen fibre; it does not discard any other torsion point. The main two-curve problem and the subsequent total-Shafarevich-group problem remain open.
