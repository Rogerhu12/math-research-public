# Higher norms and exact logarithms of the original Robert functions on translated division fibres

Let $E:y^2=x^3+225$, and use the normalized function $\theta={}_\lambda\theta_E$ for the fixed split smoothing ideal of prime norm $s$. In [the two fixed Mordell–Weil fibres](2026-12-09-the-complete-robert-products-on-two-fixed-mordell-weil-division-fibres-and-their-augmentation-quotients.md) choose the points $Q_i$, the field $M$, the old orbit $\mathcal A$ of $648$ points of order $90$ and its detecting place $w$. For each sufficiently large $p\equiv-1\pmod{360}$ and every $n\ge1$ write $m=p^{2n}$, $S=\mathbf Z/m$, $L_0=M(E[m])$ and $I=\ker(S[E[m]]\to S)$. On each fibre the $648m^2$ evaluations have a diagonal valuation matrix. The diagonal entry $(s-1)e_i$ is invertible in $S$, and the complete array consists of units outside a fixed finite set of places of $M$. These facts give explicit values of the higher norm and of its first two augmentation components.

## The norm over the translation group

Fix one old mark $A'$, one of the two points $Q_i$, and $X_0\in[m]^{-1}Q_i$. Write $u=\theta(A'+X_0)$ in additive notation for $L_i^\times/L_i^{\times m}$, where $L_i=L_0([m]^{-1}Q_i)$. For $d=1,2$ use the rank-one higher norm, as in [Sano, Definition 2.13](https://doi.org/10.1112/S0010437X14007416),
$$
 \mathcal N_H^{(d)}(v)
     =\sum_{h\in H} hv\otimes[h^{-1}]
     \quad\text{in }(L_i^\times/L_i^{\times m})
               \otimes_S S[H]/I^{d+1},\qquad H=E[m].
$$
If $P\in I^d$, changing variables $h\mapsto hh_0$ in the sum for $[h_0]v$ gives the following equality, with the indicated sign convention
$$
 \mathcal N_H^{(d)}(P u)
   = \mathcal N_H^{(d)}(u)(1\otimes P)
   = N_H(u)\otimes(P\bmod I^{d+1}).
                                                                    \tag{5}
$$
The last expression is taken in the ambient tensor product via the natural map from the associated graded. Here the first factor has the explicit representative in the base field
$$
 N_{L_i/L_0}\theta(A'+X_0)
     =\prod_{[m]X=Q_i}\theta(A'+X)
     =\theta([m]A'+Q_i)=\theta(A'+Q_i).                            \tag{6}
$$
This is the exact isogeny norm distribution of the normalized Kato function for $(m,s)=1$. The translation $X\mapsto A'+X$ identifies the two full sets of preimages, and $[m]A'=A'$ by the chosen study ray. Thus the concrete preimage of (1) in
$(L_0^\times/L_0^{\times m})\otimes_S I^d/I^{d+1}$ is
$\theta(A'+Q_i)\otimes \bar P$. Its image is nonzero for every nonzero $\bar P$: a conjugate of $w$ has normalized valuation $(s-1)e_i$ on this first factor, prime to $m$, and splits in $L_i/L_0$. The map $I^d/I^{d+1}\to S[H]/I^{d+1}$ is split as a map of $S$-modules for $d\le2$ since in a basis of $E[m]$, the relations $(1+Y)^m-1$ have zero coefficients in degrees one and two over $S$. The same valuation, divided by $(s-1)e_i$ in $S$, recovers $\bar P$. Distinct old marks may be separated by conjugating $w$. Equations (1) and (2) therefore respect the complete old transfer. They distinguish the corresponding classes in $E[m]$ and $\operatorname{Sym}^2_SE[m]$ over the torsion base $L_0$, even though the ordinary norm of $P u$ is trivial.

## Logarithms and the two types of section

There is also an exact statement about logarithms at the study prime. For either of the fixed fibres and all sufficiently large $p$, the fixed support bound makes every evaluation $\theta(A'+X)$ a $p$-unit. In any fixed embedding in $\mathbf C_p$, their $p$-adic logarithms are linearly independent over $\mathbf Q$. A rational linear relation, after clearing its denominators, would give an algebraic unit at $p$ with zero logarithm, hence a root of unity. The integral valuation matrix forces all exponents to vanish. [Brumer's $p$-adic logarithm theorem](https://doi.org/10.1112/S0025579300003703) then gives linear independence over $\overline{\mathbf Q}$. This assertion concerns exact logarithms. It gives no uniform upper bound for the valuation of such a linear form as the division level and its coefficients vary.

The rational logarithm sheaf gives a precise comparison of the fibres used here. Huber–Kings define its first stage by the universal Kummer extension. At a section $Q$ its realization has class $\kappa(Q)$, and at $O$ it has the distinguished splitting. Their isogeny splitting principle gives a canonical rational identification at a torsion section in the kernel of an isogeny. These are [Corollary 3.2.2, Definition 4.2.1, Remark 4.2.4 and Definition 4.3.1](https://www.ams.org/jag/2018-27-03/S1056-3911-2018-00717-9/S1056-3911-2018-00717-9.pdf). In the elliptic-unit calculation, [Kings, Definition 3.5.9 and Proposition 4.2.4](https://arxiv.org/pdf/math/0003113) use torsion arguments and this splitting to produce the Eisenstein moments. The extension $0\to E[m]\to F_i/I^2 F_i\to S\to0$ of the evaluation module in the linked proof has class $\kappa_m(Q_i)$. This shows directly why an augmentation-preserving splitting at $Q_i$ over $M$ would force the genuine Kummer class $\kappa_m(Q_i)$ to vanish. A section of order divisible by $p$ can also require division by $p$ in the rational isogeny comparison. For example, the fibre of $[m]$ above a primitive $m$-torsion label acquires a point over the $m^2$-torsion field. This issue is separate from using $E[m]=[m]^{-1}O$ as the labels of the native array.

In particular (1) gives $\theta(A'+Q_i)$ in its first factor. It does not give $\theta(A'+T)$ for a primitive $T\in E[m]$. At the detecting place these latter values are units: $A'$ has prime-to-$m$ order $90$, its reduction is primitive, and the smoothing kernel has order $s$ coprime to $90m\ell$. The nonzero valuation used to split (1) therefore belongs to the translated section. A comparison with the original derived Robert class requires an additional identity retaining its actual primitive torsion arguments.
