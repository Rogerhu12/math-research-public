# Exact two-variable class-group control and a finite difference test away from the Tate point

R57 Supplement 333. Let \(E=E_d\), \(d=137,219\), and take any sufficiently large inert good prime \(p\) as in R325. Write \(O=\mathbf Z_{p^2}\), \(k=O/p\), \(F_m=K(E[p^m])\), \(D=\mathrm{Gal}(F_1/K)\), and \(\Gamma=\mathrm{Gal}(F_\infty/F_1)\simeq\mathbf Z_p^2\). Use the actual tame character \(\omega\) of \(D\) and its idempotent \(e\), with the convention \(g e=\omega(g)e\) for \(g\in D\). Define
\[
 C_m=e(O\otimes_{\mathbf Z}\mathrm{Cl}(F_m)),\quad
 C=\varprojlim_{\rm Nm} C_m,\quad
 \Lambda=O[[\Gamma]],\qquad L_i=\mathrm{length}_O\bigoplus_{j>i}O/p^{l_j},
\]
where \(l_1\ge l_2\ge\cdots\) are the Smith exponents of the **whole** tame module \(C_1\), not just its residual quotient. The true character on the wild group is \(\rho\); set \(c=\mathrm{corank}_{\mathbf Z_p}\mathrm{Sha}(E/\mathbf Q)[p^\infty]\). We use \(h,t\) from R325, the length of the finite quotient of that primary and the local index of the integral Selmer group.

Here is a finite construction. Choose topological generators \(\gamma_1,\gamma_2\) forming a basis of \(\Gamma\). For \(i\ge0,\ q\ge1\), put \(M=qL_i+1\), and set \(V=O[X,Y]_{(p)}\), the discrete valuation ring obtained by inverting all polynomials whose reductions are nonzero. Its residue field is \(k(X,Y)\). In the single field \(F_M\) use the character
\[
   \gamma_1\longmapsto\rho(\gamma_1)(1+p^q X),\qquad
   \gamma_2\longmapsto\rho(\gamma_2)(1+p^q Y)
                 \quad \text{in } (V/p^M)^\times.                  \tag{1}
\]
These images have \(p^{M-1}\)-st powers one. Apply (1) to the \(i\)-th Fitting ideal of \(C_M\) over \(O[\Gamma/\Gamma^{p^{M-1}}]\). It is **nonzero** in \(V/p^M\); denote its valuation by \(G_i(q)\). Thus every value here uses finite class groups and only polynomial arithmetic with coefficients modulo a specified power of \(p\).

The differences \(\delta_i(q)=G_i(q+1)-G_i(q)\) are nonincreasing nonnegative integers and
\[
 \begin{split}
 G_i(q)&\le qL_i,\qquad
 \delta_i(q)\ge (1+c-i)_+,\\
 1+c&=\min\{i:\delta_i(q)=0\text{ for some }q\ge1\}.                \tag{2}
 \end{split}
\]
In particular at a fixed prime the following conditions are equivalent:
* the entire usual primary is finite;
* \(\delta_1(q)\le1\) for some \(q\);
* \(\delta_1(q)=0\) for some \(q\).

At any plateau of \(G_1\), its value is \(h+t\). A single difference \(\delta_0(q)\le2\) is also sufficient for finiteness. No equality of an order of vanishing with the minimum rank forced by Mordell--Weil is used.

## Coinvariants before taking any arithmetic value

For \(m\ge n\), norm induces
\[
                (C_m)_{\mathrm{Gal}(F_m/F_n)}\simeq C_n.          \tag{3}
\]
Here is a direct check so that a finite control error cannot affect (2). Use the Hilbert class fields for abelian \(p\)-extensions, or equivalently the characters of the class groups valued in \(\mathrm{Frac}(O)/O\). The extension \(F_m/F_n\) is totally ramified at the unique prime above \(p\), unramified elsewhere: inertia at old primes is of order prime to \(p\), and the inertia at \(p\) is full. Thus its intersection with the unramified class field is \(F_n\), giving surjectivity of norm by class field theory.

For injectivity on the indicated coinvariants dualize, retaining the contragredient tame character. Write \(P=\mathrm{Gal}(F_m/F_n)\). In inflation-restriction for trivial coefficients \(\mathrm{Frac}(O)/O\), the end terms \(H^1(P,-)\) and \(H^2(P,-)\) have trivial \(D\)-action since \(D\) commutes with \(P\). Thus on the nontrivial dual character every invariant unramified character upstairs descends uniquely as a global character. Away from \(p\) it remains unramified. At \(p\) the character upstairs vanishes on the whole decomposition group: it is unramified, and the unique prime above \(p\) has \(D\)-fixed class. The downstairs localization therefore factors through \(P\); again this is a trivial \(D\)-component, hence zero. This proves (3). Reciprocity identifies restriction with the dual of norm.

Passing to the compact inverse limit gives \(C_{\Gamma^{p^{n-1}}}=C_n\). In fact a kernel element is a sum of the two augmentation generators for this subgroup times elements of \(C\): at every finite level the assertion holds by (3), and the closed solution sets for the two unknowns in \(C^2\) have the finite intersection property by surjectivity. Lifts of generators of \(C_1\) generate each \(C_m\) by Nakayama over the local group ring. The image of the corresponding finite free compact \(\Lambda\)-module is closed and surjects to every level, hence equals \(C\). This proves finite generation, and finite presentation since \(\Lambda\) is Noetherian. In particular all Fitting ideals below admit exact base change, including in rings with nilpotents. At the true value one has
\[
                    C\otimes_{\Lambda,\rho}O=A_\infty .
\]
Indeed modulo \(p^n\) this is \(A_n\) by (3) and the fact that \(\rho\bmod p^n\) factors at level \(n\). Both sides are complete for the indicated reductions by finite generation and R325.

## Orders in the translated power series ring

Write \(Z_j=\rho(\gamma_j)^{-1}\gamma_j-1\). These give formal coordinates on \(\Lambda=O[[Z_1,Z_2]]\), since \(\rho(\gamma_j)\in1+pO\). For \(J_i=\operatorname{Fitt}_{\Lambda,i}(C)\) define
\[
 g_i(q)=\min_{f\in J_i,\ \alpha\in\mathbf N^2}
         \{v_p(f_\alpha)+q|\alpha|\},\qquad
 f=\sum f_\alpha Z^\alpha .
\]
Here \(\mathbf N\) includes zero, and a zero coefficient has infinite valuation. One can use any finite generating set: sums and products by integral series do not lower the minimum. At the trivial wild character the value of \(J_i\) is exactly \((p^{L_i})\) by (3). Since its coordinates \(Z_j\) are in \(pO\), \(g_i(1)\le L_i\). In particular there is a nonzero coefficient, and \(0\le g_i(q)\le q g_i(1)\) for every \(q\ge1\). In (1), monomials of the same weighted valuation remain distinct in the residue field after division by that power of \(p\). Only finitely many enter the minimum. All series reduce to polynomials at the given precision. Thus (3) and Fitting base change show that \(G_i(q)=g_i(q)<M\), as asserted. Equivalently one may use an unramified integer extension of \(O\) with residue field of cardinality greater than \(L_i\) and take the minimum over the two residue coordinates: the initial polynomial attaining that minimum has total degree at most \(L_i\), and cannot vanish on that grid. This last version also works when \(L_i=0\).

Let \(r=1+c\). In a presentation with \(b\) generators the relation matrix at \(Z=0\) has rank \(b-r\) over \(\mathrm{Frac}(O)\), by R325. Every minor of size \(b-i\) vanishes through degrees below \(r-i\) if \(i<r\): expand by columns around the constant matrix, where a term using more than \(b-r\) constant columns vanishes. Hence
\[
             J_i\subset (Z_1,Z_2)^{(r-i)_+}.
\]
For \(i\ge r\) its value at zero is nonzero by the same rank calculation. The convention for \(i\ge b\) is the unit ideal. Thus the minimum total degree \(D_i\) occurring in \(J_i\) is at least \((r-i)_+\), and is zero exactly for \(i\ge r\). Since \(g_i\) is a lower envelope of affine functions with integral slopes, it is concave and its successive differences are at least \(D_i\). Eventually \(g_i(q)=qD_i+b_i\), where \(b_i\) is the least coefficient valuation in degree \(D_i\): every higher degree costs at least \(q(D_i+1)\). This proves (2). When \(r=1\), \(b_1\) is precisely the torsion length of \(A_\infty\), namely \(h+t\); any plateau is permanent. When \(r>1\), evenness of \(c\) gives \(r\ge3\), proving both small-difference criteria.

This is a finite test for small growth, using universal character coefficients instead of values at the true point. Neither a tame length estimate nor the existence of a plateau for infinitely many different study primes follows from the concavity argument.
