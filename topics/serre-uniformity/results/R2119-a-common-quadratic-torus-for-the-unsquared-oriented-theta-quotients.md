# A common quadratic torus for the unsquared oriented theta quotients

**Proved.** At each original marked graph use the **unsquared** cyclic quotient $s=s_\alpha$ of [the adjacent theta identity](R2119-an-exact-adjacent-theta-identity-coupling-all-three-projector-types.md), with the chart lifted compatibly modulo four as there. Let $\delta$ be the permutation sign of the three nonzero points of $E[2]$ and $\epsilon$ the actual Cartan quotient character. Then
$$
                     \sigma(s_\alpha)=s_\alpha^{\,\delta(\sigma)\epsilon(\sigma)}.
                                                                        \tag{1}
$$
With $D_*$ any rational representative of the square class of this character (the trivial class allowed), there are rational $w_\alpha,v_\alpha$, $v_\alpha\ne0$, satisfying
$$
 \begin{aligned}
   s_\alpha&=w_\alpha+\sqrt{D_*}\,v_\alpha,\qquad
             w_\alpha^2-D_*v_\alpha^2=1,\\
   (w_\alpha^2-1)^4&=2^8 S_{0,\alpha}^2 F_\beta/T_\alpha,
                \qquad \beta=(\alpha-1)/(\alpha+1).                 \tag{2}
 \end{aligned}
$$
Thus the conic and square class are the same for every slope. In particular one can use $D_*=(J-1728)d_K$ where $K=\mathbf Q(\sqrt{d_K})$ is the actual Cartan field, since the cubic discriminant of the binary roots has square class $J-1728$. For the latter assertion $J-1728=c_6^2/\Delta$ in the usual elliptic invariants. All assertions are for non-CM points.

## 1. Retaining the fourth-level marking

For a symplectic period basis on a surface consider the quotient
$$
                        s=\frac{\theta_{01}\theta_{12}\theta_{20}}
                                  {\theta_{10}\theta_{21}\theta_{02}}
$$
with the even elliptic labels $0,1,2$ of the cited proof. It is invariant under $\Gamma_2(4)$, the principal symplectic congruence subgroup of degree two and level four. Here one needs the actual quotient, since the eighth powers alone would lose a character.

To check this, use the classical theta transformation formula (J.-I. Igusa, *Theta Functions*, 1972, Chapter V, §§1–2, or B. van Geemen and D. van Straten, [*The cusp forms of weight 3 on the group $\Gamma_2(2,4,8)$*](https://sites.math.unt.edu/~schmidt/dimension_formulas/papers/1993_van_geemen_van_straten_the_cusp_forms_of_weight_3.pdf), 1993, transformation lemma). For blocks $A,B,C,D$ congruent to those of the identity modulo four the transformed binary characteristic differs by multiples of four before reduction, with no reduction sign. Apart from a common factor the multiplier on $\theta[e;f]$ is
$$
             (-1)^{\operatorname{diag}(B/4)^t e+
                       \operatorname{diag}(C/4)^t f}.
$$
Indeed the two pure quadratic terms reduce to the indicated diagonals modulo two after division by four, while the mixed and diagonal-correction terms contribute integers in the exponential with period one. Both cyclic lists have identical multisets of first vectors $00,10,01$ and identical multisets of second vectors $00,10,01$, so all these signs cancel.

Under simultaneous elliptic changes on the two coordinates the quotient is preserved or inverted according to the sign of the induced permutation on the three even elliptic labels. For the simultaneous translation by one, $00,01$ are exchanged and $10$ receives the factor $\exp(\pi i/4)$ on each axis. These factors cancel. For simultaneous inversion the two bits are exchanged on both axes and the characteristic phase is trivial since $e^t f=0$ for these six characteristics. These two generators prove the assertion. The sign agrees with the permutation sign on the nonzero binary points, via translation of the unique odd refinement by those points. The signed coordinate quarter turn acts by inversion as well: it exchanges the two indices and a sign change of an axis contributes no factor because the elliptic labels are even.

## 2. From changes of periods to Galois transport

The fourth-level basis on the graph quotient is fixed by the marking of $E[4]$ as follows. In the chart $\Omega=(\tau I+B)/p$, $B\equiv0\bmod4$, the old periods in the new coordinates have matrix
$$
                         \begin{pmatrix} I&-B\\0&pI\end{pmatrix}
                             \equiv\begin{pmatrix} I&0\\0&pI\end{pmatrix}
                                                   \pmod4.
$$
In particular the two original axes use exactly the same adjustment of their imaginary generators. Changing the elliptic symplectic basis therefore induces modulo four a simultaneous elliptic change (conjugated by the same diagonal adjustment on both planes). Modulo two the adjustment is trivial. The simultaneous matrix modulo four has an integral lift of determinant one by elementary generation over $\mathbf Z/4$. Section 1 then applies, with the remaining symplectic change in $\Gamma_2(4)$. In particular the choices of lifts of $B$ do not introduce a sign.

For arithmetic descent we detail the component change. Work first on the elliptic full $4p$-marking, or any multiple including $8p$. At the standard Tate cusp the graph is described modulo $p$ by real coordinates $B$ times the imaginary coordinates. If the first Tate basis vector (root of unity) is multiplied by a unit $d$ and the second is kept, the transported subgroup in the same analytic coordinates has real matrix $dB$ modulo $p$. In the expansion of each of these six constants the phase from the second half-characteristic is just $(-1)^{n^t f}$ since $e^t f=0$. The remaining coefficient phase is
$$
                 \exp\big(\pi i (2n+e)^t B(2n+e)/(4p)\big).
$$
Applying the cyclotomic operation of exponent $d$ thus replaces $B$ by $dB$, with the same compatible lift modulo four. This proves exactly the required component equivariance by the Fourier expansion principle. More explicitly the quotients are meromorphic modular functions over the cyclotomic field on a full-level component by §1 and these Fourier expansions; the indicated component action together with symplectic changes gives the full basis action since determinant is onto the units. No factor coming from the theta multiplier survives this passage.

An element of the actual Galois group transports the graph slope to itself or to $\bar\alpha=-1/\alpha$ according as $\epsilon$ is positive or negative. In the latter case the signed quarter turn identifies the two quotients, and acts on the fourth-level frames by that same coordinate change since the common adjustment commutes with it. By §1 it gives an inversion. The simultaneous binary basis change contributes the independent sign $\delta$. This proves (1).

## 3. The rational equation

Take $w_\alpha=(s_\alpha+s_\alpha^{-1})/2$ and $v_\alpha=(s_\alpha-s_\alpha^{-1})/(2\sqrt{D_*})$. Both are rational by (1), including when $\delta\epsilon=1$. The adjacent identity gives $(s_\alpha-s_\alpha^{-1})^8=2^{16}S_{0,\alpha}^2 F_\beta/T_\alpha$, giving precisely (2) and excluding $v_\alpha=0$. The choice of orientation can interchange $s_\alpha$ and its inverse and hence change the sign of $v_\alpha$, without changing $w_\alpha$.
