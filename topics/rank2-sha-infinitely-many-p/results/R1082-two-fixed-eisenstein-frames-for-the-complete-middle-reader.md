# Two fixed Eisenstein eigendirections for the entire projected ramified middle reader

**会话核验：2026-11-30。** 这里 (R1)–(R5) 指[真实分歧两极与固定 11 箭](R1082-ramified-middle-poles-and-fixed-eleven-edge-transport.md)；尖点的必要消失接续[三个真实尖点](R1082-physical-three-cusp-teich-and-igusa-root.md)及[完整中间根的排权](R1082-middle-cusp-theta-cycle-and-actual-weight-exclusion.md)。根核两套在输入之前选定的真实标记、完整运输与同一投影；此处没有把两套坐标视为独立周期。

Use (R1)–(R5) for the original $E_{137}$, $n=11r^2$, including every actual $\mathcal P$ transport, the complete marked toric contraction and the $137$ descending labels. Intersect its fixed progressions with $p=1\bmod 3$. This condition is compatible with $p=11\bmod 56$ and $p=11$ at the fixed $2,7,137$ ray. Any fixed reference quadratic discriminant, coprime to these marked primes, required to be split at $p$ may be paid simultaneously by restricting $p$ to $1$ at its odd prime divisors. This leaves a fixed Dirichlet progression. All calculations below hold at the original physical $p$.

**S1. Two legal chart systems on the finite marked array.** Use the underlying maximal orders before the finite tame translates. The Hamilton Hurwitz maximal order has class number one, so on a representative of each actual finite tame vertex choose a rationally conjugated Hamilton frame $i,j,k$ inside its underlying maximal order. Take
$$
 u_0=i+j+k,\qquad u_1=i-j-k,\qquad u_0^2=u_1^2=-3.
$$
Their commutator has norm $32$: the vector cross product of $(1,1,1)$ and $(1,-1,-1)$ is $(0,2,-2)$ and the commutator is twice this vector. It follows that for $p>3$ their reductions have no common eigenline, since simultaneous triangularizability would give a traceless singular commutator. Each has two distinct $p$-adic eigenlines, since $p=1\bmod 3$. A determinant-one integral eigenbasis exists on each marked $p$-lattice for each $u_i$ (the two integral eigenprojectors have denominator $2\sqrt{-3}$ a unit). The frame may equally be taken in a fixed splitting field $\mathbf Q(\sqrt{-3})$ up to fixed denominators: the Hamilton algebra splits over this field, and the chosen orders and initial vertices form a fixed finite set. Exclude any fixed residual exceptions, or choose integral $p$-adic bases directly.

Choose these representatives and eigenbases first on a sufficiently fine **fixed** tame marked array. For a first flag $a$ use $u(a)=u_0$ unless $a$ is one of the two reductions of its eigenlines; in that case use $u_1$. Write $v_+,v_-$ for the determinant-one eigenbasis of $u(a)$. For each of the two systems with transverse vector $v=v_+$ or $v_-$ and each lifted cyclic flag $A$ above $a$, normalize its primitive generator by $\det(v_A,v)=1\bmod p^2$. This is possible and unique modulo $p^2$ since $a\ne\bar v$. It is **one choice on flags made prior to specifying $Y$ or its norm**. The complete theta series of (F1) is defined for such representative-frame choices. To restore the given physical contraction, transport the forms, both eigenbases, the labeling rule and the flag generators by the same finite stabilizer and fixed tame action, then average with the prescribed finite weights. Their orders are $p$-units after a fixed finite exclusion. Each summand is thus interpreted in its transported fixed chart. At a good-prime correspondence all of this is a coefficient array with precisely its prescribed transported test: no invariance of $u_0$ under that Hecke operator is assumed.

The same residual idempotent $\mathcal P$ may be imposed on both arrays at once in (F1), (K1)–(K5) and (L1)–(L3), using the common good-prime Hecke algebra on their direct sum. Replacing a flag generator changes its absolute first coefficient by twice a scalar digit times the unit-cutoff test. The entire spherical/invariant-first-line incidence correction is exactly the one in (F1); no such correction is discarded before projection. Thus original usual bad implies vanishing of the two *projected* middle arrays. This assertion gives their sum as a single necessary zero. It gives no extra equation by treating them as independent.

**S2. A fixed transverse trace and both full derivative terms.** With $a=\ker\bar Y$ on a middle fiber, set $U=u(a)$ and write
$$
 Y=\begin{pmatrix}d&b\\c&-d\end{pmatrix},\qquad
 D_Y=\operatorname{Tr}(YU)=2\sqrt{-3}\,d
$$
in the chosen determinant-one eigenframe with $v_+$ first. Since the kernel of the rank-one nilpotent $\bar Y$ is neither eigenline, $b,c$ and $d$ are all units; indeed $bc\equiv-d^2\bmod p$. For the transverse choices $v_-$ and $v_+$ in (R1), the two actual unit coefficients $\beta$ are **exactly** $b$ and $-c$: in a determinant-one frame completed by $v$, the upper right entry equals $-\det(v,Yv)$, independent of the first vector used to complete the frame. Consequently their scalar sum has coefficient
$$
 q_p(-bc)-2q_p(n)
  =2q_p(D_Y)-q_p(-12)+12n/D_Y^2-2q_p(n)\pmod p.             \tag{S1}
$$
Here $-bc=d^2+pn$ and $q_p(1+pz)=-z$. The two fixed-norm constant terms vanish only after the corresponding complete old mass is summed. Although the two individual eigenframes take values in the quadratic splitting field, (S1) uses only the *rational* trace of a fixed marking with the actual global $Y$. In the transported $J_{11,r}$ chart, the sum of the derivative terms is
$$
 \frac{11}{2}\left(\partial_{v_+}^2 H_{J_{11,r}}(Yv_+/r)
                  +\partial_{v_-}^2 H_{J_{11,r}}(Yv_-/r)\right)\pmod p.
                                                                    \tag{S2}
$$
This follows from the actual map $Y/(pr)$, which takes the reverse vector of each chart to $Yv/r$ and its differentiation direction to $-11r v$. These evaluations retain the full high-weight polynomial, both angular directions, and the actual auxiliary even-length marks of (R4). Under a reciprocal rescaling of the determinant-one eigenbasis (S1) is unchanged; in each term of (S2) the rescaling has power $p-1$ and so acts trivially on the residue field when the eigenvectors are in the given $\mathbf Q_p$-lattice. All physical marked data, not a varying reorientation at $Y$, accompany these identities.

**S3. The base norm and the fixed binary norm form.** At $r=1$ the fallback marking $u_1$ is never used for all sufficiently large primes. In fact for a fixed common tame denominator $D$ prime to $p$ and $11$, $D\operatorname{Tr}(Yu_0)$ is a rational integer of absolute value at most $2D\sqrt{33p}$. If the nonzero nilpotent $\bar Y$ fixes either eigenline of $u_0$, then $\operatorname{Tr}(Yu_0)=0\bmod p$. The bound forces it to be zero in characteristic zero for $p>132D^2$. Two traceless elements with zero product trace anticommute. At $11$, the quadratic algebra of $u_0$ is the unramified quadratic field (since $11=2\bmod3$). In $M_2(\mathbf Q_{11})$ an invertible element anticommuting with $u_0$ acts in the quadratic-field model as $z\mapsto c\bar z$. Its determinant has even valuation, because the field norm has even valuation and conjugation has determinant $-1$. This contradicts $v_{11}(\det Y)=1$. The same argument works for $p>132D^2r^2$ at any prime-to-$11$ $r$; without that bound (S1) and (S2) still hold using the fixed flag rule of the first subsection.

In an unshifted Hurwitz frame write $Y=xi+yj+zk$. Its traceless integral lattice has $x,y,z\in\mathbf Z$. For $u_0$, set $s=x+y+z$, $a'=x-y$, $b'=y-z$. Then $D_Y=-2s$ and, with $\omega^2+\omega+1=0$,
$$
                33pr^2-s^2=2N_{\mathbf Q(\sqrt{-3})/\mathbf Q}
                                           (a'-b'\omega).          \tag{S3}
$$
Conversely $s\equiv a'-b'\bmod3$ recovers the three coordinates integrally by $3y=s-a'+b'$. For $u_1$ replace $y,z$ by $-y,-z$. If a fixed tame translate introduces denominators, make this coordinate substitution on $DY$ and retain all the resulting congruence conditions from the original lattice and markings on division by $D$. Equation (S3) then has $33D^2pr^2$ on the left. Thus even the two-end correction, paired with (S1), is on a finite list of fixed rational hyperplanes and actual binary norm slices. The original $2$-pairing, $137$-sheet, class and relative genus weights, restrictions on the binary generator, and the good-prime projection are all still required. These identities give no independent nondivisibility of that complete sum.
