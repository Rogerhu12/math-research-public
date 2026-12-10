# The order of the finite companion group at the first nontorsion point of the original signed ideal

Let $C=E_{225}$ and $R=E_{5625}$, and let $p\equiv-1\bmod360$ be sufficiently large. All local valuations send $p$ to one. Write $K=\mathbf Q(\sqrt{-3})$, $\mathcal O=\mathcal O_{K_p}$. Use the notation $\eta_W=\psi_W\theta_W$ of [the conjugate-residual companion theorem](2026-12-10-the-two-signs-and-local-lines-of-the-conjugate-residual-weight-two-companion.md), for $W=C,R$. Let $B_W$ be its marked finite Bloch--Kato group over $\mathbf Q$, with coefficient ring $\mathbf Z_p$. Define on $G_K$
$$
 \rho=\frac{\psi_W^c/\psi_W}{\theta_W}
       =\left\langle\frac{\psi_W^c}{\psi_W}\right\rangle .
$$
This is independent of $W$: the two original characters differ by a fixed finite cubic twist, and Teichmüller lifting removes the twist from this formula. The character is anticyclotomic, unramified outside $p$ and trivial on torsion. Under class field theory it factors through $\Gamma=\operatorname{Gal}(K_\infty/K)$, the principal anticyclotomic $\mathbf Z_p$-extension. On principal local units it is the quotient of the two conjugate tautological Lubin--Tate characters. The local group on principal units is $1+p\mathcal O$, modulo rational principal units. Its conjugate quotient maps onto the principal norm-one units since $p$ is odd, and the global units are finite. Therefore
$$
                   v_p(\rho(\gamma)-1)=1
$$
for any topological generator $\gamma$ of $\Gamma$.

Let $\mathscr L_C$ be Rubin's series in the cohomological convention of Burungale--Kobayashi--Ota (BKO), Definition 3.13. Put $y_*=\rho(\gamma)-1$. If the Artin convention of the chosen Hamilton coordinate is reversed, evaluate that coordinate at $(1+y_*)^{-1}-1$ throughout. With the same choice of orientation on both sides one has
$$
  v_p(\#B_C)=v_p(\mathscr L_C(\rho))
        =2v_p(F_0(y_*))
        =2+2v_p(\Delta(y_*)),\qquad B_R=0.                          \tag{1}
$$
Here $F_0$ is the *original* untwisted angular quotient, whose principal ideal is $(Y\Delta(Y))$, and $\mathscr L_C(\rho)$ means evaluation of the signed power series. The terms in (1) are finite. In particular this is a value on the original series at an explicitly specified nontorsion point of valuation one. It gives the full order of a finite group, extending the residual equality in the companion theorem.

## Integral determinant at the exchanged character

Let $T_W=\mathcal O(\psi_W)$ and use the BKO cohomology line with coefficients $T_W^\vee(1)=\mathcal O(\psi_W^c)$. The usual group-ring action on the inverse system with corestriction identifies its universal coefficients with the inverse regular action. Thus its base change $\gamma\mapsto\rho(\gamma)$ has Galois coefficient
$$
          T'_W=T_W^\vee(1)\otimes\rho^{-1}=\mathcal O(\eta_W).
                                                                    \tag{2}
$$
For finite characters this convention is the one for which the sum with coefficients $\chi(\sigma)$ projects to the $\chi^{-1}$-eigenspace. Complex conjugation in BKO (3.1) instead exchanges the Tate lines and inverts the group-ring variable. Formula (2) specifies the convention even without naming the generator by a residue coordinate.

Consider the two-variable CM ray elliptic unit with its actual old conductor and the smoothing ideal $(11)$. The inverse system has coefficients $\mathcal O(1)$ before the Tate twist. The finite projector and twist to (2) have character $\eta_W/\chi_{\rm cyc}=\theta_W/\psi_W^c$, whose residue is $1/\overline{\psi_W}$, exactly the residual projector of the original $T_W^\vee(1)$. Thus the arithmetic evaluation takes place in the *same* two-variable character component as the original Rubin series. It twists the same norm-compatible Robert units. This follows directly by multiplying the character on each term of restriction and corestriction and passing to the inverse limit; it is the twisting of elliptic units in Johnson-Leung--Kings (JLK), Lemma 6.1. The finite part of the full ray group has prime-to-$p$ order: its old factor is fixed and its extra local factor divides $p^2-1$. No division by a wild group order occurs. The character on old inertia has the conductor of $\psi_W$ also after specialization. At $(11)$ the anticyclotomic character is trivial, $\psi_W((11))=-11$, and the smoothing factor of the normalized elliptic unit is $121-(-11)=132$, a unit. With inverse group-ring conventions the same test is its inverse-Frobenius version and remains a unit. Fixed changes of the old Betti generator, differential or choice of compatible division generator are units for all the primes retained. In particular the elliptic unit here generates the JLK smoothing ideal locally at the maximal ideal of this character component. Choosing a primitive Betti label in BKO Proposition 3.1 gives this same normalized Robert element: Kato Proposition 15.9 constructs it from the primitive $\mathfrak f_Wp^m$-division labels by twisting the Robert units and removing the smoothing factor. The fixed old degree and the index of a fixed choice of Betti lattice exclude at most finitely many $p$. [Kato, §15.4--15.9](https://www.numdam.org/article/AST_2004__295__117_0.pdf#page=137). [BKO, equations (3.1)--(3.5), Definition 3.13](https://catalog.lib.kyushu-u.ac.jp/opac_download_md/7330258/7330258.pdf#page=15).

Denote the resulting actual class in $H^1(G_{K,S},T'_W)$ by $z'_W$, with $S$ the old bad places, $p$, and infinity. The following is an **integral** descent of JLK Theorem 5.2(3) and its determinant statement. At the original maximal ideal the smoothing ideal is generated by a unit. In its regular local Iwasawa ring the determinant map induced by the class has divisor zero at every height-one prime, including the prime over $p$. Therefore its determinant is a unit, and derived base change to the evaluation (2) identifies the two integral determinant lattices. Work with the perfect cone of the map from the rank-one free module placed in degree one. This step does not specialize a quotient of cohomology groups as though flat. The finite-part characteristic of the coefficient in that theorem can equivalently be separated first and then its two principal variables twisted by the original CM character. At the old ramified places nontrivial residual inertia has invertible difference from one, so their local terms are acyclic. These are precisely the characterwise hypotheses; no equivariant $\mu$-invariant assertion at an inert prime is used. [JLK, Theorem 5.2 and Corollary 5.3, pp. 24--25](https://arxiv.org/pdf/0804.2828#page=24).

The two characters $\eta_W,\eta_W^c$ have finite Bloch--Kato groups, by (2) of the companion theorem, Shapiro and conjugation. Their compact finite Selmer groups vanish. The global invariants and the local residual invariants at all finite places of $S$ for the two Tate-dual lines vanish (at $p$ this is the nontrivial fundamental tame character). Consequently global $H^1(T'_W)$ is torsion-free; Poitou--Tate and the Euler characteristic give rank one and finite $H^2(T'_W)$. Over $K_p$ the finite local submodule $H_f^1(T'_W)$ is saturated of rank one, and
$$
 Q_W=H^1(K_p,T'_W)/H_f^1(K_p,T'_W)
$$
is free of rank one over $\mathcal O$. These local ranks also follow by killing the finite tame twist, projecting the elliptic Kummer space and using its two labeled Hodge weights. The rational global $H^1$ maps injectively to $Q_W[1/p]$ since its finite kernel is zero. The class $z'_W$ is nonzero: equivalently one can use the finite-character explicit reciprocity law for the conjugate CM Tate line at $\theta_W$ and $L(\eta_W,1)\ne0$. For the first argument the two constructions yield identical coefficients (2) on every Galois element; the finite twisting on the conjugate line and the algebraic twisting on the original line are the same specialization of the two-variable Robert unit. Complex conjugation of the curve, differential and division labels identifies their systems, with the rational smoothing $(11)$ fixed. Only a fixed change of an old label or a group-like element from a changed division generator can occur.

The specialized cone is thus rationally acyclic. Its canonical determinant trivialization has valuation zero by the integral descent above. In explicit lengths this says
$$
   \operatorname{length}_{\mathcal O} H^1(G_{K,S},T'_W)/\mathcal O z'_W
         =\operatorname{length}_{\mathcal O} H^2(G_{K,S},T'_W).
                                                                    \tag{3}
$$
Poitou--Tate now supplies the exact sequence
$$
 0\longrightarrow H^1(G_{K,S},T'_W)
   \longrightarrow Q_W
   \longrightarrow \mathrm{Sel}_{f}(K,(T'_W)^*(1)\otimes
                      \mathbf Q_p/\mathbf Z_p)^\vee
   \longrightarrow H^2(G_{K,S},T'_W)\longrightarrow0 .
$$
At a finite place away from $p$ in $S$ the residual local groups vanish, and at $p$ the Tate-dual invariants vanish, giving the last zero. Local finite subspaces are exact annihilators. The dual Selmer group in this display has length $v_p(\#B_W)$: induction of the integral CM line gives the marked rank-two lattice over $\mathbf Q$ after tensoring with $\mathcal O$, because the residual induced representation is absolutely irreducible; both lattices are homothetic. The dual line is the conjugate CM line. Conjugation preserves the unique $p$-place and the finite conditions. The unramified flat coefficient change $\mathbf Z_p\to\mathcal O$ preserves length when one uses the respective uniformizers $p$. Combining the exact sequence and (3) gives
$$
             v_p(\#B_W)
              =\operatorname{length}_{\mathcal O}
                       \bigl(Q_W/\mathcal O\,\overline{\operatorname{loc}_p z'_W}\bigr).
                                                                    \tag{4}
$$
Thus the denominator in this index is a generator of the actual determinant line; no primitivity of an arbitrary local exponential or of an unspecified class has been assumed.

## A common local lattice and its absolute index

The twist from $C$ to $R$ is a sixth power locally at an inert $p$ since their coefficients differ by $25=5^2$ and the cube map is bijective on $\mathbf Z_p^\times$. The local isomorphism has unit differential. It identifies the two original integral CM Tate lines, their signed local Iwasawa modules, and the two *exchanged* local representations after (2). It also identifies the finite local subspaces by functoriality of Bloch--Kato. In this common module choose a generator $v_+$ of the positive-sign summand. Both original curves have sign plus. With unit changes if the integral generators were chosen independently, BKO (3.14) reads
$$
           \operatorname{loc}_p z_W=\mathscr L_W\,v_+.
$$
The construction already uses a single primitive generator in each integral rank-one lattice. Base change to $\rho$ is integral: the local residual invariants and dual invariants vanish, so the local cohomology complex in its degree-one realization is a free module and its specialization gives $H^1(K_p,T'_W)$. The projected image $\overline{v_{+,*}}$ of $v_+$ in $Q_W$ is consequently the same for the two curves up to an $\mathcal O$-unit.

For $R$, the original curve has analytic rank zero and finite whole Tate--Shafarevich group, so $\mathrm{Sel}_p(R/\mathbf Q)=0$ for all sufficiently large $p$. Its companion has $B_R[p]=0$ by the inert local-line comparison, and $B_R=0$ since this is a finite $p$-group. Equation (4) therefore proves that $\mathscr L_R(\rho)\overline{v_{+,*}}$ generates the common quotient integrally. Both factors are integral, so $\overline{v_{+,*}}$ itself is primitive. This calibrates the local regulator at the infinite-order character; finite-character interpolation was not applied at that character.

For $C$, formula (4) now gives exactly the first equality in (1). The [full integral comparison with the actual arithmetic reference](2026-12-09-the-complete-rubin-characteristic-ideal-as-the-square-of-the-integral-graph-coordinate-for-the-original-curve.md) reads $(\mathscr L_C)=(F_0^2)=(Y^2\Delta^2)$ in the matched coordinate. Units stay units after $\rho$. This proves (1), including the vertical valuation. The absolute-value convention for the cardinality of $B_C$ uses its rank-two marked $\mathbf Z_p$ realization, without multiplying by the residue degree of $K_p$.

In particular
$$
          v_p(\#B_C)=2
       \quad\Longleftrightarrow\quad \Delta(0)\in\mathcal O^\times ,
$$
since $y_*\in p\mathcal O$. In that case $\mathrm{Sel}_p(C/\mathbf Q)=B_C[p]$ has dimension two; indeed the two independent original Mordell--Weil points already give dimension two, and a group of order $p^2$ cannot contain more. Thus the original usual primary group is zero then. In general the finite companion order can have larger valuation. Equation (1) proves nonvanishing of the original signed function at this noncentral argument for every sufficiently large $p$ in the specified ray; it leaves open whether the original first angular coefficient at zero is nonzero for infinitely many study primes.
