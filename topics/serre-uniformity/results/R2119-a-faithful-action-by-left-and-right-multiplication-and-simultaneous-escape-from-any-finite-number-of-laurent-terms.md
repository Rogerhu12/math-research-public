# A faithful action by left and right multiplication and simultaneous escape from any finite number of Laurent terms

Keep $k_0=\mathbf F_{p^2}$, $U=T_1P_h$, $N$, $D$, $\tau$, $T=\tau-1$, $K=k_0((T))$ and $B$ as in [the two-term theorem](R2119-escaping-two-local-laurent-series-contributions-in-the-principal-projective-tower.md). Write $\mathcal R=k_0[[U]]$. We use the valuation with weights $1,w,w$, $w=p^{h-1}$, from [the matrix of fractions](R2119-a-single-matrix-of-fractions-for-the-varying-second-lift-differences-on-the-original-fields.md). All symbols below are for these weights.

**Theorem.** The complete group algebra
$$
                           \mathcal H=k_0[[U\times U^{\rm op}]]
$$
acts faithfully on $\mathcal R$ by $(g,h)z=gzh$. For any finite list $a_i,b_i\in D$ and any nonzero rows $x,y$ of length $d|N|$ over $D$, additive Haar $Z$ on skew matrices of size $d$ over $B$ in $N$-coordinates satisfies
$$
                \Pr\left\{x Z y^*\in\omega+
                     \overline{\sum_i a_i K b_i}\right\}=0
                            \qquad(\omega\in D).                          \tag{1}
$$
Here $Z$ uses the original $\mathbf F_p$ coefficients. Arbitrary poles are allowed and the list can have any fixed finite size.

We will also give a uniform application to the individual test rows in [the good lower-limit theorem](R2119-a-positive-lower-limit-for-a-single-receiver-in-the-good-supersingular-case.md), without any required local vanishing on the chosen rows.

## 1. Detecting each coset of the first factor

The action is defined by continuity. One may view an element $\lambda\in\mathcal H$ as a $k_0$-valued measure on $U\times U^{\rm op}$, that is, a compatible system of coefficients on the finite quotients. We write
$$
                            \lambda(z)=\int gzh\,d\lambda(g,h).
$$
Suppose this is zero for every $z\in\mathcal R$. We prove that restricting the first variable to any coset of $U\cap P_d$ preserves this property. Use induction starting at $d=1$. Given a coset at the current stage, translate on the left to assume the first support lies in $U\cap P_d$.

For $g$ in this support write $c_i(g)\in\mathbf F_p$ for the three coordinates of its level-$d$ digit in a basis of the axis and plane, and let $\lambda_i=c_i(g)\lambda$. We claim that each $\lambda_i$ acts as zero. Take any $u\in P_h$ of digit $A\in\mathfrak{sl}_2(\mathbf F_p)$, and let $q=p^a$. Conjugating the first variable by $u^q$ preserves zero action, since it replaces $\lambda(z)$ by $u^q\lambda(u^{-q}z)$. The new integral minus the old one is
$$
                        \int ([u^q,g]-1)gzh\,d\lambda(g,h)=0 ,             \tag{2}
$$
where the group commutator has leading digit $[A,\sum_i c_i(g)e_i]$ at level $d+h+a$ with $e_i$ the chosen basis.

Put $L=p^{d+h+a-1}$. Choose the basis given by the leading digits of the three chosen group generators with differences $T,T_2,T_3$ of weights $1,w,w$. In the filtration on $\mathcal R$ the commutator minus one agrees, modulo degree at least $2L$, with
$$
                \sum_i c_i(g)\sum_{b=1}^3
                       [A,e_i]_b\, T_b^{L/w_b},
           \qquad T_1=T,\quad (w_1,w_2,w_3)=(1,w,w).
$$
Indeed the digits at the displayed level use the ordered powers of these generators, with every quadratic product of differences of degree at least $2L$ and every higher digit of degree at least $pL$. This also covers a zero leading digit. Accordingly (2) gives
$$
                 \sum_{b=1}^3 T_b^{L/w_b}
                         \sum_i[A,e_i]_b\,\lambda_i(z)=0
                                       \pmod{\text{degree }\ge2L}.         \tag{3}
$$
The inner sums are independent of $a$. If any is nonzero, take the minimum of their degrees and extract the symbols at that degree, writing zero for higher terms. For $a$ sufficiently large, multiplication by the three displayed pure powers gives disjoint monomial supports and the resulting degree is below $2L$. This contradicts (3).

Thus $\sum_i e_i\lambda_i(z)$ commutes with all $A$ in the sense of the Lie bracket with scalar coefficients extended to the vector space $\mathcal R$. Since the Lie center is zero, all $\lambda_i(z)$ vanish. As this holds for every $z$, one can iterate, so multiplication of the measure by any polynomial in the digit coordinates preserves zero action. Indicators of all next digits are such polynomials. Translating back proves the induction.

Finally evaluate each restricted measure at $z=1$ and reduce the result modulo $U\cap P_d$. The first coordinate is now a fixed group element in that quotient. Cancelling it forces every coefficient in the second coordinate to vanish in the same quotient. Passing through all $d$ proves $\lambda=0$, giving faithfulness.

## 2. One operator annihilates the whole local space

The action extends to the valuation completion of $D$. In fact the ordered expansion in generator differences on the two factors acts by convergent sums of left and right multiplications, and an operator of weight at least $l$ increases the degree by at least $l$. This proves continuity and multiplicativity by finite approximation. The associated graded of $\mathcal H$ is a polynomial ring in six generators by the two ordered expansions and the commutator estimates for $U$. In particular $\mathcal H$ is a domain and is left noetherian by lifting generators of graded ideals using completeness. Any two nonzero elements have a common nonzero left multiple. For example disjoint nonzero principal left ideals $\mathcal H a,\mathcal H b$ would give an infinite direct sum of the left ideals $\mathcal H a b^i$, by successively multiplying on the right by $b$, contrary to noetherianity.

Left and right multiplication by a fixed nonzero fraction each satisfy an integral relation after clearing denominators on the output. More precisely to kill $a K b$ with $a,b\ne0$, use
$$
                     (a T a^{-1})z-z(b^{-1}Tb)=0.
$$
Write the two parenthesized elements as $c^{-1}d_1$ and $e f^{-1}$ with nonzero integral factors. The operator
$$
                              z\longmapsto d_1 z f-c z e
$$
belongs to $\mathcal H$ and is nonzero, since $\nu(d_1)=\nu(c)+1$, so the two first factors are linearly independent over $k_0$. Here finite tensors embed in the completion, as independence of any finite independent list is retained on some finite quotient by finite-dimensionality. Take a common nonzero left multiple of the finite list of operators. This gives a nonzero $\lambda\in\mathcal H$ annihilating the closed space in (1).

## 3. Skew perturbations survive every nonzero operator

Clearing common left denominators on $x,y$ multiplies the expression in (1) by invertible fixed elements on the two sides, changing the listed coefficients and $\omega$. Thus assume $x,y$ integral and use the operator of §2 for that changed list. We prove that $\lambda(x Z y^*)$ has infinite image. If finite, continuity implies it vanishes on an open subgroup of the skew matrices.

Choose a nonzero coordinate of $x$ and one of $y$, including their $N$ indices. Take a matrix unit from the first matrix position to the second, with entry $f v$ for $f\in\mathbf F_p[[U]]$ and $v\in N$ carrying the first coset to the second by right multiplication. Subtract its adjoint. In $N$ coordinates the asserted vanishing for $f$ of sufficiently high degree gives
$$
                  \sum_{\gamma\in N}
               \left(A_\gamma(\gamma f)+B_\gamma(\gamma f^*)\right)=0 ,    \tag{4}
$$
where $\gamma f$ denotes conjugation and $A_\gamma,B_\gamma\in\mathcal H$ are fixed. Indeed the forward entry acts from each coset to exactly one coset with transformed coefficient, and the adjoint gives the reverse entry. One forward operator $A_\gamma$ is nonzero: at the chosen pair it is $\lambda$ times a simple tensor of two nonzero coordinate factors, so this follows from the domain property.

Fix $f_0\in\mathbf F_p[[U]]$ on which one such $A_\gamma(\gamma f_0)$ is nonzero by §1 and scalar extension. Among all $A_\gamma(\gamma f_0),B_\gamma(\gamma f_0^*)$ take the minimum degree $l$, and let $a_\gamma,b_\gamma$ be their respective degree-$l$ symbols (zero for terms of larger degree). For a monomial $P$ of positive weighted degree $j$ choose the ordered lift $z_q$ of $P^q$ with $q=p^a$. In (4) use $f=z_q f_0$. At degree $jq+l$ this gives for all large $a$
$$
               \sum_{\gamma\in N}(\gamma P)^q
                           (a_\gamma+(-1)^j b_\gamma)=0 .                 \tag{5}
$$
To check the precision, for each generator difference raised to $q$ its additive commutator with any integral element has degree exceeding its own degree by a quantity tending to infinity. This follows on the group generators from the congruence commutator at the shifted level, and then by products and series. The same bound holds after conjugation by $N$ and for the involution. Hence each transported $z_q$ can be moved past the fixed multipliers of any operator in (4) to this precision, first for finite expansions and then by continuity. The involution gives the sign $(-1)^j$ since $q,w$ are odd. This proves (5).

For a fixed sufficiently large $j$ the evaluations $P\mapsto\gamma P$ on degree-$j$ monomials are linearly independent over the fraction field of the symbols. Indeed writing $X,Y_1,Y_2$ for the variables one uses the two ratios $Y_i/X^w$. They have distinct ordered pairs of transforms since $N$ acts by a sign on the axis and its adjoint action has no nonidentity scalar. Polynomials of degree at most $|N|-1$ interpolate on these pairs, and multiplying by $X^j$ realizes the tests as homogeneous polynomials for $j\ge w(|N|-1)$. The nonzero minor remains nonzero on raising to $q$. Thus (5) forces $a_\gamma+(-1)^j b_\gamma=0$ for all $\gamma$. Using both parities contradicts the choice of $l$.

The image is therefore an infinite compact group, and each of its values has probability zero under additive Haar. Since (1) implies one specified value for this operator, the result follows.

## 4. Any fixed pair of regular rows

In the good lower-limit theorem retain its notation $G,c,Y,Q_m,D_m,\Theta_t,C$ and its choice of a reference receiver $u$ on a finite-$e$ class. Fix *any* two nonzero rows $x,y$ in $\mathcal R^k$. No annihilation of columns in the local matrix is required. In fact we may dispense with the weight-space diagonalization in §4 there. In any fixed basis of the local free module the correction in (3) there is a sum of finitely many terms
$$
                                  A_i q_{i,m} B_i^* ,
                     \qquad q_{i,m}\in k_0[T]/T^s
$$
with fixed integral columns, just by expanding every entry.

By (1) and translation invariance by $C Z C^*$, for a relative density-one set of fixed $t$ in the indicated class we have
$$
             x(G+c\Theta_t c^*)y^*
                       \notin\overline{\sum_i(xA_i)K(yB_i)^*}.
$$
Here $x c C,y c C$ are nonzero, and the closed exceptional set is null by averaging the translations and applying weak convergence as in §5 of the good lower-limit theorem. The remaining argument there applies verbatim to these fixed rows: after a common nonzero splitting multiplier $b$, the pairing between their two regular spans with row factors $D_m b$ has rank at least
$$
                               (1-4/p-o(1))a_m
$$
at every sufficiently high $m$. For any prescribed finite family of pairs the same density-one set works by intersection. This is a statement about the indicated individual pairing ranks. It gives no automatic additivity of these lower bounds for the joint matrix.
