# An absolute two-Selmer matrix in the real two-division field for any number of pole primes

**Proved.** Use the original signed system, the pole primes $Q=\prod_{i=1}^m q_i$ and the contact product $R$ of [the Cassels matrix variation theorem](R2119-variation-of-the-entire-binary-cassels-matrix-at-a-fixed-set-of-true-pole-candidates.md). Thus $p\equiv5\bmod8,\ q_i\equiv3\bmod4,\ (q_i/p)=1$, $m$ is odd, and $R$ is an odd product of distinct primes $r\ge5,\ r\equiv3\bmod4,\ (r/p)=-1$. All support primes are distinct and away from $p$. Write $D=pQR$. The matrix below uses only these input primes and arithmetic in $F=\mathbf Q(\sqrt p)$. In particular its absolute entries do not require a reference Selmer group or any Fourier coefficient of the level-$4p$ form.

Write $[x/\mathfrak q]$ for the additive residue symbol of an element with **even** valuation at a prime of odd residue characteristic: first divide by that even power of a uniformizer, then take the quadratic symbol of the remaining unit, in $\mathbf F_2$. The definition is independent of the uniformizer. Use $[x/q]$ for its rational analogue. Let $\epsilon$ be a norm-$-1$ unit positive at the place $\sqrt p>0$. The narrow class number $h$ of $F$ is odd. Choose one prime $\mathfrak q_i$ above each $q_i$ and a totally positive generator $\xi_i$ of $\mathfrak q_i^{\,h}$. Define
$$
\begin{split}
  t_i&=[q_i/(\epsilon D)\,/\,\mathfrak q_i],\\
  m_i&=q_i^{\,t_i}
       \prod_{r\mid R}r^{[q_i/r]}
       \prod_{k\ne i}q_k^{[q_i/q_k]},\qquad \alpha_i=\xi_i m_i .
\end{split}                                                        \tag{1}
$$
In the first expression the argument of the residue symbol is the unit $q_i/(\epsilon D)$. Give the quotient of $S_\psi$ by rational torsion the basis $p,-q_1,\ldots,-q_m$. Make $C$ alternating. For $i<j$ set
$$
         C_{ij}=
            \left[\frac{\alpha_i}{(\epsilon D)^{[q_i/q_j]}}
                     \,\Big/\,\mathfrak q_j\right].                  \tag{2}
$$
Use the known first row, whose additive sign convention is
$$
              (-1)^{C_{0j}}=-(q_j/p)_4(-1)^{s_j},\quad
              s_j=\#\{r\mid R:(-pq_j/r)=1\}.                       \tag{3}
$$

Then $C$ is precisely the Cassels matrix of the signed modular factor twisted by $\chi_D$; its full two-Selmer dimension at the indicated coefficient place is $1+\dim\ker C$. A nonsingular $C$ therefore excludes the actual binary discriminant $QR$ for a point in the scope of the signed positive-rank projection. This conclusion concerns the given original point if its support has the indicated form. Existence of such a non-CM exceptional point is not assumed for the matrix calculation. The field $F$ is the real field cut out by the modular factor's two-torsion lattice; the original Cartan quotient field of the non-CM curve can vary independently.

## Normalizing a two-isogeny connecting class globally

Initially work with the untwisted form $g$ and the adjacent isogenies $\phi:A\to B,\ \psi:B\to A$ whose source extension has character $\chi_p$. Let $M=A[2]_\lambda$. Over $F$ it has basis $P_+,P_-$ interchanged by conjugation; their sum $P$ is the rational kernel point of $\phi$. The quotient $\pi:M\to\mathbf F_2$ is the sum of the two coordinates. Write $u\in F^\times/F^{\times2}$ for the $\psi$-Kummer class of $P_+$. Its norm is the $\psi$-Kummer class of $P$, namely $-1$, by compatibility of connecting maps with transfer. The permutation-module exact sequence, or Hilbert 90 modulo squares, gives $u=\epsilon m$ for a rational squareclass $m$. Good reduction outside $2p$ implies even valuations there, hence $m$ is supported on $2,p,\infty$.

At the unramified quadratic completion of $F$ at two both component groups still have odd order and the $\lambda$-differential of $\phi$ is a unit, by unramified base change of the Néron calculation in [the one-pole theorem](R2119-binary-descent-at-a-single-true-pole-and-the-parity-of-the-split-shifted-contacts.md). The isogeny index formula gives dimension one for the $\phi$-image. That image contains the unramified line: any unramified class of the rational kernel maps to zero in the local Weil–Châtelet group, whose unramified part has odd order. The dual $\psi$-image is therefore exactly the unit squareclasses. In particular $u$ has even dyadic valuation. Now $p$ is square in $F$; thus $u=\epsilon$ or $-\epsilon$. The classes of $P_+$ and $P_-$ differ by $-1$. Label them so that $u=\epsilon$; this fixes the identification of $M$ with the permutation module and its Shapiro coordinate, selecting the $P_+$ coordinate on restriction to $G_F$.

The full two-Kummer class of $P$ has Shapiro coordinate $\epsilon$. To verify the sign, choose a basis of the four-torsion lifting $P_+,P_-$. On $G_F$ write its matrices modulo four as $I+2\left(\begin{smallmatrix}a&b\\c&d'\end{smallmatrix}\right)$. The quotient Kummer classes of $P_+,P_-$ are $a+c,b+d'$, by projection of their full Kummer cocycles. Their sum is the character of $-1$. The determinant also gives $a+d'=\chi_{-4}|_{G_F}$ in additive notation. Hence the first coordinate $a+b$ of the Kummer class of $P=P_++P_-$ equals $a+c$. This proves the identification. Upon twisting by $D$, the same half-points change their cocycles by $\chi_D$ times the point being halved. Thus the full rational torsion class has Shapiro coordinate $\epsilon D$, and the two $\psi$-Kummer classes over $F$ are $\epsilon D,-\epsilon D$.

## Computing each off-diagonal entry

The norm of $\alpha_i$ has squareclass $q_i$. It gives a global cocycle lift of the first argument $q_i$; this is equivalent to $-q_i$ in the pairing since $-1$ is rational torsion. Pair with the second argument $-q_j$. Because the first argument lifts globally in cohomology, its global obstruction cochain can be taken zero. The Cassels formula is the sum of the local Hilbert symbols of the diagonal corrections taking this lift to local Selmer lifts, against $-q_j$.

At $q_k$ the source module splits, with coordinates indexed by $\mathfrak q_k,\overline{\mathfrak q}_k$. The full local Kummer group is the image of the four source two-points, and its projection to the $\psi$-image is an isomorphism. The ramification valuation vector of the Kummer image of $P_+$ is $(1,0)$, and that of $P_-$ is $(0,1)$: a half of a two-point on the original good variety is unramified there, and ramified twist inertia changes it by that two-point. At $q_i$, select $P_+$ or $P_-$ for the local lift of $q_i$ according as $q_i/(\epsilon D)$ is square or nonsquare in the chosen local coordinate. These are precisely the two possibilities because the quotient Kummer values are $\epsilon D,-\epsilon D$ and $-1$ is nonsquare there. The ideal valuations of $\xi_i$ have parities $(1,0)$, and the factor $q_i^{t_i}$ gives exactly the required two valuation parities.

At $q_k$, $k\ne i$, the quotient argument $q_i$ is a unit. Its local full lift is trivial if $[q_i/q_k]=0$, and is the full Kummer class of $P$ otherwise. The factor $q_k^{[q_i/q_k]}$ makes the valuations of $\alpha_i$ agree modulo two with this local lift. Thus at *every* marked pole the correction is a unit class. Only $q_j$, where the second argument has odd valuation, contributes. Its unit residue symbol is exactly (2), since the true lift there has Shapiro coordinate $(\epsilon D)^{[q_i/q_j]}$. The two local coordinates of the ratio agree as squareclasses: their product is locally square. This also proves that (2) is well-defined.

At each contact $r\mid R$, a local lift of the unit class $q_i$ is trivial if its residue is square, and otherwise is the unique class of odd valuation with nonsquare norm in the unramified quadratic field over $\mathbf Q_r$. The factor $r^{[q_i/r]}$ meets this condition in either case. Other good places contribute zero by their unramified condition. At $p$ the second argument is square and at infinity the positive first argument has totally positive lift $\alpha_i$. Finally, at two the full local lift of $-q_i$ is unramified because $-q_i\equiv1\bmod4$. Multiplying it by the torsion lift $\epsilon D$, a dyadic unit, gives the local lift of $q_i$ with even valuation. Since $\alpha_i$ is also a dyadic unit, the diagonal correction is represented by a rational unit: the quadratic completion of $F$ is unramified and therefore preserves the parity of valuations. The second argument $-q_j$ is an unramified character at two, so this last correction also pairs trivially.

This proves (2), while (3) is [the distinguished-row calculation](R2119-the-pole-columns-of-the-distinguished-cassels-row-and-the-exact-one-pole-two-selmer-group.md). Since the entries compute the intrinsic pairing, the result is independent of the auxiliary primes above the $q_i$ and of the positive generators used in (1). The kernel and rank consequences follow from $S_\phi=\langle p\rangle$, exhausted by the connecting class of the opposite kernel point.
