# R2919 — A same-sign integral Steinberg cycle for every bounded nonzero horizontal source and the two alternatives at a genus packet

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-a-same-sign-integral-steinberg-cycle-for-every-bounded-nonzero-horizontal-source-and-the-two-alternatives-at-a-genus-packet.md)。以下保留全部证明正文。

# A same-sign integral Steinberg cycle for every bounded nonzero horizontal source and the two alternatives at a genus packet

Use the fixed definite level for $B:y^2=x^3+2025$ and its [non-scalar one-letter horizontal packet](../notes/2026-12-13-the-full-integral-torus-ratio-tower-at-non-scalar-split-primes-is-exhausted-by-cm-forms-with-a-fixed-old-packet-for-the-isolated-native-central-value.md). Work at a projectively neat refinement away from a good split auxiliary prime $q$, so that values and ordinary counting cycles on directed marked edges are integral duals. Write $V$ for the fixed old vertex set, $E_q$ for its directed Iwahori edges, and $W$ for edge reversal. The following obstruction applies to arbitrary horizontal sources, including sources chosen so that one of their toric periods vanishes by its functional equation.

**Same-sign obstruction.** Fix odd $p$, $n=p^b\mid q-1$, and $s=\pm1$. Let $x_s$ be an $O/n$-valued function on $E_q$, with $Wx_s=sx_s$, supported on at most $C$ edges for fixed $C$. If some edge value is a unit, then for every sufficiently large such $q$ there is an integral $q$-new cycle $z_s$ of the **same** $W$-sign, supported on at most four oriented edges, such that $\langle x_s,z_s\rangle$ is a unit. More generally its valuation can be chosen equal to the minimum valuation of any nonzero edge value modulo $n$. Thus a bounded horizontal source with nonzero original old projection cannot eliminate the whole matching Steinberg sign even at augmentation. The assertion persists after any fixed finite collection of translations and Hecke words of fixed degrees away from $q$, provided the resulting source is nonzero. It concerns the entire new lattice; vanishing of a particular pairing with a particular target is a different condition.

For the proof, the number of parallel edges over any available ordered pair of endpoints is $\gg_U q$. Indeed the counting adjacency of $E_q$ is the old Brandt operator. On the finite old norm characters it is $(q+1)$ times translation by the norm class of $q$. Fourier inversion gives a positive fixed multiple of $q+1$ at each endpoint in the corresponding norm class, with coefficient given by its relative mass. On the orthogonal cuspidal space the operator norm is at most $2\sqrt q$ by Jacquet–Langlands and the weight-two Ramanujan bound. The fixed coordinate-to-norm constants are harmless. A nonempty pair automatically satisfies the norm-class condition. The classical Brandt graph calculation and the role of the cusp bound are also described in [W.-C. W. Li, Number theoretic constructions of Ramanujan graphs](https://numdam.org/item/AST_1995__228__101_0/).

Choose a nonzero $e_1$ of minimal valuation and take a parallel edge $e_2$ outside the support. Write $\delta_e$ for the point cycle. Both endpoint traces of
$$
                z_s=(1+sW)(\delta_{e_1}-\delta_{e_2})
$$
vanish over the integers. This is precisely the sublattice orthogonal to the two old degeneracies, whose characteristic-zero cuspidal constituents are the Steinberg twists new at $q$. The cycle has sign $s$ and its pairing with $x_s$ is exactly $2x_s(e_1)$. This argument also covers loops and uses no division by a level-raising congruence. Equivalently, an old vector of sign $s$ is a function of the form $f(\mathrm{source})+s f(\mathrm{target})$ and cannot distinguish parallel arrows.

## First-order compact Weyl algebra

Let $\Delta=C_n$, $X=[g]-1$ for a generator $g$, and work over $(O/n)[\Delta]/(X^2)$. Take the unnormalized compact Bruhat correspondence $S=[I'wI']$ for $w=\left(\begin{smallmatrix}0&1\\-1&0\end{smallmatrix}\right)$, where $I'$ is the ratio kernel in the Iwahori. Both $S$ and $W$ reverse diamonds. The finite Bruhat product is
$$
 S^2=q+\frac{q-1}{n}\left(\sum_{d\in\Delta}d\right)S.
$$
Here $-1$ is trivial in the odd ratio quotient. Since the norm is $n+\binom n2 X=0$ in this ring, $S^2=W^2=1$, $SX=-XS$, $WX=-XW$. Put $U=WS$, $Z=WS+SW$, and $E_s=(1+sW)/2$. The element $Z$ commutes with $S,W$ and the diamonds. Multiplication gives
$$
 E_{-s}(1-S)W(1+S)E_s
                         =-(Z+2s)E_{-s}SE_s.                              \tag{1}
$$
On a Steinberg augmentation of sign $w_0$, $S=-1,W=w_0$, and on its $X$-multiple $S=1,W=-w_0$. Hence the potentially nonzero first-order crossing of the short word $E_{-s}SE_s$ on a self-extension of that type is from augmentation with $w_0=s$ to the opposite tangent sign. This explains why removing the other sign at its source does not clear (1).

In particular, on the elementary two-layer model with $W=\operatorname{diag}(w_0,-w_0)$ and $S=\left(\begin{smallmatrix}-1&0\\ k&1\end{smallmatrix}\right)$, the coefficient $k$ can be arbitrary in the abstract involution algebra. Replacing the basis or taking the adjoint does not turn an unconditional zero for sign $-s$ into an augmentation zero for sign $s$. The graph theorem above gives an actual integral augmentation obstruction independently of whether the particular global extension has nonzero $k$ on the detected cycle.

## Split and inert specializations of a genus source

Suppose a third imaginary quadratic genus character has Dirichlet halves $\chi_1,\chi_2$, and both central values for $B\otimes\chi_i$ are nonzero. In comparing with a $q$-new packet, assume its old conductor and old local signs for the twists agree with those of the original packet; the comparison below is only asserted under this hypothesis. Denote by $w_0$ its Atkin–Lehner eigenvalue at $q$. The ratio of the two global signs for each fixed twist, comparing new with original, is $w_0\chi_i(q)$. Indeed an unramified weight-two component has local sign one, while an unramified twist of Steinberg with Atkin–Lehner sign $w_0$ has twisted sign $w_0\chi_i(q)$. The geometric reversal and the usual Fricke matrix differ by a compact diagonal sign, trivial in the odd ratio quotient.

If $q$ splits in the third field, its two halves have the same local value $z=\chi_1(q)=\chi_2(q)=\pm1$. On the two old spherical translates at the horizontal endpoints the period values have ratio $z$, by torus translation. Its original old component can consequently survive only at $s=z$. Both new twists have sign $-1$ when $w_0=-z$, so their central values vanish there. At the matching sign $w_0=z$ both signs are positive. This is precisely the sign left in the short crossing in (1).

If $q$ is inert in the third field, $\chi_1(q)=-\chi_2(q)$; for either Steinberg sign one of the two central values vanishes. The unramified third torus now fixes an old vertex and is transitive on its $q+1$ adjacent flags, since $\mathbf F_{q^2}^\times/\mathbf F_q^\times$ acts simply transitively. Its augmentation is spherical there. This meets the size required by the graph theorem, and $q+1$ is a unit at $p$.

There is a useful first-order freedom for any source with spherical augmentation. Let $P_0$ be a fixed good Hecke polynomial projecting the entire fixed old spherical space to the $B$ packet, including the fixed line selection at old places where needed. Let $\ell$ be the genuine target toric reading whose augmentation vanishes on the old $B$ packet by the central factor $L(\psi_A,1)=0$. The value of
$$
                       \ell\big(P_0^2(1-S)W\widehat x\big)
$$
is unchanged under $\widehat x\mapsto\widehat x+Xv$. Indeed the change is $-X\ell_0(P_0^2(1+S)Wv_0)$; $1+S$ is the spherical trace at augmentation and the remaining spherical summand is killed by $\ell_0$. If the source has spherical augmentation $f_0$ on $B$, putting $f_1=Wf_0$ gives $(1-S)Wf_0=2f_1-a_q(B)f_0$ on the old local plane. Its projection to either of the two residual non-scalar refinements is nonzero when $f_0$ generates the old line: in the basis $v_\alpha=f_0-\alpha^{-1}f_1$, $v_\beta=f_0-\beta^{-1}f_1$ the coefficients are exactly $-\alpha,-\beta$, both units; the two refinements separate integrally because $\alpha\ne\beta\bmod p$.

The freedom to change a lift still requires the same spherical augmentation. In particular it does not authorize replacing a $q+1$-flag source by boundedly many edges with the same nonzero spherical data.
