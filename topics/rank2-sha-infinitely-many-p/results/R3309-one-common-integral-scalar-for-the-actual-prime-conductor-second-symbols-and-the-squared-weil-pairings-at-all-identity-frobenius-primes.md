# R3309 — One common integral scalar for the actual prime-conductor second symbols and the squared Weil pairings at all identity Frobenius primes

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-one-common-integral-scalar-for-the-actual-prime-conductor-second-symbols-and-the-squared-weil-pairings-at-all-identity-frobenius-primes.md)。以下保留全部证明正文。

# One common integral scalar for the actual prime-conductor second symbols and the squared Weil pairings at all identity Frobenius primes

Fix the curve $E:y^2=x^3+225$, two independent rational points $P,Q$, and the normalization of the [integer second symbol](../notes/2026-12-13-one-integer-at-each-split-prime-reads-all-usual-primary-lengths-to-the-full-first-invariant-factor-of-the-reduction.md)
$$
                 H_q(g)=\sum_{j=0}^{q-2}\binom j2 F(g^j/q).
$$
Let $p$ be any retained study prime of either type. There is **one** number $c_p\in\mathbf Z_p$, independent of the good auxiliary prime, depth and primitive root, such that for every $n=p^a$, $a\ge1$, every $q$ split completely in $\mathbf Q(E[n])$, and every generator $g$ of $\mathbf F_q^\times$,
$$
                     H_q(g)=c_p\,\Delta_{q,n}(g)^2\bmod n .            \tag{1}
$$
Here take $V_R=(\operatorname{Fr}_q-1)\widetilde R$ for any $n$-division point of the reduction of $R=P,Q$, using arithmetic Frobenius. This is independent of that choice and belongs to $E[n](\mathbf F_q)$. Define the scalar in $\mathbf Z/n$ by
$$
               e_n(V_P,V_Q)=(g^{(q-1)/n})^{\Delta_{q,n}(g)},
$$
with the usual Weil pairing. The sign convention for the pairing does not affect (1). The $c_p$ is unique and
$$
                v_p(c_p)=\ell\Sha(E/\mathbf Q)[p^\infty],             \tag{2}
$$
with both sides infinite when the full primary is infinite. The preceding valuation theorem alone does not imply (1). In particular any two such auxiliary primes give the exact cross multiplication congruence, also when a point determinant is imprimitive. We use a regular conductor only for comparison, without identifying its leading coefficient with any conjectural BSD constant.

## Comparing a finite list by a single additional variable

If the primary is infinite (1) holds with $c_p=0$ by the single integer theorem. Suppose it is finite of length $t$. Fix an arbitrary finite list of $(q,n,g)$ as above. Take an extra split prime $r$ away from the list as in the [regular pencil theorem](../notes/2026-12-10-the-exact-second-moment-of-the-marked-central-values-at-every-slope-and-the-whole-usual-primary.md) with $p^B\mid r-1$, Frobenius $-1$ on $E[p]$, and the Dirichlet direction of order $p^B$. Choose $B$ before $r$ so that
$$
              B>t+\max_{(q,p^a,g)}(a+v_p(e_q)),\qquad
          e_\ell=(1-\alpha_\ell/\ell)(1-\bar\alpha_\ell/\ell),
$$
where $\alpha_\ell,\bar\alpha_\ell$ are the two CM Frobenius values at $\ell$. These products are nonzero, and $e_r$ is a unit. The actual primitive-direction CM quadratic coefficient at $r$ has valuation $t$ modulo $p^B$.

Work over a common unramified coefficient ring $O$ at $p$ large enough for this finite list. Write $X=\sigma_q-1$, $Y=\sigma_r-1$ in the two cyclic groups of orders $n,p^B$. Let $\Theta_q,\Theta_r,\Theta_{qr}$ denote the integral raw CM values with the indicated Euler omissions on each modulus, in the common period convention of the [partial value formula](../notes/2026-12-13-the-integral-functional-equation-on-the-two-sided-primitive-ray-quotient-its-full-reciprocal-coefficient-rectangle-and-the-one-sided-origins-of-the-pure-jets.md). They are evaluated along Dirichlet base change in each variable. Their one-variable specializations satisfy
$$
        \Theta_{qr}(0,Y)=E_q(Y)\Theta_r(Y),\qquad
        \Theta_{qr}(X,0)=E_r(X)\Theta_q(X),                            \tag{3}
$$
where $E_\ell(0)=e_\ell$. This follows by removing the corresponding two Euler factors at every character, including trivial ones, and using torsion freeness. The inversion convention on cyclic groups is taken consistently. The [unit cofactor theorem](../notes/2026-12-12-unit-global-cofactors-on-the-entire-tame-ray-algebra-and-the-cm-tower-including-the-unramified-faces.md) gives
$$
                \Theta_{qr}=U_{qr}\det M_{qr},\qquad U_{qr}\ \text{a unit},
                                                                        \tag{4}
$$
for the usual study condition on one CM line, unrestricted at both pairs of auxiliary places. The same holds for $r$ alone. The group-ring units in (4) may *a priori* depend on the conductor. We compare their **augmentations** by retaining the variable $Y$ to sufficiently high precision.

We specify bases. Use a fixed square minimal complex at the base with differential $N$ in Smith bases, the last two columns in the kernel and the last two rows projecting onto the free quotient. Let $M_r(Y)$ be a minimal presentation at $r$ augmenting to this one; at $r$ the singular quotient at the origin is acyclic, and reduction of its differential remains invertible. Fix this presentation once for the whole list. Upon setting $X=0$ choose $M_{qr}$ to have matrix
$$
             \begin{pmatrix}
                    M_r(Y)&B(Y)\\0&S_q(Y)
             \end{pmatrix},\qquad
 S_q(0)=\operatorname{diag}(\alpha_q/q-1,\bar\alpha_q/q-1).             \tag{5}
$$
Indeed at $X=0$ the unramified-to-relaxed triangle adds one singular term at each of the two places. In degrees one and two its differential is Frobenius on $T(-1)$ minus one, since the inertia degree-one module is $T(-1)$. In each local copy use the same basis for the two degrees and arithmetic Frobenius to evaluate unramified degree one. This gives (5) by the cone construction. For precision about lifts, a cone at $X=0$ differs from the reduction of a minimal free model only by contractible unit pairs and changes of basis. This follows by splitting off unit entries and reducing a homotopy equivalence of minimal complexes to the residue field. Add those unit pairs upstairs if needed and lift the two invertible changes of basis through the local quotient. Thus (5) can be imposed literally, even if $B(0)$ contains units. At the origin its upper-right columns are the connecting homomorphism from the local singular inputs, represented at cochain level. Modulo $n$ their projection to the free quotient of the old degree two is the dual localization, as detailed below.

At $X=0$ take the $Y^2$ coefficient modulo $p^B$. This operation is well defined since $(1+Y)^{p^B}-1$ vanishes in the corresponding quadratic truncation. The determinant of $M_r$ has zero constant and linear coefficients there by the two zero columns of $N$. The same holds for $\Theta_r$. Put $d_r=[Y^2]\det M_r$ in $O/p^B$. By the regular theorem and the unit identity it has valuation $t$. Equations (3)–(5) give
$$
          e_q [Y^2]\Theta_r=U_{qr}(0,0)e_q d_r\bmod p^B .
$$
Thus **all** the constant units $U_{qr}(0,0)$ equal one and the same unit modulo their respective $n$, namely the ratio $[Y^2]\Theta_r/d_r$ taken to precision $B-t$ using lifts. No division by a zero Euler factor or by a nonunit at insufficient precision has been made.

## The quadratic coefficient on the other axis

At $Y=0$ work in $(O/n)[X]/X^3$. The two bottom rows of (5) are zero at $X=0$. Thus in the determinant its quadratic coefficient uses the derivatives of these two rows and the constant terms of all the others. The two kernel columns force those derivatives to be evaluated precisely on the old kernel. Writing $N'$ for the nonzero Smith block gives, with a fixed determinant sign,
$$
      [X^2]\det M_{qr}(X,0)=\pm\det(N')\,\det B_{\rm free}\,\det C.
                                                                        \tag{6}
$$
Here $B_{\rm free}$ is the projection of $B(0)$ to the two free rows and $C$ is the bottom derivative on the old integral kernel. The latter is unramified localization at the two places with a common possible sign. To see this, lift a base cocycle to the first-order coefficient module and apply its differential. The obstruction is cup with the infinitesimal character (its negative for inverse regular action). Projection to the two terminal singular coordinates is restriction followed by evaluation in $H^1(\operatorname{Fr},H^1(I,T/n))$. In the tame presentation this is the alternating product of the values on Frobenius and tame inertia: modulo $n$ the representation and the conjugation exponent are trivial. On an unramified class only its Frobenius value times the inertia value of the character survives. The tame generator at each place is chosen to act by $g$ on $\mu_q$ and gives exponent one. The projector to the terminal terms is exactly the bottom projection in (5) modulo $n$. Changes of lifts of the basis cannot change this derivative on kernel to cokernel. This also explains why the derivative on the two extra columns need not be computed.

The dual columns $B_{\rm free}$ pair the same two singular generators with unramified evaluations of the dual integral kernel by the localization triangle and local Tate duality. We record the normalization since separate arbitrary units here would not suffice. If $\tau$ acts on $\mu_q$ by $g$, then
$$
               \tau(q^{1/n})/q^{1/n}\ \bmod q=g^{(q-1)/n}.
$$
Indeed $1-\zeta_q$ is a uniformizer of the cyclotomic extension, its ratio under $\tau$ reduces to $g$, and an $n$-th root of a unit in the strict unramified extension of that cyclotomic field is available because $n$ is prime to $q$. Equivalently use the tame character of inertia on $q^{1/(q-1)}$. Therefore the local invariant on $H^2(\mu_n)$, evaluated by Frobenius and this inertia generator, is discrete logarithm relative to $g^{(q-1)/n}$ up to the universal cup-order sign. This follows by testing the cup of the unramified character with Frobenius value one and the Kummer class of $q$, whose invariant is $1/n$ up to reciprocity sign. We identify $(1/n)\mathbf Z/\mathbf Z$ with $\mathbf Z/n$ by multiplication by $n$. The same normalization holds at both places.

For an explicit verification of the product in (6), split the two CM lines over $O$ and choose bases $e,f$ interchanged by complex conjugation. Polarization pairs them perfectly and each with itself trivially. The two projected rational points form a basis of the old integral kernel and the opposite projections form a basis of the dual integral kernel since the usual primary is finite and the rational point index is a unit. Converting the fixed Smith bases to these bases costs a single fixed unit. At the first embedding write $V_R=x_R e+y_R f$; at the conjugate embedding the coordinates are interchanged. Use $e$ as inertia input in both copies. The rows of $C$ are $(x_P,x_Q),(y_P,y_Q)$ up to the common sign. On dual localization the rows before transposing are $(y_P,y_Q),(x_P,x_Q)$, each multiplied by the local logarithm of $e_n(e,f)$ relative to the specified root. At the opposite embedding this logarithm changes sign, since conjugation inverts roots of unity. The row exchange cancels that sign. The product is therefore, up to the fixed basis unit,
$$
   \big(\log_{g^{(q-1)/n}} e_n(e,f)\big)^2(x_Py_Q-x_Qy_P)^2
                               =\Delta_{q,n}(g)^2.
$$
Pairings here are extended bilinearly in additive coordinates to $O/n$, so the computation also applies to inert $p$. Using a different basis of a singular module rescales its degree-one and degree-two coordinates inversely in the two determinants and has no effect.

Since the constant and linear terms on the $X$ axis vanish modulo $n$, (3)–(6) show that $[X^2]\Theta_q$ is one common multiple of $\Delta_{q,n}(g)^2$ modulo $n$, with scalar obtained by multiplying the common unit by $\pm\det(N')/e_r$ and the fixed basis unit. Here $e_r$ is a unit independent of $q$. The modular symbol differs in this quadratic coefficient by a single fixed period factor and the augmentation $-1$ of the Gauss element, by the single integer theorem. Inversion has no effect. This gives the common multiple for $H_q$ on the entire finite list.

## Descent and uniqueness

For each maximal requested depth add a witness with unit point determinant at that depth, possible by the point translation theorem. Its integer $H_q$ divided by the square of that unit shows that the common scalar descends to $\mathbf Z/n$ at maximal depth. Taking two such witnesses in the same list shows independence of all choices. Taking lists containing witnesses of two depths gives compatibility, hence a unique $c_p\in\mathbf Z_p$. In evaluating at a smaller depth both the Kummer translations and the logarithm of the Weil pairing reduce compatibly by the torsion transition and the same primitive root. Finally (2) follows by applying the valuation theorem at these unit witnesses. This gives the actual congruence with one fixed local scalar but does not identify the collection of these scalars with a nonzero rational constant.
