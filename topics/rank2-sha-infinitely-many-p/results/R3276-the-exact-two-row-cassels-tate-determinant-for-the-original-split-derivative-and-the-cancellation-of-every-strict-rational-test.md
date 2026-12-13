# R3276 — The exact two-row Cassels–Tate determinant for the original split derivative and the cancellation of every strict rational test

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-the-exact-two-row-cassels-tate-determinant-for-the-original-split-derivative-and-the-cancellation-of-every-strict-rational-test.md)。以下保留全部证明正文。

# The exact two-row Cassels–Tate determinant for the original split derivative and the cancellation of every strict rational test

Keep $N=p^b$ and specialize $h=b$ in the [double-precision split derivative](../notes/2026-12-13-twice-the-study-precision-is-exactly-enough-for-a-single-split-kolyvagin-derivative-to-return-the-full-original-point-in-both-inertia-groups.md). Denote its classes of precision $N,N^2$ by $k,\widetilde k$. The lower class is usual everywhere and $N\widetilde k=k$. The upper class is usual outside the single split auxiliary rational prime $\ell$. Its two CM eigenvalues satisfy
$$
          \alpha=1+Nu,\quad \alpha'=1+Nu',\qquad
          u,u'\in\mathbf Z_p^\times,\quad u'\equiv-u\bmod N.
$$
Both places split completely in the old-marked projective field $H$ of the actual study point. Use a conjugation-stable marking, with a fixed old extension if needed. Let $P_1,P_2$ be the rational point basis up to fixed index, $r=(l_2/a,-l_1/a)$ the primitive strict vector, $a\mathbf Z_p=(l_1,l_2)$ and $l_i=\log_A(P_i)$. Write $R^*=r_1P_1+r_2P_2$ and $Z_{A,p}=c_p R^*$ in the original opposite CM slot, taking $c_p=0$ on the infinite side. The [strict content formula](../notes/2026-12-13-the-original-strict-heegner-class-has-exact-content-equal-to-the-usual-half-length-plus-the-rational-localization-index.md) gives $v_p(c_p)\ge e_p=v_p(a)-1$.

Choose generators of the two $A[N]$ lines interchanged by rational complex conjugation. Over $H$ the two characters agree modulo $N$, so the coefficient swap sending either generator to the other is an isomorphism of the restricted modules. Let $Q=q_1P_1+q_2P_2$ with $q=(q_1,q_2)$ over $\mathbf Z_p$, interpreted in the completed point group. Take its connected-slot Kummer class modulo $N$ and swap its restriction to the opposite slot over $H$. This gives a global cohomology class $x$. At the two auxiliary places its local condition is finite. When the original connected Kummer class of $Q$ is strict at the study prime modulo $N$, $x$ satisfies the usual local conditions everywhere. Use the nonexceptional strong-ray primes, so $p\nmid\# A(\mathbf F_p)$, and the usual fixed old exclusions.

At one marked place $\lambda\mid\ell$ over $K$ put
$$
       M_\ell=\begin{pmatrix}
          k_\pi(P_1)&k_\pi(P_2)\\
          k_{\bar\pi}(P_1)&k_{\bar\pi}(P_2)
       \end{pmatrix} .
$$
The entries are the two components of the unramified $N$-Kummer translations at its arithmetic Frobenius. The second row is also the connected row at $\bar\lambda$ in the conjugate framing. This matrix can be any prescribed matrix modulo $N$ by the construction of the split prime. Let $w,cw$ be one conjugate pair of places of $H$ over $\lambda,\bar\lambda$.

The two contributions to the finite Cassels–Tate lifting obstruction for $(k,x)$ at this conjugate pair sum, in $(\tfrac1N\mathbf Z)/\mathbf Z$, to
$$
       \frac{\varepsilon\,c_p}{N}
          \det M_\ell\ \det\begin{pmatrix} q_1&q_2\\r_1&r_2\end{pmatrix},
                      \qquad \varepsilon\in(\mathbf Z/N)^\times.                \tag{1}
$$
The unit includes the fixed point normalization, the Frobenius slope and the common choice of a local tame generator. With coherent generators the same value occurs at every conjugate pair over $\ell$. For an arbitrary $Q$, (1) is still the sum of the specified two local symbols. It is a Cassels–Tate calculation on usual Selmer groups when the transferred class is usual.

**Every strictly admissible rational $Q$ gives zero in (1), even when the auxiliary matrix is invertible and the original usual primary is finite.** This vanishing already holds for each pair before summing over the study layer. An arbitrary independent rational row can have a unit determinant, but its study-prime local condition must then be accounted for. The finite lifting pairing itself remains applicable to any usual Selmer test over $H$, including tests which do not come by transfer from rational points.

## The lifting pairing supported at the two sets of places

Use the exact sequence $0\to A[N]\to A[N^2]\xrightarrow{N}A[N]\to0$, with ordinary Kummer local conditions and the principal polarization. A global cocycle lifting $k$ is provided by $\widetilde k$. In the local formula for the finite Cassels–Tate pairing, subtract a finite local lift at each place and take the cup product of the resulting $A[N]$ class with $x$. The global lift is already a cocycle, so the degree-two correction cochain in the definition can be taken to be zero. We use the same order of the cup and invariant at both split places; an overall sign is included in $\varepsilon$. Outside $\ell$ take the given finite lift itself and get zero. The usual Kummer local lifts exist by lifting a representative point from its class modulo $N$ to its class modulo $N^2$. This is the finite-module construction of [Morgan–Smith, Definition 3.2 and Proposition 3.3](https://arxiv.org/abs/2103.08530).

At a place over $\ell$, the finite local lift is unramified. On inertia the $A[N]$ difference therefore equals the singular value of $\widetilde k$ under the inclusion $A[N]\subset A[N^2]$. With a tame generator from a common residue unit the value calculated in the split derivative is
$$
                    \pm d\,\overline Y_b,\qquad
                  d=-\#A(\mathbf F_\ell)/N^2\in\mathbf Z_p^\times,              \tag{2}
$$
with opposite signs at the two $K$-places. Here $d$ annihilates the prime-to-$p$ part of the reduction. An unramified test $x$ pairs with (2) through the Weil pairing of $x(\operatorname{Fr})$ with that singular value. To turn it into a local invariant take the discrete exponent in the root $\tau(\ell^{1/N})/\ell^{1/N}$ for the same tame generator $\tau$. Depending on the order of cup factors this introduces one common sign. This formula follows by the unramified/tame decomposition of degree-two cohomology, or by pairing an unramified character with the Kummer class of a uniformizer. In particular the test need only live at precision $N$. Requiring an $N^2$-valued global lift of $x$ would discard valid Selmer tests.

## Local linear algebra and the conjugate sign

At a chosen place write a reduced $p$-primary point as $y/N$ in rational Tate coordinates modulo the integral Tate module, with $y\in(\mathbf Z/N)^2$. Division by $N$ can be represented by $y/N^2$. Therefore its unramified Kummer translation at precision $N$ has coordinates
$$
                   ((\alpha-1)/N,(\alpha'-1)/N)\cdot y
                      =\operatorname{diag}(u,u')y\pmod N .                     \tag{3}
$$
The prime-to-$p$ component has trivial Kummer image. The connected coordinates of the actual weighted point satisfy
$$
         \operatorname{Kum}_N(Y_b)^\pi
             =d_b\,i_{\bar\pi\to\pi}\operatorname{res}
                       \operatorname{Kum}_N(c_p R^*)^{\bar\pi},\qquad
                       d_b\in(\mathbf Z/N)^\times.                              \tag{4}
$$
Indeed the stabilized angular numerator has this identity by restriction of the [weighted strict specialization](../notes/2026-12-13-the-characteristic-zero-strict-class-on-the-original-curve-and-an-inert-finite-field-criterion-for-finiteness-of-the-entire-usual-primary.md), multiplied by the unit relating the fixed direct point system to its integral generator. In [the unstabilized recurrence, formula (3)](../notes/2026-12-13-one-ordinary-integral-stickelberger-numerator-on-the-fixed-elliptic-curve-and-its-exact-division-depth.md) the only other term is $p\alpha_p^{-1}Y_{b-1}$, with $\alpha_p$ the ordinary root at the study prime. Use compatible coefficient generators through the levels. Multiplying a congruence modulo $p^{b-1}$ by $p$ gives the corresponding congruence in the level-$b$ Kummer module; the coefficient swap is compatible on this submodule. Thus the additional term is a multiple of $p$ times the same class. The coefficient of the stabilized term is a unit, so induction gives (4). Balanced integer weights give the same Kummer class as the original numerator.

Let the two rows of $M_\ell$ be $m_1,m_2$. At $w$, the opposite-coordinate test has entry $m_1q^{\rm t}$ and the connected entry of (2) is $dd_bc_p\,u^{-1}m_2r^{\rm t}$ by (3) and (4). At $cw$ the rational points are fixed by conjugation and the chosen Tate generators are interchanged, so the rows swap. The connected Frobenius slope there is $u'=-u\bmod N$. Under conjugation the Weil pairing of the chosen generators is also inverted when reduced in the two local copies of $\mathbf Q_\ell$, because complex conjugation inverts roots of unity. The exponent of that pairing in the common locally defined tame root thus changes sign. These two signs cancel, leaving the opposite sign of the auxiliary inertia in (2). The net coefficient is proportional to
$$
       (m_1q^{\rm t})(m_2r^{\rm t})-
       (m_2q^{\rm t})(m_1r^{\rm t})
       =\det M_\ell\ \det\begin{pmatrix}q_1&q_2\\r_1&r_2\end{pmatrix}.
$$
This proves (1). At another place above $\lambda$ the two rational Kummer rows acquire their two CM character factors and hence their product acquires the cyclotomic character. Converting the Weil value to the local exponent contributes its inverse, since the local embedding is changed by the reciprocal Galois transport. Thus the pair value is unchanged. Equivalently the pairing of the two oppositely transferred coefficient lines has trivial total character relative to the polarization.

## The strict rational obstruction

On the nonexceptional original study completion the formal logarithm identifies the $p$-completed rational local point lattice with $p\mathbf Z_p$. Thus a connected rational combination $Q$ is zero locally modulo $N$ precisely when
$$
                     q_1l_1+q_2l_2\in pN\mathbf Z_p .
$$
Its restriction and coefficient swap then give zero in both the relevant local tests at the study places: the old connected class vanishes at the connected place, and the opposite étale component of a rational Kummer class is already zero at the other place. Away from $p$ the unramified conditions are preserved at good primes. At old bad primes one can pass to the fixed prime-to-$p$ good-reduction extension and descend the finite condition, or use the vanishing of the rational $p$-completion away from $p$ at the fixed bad places outside the finite exclusions.

By the definition of $r$,
$$
          \det\begin{pmatrix}q_1&q_2\\r_1&r_2\end{pmatrix}
                              =-(q_1l_1+q_2l_2)/a .
$$
Strictness therefore gives valuation at least $\max(0,b-e_p)$. Since $v_p(c_p)\ge e_p$, (1) vanishes already at one conjugate pair. Invertibility of the independently prescribed auxiliary matrix cannot remove this factor. Over the entire old study field a further multiplicity $[H:K]$ appears on summing over pairs; it was not needed for the vanishing. In particular the two-rational-point CRT alone supplies no nonzero Cassels–Tate lifting obstruction on these admissible tests.
