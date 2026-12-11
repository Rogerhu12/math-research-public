# The entire extra cuspidal layer at each split denominator prime

**Proved.** Let $p>37$ be an actual exceptional prime of a non-CM $E/\mathbf Q$ and let $q$ be a true pole of $j(E)$ with $q\equiv1\bmod p$. Put
$$
       a=v_p(q-1),\qquad n=p^{a+1},\qquad b=(q-1)/p^a,\qquad
       L=\mathbf Q(\mathbf P E[q]).
$$
Let $Y$ be the normalized product $X_{\rm ns}^+(p)\times_{X(1)}X_0(q)$, $J_Y$ its Jacobian, $\pi:Y\to X_0(q)$ the projection. Set
$$
                 B=J_Y/\pi^*J_0(q),\qquad
              U=\operatorname{Aug}_{\mathbf Z_p}\mathbf P^1(\mathbf F_q).
$$
At the actual $q$-line points $P_i\in Y(L)$ with the original rational normalizer marking the cuspidal Tate evaluation injects
$$
               U/nU\ \hookrightarrow\ L^\times/L^{\times n}.     \tag{1}
$$
The quotient test modulo $p$ factors through the actual images of the divisors in $B(L)/p B(L)$. It remains injective after passage to the free part at the Eisenstein maximal ideal. In particular the image in the free localized lattice of $B(L)\otimes\mathbf Z_p$ is a saturated rank-$q$ copy of $U$. Some actual nonzero standard projection lies on a newform of exact level $qp^2$, trivial central character, $a_q=1$, with residual semisimplification $1\oplus\overline\chi_p$.

The depth $a+1$ in (1) concerns the whole Jacobian. The conclusion after removing the classical old subvariety uses one extra layer. We do not assert a congruence modulo $p^{a+1}$ on an individual newform. The auxiliary prime is the **denominator prime itself**, and $p$ divides the auxiliary Galois group order.

## 1. The actual cuspidal divisor

The mod-$q$ image is full. Indeed $q>37$, so failure would put it in a nonsplit normalizer, impossible at the own prime for potentially multiplicative reduction: the projective cyclotomic inertia ratio has order $q-1$ if the unipotent part vanishes, and otherwise there is a forbidden element of order $q$. Thus $G=\operatorname{Gal}(L/\mathbf Q)=\mathrm{PGL}_2(\mathbf F_q)$.

Write $Z_\infty,Z_0$ for the reduced sums of cusps above $\infty,0$. As in the cusp calculation of
[the common quotient theorem](R2119-one-preselected-fundamental-quotient-detects-every-large-integral-original-point.md),
the ramification indices over either cusp are $p$ and each reduced sum has degree $(p-1)/2$. Therefore
$$
 u=q^{12}\Delta(qz)/\Delta(z),\qquad
                   \operatorname{div}_Y(u)=n C,\qquad
                C=b(Z_\infty-Z_0).
$$
On the classical prime-level curve $c=(\infty)-(0)$ satisfies $(q-1)c=0$ in its Jacobian by the very same unit. In particular
$$
                   \pi_* C=b(p-1)c/2,\qquad p^a\pi_*C=0 .        \tag{2}
$$
The good Hecke operators act on $C$ by $1+\ell$ by the two cusp types. The corresponding pairing is evaluation of $u$ on the actual differences with coefficients in $\mathbf Z/n$.

## 2. Primitivity even after taking the full projective field

Work first in the field of one ordered pair of lines, choosing an embedding at $q$ with the first line canonical on the Tate curve and the second transverse. The Tate parameter $Q$ has $v_q(Q)=m=-v_q(j(E))$. The canonical line is locally rational and a transverse one is given by a root of $X^q-Q$. A possible quadratic twist does not affect the projective lines. The local field of the pair has degree at most $q$. More precisely, if $Q$ is not a $q$-th power the binomial is irreducible and this degree is $q$. If it is a $q$-th power, choose the rational transverse line and the local degree is one. Thus the ramification index $e$ is prime to $p$. For the irreducibility assertion one can also take the norm of a root in a purported extension of degree less than $q$: as that degree is prime to $q$, the norm forces $Q$ itself to be a $q$-th power.

The canonical value is $q^{12}Q^{q-1}$ times a principal unit. A transverse value is $\Delta(\zeta_q^j Q^{1/q})/\Delta(Q)$ in multiplicative Tate notation. Its valuation normalized by $v_q(q)=1$ is $(1/q-1)m$. Hence the integral valuation of their ratio is
$$
                           e\left(12+(q-1)(1+1/q)m\right)
                                           \equiv12e\bmod p .
$$
It is prime to $p$, so the class has exact order $n$ in the field of the pair. The full field $L$ contains no nontrivial $p$-th root of unity because $G$ has abelianization of order two. Restriction of Kummer classes modulo $n$ to $L$ from any intermediate field is consequently injective by inflation-restriction. Thus primitivity persists even if the full local ramification index has an extra $p$-factor. The pairing also proves that $C$ has exact order $n$.

## 3. Absolute irreducibility in this characteristic

The augmentation $U/pU$ is simple even over $\overline{\mathbf F}_p$. Indeed $p\nmid q+1$ splits off the constant line in the permutation representation. For the translations of the affine line, the augmentation has one trivial character and all $q-1$ nontrivial additive characters once each. The diagonal units permute the nontrivial characters transitively. A submodule therefore either lies in the translation-invariant line, or has dimension at least $q-1$.

There is no one-dimensional submodule or quotient. A linear character of $G$ is trivial or the determinant square-class character since $\mathrm{PSL}_2$ is perfect. Neither occurs as a submodule of the augmentation: the only constants are in the complementary line and the line stabilizer contains both determinant square classes. The same holds for quotients by the nondegenerate invariant dot product since $p\nmid q+1$. This proves the assertion.

A nonzero kernel in (1) would meet $p^a U/nU$ nontrivially and so contain this entire simple module. This contradicts the primitive evaluation just proved. In particular (1) requires no semisimplicity of the full group algebra.

## 4. Removing the classical level and the torsion

Reduction of the evaluation modulo $p$ pairs with $D=p^a C$, of exact order $p$. By (2) one has $\pi_*D=0$. We verify that $D$ belongs to the embedded dual $B^\vee$, not just an extra component of the kernel. The pullback $\pi^*$ has kernel of order prime to $p$. Otherwise a nontrivial line bundle of order $p$ trivialized by the pullback would give a cyclic étale degree-$p$ intermediate cover over the geometric base. The geometric Galois closure of the forgetful cover has group $\mathrm{PSL}_2(\mathbf F_p)$ by coprime levels and projective monodromy, with no cyclic quotient. This excludes that kernel. Factoring $\pi^*$ through its image and dualizing, the component group of the kernel of $\pi_*$ has order prime to $p$. Thus $D\in B^\vee[p]$.

By functoriality the test modulo $p$ descends to $B(L)/pB(L)$. It is injective on $U/pU$ by the primitive pair and Section 3. It factors through the Eisenstein localization $\mathfrak m$ by Hecke adjointness.

To check that torsion cannot absorb this submodule, take a generator $g$ of a nonsplit projective torus at $q$. Its permutation of the $q+1$ lines is a full cycle. Thus it has no eigenvalue one on $U/pU$, since $p\nmid q+1$. Chebotarev gives a good prime $\ell=1\bmod p$ with Frobenius conjugate to $g$ in $G$. Indeed the only possible common nontrivial abelian quotient of $L$ and $\mathbf Q(\zeta_p)$ is quadratic. The unique quadratic subfield of $L$ is cut out by the determinant modulo squares at $q$, ramified at $q$; it cannot occur in $\mathbf Q(\zeta_p)$.

On $B[\mathfrak m](L)$ the Eichler–Shimura relation gives $(g-1)^2=0$. More generally on all finite $\mathfrak m$-primary torsion over $L$ the filtration by powers of $\mathfrak m$ gives only constituents with eigenvalue one for $g$. This follows also by iterating the operator $g^2-T_\ell g+\ell$ and using $\ell=1\bmod p$. Hence no subquotient of that torsion modulo $p$ is $U/pU$. This argument uses just this one semisimple cyclic action. The test on the free quotient is now understood on the image of the actual submodule: its projection to the free quotient modulo $p$ is still injective. The elementary divisor theorem gives saturation.

## 5. Exact level

The single-level Jacobian $J_{\rm ns}^+(p)$ has no Eisenstein characteristic-zero support by
[the single-level exclusion](R2119-no-eisenstein-constituent-at-the-single-nonsplit-normalizer-level.md);
this excludes all $q$-old terms. Removing $\pi^*J_0(q)$ has excluded the terms unramified at $p$ with normalizer invariants from the trivial finite type. For clarity, an unramified principal series restricted to the principal congruence invariants gives the finite permutation representation on the lines, and its nonsplit-normalizer invariants are exactly the constant line already at spherical level. A conductor-one Steinberg representation with unramified twist has no such invariants, since the nonsplit torus is transitive on lines. The principal-congruence depth at $p$ permits conductor at most two. Thus the remaining factors have exact level $qp^2$.

The nonzero free localized image supplies at least one such actual projection. Its residual trace is $1+\ell$ at the good primes. Chebotarev then gives the residual semisimplification stated above. At $q$ its Steinberg trace is $(1+q)a_q$ on a Frobenius lift and $a_q=\pm1$; comparison modulo $p$ forces $a_q=1$ since $1+q=2\bmod p$. This completes the proof.

The primitive standard component is a necessary consequence of each positive-sign pole. Producing such a component at a varying level does not bound the depth of that pole.
