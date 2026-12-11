# The totally real cubic neighbour and an excess-order alternative for positive rational cubes

**Proved.** Assume the original $p>3000$ is exceptional for a non-CM elliptic curve $E/\mathbf Q$, that $J=j(E)>1728$ is a rational cube, and that the true two-division field $L_2$ has group $S_3$. The $p$-rotation field $K$ is imaginary, while $D=L_2^{A_3}$ is real. Put $M=\mathbf Q(\sqrt{-3})$ and $\rho_2={\rm Std}(E[2])$. For each $e=0,1$ there exist a non-CM newform $f$ of weight two and exact level $9p^2$ and an actual rotation $\nu$ of order not dividing 12. Put
$$
 \alpha=({\rm Ind}_{K}^{\mathbf Q}\nu)\otimes\chi_M^e,\quad
 L_0(s)=L(f\otimes\alpha,s),\qquad
 L_1(s)=L(f\otimes\alpha\otimes\rho_2,s).
$$
The representations $\alpha$ and $\alpha\otimes\rho_2$ are irreducible of dimensions two and four. Their respective global root numbers after tensoring with $f$ are $-\chi_{K,3}(-1)$ and $+1$. At least one of the following conclusions holds:
$$
 \operatorname{ord}_{s=1}L_1(s)\ge2
 \qquad\text{or}\qquad
 \operatorname{ord}_{s=1}L_0(s)\ge
 \begin{cases}2,&3\text{ ramifies in }K,\\
               3,&3\text{ is unramified in }K.
 \end{cases}
$$
In particular when $3$ ramifies in $K$ at least one irreducible positive-sign angle has a central zero. In the unramified case the alternative is an excess zero on the negative-sign dihedral factor.

## Arithmetic input

Use the transported two-isogeny neighbours of the original curve, separately project the two cubic reflection signs, and apply the unipotent, split-scaling, rotation and $T_5$ filters of [the three-neighbor theorem](R2119-positive-sign-irreducible-rankin-zeros-from-the-three-actual-two-isogeny-neighbours-of-a-cube.md). Every argument there through non-torsion, the exact non-CM finite types, irreducibility and the calculation of the local signs applies in the present real-$D$ case. In those arguments $K\ne D$ is the condition preventing an $S_3$-quotient with the same rotation field. In particular one has
$$
 {\rm Hom}_{G_{\mathbf Q}}\!\left(\alpha\otimes\rho_2,
 A_f(\overline{\mathbf Q})\otimes\mathbf C\right)\ne0
$$
at an appropriate coefficient embedding. The last CM rank-zero argument in the imaginary-$D$ paper is replaced below.

For $L_0$, at all finite places other than 3 the unramified or regular principal pair of $f$ gives $\det(\alpha_q)(-1)=\chi_{K,q}(-1)$. At 3 the rotation filter kills the rotation subgroup in inertia. If $K$ splits there, the two components of $\alpha_3$ are a dual pair. Otherwise they are two quadratic characters, and the order-four depth-zero $\pi_{f,3}$ has every local quadratic self-twist. Thus the local sign is $+1$ at 3, as it also is at infinity. The global quadratic product formula gives $w(L_0)=-\chi_{K,3}(-1)$. At 3 this quadratic character takes $-1$ to $-1$ exactly when ramified. For $L_1$ the determinant is trivial. Away from 3 this gives local signs one. The same paired-character or quadratic-self-twist calculation at 3 gives one there as well after inserting the self-dual $\rho_2$.

The degree-four twist $L_1$ is holomorphic near the center. For example write $\rho_2={\rm Ind}_D\eta$ with $\eta$ a finite-order cubic character. Over $D$ this expresses $L_1$ as a Rankin product of the weight-two base change of $f$, twisted by $\eta$, and the weight-one dihedral theta series from $KD/D$ of the restriction of $\alpha$'s inducing character. A pole of the cuspidal Rankin product is excluded by the distinct infinity types. The dihedral theta series is cuspidal since restricting $\nu$ to $KD$ lowers its order by at most two and its restriction has order greater than two.

## Compare rank zero and rank one in the real cubic subfield

Let $H$ be the subfield of $L_2$ fixed by a transposition. All three roots of the two-division cubic are real because $J>1728$, so $H$ and its normal closure are totally real. There is a cuspidal parallel-weight-two base change $f_H$ whose Galois representation is the restriction of that of $f$. One can construct it by cyclic base change up the tower $\mathbf Q\subset D\subset L_2$ and cyclic descent through $L_2/H$. The non-CM representation remains irreducible on the splitting field. A descent has the holomorphic weight-two infinity type, and its Galois representation differs from the desired restriction at most by the quadratic character of $L_2/H$, by Schur's lemma. Choose the corresponding twist of the descent. Its central character is trivial and it remains non-CM. Equivalently one may use solvable base change for the restricted compatible system. The corresponding simple factors of $A_f/H$ realize this Hilbert representation up to isogeny and multiplicity by Eichler--Shimura and Faltings.

Write $\lambda=\nu\cdot\chi_M^e|_{G_K}$ and $\lambda_H=\lambda|_{G_{HK}}$. The first character is anticyclotomic over $\mathbf Q$; for the quadratic twist this uses that its norm on a rational idele is a square. Norm pullback makes the second anticyclotomic over the totally real $H$. Mackey restriction gives $\alpha|_{G_H}={\rm Ind}_{HK}^{H}\lambda_H$. Artin formalism and ${\rm Ind}_{H}^{\mathbf Q}1=1\oplus\rho_2$ give
$$
 L((f_H)_{HK},\lambda_H,s)=L_0(s)L_1(s).
$$
There is a parallel direct-sum identity for the Mordell--Weil multiplicity. Indeed put $V=A_f(\overline{\mathbf Q})\otimes_{L_f,\iota}\mathbf C$, with $L_f$ the coefficient field and $\iota$ the chosen embedding. Frobenius reciprocity identifies
$$
 {\rm Hom}_{G_H}(\alpha|_{G_H},V)
 =
 {\rm Hom}_{G_{\mathbf Q}}(\alpha,V)\ \oplus\
 {\rm Hom}_{G_{\mathbf Q}}(\alpha\otimes\rho_2,V).
$$
Both sides may be calculated in a common finite field of definition. The left dimension is the $\lambda_H$-multiplicity over $HK$; the first right-hand dimension is the $\lambda$-multiplicity over $K$. The second summand is nonzero by the actual neighbour construction. Thus the multiplicity strictly increases.

For clarity, the rank comparison needed here is known at analytic orders zero and one. For a totally real base, a CM quadratic extension, a finite-order anticyclotomic character, and a non-CM modular abelian factor of parallel weight two and trivial central character, analytic order zero gives zero Mordell--Weil character multiplicity by Nekovář's rank-zero theorem. At analytic order one, the local toric test vector criterion and the Yuan--Zhang--Zhang Gross--Zagier formula give a non-torsion character component of a CM point on a suitable Shimura curve. Nekovář's CM-point Euler system theorem then gives multiplicity one over the endomorphism coefficient field. His CM-exclusion assumption holds because $f$ and its finite base changes here are non-CM. At the two bases used here (degrees one and three over $\mathbf Q$) the Hilbert modular motives concerned are realized by modular abelian factors. These statements apply at the chosen embedding with the character or its inverse, which have equal multiplicities and Rankin functions.

If $L_1(1)\ne0$ and $L_0$ has analytic order zero or one, the factorization gives identical analytic orders at those two bases. The rank comparison contradicts the strict multiplicity increase. Hence $L_1(1)=0$ or $L_0$ has order at least two. Applying the two functional-equation signs finishes the proof. The dichotomy uses the CM rank theorems only for $\lambda$ and $\lambda_H$; the cubic character over the real quadratic field $D$ enters the analytic factorization alone.

References: X. Yuan, S.-W. Zhang and W. Zhang, *The Gross--Zagier formula on Shimura curves*, Annals of Mathematics Studies 184, Princeton, 2013, Theorem 1.2. J. Nekovář, *The Euler system method for CM points on Shimura curves*, LMS Lecture Note Series 320 (2007), 471–547, Theorem 3.2; author version at https://webusers.imj-prg.fr/~jan.nekovar/pu/euler.pdf. J. Nekovář, *Level raising and anticyclotomic Selmer groups for Hilbert modular forms of weight two*, Canadian J. Math. 64 (2012), Theorem A′. J. Arthur and L. Clozel, *Simple algebras, base change, and the advanced theory of the trace formula*, Annals of Mathematics Studies 120, Princeton, 1989.
