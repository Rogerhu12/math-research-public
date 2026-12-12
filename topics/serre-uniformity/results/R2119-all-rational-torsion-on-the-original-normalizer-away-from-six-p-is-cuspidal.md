# Rational torsion on the nonsplit normalizer away from 6p

Let $p>37$, $X=X_{\rm ns}^+(p)$, $J=\operatorname{Jac}(X)$ and $\mathcal C$ the geometric cuspidal subgroup. Put $e=(p-1)/2$, choose $a$ primitive modulo $p$, and write
$$
 M_p=\sum_{t=1}^e t\log_a t\pmod e,\qquad
                   m=\gcd(e,M_p)_{(6)'} .
$$

**Theorem (proved).** One has
$$
       J(\mathbf Q)_{\rm tors,(6p)'}
              =(\mathcal C^{G_{\mathbf Q}})_{(6)'}
                 \simeq \mathbf Z/m .
$$
Here the subscript on the left retains only the primary factors away from $2,3,p$. In particular this assertion makes no claim on the $p$-primary part. We use [the exact rational cuspidal subgroup theorem](R2119-the-exact-rational-cuspidal-subgroup-of-the-original-normalizer-away-from-six.md) and [the full Merel obstruction to an Eisenstein quotient at the original level](R2119-the-full-merel-obstruction-on-the-original-good-hecke-algebra.md). The extra step is to bound the number of rational torsion generators.

## 1. The exponent and the possible residue characteristics

Let $s\ge5$ be a prime different from $p$. For a rational point of order $s^b$ on $J$, all good $T_q$ act on it by $q+1$, including $q=s$. Indeed [the good-reduction Eichler–Shimura identity](R2119-no-torsion-loss-at-any-prime-of-the-cuspidal-norm-character.md) gives this after reduction and the point reduces injectively. At $s$ use the formal group logarithm on the kernel of reduction over $\mathbf Q_s$, which is torsion-free for $s>2$. The action on the resulting cyclic group gives an integral Eisenstein quotient of order $s^b$.

Recall the local calculation. All the systems on $X$ have conductor $p^2$ and trivial central character. In the Eisenstein localization for $q\ne p,s$, the trace of a tame generator at $p$ reduces to $2$, by simultaneous Chebotarev approximation. The conductor-two calculation of the full Merel obstruction shows that the two characters have common nontrivial $s$-power order dividing $p-1$ or $p+1$.

We spell out the exclusion when $s\mid p+1$. Here the eigencharacters are interchanged by Frobenius. The representation is depth-zero supercuspidal, with the finite cuspidal representation $\pi_\theta$ of $G=\mathrm{PGL}_2(\mathbf F_p)$ on its principal-congruence fixed vectors. The character $\theta$ of $T=\mathbf F_{p^2}^\times/\mathbf F_p^\times$ is given up to inversion by either tame eigencharacter, of odd order. We use the standard depth-zero local Langlands description for $\mathrm{GL}_2$ (Bushnell–Henniart, *The Local Langlands Conjecture for GL(2)* (2006), the unramified quadratic level-zero case, where the rectifying twist is unramified), and the ordinary finite $\mathrm{GL}_2$ character table (see I. Piatetski-Shapiro, *Complex Representations of $GL(2,K)$ for Finite Fields $K$*, 1983). In that table the values on the identity, regular split and regular nonsplit elements are $p-1,0,-\theta(t)-\theta(t)^{-1}$ respectively. Averaging over $T$ gives one invariant line. On this line the nontrivial normalizing coset acts by $-\theta(\epsilon)$ for the unique involution $\epsilon\in T$. Indeed half of the semilinear involutions $x\mapsto ux^p$ are split and half nonsplit by the two squareclasses of $N(u)$. Thus the trace on the line is the average of zero and $-2\theta(\epsilon)$. It equals $-1$, impossible for the normalizer invariants.

Consequently $s\mid p-1$. By the full Merel obstruction the exponent of rational $s$-primary torsion divides $s^{v_s(m)}$. The rational cuspidal subgroup attains this exponent. It remains to show $\dim_{\mathbf F_s}J(\mathbf Q)[s]\le1$.

## 2. From rational torsion to a finite group module

Use the full projective $p$-basis curve $\mathscr Y$ with all pairing components and bases modulo common scalars, with group $G$. Its quotients by the nonsplit normalizer $N$, a Borel $B$ and $G$ are $X,X_0(p),X(1)$ respectively. We use the smooth compactified curves at $s$. Geometrically the full projective curve has two components distinguished by the squareclass of the pairing exponent. The point stabilizers of the $G$-action have order prime to $s$. At interior points they come from automorphisms modulo signs and at the cusps from projective unipotents of order $p$, as is also seen from the widths. Hence invariant regular differentials descend to the corresponding quotient, including in characteristic $s$. Locally at a ramified point this is descent along $t\mapsto t^d$, $s\nmid d$.

Reduce $J(\mathbf Q)[s]$ at $s$. Its image injects into the regular differentials on the special fibre of $X$ over $\mathbf F_s$ by
$$
              [D]\longmapsto d\log f,\qquad\operatorname{div}f=sD .
$$
One can first work geometrically and descend by functoriality. The form is regular, changing the divisor representative does not change it, and $df=0$ implies that $f$ is an $s$-th power over the algebraic closure, proving injectivity. These differentials are Cartier-fixed. Pullback and norm of functions give pullback and trace on logarithmic derivatives, so the maps commute with $T_q$ for $q\ne p,s$.

Pull the image back to $\mathscr Y$ and let $V$ be the $\mathbf F_s$-span of all its $G$-translates. Every element of $V$ is Cartier-fixed and satisfies $T_q=q+1$ away from $p,s$, since transport of markings commutes with Hecke. We have
$$
             \dim J(\mathbf Q)[s]\le\dim V^N,\qquad V^G=0.           \tag{1}
$$
The last equality follows by descent to $X(1)$.

Put $b_0=s^{v_s(p-1)}$ and let $U'$ be the kernel of
$$
       B\longrightarrow \mathbf F_p^\times\longrightarrow
                                   \Gamma=C_{b_0}
$$
using the diagonal ratio and its maximal $s$-power quotient. Then $|U'|$ is prime to $s$. Let $\gamma\in B$ have diagonal ratio the primitive residue $a$.

**Claim.** All composition factors of $V$ are $\mathbf 1$ or the Steinberg representation $\mathrm{St}$. On $V^{U'}$ one has
$$
                            (\gamma-1)^2=0.                         \tag{2}
$$

To prove this, localize the integral good-Hecke action on differentials at the Eisenstein maximal ideal away from $p,s$, using the finite $\mathbf Z_s$-algebra and its idempotent. All the $N$-invariant vectors used to generate $V$ lift in this summand since differentials lift and $|N|=2(p+1)$ is a unit. Take the characteristic-zero $G$-span of its $N$-invariants, and the saturated lattice given by intersection with the integral differential space. Its reduction contains $V$.

On extending scalars in characteristic zero the span is made up of finite principal series $\operatorname{Ind}_B^G\alpha$, with $\alpha$ on the diagonal ratio a nontrivial $s$-power character. This is the principal-series calculation at $p$ of [the inertia-order theorem](R2119-many-eisenstein-inertia-orders-in-the-actual-thirteen-new-negative-support.md). In particular the only good systems that occur are those on $X$, since the span is generated by its $N$-invariants. The natural induced lattice reduces to the permutation module on $\mathbf P^1(\mathbf F_p)$, which splits as $\mathbf1\oplus\mathrm{St}$ because $s\nmid p+1$. Its augmentation is absolutely irreducible here. In fact any nonzero submodule of the augmentation over a splitting field contains a nontrivial additive character line for the upper unipotents. Otherwise their normal closure would act trivially, giving only constants. The diagonal torus permutes those character lines transitively and they span the differences on the affine line. Their $G$-translates span the entire augmentation. Independence of semisimplified reduction from the stable lattice proves the assertion about composition factors.

On the $U'$-invariants of each principal series, $\gamma$ has eigenvalues $\alpha(a),\alpha(a)^{-1}$, by the two Borel cells. Hence $\gamma+\gamma^{-1}$ there equals the simultaneous Hecke trace of an inertia element acting by $a$ on $\mu_p$. As in §1 this operator belongs to the closed integral good-Hecke image by Chebotarev, and on $V$ acts as $2$. Because $|U'|$ is a unit the identity passes to invariants on reduction of the saturated lattice and then to $V^{U'}$. This proves (2).

## 3. The simple submodules

One has $\dim_{\mathbf F_s}V^B\le1$. Indeed an invariant descends to a differential on $X_0(p)$ over $\mathbf F_s$. Its expansion $\sum_{n\ge1} a_n q^n\,dq/q$ has $a_{sn}=a_n$ by Cartier and
$$
               a_{qn}+q a_{n/q}=(q+1)a_n\qquad(q\ne p,s\text{ prime}),
$$
with the usual zero convention. These determine all coefficients of index prime to $p$ from $a_1$.

For clarity, a differential on $X_0(p)$ whose expansion is supported on multiples of $p$ must vanish. On $\mathscr Y$ choose a basis $u,v$ and use the map taking the quotient by $\langle v\rangle$ with its dual line. It is the forgetful map to the $v$-line followed by $w_p$. The pulled-back differential is invariant by the stabilizer of $v$ as a line. Near a cusp use $u=\zeta_p^j$, $v=Q^{1/p}$ on the Tate curve, choosing the squareclass of $j$ separately for each geometric component. The target Tate parameter is $Q^{1/p}$ with the multiplicative line. Replacing $v$ by $v+u$ multiplies the target parameter by $\zeta_p^j$, leaving the expansion unchanged by the support condition. Thus the differential is also invariant by this transvection, by expansion on each component. Together with the line stabilizer it generates $G$. Descent to $X(1)$ proves vanishing. This proves the dimension bound.

If $V\ne0$, every simple submodule is $\mathrm{St}$ by (1) and the claim. Each copy has a $B$-invariant line, so the sum of simple submodules consists of a single copy of $\mathrm{St}$.

## 4. Two differences on a cyclic group

Choose a $U'$-invariant functional $l:V\to\mathbf F_s$ nonzero on this unique simple submodule. This is possible by first evaluating on a nonzero $B$-fixed vector in it, extending the functional and averaging over $U'$. The map
$$
         V\longrightarrow\operatorname{Fun}(U'\backslash G,\mathbf F_s),
                       \qquad v\longmapsto[g\mapsto l(gv)]
$$
is injective, since a nonzero kernel would contain a simple submodule. On $V^N$ its functions are on $U'\backslash G/N$. The nonsplit torus acts transitively on the rational lines, so $G=BN$ and $|B\cap N|=2$. As $B\cap N\subset U'$, the double cosets are indexed by $\gamma^j$, $j\in\mathbf Z/b_0$.

For such a function the values $l(\gamma^jv)$ are unchanged on replacing $v$ by its $U'$-average, since $\gamma$ normalizes $U'$. By (2) their second differences vanish. These functions lie in the two-dimensional space $j\mapsto A+jB$ over $\mathbf F_s$. A constant function in the image would correspond under the injection to a $G$-fixed vector of $V$, which is zero. Hence the image has dimension at most one. This proves cyclicity, and §1 gives the asserted equality of rational and rational cuspidal torsion away from $6p$.
