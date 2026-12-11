# A shared fundamental Eisenstein factor for the original binary detection and every real quadratic field with one dyadic place and class number prime to p

Let $p>67$, let $Y$ be the compact normalized product of $X_{\rm ns}^+(p)$ with $X_0(2)$ and put
$$
                    t=\lambda(1-\lambda),\qquad D=\operatorname{div}(t)/p .
$$
Use the order-$p$ class and Eisenstein ideal of [the binary detection theorem](R2119-an-actual-nonzero-legendre-class-in-a-fundamental-eisenstein-quotient.md). Let $F$ be **any real quadratic field** with a unique dyadic place and unramified at $p$. Write $h_F$ for its ordinary class number and $\epsilon_F>1$ for a fundamental unit in a chosen real embedding.

**Theorem.** There is an integral CM divisor $Z_F$ of degree zero on $Y$ over $F$, anti-invariant under the nonidentity automorphism of $F$, with
$$
                   t(Z_F)=\pm\epsilon_F^{\pm 8 e w_c h_F},            \tag{1}
$$
where $w_c\in\{2,4,6\}$ is the unit count of an imaginary quadratic order and $e$ is prime to $p$.

Suppose $p\nmid h_F$. For any original non-CM exceptional curve with $S_3$ two-division field and nonzero Legendre detection, some fundamental Eisenstein newform $f$ of exact level $2p^2$, with $a_2=1$, $w_{p^2}=1$, simultaneously has the two nonzero projections

* the original standard two-division component,
* the quadratic component of $Z_F$ over $F$.

For this same $f$, the rank over $F$ is exactly one over $K_f$, all in the quadratic character. Its $\mathfrak p$-primary Tate–Shafarevich group over $F$ vanishes on the oriented representative of [the split Steinberg bound](R2119-split-steinberg-local-conditions-and-localized-class-group-rank-bounds.md). Without an original curve there still exists such a factor detecting $Z_F$ with this rank and vanishing assertion.

If $p^2\nmid 2^{p-1}-1$, **one fixed factor works for all such $F$ and all the indicated original curves**. In general the assertion is for each pair of detections. For instance $F=\mathbf Q(\sqrt2),\mathbf Q(\sqrt3),\mathbf Q(\sqrt5),\mathbf Q(\sqrt6)$ are all allowed for every $p>67$. The field $\mathbf Q(\sqrt5)$ uses the inert case at two. The construction does not require $p$ inert in any specified imaginary quadratic field.

## 1. One fixed auxiliary quadratic character

Set $k_0=\mathbf Q(\sqrt{-3})$, $B=Fk_0$ and let $k$ be its other imaginary quadratic field. Let $\psi$ be the nontrivial quadratic character of $B/k$. It is the norm pullback of the Dirichlet character of $k_0$, so is trivial on rational ideles. It factors through the ring class group of $R=\mathbf Z+c\mathcal O_k$ for $c=1$ or $3$. Indeed away from three it kills local units, and at three it kills $\mathbf Z_3^\times(1+3\mathcal O_{k,3})$ by the norm description. Use the minimal $c$. This includes the possibility that $3$ is ramified in $F$. We have $p\nmid cD_k$.

If two is inert in $F$, then it splits in $k$ since it is also inert in $k_0$. If it ramifies in $F$, it ramifies in $k$. In either case a prime $\mathfrak l$ of $R$ above two has norm two, is invertible, and
$$
                            \psi(\mathfrak l)=-1 .                     \tag{2}
$$
For each class $A\in\operatorname{Pic}(R)$ take an ideal lattice $\Lambda_A$ and the horizontal binary isogeny to $\mathfrak l^{-1}\Lambda_A$. Label its $X_0(2)$ point by $P_A$. The main theorem of complex multiplication gives the class group action on these points, just as in §2 of [the cubic unit construction](R2119-a-cm-divisor-detected-by-the-fundamental-unit-of-a-variable-cubic-field.md). The ramified case uses the unique prime of norm two with exactly the same ideal transport.

Lift the orbit by taking one $G_k$-orbit of marked points of $Y$ above it, and write $\widetilde P_A$ for the sum of the lifts above $P_A$. There are $e$ such lifts in each fiber with $p\nmid e$. Indeed over the ring class field all CM endomorphisms are rational, and the projective action then factors through the split or nonsplit torus of order $p-1$ or $p+1$, as in §3 of the cubic construction. Automorphisms can only reduce orbit sizes by taking quotients. Define
$$
         Z=\sum_A\psi(A)\widetilde P_A,\qquad
         Z_F=(1+\iota) Z
$$
with $\iota$ complex conjugation fixing $F$. The degree of $Z$ is zero and it is defined over $B$, transforming by $\psi$ over $k$. As $B/\mathbf Q$ is biquadratic, the second divisor is defined over $F$ and anti-invariant there. No division by a ring class number occurs.

## 2. Evaluating the actual modular unit

Use $G(\Lambda)=\log(\operatorname{covol}(\Lambda)^6|\Delta(\Lambda)|)$ with the normalization of (7)–(8) in the cubic construction. The primitive zeta calculation applies to $\psi$ unchanged. In particular at a conductor prime it is the minimality of the ring class conductor that cancels the nonunit ideal terms by the unit orbit action. The only change in the derivative is the factorization
$$
           L_k(s,\psi)=L(s,\chi_{-3})L(s,\chi_F)
$$
by induction from the biquadratic extension. By the class-number formula at zero, $L(0,\chi_{-3})=1/3$ and $L(s,\chi_F)$ has a simple zero at zero with derivative $h_F\log\epsilon_F$. Therefore with $w_c=|R^\times|$,
$$
      \sum_A \psi(A)G(\Lambda_A)
                     =-6w_c L'_k(0,\psi)=-2w_c h_F\log\epsilon_F .
$$
Formula (11) there expresses $\log|t(P_A)|$ as the difference of the two lattice values of $G$ plus a fixed constant, up to the cusp convention. The constant cancels in the character sum. The target-lattice sum equals the source sum times $\psi(\mathfrak l)=-1$. Including the multiplicity $e$ and the conjugate gives
$$
                         \log|t(Z_F)|=\pm8 e w_c h_F\log\epsilon_F .
$$
This already gives (1) by the chosen real embedding. Also $t(Z_F)$ is a two-unit by the integral CM invariant and $256(1-t)^3=j t^2$. Its norm is one by anti-invariance, so the unique dyadic place makes it an ordinary unit.

## 3. Common support and the quantifiers

Under the class number condition (1) is nonzero in $F^\times/F^{\times p}$ and gives the actual pairing with $D$. The quadratic type has no Eisenstein-primary torsion on any Hecke quotient. Indeed a nonzero finite such module would have a nonzero socle. Choose a good prime inert in $F$ and one modulo $p$, possible since $F$ is unramified at $p$ and disjoint from $\mathbf Q(\zeta_p)$. On the socle Eichler–Shimura gives $(\operatorname{Frob}-1)^2=0$, whereas the specified type has Frobenius $-1$. This gives the required contradiction.

Consequently the pairing gives nonzero free Eisenstein support. The standard torsion exclusion for the original curve and the partition argument of [the two-detection theorem](R2119-two-actual-kummer-detections-share-an-eisenstein-newform.md), §§4–5, give a common factor when the original curve is present. The fundamental type and signs follow there. The split Steinberg bound on $F$ is one and the rational rank is zero. The nonzero quadratic projection therefore attains the bound, proving also the vanishing by §5 of that result. All four small examples above have ordinary class number one, for example by the quadratic Minkowski bound and the principal prime over two in $\mathbf Q(\sqrt6)$ generated by $2+\sqrt6$.

Finally [uniqueness at a non-Wieferich auxiliary prime](R2119-a-unique-fundamental-eisenstein-p-adic-system-at-a-non-wieferich-auxiliary-level.md) with $r=2$ gives the fixed factor in the stated case. The original nonzero detection hypothesis is automatic for sufficiently large integral original points in the indicated $S_3$ setting by [the original unit exponent theorem](R2119-an-absolute-exponent-bound-for-the-original-binary-unit.md). For general $p$ no simultaneous intersection of three or more supports follows just from the partition argument.
