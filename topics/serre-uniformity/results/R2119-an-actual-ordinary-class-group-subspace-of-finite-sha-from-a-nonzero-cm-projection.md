# An actual ordinary class-group subspace of finite Sha whenever the CM projection is nonzero

**Proved.** Let $Y=Y_2$ and $J=\operatorname{Jac}(Y)$. Let $F$ be a cubic field of signature $(1,1)$, with $S_3$ closure $L$, imaginary quadratic resolvent $k$, and nontrivial cubic character $\psi$ of $\operatorname{Gal}(L/k)$. For a fundamental Eisenstein constituent $f$ of exact level $2p^2$, with $a_2=1$ and trivial central character, put
$$
          m_f=\dim_{K_f}
             \operatorname{Hom}_{S_3}
                (\mathrm{std},A_f(L)\otimes\mathbf Q).
$$

If an integral standard CM divisor on $Y$ has non-torsion image on $A_f$, then
$$
                       m_f=1,\qquad
                       \Sha(A_f/L)_{\mathrm{std}}\text{ is finite}.       \tag{1}
$$
Here finiteness of the standard component means finiteness of the image under an integral multiple of its rational projector, equivalently of the trace-zero component for the order-three subgroup, up to the finite primes dividing the group order. This conclusion does not require any hypothesis on $h_F$ or on the Wieferich condition.

Now impose
$$
 \begin{gathered}
         p>67,\qquad p\text{ unramified in }L,\qquad
         v_p(2^{p-1}-1)=1,\\
         F\text{ has a unique place above two}.
 \end{gathered}                                                   \tag{2}
$$
Suppose there is an actual $F$-rational standard divisor $b$ with nonzero $D$-pairing represented by an ordinary unit. This is supplied for all sufficiently large integral original points in this branch by the
[absolute unit exponent theorem](R2119-an-absolute-exponent-bound-for-the-original-binary-unit.md).

Use the unique completed Eisenstein component $\mathfrak m$ specified in Section 2. If a standard CM divisor has non-torsion projection to its simple constituent, there is a natural injection
$$
       \boxed{\operatorname{Hom}(\operatorname{Cl}(F),\mathbf F_p)
                    \ \hookrightarrow\
                     \Sha(J/F)[p]_{\mathfrak m}^{\,0},}            \tag{3}
$$
where the superscript denotes trace zero over $\mathbf Q$. The receiving group belongs to the finite standard component of (1).

If $p\mid h_F$, every integral standard CM divisor has image divisible by $p$ in the actual trace-zero Mordell--Weil lattice of this component. Exhibiting even one such divisor with nonzero image modulo $p$ in this lattice would therefore rule out the assumed actual point $b$.

## 1. The Euler system applies to every CM orbit that contributes

Use the normal-closure argument of the
[all-CM evaluation theorem](R2119-which-integral-cm-divisors-detect-the-binary-cuspidal-class.md).
Every orbit supporting a nonzero standard divisor has imaginary CM field $k$. On each contributing orbit of a marked CM point $x$, the field $k(x)$ contains $L$. The character $\psi$ inflates to a character $\alpha$ of $\operatorname{Gal}(k(x)/k)$.

Suppose the image of a standard CM divisor on $A_f$ is non-torsion. Over $K_f(\zeta_3)$ its image decomposes into the $\psi$ and $\psi^{-1}$ Fourier components. At least one individual marked CM orbit has a non-torsion component for one of these two characters. Interchange the characters if necessary, so it is the $\alpha$-component.

We apply Jan Nekovář's *The Euler system method for CM points on Shimura curves* (2007), Theorem 3.2, to this individual $x$. For clarity, in that theorem the totally real base field is $\mathbf Q$, the quaternion algebra is split, and the CM quadratic field is $k$. The curve $Y$ is the modular curve for the indicated open compact subgroup with scalar center. There is no finite quaternion ramification condition to check.

One may replace the simple quotient by an isogenous variety with maximal integral endomorphism order and compose the Hecke-equivariant quotient map with that isogeny. After clearing a denominator this supplies the morphism in Section 3.1 of the theorem. Non-torsion of the Fourier component is unchanged. The choice of a normalized degree-one divisor in the Abel map makes no difference, since the character is nontrivial.

The hypothesis excluding CM over a quadratic field holds. The split Steinberg local factor at two gives positive toric rank, which persists under finite base extension, whereas an abelian variety with CM has potentially good reduction everywhere.

Nekovář's theorem gives rank one over the extended coefficient field and finiteness of the Tate--Shafarevich component, both for $\alpha$ and for $\alpha^{-1}$. It applies to the specified marked CM point. No assumption of coprimality between its order conductor and the level is needed here.

Restriction to $k(x)$ from $L$ has finite kernel on the Tate--Shafarevich group, contained in
$$
                 H^1(\operatorname{Gal}(k(x)/L),A_f(k(x))).
$$
This is finite because the acting group is finite and the Mordell--Weil group is finitely generated. The eigenspace condition is preserved. On the Mordell--Weil group tensored with $\mathbf Q$, restriction is injective. These facts descend the upper rank bound and the finiteness to the two nontrivial characters of $\operatorname{Gal}(L/k)$.

More explicitly, the sum of the two unnormalized character operators on the order-three group is $3-N_C$. A fixed multiple of the standard projection consequently has finite image on $\Sha(A_f/L)$. Any bounded-order kernel involved in changing isogeny or scalar lattice is finite by the ordinary finite-level Selmer theorem. Thus the conclusion is unaffected at the finitely many primes dividing those denominators.

The restriction of the standard representation of $S_3$ to its cubic subgroup is $\psi\oplus\psi^{-1}$. The non-torsion CM component gives the reverse rank inequality, proving (1).

In particular, if $m_f\ge2$, every standard CM divisor has torsion projection to this constituent.

## 2. The actual integral Mordell--Weil lattice

Assume (2). The
[absence of the old Eisenstein component](R2119-no-eisenstein-constituent-at-the-single-nonsplit-normalizer-level.md), the
[fundamental-type assertion](R2119-an-actual-nonzero-legendre-class-in-a-fundamental-eisenstein-quotient.md)
and the
[uniqueness theorem](R2119-a-unique-fundamental-eisenstein-p-adic-system-at-a-non-wieferich-auxiliary-level.md)
give a single rank-two direct Tate summand with completed Hecke algebra $\mathbf Z_p$.

Its integral Hecke idempotent $e_{\mathfrak m}$ is self-adjoint. If $G=e_{\mathfrak m}J[p]$, then
$$
                 0\longrightarrow \mathbf F_pD
                    \longrightarrow G
                    \longrightarrow\mu_p
                    \longrightarrow0                           \tag{4}
$$
is the exact symplectic sequence of the
[explicit residual extension theorem](R2119-a-single-explicit-residual-extension-and-its-integral-local-models-at-every-height.md).
On ordinary Kummer classes the quotient map is precisely evaluation against $D$, up to inversion of the pairing convention.

On $F$-points and $F$-cohomology use the trace-zero projector
$$
                              e^0=1-\tfrac13\operatorname{res}
                                                   \operatorname{cor}.
$$
It is integral over $\mathbf Z_p$. Under restriction to $L$ it selects the standard summand of the permutation representation on the three embeddings of $F$.

By the torsion argument in Section 5 of the
[two-detection theorem](R2119-two-actual-kummer-detections-share-an-eisenstein-newform.md),
there is no standard $p$-power torsion in this summand over $L$. Therefore
$$
                    \mathcal M=e^0e_{\mathfrak m}
                                  (J(F)\otimes\mathbf Z_p)
$$
is free of $\mathbf Z_p$-rank $m_f$. When $m_f=1$, the actual $b$ is a generator of $\mathcal M$ because its nonzero multiplicative Kummer class excludes divisibility by $p$.

## 3. The additive class group embeds in Selmer

Let $A\subset J$ be the rational subvariety carrying the Eisenstein component, as in the
[exact local isogeny theorem](R2119-exact-local-isogeny-selmer-conditions-and-the-moving-ray-class-group.md).
Use the isogeny $\phi:A\to A/\langle D\rangle$.

The constant-kernel Selmer group is exactly
$$
 \begin{split}
 \operatorname{Sel}_{\phi}(A/F)
   &=\operatorname{Hom}(\operatorname{Cl}(\mathcal O_F[1/2]),\mathbf F_p)\\
   &=\operatorname{Hom}(\operatorname{Cl}(F),\mathbf F_p).
 \end{split}                                                     \tag{5}
$$
For the second equality, the unique dyadic ideal has a power of exponent one or three equal to $(2)$, so its class has order prime to $p$.

The inclusion of the constant line in (4) induces an injection on global $H^1$ since $\mu_p(F)=1$. It carries the classes in (5) to the $[p]$-Selmer group of $J$ on this summand. Indeed $[p]$ on $A$ factors through $\phi$, and the Kummer diagrams for this factorization and $A\hookrightarrow J$ give the local conditions at every place. Projection by $e_{\mathfrak m}$ preserves the line generated by $D$.

The corestriction of an everywhere unramified character is everywhere unramified over $\mathbf Q$. Locally this follows because the inclusion of $\mathbf Q_\ell^\times$ in the local multiplicative groups takes units to units. The class group of $\mathbf Q$ is trivial. Thus (5) lands in trace zero, and we obtain
$$
             \operatorname{Hom}(\operatorname{Cl}(F),\mathbf F_p)
                       \hookrightarrow e^0e_{\mathfrak m}
                                        \operatorname{Sel}_p(J/F).
                                                               \tag{6}
$$
Its image is killed by projection to $H^1(F,\mu_p)$. The assertion so far is an injection into Selmer, with no additional CM nonvanishing hypothesis.

## 4. A nonzero CM projection turns (6) into a finite Sha subspace

Suppose now that a standard CM projection on this constituent is non-torsion. Section 1 gives $m_f=1$. Section 2 gives
$$
                              \mathcal M/p\mathcal M
                                    =\mathbf F_p\overline b .
$$
Its projection to $H^1(F,\mu_p)$ is nonzero. This Mordell--Weil line therefore meets the image of (6) trivially.

The exact Kummer sequence, after applying $e^0e_{\mathfrak m}$, gives (3). The finiteness assertion for the full standard component follows from (1), descent from $L$ using $p\nmid[L:F]$, and the isogeny decomposition of the Jacobian. In particular there is no use of a general conjecture about finiteness of Tate--Shafarevich groups.

If no CM projection is non-torsion, the proof still gives (6). It does not give (3) in that case.

## 5. All integral CM traces must be divisible when the class number is

Finally suppose $p\mid h_F$. By the all-CM evaluation theorem, the $D$-pairing vanishes on every integral standard CM divisor $z$.

If there is a nonzero free CM projection, then $\mathcal M$ has rank one and its reduction modulo $p$ injects into $H^1(F,\mu_p)$ by the nonvanishing of the actual $b$. Vanishing of the evaluation of $z$ forces its image to be in $p\mathcal M$.

If every CM projection is torsion, its image in the torsion-free $\mathcal M$ is zero and the same conclusion holds. Thus in both cases
$$
                          e^0e_{\mathfrak m}z\in p\mathcal M
                 \qquad\text{for every integral standard CM trace }z.
                                                               \tag{7}
$$

After the known multiplicative evaluation vanishes, the remaining possible Kummer class of $z$ is the constant-line class in (4). Proving that this class is nonzero for even one such CM trace would contradict (7). The argument specifies that additional target. It does not prove the existence of a primitive CM trace in the class-number-divisible branch.

## Source

J. Nekovář, *The Euler system method for CM points on Shimura curves* (2007), in *L-functions and Galois Representations*, London Mathematical Society Lecture Note Series 320, Theorem 3.2 and Section 3.5, pp. 18--19 of the [author's manuscript](https://webusers.imj-prg.fr/~jan.nekovar/pu/euler.pdf). The proof uses the theorem on the individual orbit with its actual cubic character and then descends by restriction.
