# Strict decrease in the order on many mixed conductors from a higher elementary divisor of the single trace kernel

Let $E:y^2=x^3+225$ and $F=\mathbf Q(\sqrt{-11})$. Use an admissible initial prime $i$ as in [the single trace-kernel calculation](2026-12-10-the-full-finite-group-of-the-single-trace-kernel-at-order-two-and-the-vanishing-test-for-its-asymmetric-cubic.md). In particular $p>5$ is sufficiently large, $\Sha(E/\mathbf Q)[p]\ne0$, $p\parallel\ell_i+1$, the rational row is nonzero and the fixed negative-twist generator is primitive at $\ell_i$. Write $b$ for the uniformizer order of the nontorsion trace $R_i$ and assume $2\le b\le p-3$. Write $z=\sigma_i-1$ and $\mathcal O=\mathbf Z_p[\zeta_p]$. The usual group of the trace kernel $H_i/F$ is finite; let $e$ be the largest elementary-divisor length of $\Sha(H_i/F)[p^\infty]$ over $\mathcal O$. The single-prime calculation shows that the number of these divisors is $\dim\operatorname{Sel}_p(E/\mathbf Q)-2$, and that $2\le e\le b$, with $b,e$ even.

There are infinitely many new primes $j$ at which the actual mixed traces satisfy
$$
  \#\{a\in\mathbf F_p^\times:
                      b_{ij,a}\le b+2-e\}\ \ge p-2-b .              \tag{1}
$$
The order of a torsion trace is taken to be infinite. In particular $e\ge4$ gives a strict decrease by at least two on every counted conductor. When the initial shifted estimate is $b<(p-1)/2$, at least half the nonzero slopes, up to an absolute additive constant, undergo this decrease. At $e=2$ the bound gives preservation. Both the initial elementary divisors and the mixed orders in (1) concern the actual points and the usual local conditions.

## A finite lift selected by the elementary divisor

Let $S^i$ be the positive single switched residual Selmer group, and $x_i$ the nonzero class of the primitive point $R_i/z^b$. Choose $t\in S^i$, independent of $x_i$, lifting to the usual $z^e$-Selmer group. Such a vector exists by the definition of the largest finite elementary divisor, since the divisible residual line is the line of $x_i$. Choose a global finite lift and project by conjugation to the eigenspace containing its residual vector. Its second coefficient is the single-prime cochain $Y_i(t)$ with $dY_i(t)=-\chi_i\cup t$. This coefficient is unique locally on the row where $t$ vanishes, since the switched negative Selmer group at this one prime is zero.

As in the single-prime calculation one can take infinitely many auxiliary $j$ with $p\parallel\ell_j+1$, nonzero reduction of the negative-twist generator, and
$$
        L_j(t)=0,\qquad L_j(x_i)\ne0,\qquad
                Y_i(t)(\operatorname{Fr}_{F,j})\ne0 .
$$
Use independent positive translations for the first two prescriptions and the commutator of the additive character $\chi_i$ with a translation on $t$ for the third. The second coordinate at $j$ is in the opposite elliptic Frobenius line. The new ring class extension can be required split at the old bad and study places. Independence of $L_i,L_j$ already on the two rational points is unnecessary for this choice.

Let $U$ be the complete trace of the two-prime point to $D_iD_j$. Its two cyclic norms are zero. The finite cyclic identity is $pU=\sum_{a\ne0}R_a$ in the completed lattice, where $D_a$ is fixed by $\sigma_i\sigma_j^a$ and $R_a$ is its trace. Write $z_j=\sigma_j-1$. On the $j$-norm-zero lattice $D_1^{(j)}=p/z_j$. We therefore have, as an identity of rationalized point lattices,
$$
                           D_1^{(j)}U=\sum_{a\ne0}R_a/z_j .          \tag{2}
$$
Every use of an individual quotient on the right below is after its integrality has been checked.

## Removing the exceptional slopes inside the same cocycle

Put $B=b+2-e$. Suppose the left set in (1) has size $s\le p-3-b$ and denote this set by $I$. Take the integral operator $P=\prod_{a\in I}(\sigma_i\sigma_j^a-1)$ on the actual points. It kills $R_a$ on every removed line. On each remaining line all factors are associates of $z$, and $z_j$ is also an associate of $z$ there. Indeed $\sigma_i=\sigma_j^{-a'}$ on the line $a'$ and $a-a'\ne0$ for all $a\in I$. Each nonzero surviving $R_{a'}$ is divisible by $z^{B+1}$ in its own norm-zero lattice. Equation (2) thus proves that
$$
                            C=P D_1^{(j)}U/z^{B+s}
$$
is integral in $H_i(D_j)\otimes\mathbf Z_p$. All of the summands of its displayed expression are there: their $i$-norm vanishes by the nonzero slopes, and the old kernel is saturated in the completed Mordell–Weil group. Define the cyclic correcting cocycle by
$$
                 \phi(\sigma_j)=pPU/z^{B+s+e}
                              =pPU/z^{b+2+s}.
$$
It is integral because $p$ has old uniformizer order $p-1$ and $b+2+s\le p-1$. Its $j$-norm vanishes; multiplying by $z^e$ gives the coboundary of $C$. The descent $gY-Y-\phi(g)$ for $z^eY=C$ defines a class in $H^1(F,H_i[z^e])$. It is finite at every place other than $j$, by local splitting or unramified descent on the good abelian scheme, as in the single-prime calculation.

At $j$, reduction of $H_i$ on the $p$-part over the ramified $j$-extension is the split sum-zero product $(\mathcal O/p)^2$. Inertia acts trivially on the reduction of the actual upper point and of its translates. The operator $D_1^{(j)}$ reduces to the scalar $p(p-1)/2$, which kills the residue $p$-group. Hence $z^{B+s}C$ has zero reduction and $C$ has locally a $z^e$-division since $B+s+e\le p-1$. The singular value of the descended class is the reduction of $-pPU/z^{b+2+s}$. To cancel the factors in this expression **before** specializing a division, write the integral operator as $(p/z^{b+2+s})P$. Reduction is functorial for this integral old cyclotomic endomorphism. The operator $P$ becomes $z^s$ on the whole vector of old translates, while the point becomes $g_j\operatorname{Fr}_{\ell_j}R_i$ with $g_j=(\ell_j+1)/p$. Commuting the integral polynomial in $z$ with $z^s$ gives the singular value
$$
                    s_j=-g_j\operatorname{Fr}_{\ell_j}
                                      \operatorname{red}_j(pR_i/z^{b+2}).
$$
In particular $z^2s_j=0$ and $zs_j=\operatorname{Fr}_{\ell_j}x_i(\operatorname{Fr}_{F,j})$ is nonzero in the positive elliptic line. The identity uses squared Frobenius $[-\ell_j]$ and the ordinary Kummer numerator $pR_i/z^{b+1}$ for the primitive class.

Pair this global descent with the chosen true finite $z^e$ lift of $t$, using the isogeny Weil pairing and the cyclic identification of the dual quotient. At $j$ the latter is unramified. Its Frobenius value is $\bar z v$, where $\bar z=\sigma_i^{-1}-1$ and the top coefficient of $v$ is a nonzero multiple of the negative value of $Y_i(t)$, since $L_j(t)=0$. Adjointness transfers $\bar z$ to $zs_j$. The elliptic Weil pairing is nonzero on these two nonzero opposite lines. This gives a nonzero local invariant at $j$, whereas the finite conditions at all other places have zero pairing. Global reciprocity contradicts the assumed bound on $s$ and proves (1).

In dimension four, if the normalized cubic in [the common determinant formula](2026-12-10-one-determinant-for-the-three-prime-heegner-classes-and-the-top-divisors-of-the-single-prime-quotients.md) has nonzero scalar, one has $e=b$ at every initial conductor under consideration. Formula (1) then gives the absolute bound two on its counted mixed conductors. In the absence of this cubic input, (1) still rules out loss-free mixing whenever the initial finite group has a cyclic summand of length at least four.