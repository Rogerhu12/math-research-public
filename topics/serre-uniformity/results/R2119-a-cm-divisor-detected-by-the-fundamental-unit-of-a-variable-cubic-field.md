# A CM divisor detected by the fundamental unit of a variable cubic field

**Proved.** Let $F$ be a cubic field of signature $(1,1)$ with a unique place above two. Let $L$ be its $S_3$ closure and let $k$ be its imaginary quadratic resolvent. Let $p>67$ be unramified in $L$. Put
$$
 Y=X_{\mathrm{ns}}^+(p)\times_{X(1)}X_0(2),\qquad
 t=\lambda(1-\lambda),\qquad D=\operatorname{div}(t)/p,
$$
with normalized fibre product and the cuspidal class of
[the actual binary detection theorem](R2119-an-actual-nonzero-legendre-class-in-a-fundamental-eisenstein-quotient.md).
Choose the real embedding of $F$ and a fundamental unit $\epsilon_F>1$ there.

There is an explicit degree-zero divisor $Z_{\mathrm{CM}}$ on $Y$, defined over $F$ and supported on CM points, for which
$$
              t(Z_{\mathrm{CM}})
                      =\pm\epsilon_F^{\,\pm12e w_c h_F}.           \tag{1}
$$
Here $h_F$ is the ordinary class number, $w_c$ is the number of units in a specified imaginary quadratic order $\mathcal O_c$, and $e$ is a positive integer prime to $p$.

In particular, if $p\nmid h_F$, its actual pairing with $D$ is nonzero. Some fundamental Eisenstein newform $f$ of exact level $2p^2$, $a_2=1$, $w_{p^2}=1$ then has a nonzero standard CM component over $L$. For this $f$ the standard component has multiplicity exactly one, by
[the localized class-group rank bound](R2119-split-steinberg-local-conditions-and-localized-class-group-rank-bounds.md).
Every actual two-division standard divisor over this same $L$ projects to that $K_f$-line.

For an original exceptional curve over $\mathbf Q$ with this two-division field and with nonintegral $j$, the actual projection on this chosen $f$ is nonzero. For integral $j$ it is allowed to be zero. No assertion of common support for every constituent of the completed Eisenstein algebra is made.

The construction works whether $p$ splits or is inert in $k$. It permits the ring class trace degree to be divisible by $p$.

## 1. The primitive ring class character

Let $\psi$ be either nontrivial character of
$\operatorname{Gal}(L/k)\simeq C_3$, viewed as an idele class character by reciprocity. Rational ideles lie in its kernel. Complex conjugation fixes each such idele and acts by inversion on $C_3$, so its value on a rational idele equals its own inverse and must be one.

Choose the minimal positive integer $c$ for which $\psi$ factors through the class group of
$$
                         R=\mathcal O_c=\mathbf Z+c\mathcal O_k.
$$
This follows locally from openness of the character and its triviality on the rational ideles. Write $H_c$ for the corresponding ring class field. Then
$$
                  L\subset H_c,\qquad p\nmid cD_k.
                                                                  \tag{2}
$$
The last assertion follows from unramifiedness of $L$ at $p$ and the minimality of the conductor. Label the three fibres of
$\operatorname{Pic}(R)\to C_3$ by $0,1,2$, so inversion exchanges $1$ and $2$. They have the same cardinality.

There are two possible local cases at two. If $F$ is unramified there, it has residue degree three. Frobenius on its three embeddings is a three-cycle, so two splits in $k$ and a prime $\mathfrak l\mid2$ has nontrivial $\psi(\mathfrak l)$. In this case $2\nmid c$.

Otherwise two is totally ramified in $F$. This ramification of degree three is tame. Frobenius acts on the cubic inertia by squaring, so the quadratic resolvent is the unramified quadratic field at two. Thus two is inert in $k$, and $\psi$ is ramified there, giving $2\mid c$.

## 2. The CM two-isogenies

For each proper invertible $R$-ideal class $A$, choose an ideal lattice
$\Lambda_A\subset\mathbf C$ representing it, and put $E_A=\mathbf C/\Lambda_A$.

In the split case at two choose a horizontal two-isogeny using
$$
                         \Lambda'_A=\mathfrak l^{-1}\Lambda_A.
$$
Its index over $\Lambda_A$ is two. Choose the fibre labels so that its target class has index $i+1$ when $A$ has index $i$.

In the ramified cubic case use the ascending two-isogeny
$$
                         \Lambda'_A=\mathcal O_{c/2}\Lambda_A.
$$
Its index is also two. The inclusion gives the canonical subgroup whose quotient raises the CM order to $\mathcal O_{c/2}$.

The main theorem of complex multiplication transports these lattice inclusions under the ideal class action. The resulting points $P_A$ on $X_0(2)$ are defined over $H_c$ and form its class-group orbit over $k$. One reference for the ideal action on CM isogenies is B. Gross, *Heegner points on X₀(N)* (1984), §3, pp. 88–90. The ascending inclusion is preserved by the same ideal transport.

Set
$$
                         U_i=\prod_{A\text{ in fibre }i}t(P_A).
                                                                  \tag{3}
$$
These products belong to $L$ and are cyclically conjugate over $k$.

## 3. Lifting the same divisors to the nonsplit p-level

Choose one $\operatorname{Gal}(\overline{\mathbf Q}/k)$-orbit of nonsplit-normalizer $p$-markings above the orbit of the $P_A$. Every $P_A$ has the same number $e$ of lifts in this orbit.

Over $H_c$ all CM endomorphisms are rational. By (2), the projective action on $p$-torsion lies in
$$
                       (R/pR)^\times/\mathbf F_p^\times,
$$
whose order is $p-1$ or $p+1$. Automorphism stabilizers of the coarse CM point only reduce orbit sizes. Thus
$$
                                  p\nmid e.                       \tag{4}
$$
This argument includes split $p$ and does not require a canonical nonsplit CM marking.

Let $Z_i$ be the sum of these lifts over the classes in fibre $i$. It is an effective divisor over $L$, and
$$
                               t(Z_i)=U_i^e.
$$
Let $\iota$ be the complex conjugation fixing the chosen real cubic field $F$. Define
$$
                         Z_{\mathrm{CM}}=(1+\iota)(Z_0-Z_1).
                                                                  \tag{5}
$$
It has degree zero, is defined over $F$, and satisfies
$$
                t(Z_{\mathrm{CM}})
                         =N_{L/F}(U_0/U_1)^e.                     \tag{6}
$$
All sums in (5) are integral divisor sums. We do not divide by the orbit cardinality or by $[H_c:L]$.

## 4. The primitive zeta identity, including primes of the conductor

For a lattice $\Lambda$ put
$$
 \begin{aligned}
 E_\Lambda(s)&=\sum_{0\ne x\in\Lambda}
               \left(\frac{\operatorname{covol}(\Lambda)}{|x|^2}\right)^s,\\
 G(\Lambda)&=\log\!\left(
              \operatorname{covol}(\Lambda)^6|\Delta(\Lambda)|\right).
 \end{aligned}
$$
Normalize the lattice discriminant by
$\Delta(\mathbf Z+\tau\mathbf Z)=(2\pi)^{12}\eta(\tau)^{24}$.
The first Kronecker limit formula and the Epstein functional equation give
$$
             E'_{\mathbf Z+\tau\mathbf Z}(0)
                 =-\log\!\left((2\pi)^2\operatorname{Im}\tau
                                         |\eta(\tau)|^4\right),
       \qquad G(\Lambda)=-6E'_\Lambda(0).                           \tag{7}
$$
See C. L. Siegel, *Lectures on Advanced Analytic Number Theory* (1961), Chapter I, §1, Theorem 1, and §5.

For $\operatorname{Re}s>1$, identify a nonzero $x\in\Lambda_A$ with the integral invertible ideal $x\Lambda_A^{-1}$. Each such ideal has $w_c=|R^\times|$ generators in this identification. One obtains
$$
 \sum_{A\in\operatorname{Pic}(R)}\psi(A)E_{\Lambda_A}(s)
       =w_c\left(\frac{c\sqrt{|D_k|}}2\right)^s L_k(s,\psi^{-1}).
                                                                  \tag{8}
$$
We verify that the right side is the primitive Hecke $L$-function, without extra factors at $c$.

At $\ell^a\Vert c$, write
$$
 R_a=\mathbf Z_\ell+\ell^a\mathcal O_{k,\ell},\qquad U_a=R_a^\times.
$$
Integral invertible local ideals have the form $xR_a$ for
$x\in R_a\cap k_\ell^\times$, modulo $U_a$. Units give the constant term one. Every nonunit belongs to $\ell R_{a-1}$. The group $U_{a-1}/U_a$ acts freely on these remaining cosets and preserves their norms. Minimality of $c$ makes $\psi$ nontrivial on this group. Each such orbit therefore has character sum zero. The entire nonunit part of this local ideal series cancels, giving precisely the primitive factor one. This works at split, inert and ramified conductor primes. At primes not dividing $c$ the usual ideal Euler factors apply.

The calculation begins in the region of absolute convergence. Both sides of (8) then continue to zero. Conjugation preserves norms and inverts the cubic character, so
$$
                    L_k(s,\psi)=L_k(s,\psi^{-1}).
$$
Artin induction for the non-Galois cubic field gives
$$
                              \zeta_F(s)=\zeta_{\mathbf Q}(s)L_k(s,\psi).
$$
The class-number formula at zero, with signature $(1,1)$ and only two roots of unity, gives
$$
 \zeta_F(s)\sim-\frac{h_FR_F}{2}s,\qquad
 \zeta_{\mathbf Q}(0)=-\frac12,\qquad R_F=\log\epsilon_F.
$$
Consequently
$$
                         L_k(0,\psi)=0,\qquad
                         L'_k(0,\psi)=h_FR_F.                      \tag{9}
$$

Put
$$
                        H_i=\sum_{A\text{ in fibre }i}G(\Lambda_A).
$$
Conjugating lattices preserves $G$ and inverts the class group, so $H_1=H_2$. Differentiate (8), use (7), and use the vanishing in (9). We obtain the exact equality
$$
                              H_0-H_1=-6w_c h_FR_F.                \tag{10}
$$
In particular no factor $[H_c:L]$ appears in this Fourier coefficient.

## 5. From the discriminant ratio to the actual cubic unit

For each of the two-isogenies in §2,
$$
                    \log|t(P_A)|
                       =G(\Lambda_A)-G(\Lambda'_A)+C_2,            \tag{11}
$$
where $C_2$ is independent of $A$. Reversing the common cusp convention changes the sign and an additive constant, which only inverts the final unit.

For a direct normalization, take source lattice $\mathbf Z+\tau\mathbf Z$ and target $\tfrac12\mathbf Z+\tau\mathbf Z$. The parameter satisfying
$j=256(1-t)^3/t^2$ is
$$
                       t=-2^{-8}\left(\frac{\eta(\tau)}{\eta(2\tau)}\right)^{24}.
$$
The covolumes differ by a factor two. Substitution into the definition of $G$ proves (11), with a fixed power-of-two constant.

In the horizontal case, (11) gives
$$
                       \log|U_i|=H_i-H_{i+1}+C.
$$
Since $H_1=H_2$,
$$
                       \log|U_0/U_1|=H_0-H_1.                    \tag{12}
$$
In the ascending case, the natural map
$\operatorname{Pic}(\mathcal O_c)\to\operatorname{Pic}(\mathcal O_{c/2})$
is surjective. The character $\psi$ is nontrivial on its kernel by the minimality of $c$. Each of its three character fibres therefore maps with the same multiplicity onto the lower class group. The target-lattice sums in (11) cancel in the difference of fibres zero and one. This gives (12) in this case as well.

Every $j(P_A)$ is an algebraic integer. The equation
$$
                      256(1-t)^3-j(P_A)t^2=0
$$
and its reciprocal have leading coefficients which are units away from two. Thus every $t(P_A)$, and every $U_i$, is a two-unit.

Let
$$
                              V=N_{L/F}(U_0/U_1).
$$
Its absolute norm is one, since $U_0$ and $U_1$ are conjugate over $k$. Since $F$ has only one dyadic place, the only possible nonzero finite valuation of this two-unit is forced to vanish by its norm. Thus $V$ is an ordinary unit.

At the chosen real embedding,
$$
                  \log|V|=2\log|U_0/U_1|
                            =\pm12w_c h_FR_F.
$$
The unit rank of $F$ is one, so
$$
                             V=\pm\epsilon_F^{\,\pm12w_c h_F}.
$$
Together with (6), this proves (1). It accounts explicitly for every possible factor divisible by $p$.

## 6. Nonzero detection and a rank-one CM component

Suppose $p\nmid h_F$. The roots of unity in $F$ have order two, and $p$ is prime to $12e w_c h_F$. Formula (1) is consequently nonzero in $F^\times/F^{\times p}$. It stays nonzero in $L^\times/L^{\times p}$ because $[L:F]=2$.

The sum of $Z_0-Z_1$ under $\operatorname{Gal}(L/k)$ is zero. Its symmetrization in (5) therefore lies in the rational standard component. Both the trivial and sign representations of $S_3$ are fixed by its order-three subgroup.

The integral old-part argument in the binary detection theorem places $D$ in the dual of the $2$-new quotient. Pairing (5) with $D$ gives exactly (1). Its nonzero completed Eisenstein projection cannot be torsion. The same $\mathfrak m$-socle argument applies, using a good prime whose Frobenius is a three-cycle on $L$ and is one modulo $p$. Hence some characteristic-zero constituent has a nonzero standard CM component.

The finite-type argument gives a fundamental form $f$ of exact level $2p^2$, with the two Atkin–Lehner signs stated above. Since $p\nmid h_F$, the localized $p$-class group also vanishes. The rank bound gives standard multiplicity at most one, and the nonzero CM component makes it exactly one.

Let an original exceptional curve have two-division field $L$. Its actual standard divisors project to this same standard component. After a choice of standard identification, their projection is a $K_f$-multiple of the CM vector.

If $j(E)$ is nonintegral, this multiple is nonzero by
[the whole-augmentation theorem at a true pole](R2119-the-whole-augmentation-of-the-original-small-lines-on-each-individual-mixed-new-quotient.md).
That theorem applies to every individual exact-level $2p^2$ newform with $w_{p^2}=1$, so it applies to the $f$ selected by the CM construction. Its proof uses the integral formal immersion of Darmon–Merel, Lemma 8.2, and all actual two-line branches. Thus this application needs no further common-support hypothesis.

For integral $j$, this argument allows a zero projection on the chosen $f$. The earlier nonzero detection theorem can select a different Eisenstein constituent.

## 7. The remaining integral issue

The facts that each characteristic-zero constituent has standard multiplicity at most one and that the unit target is one-dimensional do not by themselves prove that two detected divisors have common characteristic-zero support.

For example, consider the local reduced order
$$
        \mathcal T=\{(x,y)\in\mathbf Z_p^2:x\equiv y\pmod p\}
$$
acting coordinatewise on $\mathcal N=\mathbf Z_p^2$. Each of its two characteristic-zero components has rank one. The map
$$
                  \mathcal N\longrightarrow\mathbf F_p,\qquad
                         (x,y)\longmapsto x+y\bmod p
$$
is $\mathcal T$-linear for the common residual character. It is nonzero on both $(1,0)$ and $(0,1)$, even though their characteristic-zero supports are disjoint.

Thus a common-support assertion would require further information about the actual integral Hecke module, such as its being generated by the CM class at the maximal ideal, or preservation of this particular $D$ in every required optimal quotient. Neither property is assumed here.

Formula (1) is an exact identity for the specified divisor representative. It is not an asserted lower bound for a Néron–Tate height. The varying class groups, the integral common-support question, and the uniform bounds needed at all possible denominator primes remain open.

## Sources

* B. Gross, *Heegner points on X₀(N)* (1984), §3, pp. 88–90. [Paper](https://wstein.org/papers/bib/gross-heegner_points_on_X0N.pdf).
* C. L. Siegel, *Lectures on Advanced Analytic Number Theory* (1961), Chapter I, §§1 and 5. [TIFR edition](https://mathweb.tifr.res.in/Documents/Publications/Lectures/tifr23.pdf).
* H. Darmon and L. Merel, *Winding quotients and some variants of Fermat's Last Theorem* (1997), Lemma 8.2. [Author manuscript](https://perso.imj-prg.fr/loic-merel/wp-content/uploads/merel-pub/winding.pdf).
