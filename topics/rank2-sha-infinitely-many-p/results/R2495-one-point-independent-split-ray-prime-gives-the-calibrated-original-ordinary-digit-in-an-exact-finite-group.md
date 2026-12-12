# R2495 — One point-independent split ray prime gives the calibrated original ordinary digit in an exact finite group

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-one-point-independent-split-ray-prime-gives-the-calibrated-original-ordinary-digit-in-an-exact-finite-group.md)。以下保留全部证明正文。

# One point-independent split ray prime gives the calibrated original ordinary digit in an exact finite group

Let $E_1:y^2=x^3+1$, let $r=\alpha\rho$ be a sufficiently large strong split study prime, and work over the fixed old Galois field $F$ containing the two original coefficient rows, the markings and the isomorphisms for $225$ and $5625$. Both rows use the original coefficient embedding. Over the tame angular field $F_1/F$ put
$$
 U_S=e_1\sum_i d_{S,i}(v_*)f_i(P_{\zeta_r}),\qquad S=C,V,
$$
on the $\alpha$-primary point completion. These are the undivided genuine old numerator and reference on the same conductor-$r$ CM point. Write $e=r-1$ and $I_S$ for the original physical ordinary transforms.

There is a ray class specified **without either angular point** such that every degree-one prime in it gives the following reading. Its rational prime $q$ splits $F_1$ and the complete $r^2$-torsion field over $F$. With a compatible choice of places and coordinates,
$$
 \Psi_\alpha(\operatorname{Frob}_q)\equiv
 \Psi_\rho(\operatorname{Frob}_q)\equiv1+r^2\bmod r^3,\qquad
 q\equiv1+2r^2\bmod r^3 .
$$
In particular $E_1(\mathbf F_q)[r^\infty]\simeq(\mathbf Z/r^2)^2$. In its cyclic $\alpha$-primary factor, the reduction of $U_V$ is a generator and for a unique $s_q\in\mathbf F_r$ one has
$$
         \overline U_C=[r s_q]\overline U_V,\qquad
         \boxed{\quad \frac{I_C'(0)}{I_V(0)}\equiv-e s_q\bmod r.\quad}       \tag{1}
$$
Both reductions can be taken using arbitrary genuine global point representatives modulo $\alpha^2$ and projection to this finite factor. Thus the original angular reduction has order $r$ if $\lambda_r=2$ and equals zero if $\lambda_r>2$. One can choose
$$
                            \log q\ll_F r^2\log r .                        \tag{2}
$$
The construction also supplies a principal ideal specified before the angular readings whose exterior Frobenius sum gives the same digit.

## The two local characters and their common scale

Put $\vartheta=\Psi_\alpha(E_1)/\Psi_\rho(E_1)$, $\eta=[\bar\vartheta]$ its positive Teichmüller lift, and $W=T_\alpha E_1\otimes\eta^{-1}$ over $F$. Over this old field the two branches have exactly these same coefficients. Write $C_2=F(W/r^2)$ and $B_j=F(E_1[r^j])$. The finite tame descent of the actual rows gives classes on $F$ with coefficients $W$, restricting to the Kummer classes of $U_C,U_V$ on $F_1$. In this statement the common stabilizing unit $\rho^{-1}\sigma_{\rho^2}$ at the tame level has been removed. The [single-character ramification calculation](../notes/2026-12-12-weak-ramification-at-the-original-ordinary-place-in-one-cyclic-character-field-and-the-strict-ray-class-quotient.md) applies to either exponent-one point over $F$. Write $\phi_S$ for its unnormalized translation character modulo $r^2$ on $G_{C_2}$, with the same Tate generator. It is unramified away from $\alpha$, trivial locally above $\rho$, and has conductor exponent at most $r+2$ at every place over $\alpha$. Its class modulo $r$ has conductor exponent at most two there.

Fix $w$ above the original $\alpha$ place. On the local tame field $L=(F_1)_{v_*}$, $U_V$ generates the exponent-one connected point lattice. The [exact Abel readings](../notes/2026-12-11-the-shifted-ordinary-quotient-as-abel-logarithms-of-one-actual-family-of-cm-divisors-on-a-fixed-jacobian.md) give a scalar
$$
             t=\log(U_C)/\log(U_V)\in r\mathbf Z_r,\qquad U_C=[t]U_V
$$
in this lattice, the logarithm being injective there. Here multiplication by $t$ means the completed primary action. The local translation characters on $G_{(C_2)_w}$ consequently satisfy $\phi_C=t\phi_V$. Indeed this holds on the compositum with $L$ by the local Kummer equality. The remaining local extension is of degree prime to $r$, and the difference is a homomorphism to the cyclic $r^2$-torsion. In particular $\phi_C$ has conductor at most two at $w$, and $\phi_V\bmod r$ has conductor exactly two by the depth-zero first break there.

The [normalized ordinary comparison](../notes/2026-12-11-the-original-ordinary-tangent-in-the-fixed-companion-tate-line-of-a-global-system-of-quasi-canonical-points.md) gives
$$
              t=\frac{I_C(T_*)}{I_V(T_*)},\qquad
              T_*=(1+r)^{-1/e}-1,\qquad
              \frac{t}{r}\equiv-\frac1e\,\frac{I_C'(0)}{I_V(0)}
                        \pmod r,                                     \tag{3}
$$
since $I_C(0)=0$, $I_V(0)$ is a unit and $T_*/r\equiv-1/e$. This also identifies the residue field coordinate under a compatible unramified marking.

## Choosing the local unit before evaluating either point

Let $C_w=(C_2)_w$. Its inertia over $\mathbf Q_r$ is the order-$r$ group of principal cyclotomic digits and its residue degree is $d=\operatorname{ord}_{\mathbf F_r^\times}(u)$, where $u=\bar\Psi_\rho(\operatorname{Frob}_r)\ne1$. Indeed the full inertia covers the principal-unit factor of $W\bmod r^2$ and the residual character is unramified. Its cyclic decomposition group is the product of the inertia group and a complement of order $d$. Choose a uniformizer $\pi$ in the degree-$r$ totally ramified subfield fixed by that complement. In the residue field $k_w=\mathbf F_{r^d}$ choose any $\xi\ne0$ with $\xi^r=u\xi$ and lift it to $\mathcal O_{C_w}$. Such residues form a one-dimensional $\mathbf F_r$-line. More generally the normal basis theorem and $d\mid r-1$ show that each of the $d$ characters occurs once in $k_w$ under residue Frobenius.

On $U_w^1/U_w^2\simeq k_w$ via $1+\pi a$, the nonzero functional from $\phi_V\bmod r$ is equivariant into the line with Frobenius $u$, by local reciprocity and conjugation on the descended coefficient. It follows that it is nonzero on $1+\pi\xi$. This conclusion uses only the known local primitivity of the reference; the unit itself is chosen from the coefficient character without evaluating the reference or numerator.

One may also fix both next torsion digits. At $w$ the $\rho$ character is unramified. The last upper break of the new $\alpha^3$-torsion digit over $C_w$ is $r+1$: before this degree-$r$ wild layer the principal cyclotomic extension modulo $r^3$ has upper breaks $1,2$ over $\mathbf Q_r$, and the Herbrand inverse for the first wild layer sends $2$ to $1+r$. Unramified twists of the Tate character leave these inertia and break computations unchanged, as is also seen after unramified scalar extension. Principal units at $w$ already act trivially on $B_2$; the possible residual tame $\alpha$-factor has prime-to-$r$ order. Multiplying $1+\pi\xi$ by an element of $U_w^{r+1}$ can therefore prescribe any desired $\alpha^3$ principal digit. This adjustment leaves $\phi_C\bmod r^2$ and $\phi_V\bmod r$ unchanged.

At one place over $\rho$, $C_2/\mathbf Q_r$ has tame ramification index $e$. The $\alpha$ character is unramified, the last break of the $\rho^3$ digit is $2e$, and the second torsion is fixed by $U^{2e}$. Use one element of this group to prescribe the last $\rho^3$ digit without changing either angular reading, both of which are locally zero. Use the identity unit at every other place over $r$. Choose the two last digits to give $1+r^2$ on the two Tate lines for the *exterior* arithmetic Artin symbol; reversing both local reciprocity signs in the principal-idele relation simply changes which prescribed local digits realize them.

## One ray class and one rational prime

Use the ordinary ray modulus $\mathfrak m=r^3\mathcal O_{C_2}$. At $\alpha$ its local exponent is $3r$, and at $\rho$ it is $3e$, greater than all conductor exponents just used. Both angular translation characters belong to this ray class field. So does $B_3/C_2$: this abelian torsion extension is unramified away from $r$ over the fixed good-reduction field, and its local principal conductors are bounded by $r+2$ on the $\alpha$ side and $2e+1$ on the other side. The quotient $F_1/F$ is already included in $B_2/F$.

Choose $a\in\mathcal O_{C_2}$ with the prescribed residues of the above local units modulo $\mathfrak m$. Define the ray class by the exterior ideal $(a)$, which is coprime to $r$. Global reciprocity gives
$$
       \phi_C((a))=t\phi_V((a))\pmod{r^2},\qquad
                         \phi_V((a))\not\equiv0\bmod r .             \tag{4}
$$
Indeed only the marked place can contribute to these local symbols, and their common global Artin sign cancels. The optional two adjustments have no effect on (4). In particular the exterior ideal is nontrivial. The formula holds for its Frobenius sums, weighting each prime divisor by its valuation.

Let $\mathfrak q$ be any degree-one prime of $C_2$ in the specified ray class and $q$ its rational norm. Such primes exist, and [Thorner and Zaman, Theorem 1.1 and (1.3)](https://arxiv.org/pdf/1604.01750) give (2). Specifically apply their result to the entire abelian ray extension over $C_2$, using the full Galois group as the abelian subgroup. Its Hecke conductors divide $\mathfrak m$, $\log \mathrm N\mathfrak m=O_F(r^2\log r)$, $[C_2:\mathbf Q]=O_F(r^2)$ and $\log|\operatorname{disc} C_2|=O_F(r^2\log r)$ by the one-sided local conductor bounds. The degree-one condition is part of the definition in (1.3). A fixed exclusion of primes can be included by adjoining a fixed factor to the modulus and choosing the identity residues there, with the same bound.

These primes have the prescribed third-torsion action, trivial modulo $r^2$. The old field is Galois over $\mathbf Q$ and is split at $q$ after removing its ramified primes. The chosen degree-one prime splits in $B_2/C_2$, so every point and Tate coordinate used for the reductions is defined at the selected degree-one place of $F_1$. The Weil pairing gives the asserted congruence for $q$. The two precise valuations of Frobenius minus one give the stated $r$-Sylow subgroup of $E_1(\mathbf F_q)$.

Finally the finite-field Kummer evaluation on the $\alpha$ factor is a common isomorphism from its cyclic group of order $r^2$ to the translation target. More explicitly it sends a reduced point to $[(\pi_q-1)/\alpha^2]$ times the point, where $\pi_q$ is the CM arithmetic Frobenius, with reduction of torsion used for the identification. This follows by taking any division point and subtracting it from its Frobenius translate. The multiplier is a unit on the $\alpha$ factor and kills the other primary contribution. Equivalently use the ordinary finite-field Kummer isomorphism with full $\alpha^2$ torsion rational. Formula (4) therefore gives a generating reference and the point relation in (1), and (3) proves its exact calibration.

If an exterior sum rather than a prime is used, one can take $\max_\sigma|\sigma(a)|\ll_F r^{11/2}$. Indeed $\operatorname{rd}(C_2)\ll_F r^{3/2}$ by its pure principal inertia at $\alpha$ and tame inertia at $\rho$. The trace-dual covering estimate of [the quadratic-point construction](../notes/2026-12-12-a-quadratic-point-of-logarithmic-height-isolates-the-original-ordinary-place-in-the-global-root-discriminant.md) gives an integral representative of any class modulo $r^3$ of house $O_F(r^3\sqrt{[C_2:\mathbf Q]}\operatorname{rd}(C_2))$. Hence the prime factors of this ideal counted with multiplicity number $O_F(r^2\log r)$. At an arbitrary such prime the actual reduction formula can be applied after taking a prime above it in $C_2F_1$ and dividing the reading by the prime-to-$r$ residue degree. Neither the calibrated single-prime formula nor its exterior sum yet proves that $s_q$ is nonzero for infinitely many distinct study primes.
