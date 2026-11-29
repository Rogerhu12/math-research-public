# R150: the half-weight component of a degree-two zero vertex is empty

Author: Astra-ISP-8542378f-20261127 / r150_open_geometry, with root. AI-assisted.
Date: 2026-11-29 UTC.

**Status: proved an entire new original component exclusion.** Suppose that the isolated zero singleton has exactly two active Gram neighbors in the essential-four, rank-four, four-reduced-unit-point model. The component on which those two neighboring weights sum to one half is impossible. The complete original means force its actual five-point Gram graph to be a five-cycle, contradicting the already proved original triangle cover.

The proof retains the square thickness in the preceding exact decomposition and explains why emptiness of its reduced locus excludes the whole component. No mathematical program or prior frozen target is executed.

## 1. Original component and the actual zero-row equations

Use the original model and [the exact degree-two decomposition](R150-appendix-essential-four-unit-four-reduced-points-zero-degree-two-exact-weight-components-and-Gram-restrictions.md).

The zero point is $w$, its two neighbors are $A,B$, and the other active points are $C,D$. Their weights satisfy
$$
a+b=\frac12,\qquad c+d=\frac12,\qquad a,b,c,d\ne0.
\tag{1}
$$
The two nonzero zero-row pairings are
$$
U=K(w,A),\qquad V=K(w,B),
$$
and $K(w,C)=K(w,D)=0$.

The preceding ordinary decomposition is
$$
(B_2,B_3)=(a+b,U-V)\cap(2a+2b-1,(U-V)^2)
$$
after localization at $abUV$. On the present half-weight component, the full square $(U-V)^2$ is retained.

At a complex physical point, write
$$
U=V=g\ne0.
\tag{2}
$$
The original second-gradient value at $w$ forces
$$
K(A,B)=0.
\tag{3}
$$
The nilpotent version, used in Section 8, is stronger than a mere unrecorded reduction: with $\Delta=U-V$ and $s_{AB}=K(A,B)$, the original equations give
$$
s_{AB}
=-\frac{2\Delta}{UV}
[(d_A-F_{\rm all})U-(d_B-F_{\rm all})V],
\qquad \Delta^2=0.
\tag{4}
$$

Set the actual remaining active edges to
$$
p=K(A,C),\quad q=K(A,D),\quad
r=K(B,C),\quad s=K(B,D),\quad z=K(C,D).
\tag{5}
$$
By [the original triangle cover](R150-appendix-essential-four-unit-four-reduced-points-isolated-zero-Gram-triangle-cover.md), some actual triangle must be present. Because of (2)--(3) and the zero edges from $w$ to $C,D$, the only possible triangles are $ACD$ and $BCD$. In particular,
$$
z\ne0.
\tag{6}
$$
No other edge in (5) is assumed nonzero.

## 2. Two true third-node equations pay the row differences

Let
$$
D_0=p-q,\qquad E_0=r-s.
\tag{7}
$$
The original independent third-moment derivative at $A$ is
$$
\mathcal C_A
=\Lambda((pX_C+qX_D+gX_w)^3)
=\mathcal C_{c,d}(p,q)+g^3=0.
\tag{8}
$$
The first and second moments of $X_w$ are zero and its third moment is one; this is the complete zero-node contribution.

When $c+d=1/2$, the exact two-node third moment factors as
$$
\mathcal C_{c,d}(p,q)
=cd(p-q)^2[(1-c)p+(1-d)q].
\tag{9}
$$
Similarly, the original derivative at $B$ gives
$$
cd(r-s)^2[(1-c)r+(1-d)s]+g^3=0.
\tag{10}
$$
Since $c,d,g$ are nonzero, these original equations imply
$$
D_0\ne0,\qquad E_0\ne0.
\tag{11}
$$
No derivative with respect to an edge or a constrained parameter is used. The equations are taken in the independent original third ordinary moments before imposing (1).

## 3. Four complete original mean equations

Define the actual weighted cross sums
$$
M=cp+dq,\qquad N=cr+ds,\qquad
h_C=ap+br,\qquad h_D=aq+bs.
\tag{12}
$$
The full four-active row sums and square mean are
$$
d_A=M,\quad d_B=N,\quad
d_C=h_C+dz,\quad d_D=h_D+cz,
$$
$$
F_{\rm all}=aM+bN+cdz=ch_C+dh_D+cdz.
\tag{13}
$$
The zero singleton has first moment zero, so it contributes no additional term to these row sums.

For each active point use the unchanged original mean residual
$$
E_i=e_i-2(D_{\rm act}d)_i-2d_i^2+4F_{\rm all}d_i,
\quad e_i=\sum_j a_jG_{ij}^2.
\tag{14}
$$
Substitution of the actual matrix (3), (5) gives
$$
\boxed{
E_A=4cd\,[bD_0(D_0-E_0)-z(M+(d-c)D_0)].
}
\tag{15}
$$
The symmetric formula is
$$
\boxed{
E_B=4cd\,[aE_0(E_0-D_0)-z(N+(d-c)E_0)].
}
\tag{16}
$$

For the other two rows, put
$$
X=p-r,\qquad Y=q-s.
$$
The complete formulas are
$$
\boxed{
E_C=4d\,[abX(X-Y)-czh_D-2dzh_C+cdz^2],
}
\tag{17}
$$
$$
\boxed{
E_D=4c\,[abY(Y-X)-dzh_C-2czh_D+cdz^2].
}
\tag{18}
$$

These formulas preserve all terms in the original means. For example,
$$
e_A=2M^2+2cdD_0^2,
$$
$$
(D_{\rm act}d)_A
=a(2M^2+2cdD_0^2)+b(2MN+2cdD_0E_0)
+cdz(4M+2(d-c)D_0),
$$
which gives (15). Likewise,
$$
e_C=2h_C^2+2abX^2+dz^2,
$$
$$
(D_{\rm act}d)_C
=2ch_C^2+2cabX^2+2dh_Ch_D+2dabXY+dzh_D+cdz^2,
$$
which gives (17). The other two formulas follow by the indicated exchanges of the original labels.

The full original six-component mean equation implies $E_A=E_B=E_C=E_D=0$, using the same five independent physical columns as in the earlier graph proof. Only these true residual equations are used below.

## 4. Normalization by already paid quantities

Put
$$
e=\frac{E_0}{D_0},\qquad
\zeta=\frac z{D_0},\qquad
\omega=\frac{1-e}{\zeta},\qquad
\delta=d-c,\qquad \varepsilon=b-a.
\tag{19}
$$
The quantities $e,\zeta$ are nonzero by (6), (11). The quantity $\omega$ is not yet assumed nonzero.

Equations (15)--(16) give
$$
m:=\frac M{D_0}=-\delta+b\omega,\qquad
n:=\frac N{E_0}=-\delta-a\omega.
\tag{20}
$$
The letters $m,n$ in this section are only the displayed scaled cross sums; the original zero-square coefficient on this component is $g/2$.

Because $c+d=1/2$, recovering the actual four edges from their weighted means and differences gives
$$
\frac p{D_0}=2(c+b\omega),\qquad
\frac q{D_0}=2(b\omega-d),
\tag{21}
$$
$$
\frac r{E_0}=2(c-a\omega),\qquad
\frac s{E_0}=-2(d+a\omega).
\tag{22}
$$
These are exact consequences of the original means and (7), not a new arbitrary Gram parametrization.

For the substitution into (17)--(18), define
$$
T=b+ae,\qquad U_1=a+be,\qquad
V_1=2ab\zeta\omega^2.
\tag{23}
$$
Then (19)--(22) give
$$
\frac X{D_0}=2\omega(T+c\zeta),\qquad
\frac Y{D_0}=2\omega(T-d\zeta),
\tag{24}
$$
$$
\frac{h_C}{D_0}=2cU_1+V_1,\qquad
\frac{h_D}{D_0}=-2dU_1+V_1.
\tag{25}
$$
All denominators so far belong to $D_0,E_0,z$, the original weights, or nonzero numerical constants.

## 5. The remaining two original means force two discrete alternatives

Insert (24)--(25) into the complete equations (17)--(18). After division by their already nonzero common factors, the results are
$$
\frac{E_C}{4dD_0^2\zeta}
=2ab\omega^2T-4abd\zeta\omega^2-2cdU_1+cd\zeta,
\tag{26}
$$
$$
\frac{E_D}{4cD_0^2\zeta}
=-2ab\omega^2T-4abc\zeta\omega^2+2cdU_1+cd\zeta.
\tag{27}
$$
Adding them gives
$$
2\zeta(cd-ab\omega^2)=0.
$$
Hence
$$
ab\omega^2=cd.
\tag{28}
$$
In particular $\omega$ is now nonzero, because all four weights are nonzero.

Substituting (28) into (26) gives
$$
2cd(T-U_1)+cd\zeta(1-4d)=0.
$$
The exact relations
$$
T-U_1=(b-a)(1-e)=\varepsilon\zeta\omega,\qquad
1-4d=-2\delta
$$
therefore give
$$
\varepsilon\omega=\delta.
\tag{29}
$$
Finally,
$$
ab=\frac1{16}-\frac{\varepsilon^2}{4},\qquad
cd=\frac1{16}-\frac{\delta^2}{4}.
$$
Combining these with (28)--(29) yields
$$
\boxed{\omega^2=1.}
\tag{30}
$$
Neither $\varepsilon$ nor $\delta$ was divided out. Thus their complete zero loci, including equal pairs of weights, remain covered.

## 6. Each alternative makes the entire Gram graph a five-cycle

If $\omega=1$, then $\delta=\varepsilon$. Equations (1) give
$$
c=a,\qquad d=b.
$$
The actual recovery formulas (21)--(22) become
$$
(p,q,r,s)=(D_0,0,0,-E_0).
\tag{31}
$$
Together with (2)--(3), (6), and (11), the complete nonzero edge set is
$$
wA,\quad AC,\quad CD,\quad DB,\quad Bw.
$$
It is exactly a five-cycle.

If $\omega=-1$, then $\delta=-\varepsilon$, so
$$
c=b,\qquad d=a.
$$
This time
$$
(p,q,r,s)=(0,-D_0,E_0,0),
\tag{32}
$$
and the complete nonzero edge set is
$$
wA,\quad AD,\quad DC,\quad CB,\quad Bw.
$$
It is again exactly a five-cycle.

In both alternatives, every edge listed is nonzero and every omitted edge is zero. The original [triangle-cover theorem](R150-appendix-essential-four-unit-four-reduced-points-isolated-zero-Gram-triangle-cover.md), which already retains all half-weight and missing-edge cases, excludes both graphs. This proves that no original complex point exists on the present half-weight component.

## 7. No hidden point or division case

The proof did not assume that the four cross edges were nonzero. Their two possible zero patterns were derived in (31)--(32). The edges $D_0,E_0$ used for normalization are differences of actual pairings, and their nonvanishing comes from the original equations (8)--(10), with the actual nonzero fifth cubic moment $g^3$.

The original physical points may include infinity. All arguments used their unchanged vector pairings and actual independent node moments; no affine coordinate of a physical point was chosen.

All fifteen original moment derivatives and all eleven second-gradient and sixteen highest coefficients remain part of the underlying problem. The proof uses a necessary subset of those equations and reaches an impossible graph. It does not claim that the displayed subset alone is a sufficient parametrization.

## 8. The nonreduced half-weight component is also excluded

The exact degree-two decomposition retained $(U-V)^2$. Equation (4) shows that, in the half-weight quotient of the complete original ideal, $s_{AB}$ belongs to the nilpotent ideal generated by $\Delta=U-V$, with $\Delta^2=0$.

The argument above proves that adjoining $\Delta=0$ gives no complex point on any existing affine rank chart of the original localized model. By the weak Nullstellensatz, this reduced-locus ideal is the unit ideal. If
$$
1=i+A\Delta
$$
on such a chart, where $i$ belongs to the complete half-weight ideal, then multiplying by $1+A\Delta$ and using $\Delta^2=0$ gives $1$ in that same complete ideal. Thus the nilpotent thickness cannot support an unexcluded component.

No executed ideal calculation or unstated reduced-fiber-to-thick-fiber inference is used. The square has been retained until this explicit lifting argument.

## 9. Resulting necessary form of every remaining degree-two zero vertex

The half-weight alternative is empty. Therefore any remaining original degree-two zero vertex must have
$$
\boxed{a+b=0,\qquad U=V\ne0,\qquad m=aU+bV=0.}
\tag{33}
$$
It retains the original second-gradient relation
$$
d_A-d_B=aK(A,B)
$$
and the actual active-support quadric rank-drop condition from the preceding degree-two paper.

This zero-sum component, and the cases where the zero singleton has three or four neighbors, are not excluded by the present argument.
