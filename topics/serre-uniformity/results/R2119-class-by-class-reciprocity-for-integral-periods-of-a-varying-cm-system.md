# Class-by-class reciprocity for integral periods of a varying CM system

**Proved.** Let $k$ be an imaginary quadratic field of absolute discriminant $D$, class group $\mathcal C$ of order $h$, and $\psi$ an algebraic Hecke character of infinity type $(1,0)$ and level $N=D\,N\mathfrak f$ giving a weight-two newform of trivial nebentype. Use the indicated embedding of $k$ in $\mathbf C$. For an ordinary ideal class $C$ let
$$
 f_{\psi,C}=\sum_{[\mathfrak d]=C}\psi(\mathfrak d)q^{N\mathfrak d},
 \qquad I_{\psi,C}(e)=\int_e 2\pi i f_{\psi,C}(z)\,dz ,
$$
with integral ideals prime to $\mathfrak f$. These are forms on $X_0(N)$ by ordinary class-character inversion, since the class characters are unramified and trivial on rational ideles. Let $e$ be **one** integral homology chain made of modular symbols, or an integral cycle. Put
$$
                 U_C=\max_{\sigma\in G_k}|I_{\psi^\sigma,C}(e)|
$$
where $G_k$ fixes $k$ pointwise and acts on the algebraic character values. Either every row for every such conjugate vanishes, or
$$
      \left(\prod_{C\in\mathcal C}U_C\right)^{1/h}
       \ge\exp\!\left[-O\!\left(\log(2N)+\frac{\sqrt D}h\log^2(2D)\right)\right].
                                                                    \tag{1}
$$
In particular a single zero $U_C$ forces **all** these periods to vanish. There is no bound on the size of the chain in the assertion. The absolute constant does not depend on the coefficient field.

When all the forms for $\psi^\sigma\lambda$ with $\lambda$ an ordinary class character belong to one rational newform orbit, the result applies unchanged to the integral homology of its optimal quotient. Indeed these differentials all descend, and the connected quotient kernel gives a common integral lift. This includes the ordinary and conductor-two [Gross systems](R2119-one-rotation-order-for-all-ideal-class-twists-of-the-gross-system.md) and [the three-pairing orbit](R2119-the-other-congruence-class-via-a-single-cm-orbit-on-the-three-pairing-cover.md).

## 1. A row on a fixed lattice

Use the notation and the edge formula (2) of [the simultaneous period lemma, §§1–2](R2119-simultaneous-period-separation-for-varying-cm-newforms-on-an-arbitrary-integral-cycle.md). Thus $L=\Omega\mathcal O_k$ has discriminant one, $M=N$, $r=DM^2$. For $[\mathfrak a]=C^{-1}$ and $a=N\mathfrak a$, the row is precisely the $\mathfrak a$ summand, with harmonic factor $\beta/\psi(\mathfrak a)$ and finite multiplier $\eta(\beta)$, divided by the unit count. On the lattice $M\mathfrak a$ write
$$
     \mathcal D_{\mathfrak a}=
         (\mathfrak a/(M\sqrt{-D}))/M\mathfrak a,\qquad
     Q_{\mathfrak a}(\beta)=\beta\bar\beta/a\bmod\mathbf Z.
$$
Here the numerator denotes a fractional ideal. For an elementary edge $g\{0,\infty\}$ use the slashed row multiplier $c_{\psi,\mathfrak a,g}(\beta)$ on this finite module. Its initial values at the identity are $\eta$ on $\mathfrak a/M\mathfrak a$ and zero elsewhere. Up to the same rational unit-count factor and orientation,
$$
 \frac{I_{\psi,C}(g\{0,\infty\})}{\Omega}
 =\frac{-a}{M\psi(\mathfrak a)}
     \sum_{\beta\in\mathcal D_{\mathfrak a}}
     c_{\psi,\mathfrak a,g}(\beta)\,
     E_1^*(\Omega\bar\beta/M;\Omega\bar{\mathfrak a}).                \tag{2}
$$
At zero use the regularized zero. The finite-place proof of the simultaneous period lemma applies termwise to this one summand: locally choose its representative prime to $\mathfrak f$ and the residue characteristic. Thus $P_{\psi,C}=I_{\psi,C}(e)/\Omega$ is algebraic and $B P_{\psi,C}$ integral for one positive integer $B\ll(2N)^{O(1)}$, independent of the row and chain. This requires no denominator estimate for a projector on a large coefficient field.

## 2. Conjugating the slashed row

Take $\sigma\in G_k$. Use arithmetic Artin symbols. Choose an integral ideal $\mathfrak b$ prime to $r$ with symbol that of $\sigma$ in the ray class field of modulus $r\mathcal O_k$, and let $b=N\mathfrak b$. In particular $\sigma$ acts by the $b$-power on $\mu_r$. By the main theorem of complex multiplication in its lattice formulation (S. Lang, *Elliptic Functions*, second edition, 1987, chapter on complex multiplication), for a suitable $\Omega'$ the conjugate of the target curve with its conjugate differential has lattice
$$
           L_\sigma=\Omega'\bar{\mathfrak b}.
$$
The action on $r$-division points sends $\Omega z$ to $\Omega' b z$ for $z\in r^{-1}\mathcal O_k$, modulo the respective lattices. Indeed the ideal isogeny uses $\mathfrak b^{-1}=b^{-1}\bar{\mathfrak b}$ and inclusion on the unscaled lattice. The ray representative determines the identification up to a CM unit, which is absorbed in the choice of $\Omega'$. One may equivalently choose a finite idele representing $\sigma$ on $k^{\rm ab}$ and multiply it by a principal element to make it $1$ modulo $r$ at the primes above $r$ and integral elsewhere. The complex scalar in the CM theorem includes the change of differential.

For (2) we can choose the representative $\mathfrak a$ after choosing $\mathfrak b$, and may take it prime to $r b$. Apply the CM theorem also to the source with lattice $\Omega\bar{\mathfrak a}$. Its differential is the pullback from the target by inclusion, so the same scalar gives the conjugate sublattice $\Omega'\bar{\mathfrak a}\bar{\mathfrak b}$ and sends the argument in (2) to $\Omega' b\bar\beta/M$. Explicitly the pair of lattices and their inclusion transform by multiplication by the same inverse finite idele, and the inclusion has derivative one before and after conjugation. The torsion zeta values transform with these data by the division-function identity in the simultaneous period lemma.

The map $\beta\mapsto b\beta$ identifies $\mathcal D_{\mathfrak a}$ with $\mathcal D_{\mathfrak a\mathfrak b}$, as is clear locally above $r$, and changes $Q$ to $bQ$. For all $g\in{\rm SL}_2(\mathbf Z)$,
$$
 \sigma c_{\psi,\mathfrak a,g}(\beta)=
     \eta^\sigma(b)^{-1}
     c_{\psi^\sigma,\mathfrak a\mathfrak b,g}(b\beta).
                                                                    \tag{3}
$$
At the identity this is multiplicativity, with $\eta^\sigma$ the finite multiplier of $\psi^\sigma$ since $\sigma$ fixes $k$. For the translation generator the diagonal roots of unity are raised to the $b$-power. For inversion the bilinear pairing changes by the same factor $b$ and the scalar of the finite Fourier transform in signature two is $\pm i/(M^2\sqrt D)$, fixed by $\sigma$ because it belongs to $k$. These are the two Weil transformations used in (2), proving (3) also for any product. In particular the edge $g$ itself is unchanged.

Now $E_1^*$ is homogeneous of degree minus one under simultaneous complex scaling of argument and lattice. Inserting (3) in the conjugate of (2) and comparing with the ordinary, unscaled integral for $\mathfrak a\mathfrak b$ gives, for the **same** chain,
$$
 |\sigma P_{\psi,C}|=
    \frac{1}{\sqrt b\,|\Omega'|}\,
         |I_{\psi^\sigma,C[\mathfrak b]^{-1}}(e)|.                   \tag{4}
$$
In fact the factor before taking absolute values is
$\eta^\sigma(b)^{-1}\psi^\sigma(\mathfrak b)/(b\Omega')$.
It is independent of every edge, which is essential for adding arbitrary integral multiplicities. The convention of conjugating character values here keeps the infinity type fixed.

## 3. Geometric mean

Write $\ell_\sigma$ for the shortest length of $L_\sigma$. The shortest length in $\bar{\mathfrak b}$ is $\ll D^{1/4}\sqrt b$ by the planar lattice bound. Hence the prefactor in (4) is $\ll D^{1/4}/\ell_\sigma$. The mean of $\log^+(1/\ell_\sigma)$ over embeddings fixing $k$ is
$$
                 \ll 1+(\sqrt D/h)\log^2(2D)
$$
by the discriminant-one and reduced-ideal argument in §2 of the simultaneous period lemma. Indeed these embeddings already give all ideal classes equally often.

If any row of any conjugate is nonzero, start with that character and class. Average $\log|\sigma P_{\psi,C}|$ over $\sigma\in G_k$, equivalently over a sufficiently large finite normal extension containing the data and the ray class field. This average is at least $-\log B$ by integrality: the relative norm of a nonzero algebraic integer to $k$ has modulus at least one in the chosen embedding of the imaginary quadratic field. The classes $C[\mathfrak b]^{-1}$ are uniformly distributed. The upper bound from (4) therefore gives (1), with the same maxima even if we began with a conjugate. This proves the assertion.
