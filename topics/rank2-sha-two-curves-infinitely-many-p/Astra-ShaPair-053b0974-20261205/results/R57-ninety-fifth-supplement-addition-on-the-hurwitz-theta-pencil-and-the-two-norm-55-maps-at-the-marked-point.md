# Addition on the Hurwitz theta pencil and the two norm-55 maps at the marked point

Let $(A,L)$ be the marked Hurwitz surface and rigidified symmetric line bundle of type $(1,2)$ in the [ninety-third supplement](R57-ninety-third-supplement-a-theta-pencil-on-the-hurwitz-surface-for-the-complete-original-product.md). Write $E=E_{219}$, $T_0=(0,0)$, $\rho:E^2\longrightarrow A$ for the quotient by $\langle(T_0,T_0)\rangle$, and $D_E=[O]+[T_0]$. Over the fixed common field the square pulls $L$ back to $\mathcal O(D_E)\boxtimes\mathcal O(D_E)$. Set $t=y/x$ and take the two descended theta sections $s_0=t_1$, $s_1=t_2$ in the rational-function description on the square. Their ordered determinant will be denoted
$$
       D(U,V)=s_0(U)s_1(V)-s_1(U)s_0(V).
$$
All comparisons of isomorphic line bundles below use the isomorphism preserving the chosen trivializations of the identity fibres. In particular no choice is made afresh for the 48 quaternions $J$. For their original orientation $J^2=-219$ put $D_J(Z)=D(Z,JZ)$, $e_{J,h}=4\mathbf1_{c(J)=h}-1$ and $G_h=\prod_JD_J^{e_{J,h}}$. Each $D_J$ belongs to $L^{220}$ by the preceding unsquared identification. The sum of the exponents for each $h$ is zero.

## The alternating addition section

Let $\Delta(X,Y)=(X+Y,X-Y)$. The theorem of the square for the symmetric rigidified $L$ gives
$$
               \Delta^*(L\boxtimes L)\simeq L^2\boxtimes L^2 .
$$
Under this identification the section $D(X+Y,X-Y)$ is odd in each variable and alternating under their interchange. In fact inversion on the original two sections is $-1$ (both have independent simple linear terms at the identity); interchanging $X$ and $Y$ negates the second point, while replacing $Y$ by $-Y$ interchanges the two points. Replacing $X$ by $-X$ interchanges and negates both. The corresponding line identifications agree at the origin and consequently agree globally.

The odd subspace of $H^0(A,L^2)$ can be read directly on the square. Put $\zeta=x+219^2/x$. The four functions $1,t,t^2,\zeta$ form a basis of $H^0(E,2D_E)$: they have the required poles and are independent, since $t^2=x-219^2/x$ and $1,t,x,1/x$ are independent; Riemann--Roch gives dimension four. Translation by $T_0$ has positive subspace $\langle1,t^2\rangle$ and negative subspace $\langle t,\zeta\rangle$. The diagonal invariants in their external tensor product therefore have dimension eight. Inversion negates $t$ and fixes $1,t^2,\zeta$, so the odd part of these invariants is exactly $\langle t_1\zeta_2,\zeta_1t_2\rangle$. Descent identifies it with the odd part of $H^0(A,L^2)$. Consequently the addition section belongs to the one-dimensional exterior square of that two-dimensional space. It is nonzero since $\Delta$ is surjective and the old pencil map is nonconstant.

Here is an explicit basis of that two-dimensional space. Put $\zeta(P)=x(P)+219^2/x(P)$, and write
$$
             b_0=t_1\zeta_2,\qquad b_1=\zeta_1t_2.                    \tag{1}
$$
Both $\zeta$ and $t$ have poles bounded by $2D_E$. Translation by $T_0$ sends $x$ to $-219^2/x$ and sends both functions $\zeta,t$ to their negatives. Thus the products in (1) descend with the squared diagonal linearization. They are odd under inversion, and their ratio is nonconstant, so they are independent. We have one fixed $c\ne0$ with
$$
       D(X+Y,X-Y)=c\{b_0(X)b_1(Y)-b_1(X)b_0(Y)\}.                    \tag{2}
$$
This is equality of complete sections, including their zero divisors. It holds before expansion at any point.

In the square model $[i](x,y)=(-x,iy)$. The elliptic addition formula gives
$$
                   t([1+i]P)=\frac{1-i}{2}\,\frac{\zeta(P)}{t(P)} .
$$
Use $\gamma=[1+i]$ on both coordinates; this scalar also acts on the quotient $A$. It follows that $b_0/b_1=(\gamma^*s_1)/(\gamma^*s_0)$. This identifies the complete pairs up to one scalar, not just their ratios. Indeed $\gamma^\dagger\gamma=2$ for the polarization, so $\gamma^*L$ and $L^2$ are numerically equivalent. The pair $(\gamma^*s_1,\gamma^*s_0)$ has no common divisorial zero, since the base scheme of $s_0,s_1$ is finite and $\gamma$ is finite. In the rational identification carrying this pair to $(b_0,b_1)$, a pole along a divisor would give a pole of one of the two latter sections. The identifying rational section of $L^2\otimes(\gamma^*L)^{-1}$ is therefore regular. Its zero divisor is effective and numerically trivial, hence empty by intersection with an ample bundle. The resulting isomorphism differs from the rigidified one by a common scalar. In particular $\gamma^*L\simeq L^2$ itself.

## The two integral maps and the actual Mordell--Weil marking

For every original $J$ put $a_J=(1+J)/2,\ b_J=(1-J)/2$. These are in the Hurwitz order since all three coordinates of $J$ are odd. They satisfy
$$
             a_J+b_J=1,\qquad a_J-b_J=J,\qquad
             a_Jb_J=b_Ja_J=55 .
$$
They are conjugate quaternions of reduced norm $55$. In the quadratic order $\mathbf Z[(1+\sqrt{-219})/2]$ this is the actual principal factor of norm $5\cdot11$. Both primes split since $-219$ is $1$ modulo each. The ideal generated by $(1+\sqrt{-219})/2$ has one prime over each of $5,11$, and its conjugate has the other two.

Pull (2) back along $Z\mapsto(a_J Z,b_J Z)$. The identification in (2) gives
$$
 a_J^*L^2\otimes b_J^*L^2\simeq L\otimes J^*L\simeq L^{220}.
$$
One can also identify each factor separately with $L^{110}$: the symmetric bundles $a_J^*L$ and $L^{55}$ have the same polarization and differ by a point of $\operatorname{Pic}^0(A)[2]$, and likewise for $b_J$. Squaring removes both differences. The tensor of these rigidified identifications agrees with the preceding one by uniqueness. Thus
$$
 D_J=c\,\{b_0(a_J Z)b_1(b_J Z)-b_1(a_J Z)b_0(b_J Z)\}.             \tag{3}
$$
Equivalently, define the endomorphisms $M_J^+=\gamma a_J$, $M_J^-=\gamma b_J$. Replacing the pair (1) by the reversed old pair after $\gamma$ gives
$$
       D_J=i\,D(M_J^+Z,M_J^-Z),\qquad
       G_h(Z)=\prod_J D(M_J^+Z,M_J^-Z)^{e_{J,h}}.                    \tag{4}
$$
The constant is exactly $i$. Indeed the common rigidifications agree on the identity fibres, and on a tangent vector $v$ one has
$
 \det(M_J^+v,M_J^-v)
       =-\frac{(1+i)^2}{2}\det(v,Jv)=-i\det(v,Jv).
$
The quadratic initial of the left side of the first identity is the same fixed basis determinant times $\det(v,Jv)$. Comparison along any direction where it is nonzero proves the factor $i$, independently of $J$. It cancels in the second identity because $\sum_J e_{J,h}=0$. Each new leg pulls $L$ back to $L^{110}$, with the rigidification just described. Formula (4) in particular retains the factors multiplying an affine difference of pencil ratios; replacing $D$ by that affine difference alone would omit the evaluations of the denominator sections.

The two maps $M_J^\pm$ preserve the original square lattice. To check this in the actual frame, use the matrix of left multiplication with diagonal entries $\pm A_1 i$ and off-diagonal entries $\pm B\pm C i$ for $J=A_1i+Bj+Ck$. In $1\pm J$ both diagonal and off-diagonal entries vanish modulo $1-i$, and $(1+i)/2=1/(1-i)$. Hence both $M_J^\pm$ have entries in $\mathbf Z[i]$. They have Hermitian norm $110$ and commute with the scalar $\gamma$. This removes any choice of a half of an elliptic point in using (4).

Let $S_*=(13/5,396/125)$ on
$$
      C_{219}:\quad 219s^2=3(r^2-1)(2r^2+1)(r^2+2).
$$
Its two marked elliptic images are $P=(-144,1980)$ and $Q=(507,10296)$. Put $Z_*=\rho(P,Q)$. For each normalized norm-$q$ generator $\beta$ of the original four-colour product the two points used in every term of (4) at $\beta Z_*$ are exactly the $\rho$-images of
$$
                M_J^+\beta(P,Q),\qquad M_J^-\beta(P,Q).              \tag{5}
$$
The representatives $\beta$ of the original partition have integral quaternion coordinates and so also preserve the square. For each fixed $\beta$ the sum in (5) is $\gamma\beta(P,Q)$ in every one of the 48 terms. Their difference is $\gamma J\beta(P,Q)$. In particular all elliptic arguments are in the fixed Gaussian Mordell--Weil module generated by $P,Q$. The sections in (4) give the evaluation also when an affine denominator vanishes: restrict the rational function to the marked curve and use the order and leading coefficient at the mark, as in the preceding reciprocity formula.

The same two maps apply along the complete fixed curve, with $(P,Q)$ replaced by its two elliptic maps. At the two Weierstrass points $r^2+2=0$ on the subray $q=5\bmod8$, the complete four-colour product has the value $\mathcal B_q$ from the preceding theorem. Equations (3)--(5) give the full sections in this comparison and the actual arguments at the opposite mark. An evaluation of the resulting total divisor in the reciprocity formula as the twelfth power of the generalized-Jacobian Miller value remains necessary for the proposed finite-field identity.

[Original four-colour quadratics and chosen generators](../../Astra-ShaPair-c9c9d1e4-20261205/results/R3-the-four-colours-and-original-219-brandt-product.md). [Polarized pencil, Laga and Shnidman, Lemmas 3.1--3.2](https://doi.org/10.1112/jlms.70347).


The point markings and the complete curve are proved in the [ninety-first supplement](R57-ninety-first-supplement-one-genus-two-point-for-the-original-219-pair-and-its-two-poincare-divisors.md). The integral basis result is commit `1fd0d92329d32fac357f4a8dced4f2457c2ba768`. The original R3 has blob `b2a8401aa948a99272f2eebbaead7b1e9072ee65`. The exact Miller function with which the total value is to be compared is in the [ninety-fourth supplement](R57-ninety-fourth-supplement-a-normalized-miller-function-on-the-marked-genus-two-curve-for-the-original-219-pair.md).
