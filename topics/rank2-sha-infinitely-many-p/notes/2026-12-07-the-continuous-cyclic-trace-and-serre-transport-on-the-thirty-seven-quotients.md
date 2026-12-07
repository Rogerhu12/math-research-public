# The continuous cyclic trace and the actual Serre transport on the 37-isogeny quotients

Retain the full $j=1,3$ scalar germ $U=\sum_Te_T\log y(T+Z)$ from the [relative single-coordinate identity](2026-12-07-the-native-relative-logarithm-is-the-single-weierstrass-coordinate-y.md). There is a decomposition *of this entire germ* into the fixed cyclic $37$-quotients, each with just the six original prime-to-$37$ marks. On $p\equiv5\bmod222$ every nonzero point of a given cyclic kernel is in one actual local unramified Galois orbit. The Serre direction on each quotient is specified below; the differential frame matters in this decomposition.

## The full logarithm at arbitrary $p$-power depth

Write $T=S+M$, where $S=D+sR$ runs over the six primitive $2\delta$ points and $M$ has both split $37$ components nonzero. The cyclic lines $J=\langle M\rangle\subset E[37]$ make up the $36$ lines other than the two CM eigenlines. On any one such line the actual weight is constant as $M$ runs over its $36$ nonzero points, for fixed $S$. Indeed the diagonal copy of $\mathbf F_{37}^\times$ acts transitively there, and the two split characters of the sextic twisting field are mutually inverse by complex conjugation. Write the weight as $\epsilon(S)\chi_j(J)$ after fixing the factorization of the level and one base line. Here $\chi_j$ is a nontrivial character of the slope group $(\mathbf F_{37}^\times)^2/\mathbf F_{37}^\times$. In particular both $\sum_J\chi_j(J)$ and $\sum_S\epsilon(S)$ vanish.

Let $\pi_J:E\to E_J$ be the Vélu quotient normalized by $\pi_J^*\eta_J=\eta$. Choose the short model $Y^2=X^3+A X+B$ with that differential. The norm of the original $y$ along $\pi_J$ equals $k_J Y$ for a nonzero base constant: its divisor consists of the three nonzero $2$-torsion points minus $3(O)$ and the odd-degree isogeny maps these points bijectively to the corresponding points of $E_J$. Thus the moving relative scalar germ has the exact expression
$$
    U(Z)=\sum_J\chi_j(J)U_J(\pi_J Z),\qquad
    U_J(Z')=\sum_S\epsilon(S)\log Y(Z'+\pi_J S).                     \tag{1}
$$
In fact the complete sum over all $M\in J$ is $\log Y(\pi_J(S+Z))+\log k_J$. Subtract the $M=O$ term. Its sum over $J$ vanishes, and the constant disappears separately under the $S$ sum. Both the old points and the kernels are lifted by étaleness, so this holds on the full characteristic-zero marked family. One may specialize to every good $p$-power point on the central fibre; the old and new marked translates remain regular there. Native resolvents or Taylor functionals applied to (1) are applied to its weighted sum.

For $p\equiv5\bmod222$, $p\ne5$, the original curve is supersingular and its squared arithmetic Frobenius on the prime-to-$p$ division field is $[-p]$. This acts as $[-5]$ on the $d=222$ marks. The residue of $-5$ has order $36$ modulo $37$: its powers of indices $18$ and $12$ are $-1$ and $10$ modulo $37$, respectively, and its 36th power is $1$. It fixes $S$ and permutes $J\setminus\{O\}$ transitively. The sums leading to (1) are therefore true local cyclic traces over $K_p$, with $K=\mathbf Q(\sqrt{-3})$. The field of the prime-to-$p$ marks is unramified locally, and all the normalized cyclic quotients in (1) are defined over $K_p$. The local $p$-division fields are totally ramified over $K_p$ by the height-one $\mathcal O_{K_p}$ Lubin–Tate description. Thus the same unramified cyclic permutation can be realized **fixing every $p^n$-division point**. This action transports all coefficients and arguments simultaneously. The statement (1) itself uses only the finite subgroup trace and also holds without the special inert progression.

## Transport of the moving derivation

Put $N=37$, $c_J=\sum_{0\ne M\in J}x(M)$. Denote the invariant horizontal and vertical fields on the source vector extension by $D,V$ and the relative Serre field by $\mathscr S$; primes indicate the corresponding fields on the target. Let $\mathscr E'$ be the Euler field of weights $2,3,1,4,6$ on $X,Y,u',A,B$. On the marked Hecke correspondence the complete transport is
$$
   \pi_*D=D'-c_JV',\qquad \pi_*V=NV',\qquad
   \pi_*\mathscr S=\frac{\mathscr S'-c_J\mathscr E'}{N},\qquad
   \mathscr S c_J=\frac{N^2a-A-3c_J^2}{3N}.                        \tag{2}
$$
Here $\pi_*$ denotes the lift of the normalized isogeny and derivations, including their base directions. In particular $D$ on a scalar pullback is exactly the target $D'$.

For details, write $x_M=x(P+M)$ and similarly for the second-kind coordinate of $(P,u)+(M,a_M)$. The Vélu formulas are $X=\sum_M x_M-c_J$, $Y=\sum_M y_M$. The vector-coordinate map is $u'=\sum_M u_M$. To check this last description, its $D$ derivative is $-X-c_J$ and its $V$ derivative is $N$. Its discrepancy with additivity and the target chord cocycle has zero $D$ and $V$ derivatives in each of the two fibre variables: these two derivative formulas and the translation invariance of $D',V'$ give this directly. Hence the discrepancy is constant. Near the zero section, in invariant logarithm $z$ and regular vertical coordinate $w=u-\zeta(z)$, the sum has expansion $z^{-1}+Nw+O(z)$ since $\sum_{M\ne O}a_M=0$. The target zero section and the additive identity therefore fix the constant to zero. This gives the first two equalities in (2) and the regular group lift.

The base fields $\mathscr S',\mathscr E'$ span the tangent directions: their coefficient determinant on $A,B$ is nonzero on the smooth locus by the discriminant formula. Hence the transported group-compatible $\mathscr S$ has form $b_1\mathscr S'+b_2\mathscr E'$ with base functions $b_i$. For uniqueness, a fibrewise group-compatible vector field over zero base direction gives an additive map from the universal vector extension to its additive Lie algebra, by trivializing its tangent with invariant fields. There is no nonzero such map. Indeed its restriction to the vertical additive subgroup is a scalar in each component. A nonzero scalar gives a retraction and would split the universal additive extension, while a zero restriction makes the map factor through the proper elliptic curve. Thus both components vanish. This argument takes place in characteristic zero; the marked normalized isogeny gives a finite étale change of the generic modular base, so the base directions determine the transport there and the identities extend to all smooth fibres under consideration.

Now $[\mathscr S,V]=-D$, $[\mathscr S',V']=-D'$ and $[\mathscr E',V']=-V'$ give $b_1=1/N$, $b_2=-c_J/N$. Using $[\mathscr S,D]=-aV/3$, its target counterpart, $[\mathscr E',D']=D'$ and (2)'s first two equalities gives the claimed formula for $\mathscr S c_J$.

## A formula requiring only the six marks on each quotient

Set $F_{m,J}=(D')^mU_J(O)$ for $m\ge1$. Each is algebraic and has weight $m$: the constant Euler derivative $3$ of each $\log Y$ vanishes after the $\epsilon$ sum, and $[\mathscr E',D']=D'$. The Euler direction preserves the marked zero section. Taking one and two Serre derivatives of these numerical modular functions along the **source** gives, on $a=0,b=1$,
$$
 \begin{aligned}
 N\,\mathscr S F_{m,J}
   &=\mathscr S'F_{m,J}-m c_J F_{m,J},\\
 N^2\,\mathscr S^2 F_{m,J}
   &=(\mathscr S')^2F_{m,J}-2(m+1)c_J\mathscr S'F_{m,J}
                   +\big(m(m+1)c_J^2+m A/3\big)F_{m,J}.
 \end{aligned}                                                       \tag{3}
$$
The second follows by differentiating the first, using weight $m+2$ for $\mathscr S'F_{m,J}$ and the last formula in (2). In the three terms of (4) of the single-coordinate note, use (3) for $m=3p-2$, its first line for $m=2p-1$, and the unmodified $F_{p,J}$ for the last term. Sum over the original $\chi_j(J)$ with the original factors $1,-4\kappa,2\kappa^2$ and divisor $24p^2$. The Hasse lift here remains the source lift $H=[X^{p-1}](X^3+aX+b)^{(p-1)/2}$ with central $H=0$, $\mathscr S H=\kappa$, $\mathscr S^2 H=0$. No integer lift of the Hasse invariant of the CM quotient is silently substituted for it.

Equation (1) supplies an actual lower-level expression for each of the two original complete marked germs. It does not make an individual cyclic quotient a separate consequence of an infinite usual primary group, and does not determine the nonvanishing of the full weighted sum.
