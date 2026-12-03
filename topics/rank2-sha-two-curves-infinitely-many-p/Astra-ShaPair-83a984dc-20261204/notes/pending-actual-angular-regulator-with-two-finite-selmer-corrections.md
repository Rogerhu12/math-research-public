# Recovering the original angular marked lift from the two norm chains

Pending independent review. Fix the two transfers and their exact points in [the two-row note](pending-two-original-rows-to-two-analytic-rank-one-twists.md), commit b8d4e41fc6cf27a3710e71cc46f0e3addb080ae8. Use $a=137,b=219$, $V_a,V_b$ as in R1, and $T=B^\vee(1)$ for the two-dimensional angular quotient of $V_a\otimes V_b$. Take any odd $p$ of common good reduction, prime to the two fixed $D_i$. Enlarge $S$ away from $p$ to include all ramifications of the data below. Rational $p$-adic coefficients are understood. The R1 disappearances $H_f^1(\mathbf Q,T)=H_f^1(\mathbf Q,T^\vee(1))=0$ concern this angular summand.

## The actual marked residues

Puncture the first elliptic curve at the Galois-stable set
\[
J=\{O,P_1,P_2,U_1,-U_1,U_2,-U_2\},\qquad J_0=\{O,P_1,P_2\}.
\]
The four extra points are distinct since $U_i$ is nontorsion in a different absolute quadratic eigenspace for each $i$. For $L=J,J_0$ write $D_L=\operatorname{Div}_L^0\otimes\mathbf Q_p$, $H_L=H^1(\overline{E_a-L},\mathbf Q_p(1))$. Use the Gysin residue sign of R11, and let $M_L$ be the pushout of $H_L\otimes V_b$ along $V_a\otimes V_b\to T$. Thus
\[
0\to T\to M_L\to D_L\otimes V_b\to0.
\]
Put $d_i=[P_i]-[O]$ and $e_i=[U_i]-[-U_i]$. The latter spans a copy of the character $\chi_i$ of $K_i/\mathbf Q$. Let $v_i\in H_f^1(\mathbf Q,\chi_i\otimes V_b)$ correspond to the actual nontorsion anti-point $V_i$. Identify the character generator with $e_i$, and use $y=\kappa(Q)$.

The two geometric identities $4z(P_i,Q)+2\operatorname{Tr}z(U_i,V_i)=0$ have the explicit chains of the quadratic-transfer note, including elliptic chord-and-tangent functions implementing bilinearity. To replace the marked $Q+T_i$ by $Q$ use these same chord functions and a principal divisor for $2[T_i]-2[O]$. Their restrictions to $(E_a-J)\times E_b$ give genuine higher Chow classes, since the displayed boundary is supported on the removed fibers. The $h^1(E_b)$ projection, the Hochschild–Serre edge and the angular pushout as in R11 give $r_i\in H^1(G_{\mathbf Q,S},M_J)$ whose respective residues are
\[
                  4d_i\otimes y+2\,e_i v_i.                         \tag{1}
\]
Indeed the geometric residue at $U_i$ is $[V_i]-[O]$ and at $-U_i$ it is $[-V_i]-[O]$. These two Kummer classes are opposite. The sum contributed over the rational origin has elliptic divisor class zero because $V_i+(-V_i)=O$. This gives the exact factor in (1), using the identification of cohomology over $\mathbf Q$ with the invariants over $K_i$ for rational coefficients. No puncture of $E_b$ is used.

## Unique globally finite corrections

Let $L_i\subset M_J$ be the inverse image of the particular summand $\mathbf Q_pe_i\otimes V_b$ in $D_J\otimes V_b$, so $0\to T\to L_i\to V_b\chi_i\to0$. Locally away from $p$, the defining extension from the first curve splits: its Kummer class is represented by $[U_i]-[-U_i]$, that is $2U_i$, over $K_i$. Elliptic local point Kummer classes with rational $p$-adic coefficients vanish at $\ell\ne p$. Restriction to the degree divisor 2 extension is injective on the relevant $H^1$ by restriction–corestriction, so the split holds before restriction as a representation. It follows that the local finite conditions are exact there. At $p$ the defining Kummer classes over $K_i$ are crystalline. Since $K_i$ is unramified at $p$, equivalently the Tate realization of the elliptic curve with these unramified marked sections is crystalline; the assertion may also be checked by unramified crystalline descent. Tensor with the crystalline $V_b$ and push out to $T$. The resulting short sequence of representations is crystalline. Both endpoint crystalline modules have no $\varphi=1$ by their elliptic and tensor Frobenius weights (a character of order at most two does not alter absolute values). This holds for $L_i$ as well. The Bloch–Kato exponential thus identifies the three finite groups with their de Rham tangent quotients. These form an exact sequence by exactness and strictness of filtered de Rham modules. This proves local finite surjectivity at all places in question.

The projection now gives an isomorphism
\[
 H_f^1(\mathbf Q,L_i)\ \xrightarrow{\ \sim\ }\ H_f^1(\mathbf Q,V_b\chi_i).             \tag{2}
\]
Indeed the global obstruction in $H^2(G_{\mathbf Q,S},T)$ to lifting a finite class is everywhere locally zero by the preceding calculation. Poitou–Tate identifies the locally trivial kernel in degree two with the dual of the strict $H^1$ for $T^\vee(1)$, a subgroup of its zero finite Selmer space by R1. After a global lift exists, its local deviations from chosen finite lifts lie in $H^1(\mathbf Q_v,T)/H_f^1(\mathbf Q_v,T)$. Local $H^0(\mathbf Q_v,V_b\chi_i)$ vanishes at each finite place by potential good reduction, so the preimages of these deviations are unambiguous up to the indicated finite groups. Poitou–Tate for the finite condition surjects $H^1(G_{\mathbf Q,S},T)$ onto the sum of those singular quotients because the finite dual Selmer space is zero. Adjust the lift to be finite everywhere. The kernel is $H_f^1(\mathbf Q,T)=0$. At the real place use modified cochains.

Let $g_i$ be the unique lift of $v_i$ in (2). The analytic-rank computations for the *two actual second twists* now say more about (2): both global right sides are lines and each maps isomorphically onto its local Kummer line at $p$. In fact $V_i$ has nonzero local log since it is nontorsion, and its global rational Kummer group is the entire usual $p$-Selmer space. Consequently the global finite group of $L_i$ provides a distinguished line in $H_f^1(\mathbf Q_p,L_i)$ mapping bijectively onto its elliptic quotient. Each $\operatorname{loc}_p g_i$ is the lift on this line of the *specified* local point. At every finite $\ell\ne p$, $\operatorname{loc}_\ell g_i=0$: the local sequence splits there and both rational finite groups are zero by potential good reduction and the absence of eigenvalue one on the corresponding pure positive-weight Frobenius modules over a good extension.

## Descent to the original marked divisor

Write $\ell_i=\log_{E_a,p}(P_i)$ and $d=\ell_2d_1-\ell_1d_2$. In $H^1(G_{\mathbf Q,S},M_J)$ consider
\[
       r^\circ={\ell_2r_1-\ell_1r_2\over4}
                      -{\ell_2g_1-\ell_1g_2\over2}.                 \tag{3}
\]
Each $g_i$ is sent in by $L_i\hookrightarrow M_J$. By (1) its correction exactly cancels the two extra character residues, leaving $d\otimes y$. The kernel of $M_J\to(D_J/D_{J_0})\otimes V_b$ is $M_{J_0}$. This latter quotient has zero global invariants: $D_J/D_{J_0}$ is the sum of the two permutation modules on the extra quadratic orbits, and $V_b$ has no invariants over either $K_i$. Thus (3) has a unique preimage $r_{\rm orig}\in H^1(G_{\mathbf Q,S},M_{J_0})$.

Let $h_v\in H_{J_0}^{G_v}$ be the unique marked lift of $d$ in R11, and push $h_v\otimes y_v$ to $M_J$. The original angular compact-support class equals the compact boundary of the tuple
\[
  \left(\operatorname{loc}_v\frac{\ell_2r_1-\ell_1r_2}{4}
        -h_v\otimes y_v
        -\operatorname{loc}_v\frac{\ell_2g_1-\ell_1g_2}{2}
   \right)_{v\in S_f}.                                             \tag{4}
\]
Each difference has a unique antecedent in $H^1(\mathbf Q_v,T)$, since the local invariants of the elliptic coefficient over the finite extensions splitting the markings vanish. Apply the cochain identity R11 (3) after the angular pushout to obtain (4), with its sign convention. Only the term involving $g_i$ vanishes unconditionally away from $p$; the other terms at the bad places stay in the formula. At $p$ the two normalized lines just constructed give canonical global finite corrections. Their slopes relative to any chosen local crystalline section still need to be computed. Formula (4) constructs a lift for the original angular marked residue from actual mixed chains. It does not determine a numerical compact value or a bound on either original usual Selmer group.