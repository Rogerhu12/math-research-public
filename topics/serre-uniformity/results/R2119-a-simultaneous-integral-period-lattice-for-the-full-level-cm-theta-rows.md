# A simultaneous integral period lattice for binary CM theta rows at full level

**Proved.** This is the period input for the original $6p$ theta packet. It applies to a common homology relation on one complex component. The existence of that relation for an original point, and of a nonvanishing first Fourier coefficient in its physical packet, are separate arithmetic inputs.

Let $M=\mathbf Q(\sqrt{-3})$, $O=\mathbf Z[\zeta_3]$, $J_0=(1/\sqrt{-3})O$. Choose a real period $\Omega>0$ for a fixed rational equianharmonic elliptic curve $E_0$, with period lattice $\Omega O$ up to a fixed $M$-scaling as specified below. Let $m$ be a positive multiple of six and set $r=3m$. For a function $h:J_0/mO\longrightarrow\overline{\mathbf Q}$ define
$$
 \Theta_h(\tau)=\sum_{\alpha\in J_0}\alpha h(\alpha\bmod mO)
                     \exp(2\pi i N_{M/\mathbf Q}(\alpha)\tau/m).
$$
Only the odd part of $h$ contributes. These series have weight two; each is cuspidal since the zero lattice vector has harmonic factor zero, also after a slash operation.

Let $c$ be an integral absolute or relative modular-symbol chain with endpoints cusps on a principal modular curve on which the forms descend. Write
$$
      P_h(c)=\Omega^{-1}\int_c 2\pi i\,\Theta_h(\tau)d\tau.
$$
There is an absolute integer $D>0$ and an absolute constant $k$ such that, if $d_h h(a)$ are algebraic integers for a positive integer $d_h$, then
$$
                D(3m)^k(r+1)d_h P_h(c)\text{ is an algebraic integer}.
$
In particular a single common denominator polynomial in $m$ suffices. This denominator does not depend on the number of Manin paths or on the integer coefficients of the chain. For $\sigma$ fixing $M$, let $u_\sigma\in(O/rO)^\times$ give its action on $E_0[r]$ in the analytic marking. Define
$$
 (A_\sigma h)(a)=(\sigma h)(\bar u_\sigma^{-1}a).
$$
Then
$$
                           \sigma P_h(c)=P_{A_\sigma h}(c).              \tag{1}
$$
This is the same complex topological chain on both sides.

**Choice of rational equianharmonic model.** One can use the rational curve with real lattice homothetic to $O$ by a real scalar: on $O$ the invariant $g_3(O)$ is nonzero and real, so choose the fixed model $y^2=4x^3-\operatorname{sgn}(g_3(O))$ and the positive real sixth root that normalizes its invariants. Both this choice and an $M$-multiple of a period give the same finite representation estimates. The character of this curve at a finite prime need not be that of the automorphic input. We use only its CM torsion Galois action and its rational differential. In particular $\sigma$ fixing $M$ acts through scalars on this module, with $N u_\sigma$ equal to its cyclotomic action modulo $r$, by the Weil pairing.

**The elementary Manin period.** Put $E^*(z)=E_1^*(z,\Omega O)$, the analytically continued value at $s=1$ of $\sum_{\lambda\in\Omega O}(\bar z+\bar\lambda)/|z+\lambda|^{2s}$. At zero use the value obtained by omitting the zero summand, zero by oddness. The regularized function is periodic and odd, and differs from the Weierstrass zeta function by a real-linear function of $z,\bar z$. See [Goldstein and Schappacher, *Séries d'Eisenstein et fonctions L de courbes elliptiques à multiplication complexe*, (1.1), (1.5), 1981, printed pp. 185–188](https://irma.math.unistra.fr/~schappa/NSch/Publications_files/1981_CGNSchCrelle.pdf#page=5). Absolute convergence for $\Re(s)>3/2$ allows the Mellin transform against $t^{s-1}$ on $\tau=it$; continuation to $s=1$ gives
$$
                    P_h(\{0,\infty\})=-\sum_{a\in J_0/mO}
                                     h(a) E^*(\Omega\bar a/m).          \tag{2}
$$
Indeed $\int_0^\infty\Theta_h(it)t^{s-1}dt
=\Gamma(s)(m/(2\pi))^s\sum_{\alpha\ne0}\alpha h(\alpha)|\alpha|^{-2s}$.
After $\alpha=a+m\lambda$ the factor $m^{-1}$ at $s=1$ cancels the factor from the integral. Real $\Omega$, conjugation stability of $O$, and the differential $2\pi i\,d\tau$ give exactly the conjugation on $a$ and the minus sign in (2).

**The values in (2).** Every $\Omega\bar a/m$ is an $r$-division parameter. For $z$ a nonzero one set $N=r+1$, so $Nz=z$ modulo the period lattice. The function $\psi_N$ with divisor $[N]^*(O_E)-N^2[O_E]$ can be taken to be the rational division function of $E_0$; analytically it is up to a constant $\sigma_{\mathrm W}(Nz)/\sigma_{\mathrm W}(z)^{N^2}$, where $\sigma_{\mathrm W}$ is the Weierstrass sigma function. Its logarithmic derivative therefore equals
$$
        (d\psi_N/\psi_N)/\omega_{E_0}(z)
                   =N E^*(Nz)-N^2E^*(z)=-Nr E^*(z).
$$
Here $\omega_{E_0}$ pulls back to $dz$; the real-linear correction cancels. Thus $E^*(z)$ belongs to $M(E_0[r])$ and its Galois conjugate is the value at the conjugate point. This algebraic description is valid even at nonprimitive division points.

For integrality take a good integral model at each place, after fixed local potential-good extensions at the finitely many bad places. Vertical constants in the division function disappear in its logarithmic derivative. If the reduction of $z$ is nonzero both horizontal divisors avoid it because $Nz=z$; hence the logarithmic differential has integral value relative to an integral invariant differential. If the reduction is zero, the residue characteristic $\ell$ must divide $r$, so $N$ is a unit. Multiplication by $N$ is étale in the formal disk at zero, and the function in that disk is a vertical constant times $t^{1-N^2}$ times a formal unit in an integral parameter $t$. Consequently the logarithmic derivative has at worst the single pole $t^{-1}$ there. A nonzero torsion point in a good formal group satisfies $v_\ell(t)\le1/(\ell-1)$, with $v_\ell(\ell)=1$: the formal logarithm has integral differential and coefficients with denominator at most their index, and is an isometry on the higher open disk. Thus $\operatorname{rad}(r)$ clears the extra pole. The finitely many differential changes for the fixed curve at its bad primes cost a fixed integer. This proves that $D r(r+1)\operatorname{rad}(r) E^*(z)$ is always integral. The algebraicity and covariance include $z=0$ with the chosen zero value.

**Slash matrices and the Galois action.** For the lattice $mO$ with quadratic form $N(a)/m$, the dual is $J_0$, and its discriminant module $D_m=J_0/mO$ has order $3m^2$ and level dividing $3m$. In the vector of the $\Theta_h$, the slash by $T$ uses the factors $e(N(a)/m)$, and slash by $S$ uses finite Fourier transform for $B(a,b)=\operatorname{Tr}(a\bar b)/m$, divided by $m\sqrt{-3}$ up to a rational sign and the common choice of Fourier sign. These formulas follow by multiplication of the summand for $T$, and two-dimensional Poisson summation with linear harmonic polynomial for $S$. In particular $W_g$, defined by $\Theta_h|_2g=\Theta_{W_g h}$, has algebraic entries. On the odd subspace either choice of simultaneous Fourier convention gives the same conclusions.

There is a common polynomial denominator for all $W_g$. By J. H. Bruinier and O. Stein, [*The Weil representation and Hecke operators for vector valued modular forms*, Math. Z. 264 (2010), §2, (2.7)](https://www.mathematik.tu-darmstadt.de/media/algebra/homepages/bruinier/publikationen/weil5.pdf#page=5), the finite quadratic-module action factors through $\mathrm{SL}_2(\mathbf Z/r)$ in integral weight and even signature. Equivalently one can use its projective action there; root-of-unity scalar factors do not alter denominators, and the actual $S,T$ actions are used for (1). Over the product of the local rings $\mathbf Z/r$, any primitive column $(a,c)$ admits a $t$ making $a+tc$ a unit, by choosing $t$ in each residue field and using CRT. Gaussian elimination then expresses every matrix in a bounded number of upper and lower unipotents and a diagonal unit. A diagonal unit is itself a product of a bounded number of such unipotents. Upper unipotents have integral diagonal matrices in this model and lower ones are their $S$-conjugates. Hence $(3m)^{k_0}W_g$ has integral entries for an absolute $k_0$, independently of $g$. The complex matrices are unitary. Applying (2) to $W_g h$ and adding the Manin symbols proves the claimed common denominator.

As $\sigma$ acts on the $r$th roots of unity by $k=N u_\sigma\bmod r$, one has $kQ(\bar u_\sigma^{-1}a)=Q(a)\bmod1$ and $k B(\bar u_\sigma^{-1}a,\bar u_\sigma^{-1}b)=B(a,b)\bmod1$. The Fourier prefactor lies in $M$. Thus $A_\sigma W_g=W_g A_\sigma$ for the true slash matrices (verify on $S,T$). In (2) the point at $\Omega\bar a/m$ goes to the one at $\Omega u_\sigma\bar a/m$. The resulting substitution gives (1) for each Manin symbol, hence for their common integral chain.

For the usual finite norm-similitude extensions to components, let $P_v h(a)=h(va)$. The above semilinear action commutes with each $P_v$, because $O/rO$ is commutative. Extending a fixed norm-one isotypic component by a character $\vartheta$ on the quadratic-unit group uses $P_v$ for $Nv=\det g$, an $\mathrm{SL}_2$-operator, and the scalar $\vartheta(v)^{\pm1}$ that compensates the choice of lift. Thus $A_\sigma$ takes that action to the one with $\vartheta^\sigma$, at the same $g$; the fixed low-place characters with values in $M$ are preserved. This statement only concerns determinant classes that are norms for the similitude being used.

**Consequence for a simultaneous cusp integral.** Suppose a collection $W$ of such rows is stable under $h\mapsto A_\sigma h$ for $\sigma$ fixing $M$. Let $x$ be a marked point and $c_0$ a cusp. Suppose a common integral homology chain $\gamma$ and an operator $T$ on $W$ from an integral correspondence satisfy
$$
             P_h(\gamma)=\Omega^{-1}\int_{c_0}^x 2\pi i\,\Theta_{Th}d\tau
                       \qquad(h\in W).
$$
For instance, torsion killed in the geometric quotient with connected kernel gives such a common cycle by lifting from the quotient homology lattice; no bound on its length is required. Suppose $d_h\le m^C$ clears the coefficients of $h$, as above. If the right sides for every row $A_\sigma h$ in this orbit are $O(m^{C'}e^{-\xi m})$ for fixed positive $\xi$, all vanish once $m$ is large (a bound $o(1/\operatorname{poly}(m))$ of the required exponent suffices). Indeed multiply by the common polynomial denominator. Its conjugates over $M$ all have absolute value less than one; the other embeddings are complex conjugates of these and have the same absolute values. The norm of a nonzero algebraic integer cannot have that property. This establishes simultaneous period vanishing with no dependence on the degree of the coefficient or torsion fields.

**Several components.** The argument is unchanged for a finite tuple of components with period $\sum_i P_{h_i}(\gamma_i)$ on a common integral homology vector $(\gamma_i)_i$, provided a single integer $d$ clears all the $h_i$ and the rows transform under $A_\sigma$ component by component. Indeed both (1) and the integral denominator hold before summing, independently of the number or size of the cycles. One may take the right side of the simultaneous relation to be a path on just one component. If the components are identified by norm similitudes, the preceding calculation with $P_v$ checks covariance for the same selected identifications after conjugating the character factors. This does not supply the homology relation itself or guarantee that the chosen space of differentials is closed under these identifications.
