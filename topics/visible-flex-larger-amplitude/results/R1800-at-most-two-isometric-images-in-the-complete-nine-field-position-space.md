# At most two congruence classes per metric in the nine Cartesian fields of each realized mother

**Status: proved for the four original R1736 mothers and the complete indicated position space.** Fix one of the four physical meridians. Include its three mother coordinates and all six Cartesian coordinates of the cosine and sine angular bending fields. Let the nine fields undergo any material-independent real $3\times9$ coefficient change and a translation. For every fixed material metric there are at most two image congruence classes in this space. Two are attained for metrics of R1796. In particular allowing arbitrary continuous temporal coefficients in this nine-field representation still gives no continuous change of congruence class at fixed metric.

## 1. All constant Gram relations

Let $r'=-ur$, $z'=Lr^2$, $h'=-2ph$, $p$ the meridian potential, $a=rh$, and $b=(u+p/2)h/L$. Then $a'=-(u+2p)a$ and $Lb'=-u(u+2p)h$. Use the basis
$$
 \Phi=(X^\natural,Y^\natural_c,Y^\natural_s)
$$
in three blocks of three. Here $X^\natural=(r\cos q,r\sin q,z/L)$ and
$$
\begin{split}
Y_c^\natural&=\left(\tfrac a4(\cos3q+3\cos q),\
                  \tfrac a4(\sin3q-3\sin q),\ Lb\cos2q\right),\\
Y_s^\natural&=\left(\tfrac a4(\sin3q+3\sin q),\
                  \tfrac a4(3\cos q-\cos3q),\ Lb\sin2q\right).
\end{split}
$$
These vertical rescalings cancel in the $X$–$Y$ cross terms. The basis consequently spans exactly the same positions as the original Cartesian fields, with any nonzero angular amplitude absorbed into the coefficient matrix. For a symmetric real $9\times9$ matrix $T$ the three metric observations are the rows $(\Phi_x^TT\Phi_x,\Phi_x^TT\Phi_q,\Phi_q^TT\Phi_q)$. The two symmetric block matrices
$$
 J(u_1,u_2)=
 \begin{pmatrix}
 0&u_1 I&u_2 I\\ u_1 I&0&0\\u_2 I&0&0
 \end{pmatrix}
$$
are common null forms (that is, their two-dimensional span is null). Indeed the two bending fields obey $\mathrm{sym}(dX^TdY)=0$, with the sine phase supplied by rotating the meridian mother. This can also be checked directly by differentiation.

For completeness the exact coefficient calculation treats $r,h,u,p$ as four formal radial variables. Clearing $(1+t^2)^3$ in each differentiated coordinate with $t=\tan(q/2)$ gives an integer polynomial vector when both derivatives are first multiplied by $4$. For each of the three rows take every monomial coefficient in $(r,h,u,p,t)$ against the 45 upper-triangular entries of $T$, counting both off-diagonal contributions. The 534 nonempty rows have rational rank 43 and the two displayed null forms as their entire kernel. This supplies the universal identities; the physical radial functions might in principle satisfy additional relations.

To exclude these, the second part of each original budget evaluates the actual four frozen physical meridians separately. At 14 signed-north meridian nodes and 19 angular nodes take all three derivative observations. The original R1736 enclosure is propagated at step $1/1024$ with 128-bit Arb arithmetic. In each selected row the normalization divisor is an exact positive dyadic. Floating QR chooses 43 rows and columns, and the computed inverse of the midpoint minor is converted coefficient by coefficient to an exact dyadic matrix $B$. For the interval minor $T_{\rm box}$ itself, the sum of the absolute enclosures along each row of $I-BT_{\rm box}$ is bounded strictly above by $7.40\times10^{-6}$. Thus the actual 43-column minor is nonsingular. These rows are enough to lower-bound the rank of the metric observations over the entire material surface. Together with the two explicit null identities this proves the complete physical kernel for each of the four words. The note and the original result JSON specify the nodes, chosen rows and columns, and the four separate bounds.

## 2. The real position matrices in each fiber

Write a position as $F=C\Phi+c$, $C=(U,D)$ with $U$ of size $3\times3$ and $D$ of size $3\times6$. Equality of two induced tensors is exactly
$$
 C_1^T C_1-C_0^T C_0=J(v_1,v_2)
$$
for two scalars. In particular all candidates have the same $D^TD$ and the same $U^TU$. After an ambient orthogonal change each lower-block map is the same $D$: the isometry between the images of any two factors with equal column Gram matrices extends to all of $\mathbb R^3$. If the entire Gram matrices coincide the same argument applied to $C$ gives congruent maps, including their translations.

Consider an alternative Gram with $(v_1,v_2)\ne(0,0)$. Its cross-block difference now gives
$$
 (U_1-U_0)^TD=[v_1 I\ \ v_2 I].
$$
The right hand side has rank three. Therefore $D$ has rank three, and its row space is exactly $\{(v_1 z,v_2 z):z\in\mathbb R^3\}$. Two nonproportional nonzero pairs cannot determine that same row space. Fixing a single nonzero direction leaves all possible cross-block differences on its line, parametrized by $s$. Since $D$ has full row rank, $(U_s-U_0)^T$ is uniquely determined by right multiplication by a fixed right inverse of $D$. It follows that $U_s=U_0+sA$ with $A$ nonsingular. But the fixed top Gram requires in particular $\|U_0+sA\|_{\rm F}^2=\|U_0\|_{\rm F}^2$. This quadratic has a strictly positive leading coefficient and at most two real roots. If there was no alternative Gram, there is just the original congruence class. This proves the claimed uniform count for every realized metric.

A continuously varying coefficient matrix at fixed metric has a continuous Gram taking at most two values; it is therefore constant. R1796 supplies noncongruent exact pairs inside this same position space, so that the upper bound two is sharp for actual large-material, thick pairs. This calculation makes no temporal harmonic restriction and permits arbitrary constant mixing between the two independent bending phases. It does not constrain position changes using additional material-dependent functions, including the spatial and temporal corrections of the companion full-surface fits.
