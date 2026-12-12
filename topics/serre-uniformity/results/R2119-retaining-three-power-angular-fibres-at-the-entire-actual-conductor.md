# Retaining three-power angular fibres at the entire actual conductor

**Theorem (proved).** Use either the actual [norm-seven setting](R2119-an-unbounded-conductor-exclusion-from-the-norm-seven-pairing-of-ternary-periods.md) or the [Hurwitz setting](R2119-unbounded-products-in-the-hurwitz-pairing-including-the-wild-ternary-lattice.md). Require the conductor away from $6p$ to be cubic on local units at every prime in it, with no Frobenius restriction. Write $\theta=\chi\psi_3$ for the prime-to-three and three-primary parts of the actual product, $N=p+1$, $P=3^{v_3(N)}$. The prime-to-three part factors through the order of conductor $p$; denote its angular character by $\kappa$ and its order by $d$. Let $B=3^b\mid P$, $b\ge1$, and
$$
                   \nu=\psi_3^B,\qquad H=\operatorname{ord}\nu .
$$
Then $\nu$ factors through the ring class group at conductor $p$. Write $\varrho$ for its angular character there and use compatible inversions in the angular conventions. One has
$$
                        3\mid g_0=\frac{N}{dH},\qquad g_0\le108B.     \tag{1}
$$

Fix a principal type $\alpha$ of order greater than four. For each primitive $a\bmod d$ and each fixed unit $u_0\bmod B$ congruent to one modulo three, use the actual angular exponents reducing to $a$ modulo $d$ and $u_0$ modulo $B$. In the initial pairing one may use all $H$ columns given by the angular functions
$$
   w_{a,i}(x)=\alpha(\mathrm{Nm}(x))\kappa(x)^a
                        {\bf1}_{\varrho(x)=\zeta_H^i},
                          \qquad i\in\mathbf Z/H,                    \tag{2}
$$
where the indicator denotes a test of the **original** cyclic label, retained as zero or one in characteristic three. For $H=1$ this is the unrestricted function. Take the inverse model on the right with the same kind of indicators and possibly a different unit $v_0\equiv1\bmod3$ modulo $B$.

More precisely, form the reduced initial matrix by the original maximal unit averages with (2), the same insertion $T_7$ or the unmarked polynomial at three, and the original divided pairing. Its rank on any such two collections of columns is at most
$$
 \#\{\text{systems incident to an allowed exponent on both sides}\}
                                    +e_\alpha ,                      \tag{3}
$$
where incidence means the actual joint vanishing of the two cited proofs. Here $e_\alpha$ counts the complex eigenlines in the left model failing the simultaneous inversion test at one or more actual conductor primes, as in [the compulsory multiplicity theorem](R2119-nearly-quadratic-compulsory-singular-multiplicity-at-every-small-three-part-level.md). There is no multiplier $H$ or number of exponents in this error.

## 1. Fourier inversion before reduction

Away from $p$ every local unit character of the product has exponent dividing three: this is the assumption at the extra primes, the stated dyadic matching, and the local computation at three of [the wild ternary proof](R2119-ordered-poles-with-a-wild-ternary-character-and-both-inert-dyadic-types.md). At $p$ the local order of the product has index at most $108$ in $N$. Since $K=\mathbf Q(\sqrt{-3})$ has class number one, characters at conductor $p$ are read on $T/S$ where $S$ is the order-three group of units modulo signs. These facts prove the factorization, the equality of local and global orders for $\chi,\nu$, and (1).

Take $u_0$ as an integer lift. The full list of characters for the two fixed congruences on the left is, without repetition,
$$
                     \chi^a\psi_3^{u_0}\nu^j,\qquad 0\le j<H .
$$
Indeed the unit exponent modulo the prime-to-three part of $N$ lifting $a$ can be chosen independently of the three-primary exponent $u_0+Bj$. The low cubic lines are fixed throughout. Form the Fourier combinations $H^{-1}\sum_j\zeta_H^{-ij}Z_j$ of the **genuine integral columns** of the full conductor. At every term of the marked sum the dependence on $j$ is exactly a value of $\nu^j$. Thus each term after combination is the original term for $j=0$ multiplied by an indicator. In particular these combinations are integral, even at three. This argument concerns actual sums, not division of reduced vectors.

In detail use the same coarse base classes as in the two pairing proofs, represented by local units at the base conductor and identity elsewhere, with fixed local conductor lattices. The character $\nu$ is unramified there and trivial on these units. All its variation is on the angular function at $p$, before transporting by a quaternion representative. The indicator there is exactly (2); it is transported with that function. A change of representatives gives the equivalent indicator of the full class by the character identity. If the base order is maximal the stabilizer unit quotient is $S$, and $\nu$ kills $S$. Thus one can take the orbit without repetition before Fourier inversion. The marked unipotent eigenvector at three, if present, and the dyadic type are unchanged by $j$. The same calculation on the right uses opposite powers in the inverse transform so the indicators have the same convention. These integral columns in characteristic zero are supported within the union of the corresponding good systems, by linearity. This does not assert separate vanishing for any one of the indicators.

## 2. Recurrence on the fibre coordinates

After reduction the remaining three-power phases become one. Write $Z_i(m)$ for the resulting sums at an intermediate product $m$ of extra primes, with (2). They are defined using the same transports and the already fixed base depth at three. At a split prime $q$ to be inserted let $z=\bar\chi(\mathfrak q)$ and $\nu(\mathfrak q)=\zeta_H^r$. The recurrence on the $H$ columns, for a cyclic shift $S_r$ of the labels with the corresponding reciprocity convention, is
$$
               Z(mq)=(T_q-z^a S_r-z^{-a} S_{-r})Z(m).                \tag{4}
$$
At an inert prime the factor is just $T_q$. To verify this prior to any reduction one can use the unramified-at-extra-primes characters $\chi^a\nu^j$ in the initial unmarked angular calculation, keeping the residue character at the division prime three in the norm-seven case. Horizontal neighbours multiply those angular terms by $z^a\zeta_H^{jr}$ and its inverse with $z$ lifted. Fourier inversion gives the shifts. Equivalently the two horizontal ideal actions translate the indicator by opposite labels. The descending fibres give exactly the next sums: at maximal base order they are free triples under $S$ as in §3 of [the inversion theorem](R2119-simultaneous-residual-inversion-at-almost-all-primes-outside-a-sparse-set-of-levels.md), and the indicators are invariant on these triples. At positive base depth the units are only signs. In the Hurwitz marked calculation this unmarked computation is in the reduced fixed line, interchanging lines at inert insertions exactly as in that proof. The indicators change none of the determinant classes. This proves (4) on the genuine reductions. The initial columns lift into the invariant lattices by the stabilizer adjustment in §1 of [partial inversion](R2119-preserving-the-two-pairing-exclusions-through-nearly-linearly-many-cubic-primes-at-every-level.md), unchanged since the indicators kill $S$-ambiguity.

On a good primary summand the reduced operator (4) is invertible. Indeed $S_r-1$ is nilpotent in characteristic three, and the scalar eigenvalue of $T_q-z^a-z^{-a}$ on that summand is nonzero. The nilpotent parts commute. The inverses are polynomials in shifts and Hecke operators; unlike separate scalar inverses they may mix all $H$ columns at a fixed $a,u_0$. Such mixing never leaves the stated union of supports. The inert case needs no shift. Projection away from all failing primary components and integral lifting therefore recover the good part of the initial pairing. The removed part costs at most $e_\alpha$ in total by the dimension argument in §3 of the compulsory multiplicity proof. This proves (3).

At the ramified three the unmarked Hurwitz initial polynomial remains the same: the class of the ramified prime squares to a rational principal ideal, hence has trivial image under the odd-order $\nu$. Thus its horizontal action has no fibre shift. The upward and descending coefficients are unchanged because $S$ acts trivially on the labels. In particular all calculations of the initial matrix may use the separate indicators (2) with exactly the normalization of the cited pairing proofs.
