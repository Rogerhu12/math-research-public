# The unramified value of the original off-diagonal Artin map at each true pole

**Status: proved.** This gives the actual Frobenius values and decomposition dimensions at the supplied poles, and one common quadratic constraint on their ray classes. It makes no assertion that these conditions automatically fail for every exceptional input.

Let $p>37$, $E/\mathbf Q$ non-CM, $F$ the actual residual projective field, $K$ its nonsplit-Cartan quadratic field, $G=\mathrm{Gal}(F/\mathbf Q)$, and $P=p^h$ the highest attained Cartan level. Write $W=\mathbf F_{p^2}\sigma\subset M_2(\mathbf F_p)$ in a Cartan marking, where $\sigma(x)=x^p$, and write $\Phi:G_F^{\rm ab}\twoheadrightarrow W$ for the actual first escaping homomorphism. The split in $\mathrm{End}(\mathbf F_{p^2})=\mathbf F_{p^2}\oplus W$ is the one attached to this marked Cartan. The group $G$ acts by conjugation; the determinant $D(X)=\det X$ on $W$ is an invariant anisotropic quadratic form. On any element of $G_F$ having scalar image modulo $P$, the definition reads: multiply its matrix by the reciprocal of that scalar lifted to an integral unit, then take the order-$P$ off-diagonal part. This does not depend on the scalar lift. The finite Artin convention below sends a uniformizer to arithmetic Frobenius in the maximal unramified quotient.

The previously proved inertia formula, [R1724, §5.2](./R1724-original-first-integral-Cartan-exit-and-projective-class-group.md), determines the inertia line or its vanishing from the order of each original pole. It explicitly leaves its Frobenius value open. The [projective-unit calculation, §§1–4](./R2118-the-first-escaping-class-and-units-of-the-original-projective-field.md) determines the coefficient and the reflection sign of that inertia line. The following unramified value applies at both shallow and deep poles. No quadratic-good hypothesis at $p$ is needed for the local statements.

## 1. The value at an inert prime and an orientation-free square

Suppose $q\ne p$ is unramified in $F/\mathbf Q$ and inert in $K$. Assume first it is a genuine pole. Choose $w\mid q$; its residue degree is two. Denote by $u_w(q)$ the idèle equal to $q$ at $w$ and one elsewhere. At this pole take the unramified quadratic twist of the multiplicative local model into account by a sign $\epsilon_q$; a ramified splitting character is first removed by a local quadratic twist, which does not affect projective division fields or $\Phi$. Let $A$ be the matrix of a lift of rational arithmetic Frobenius in that model. Then

$$
 \Phi(\mathrm{rec}_F u_w(q))
      =-\frac{\epsilon_q}{\bar q}\,\overline{\frac{q+1}{P}}\;\bar A
        \quad\hbox{in } W^{\mathrm{Gal}(F_w/\mathbf Q_q)},                 \tag{1}

$$
where $\bar q=q\bmod p$ and $P\mid q+1$; the right side is unchanged by an unramified quadratic twist. In particular

$$
                 q\,D(\Phi(\mathrm{rec}_F u_w(q)))
                        =\overline{((q+1)/P)^2}\quad\text{in }\mathbf F_p. \tag{2}

$$
At a potentially good $r\ne p$ unramified in $F$ and inert in $K$, one has the identical equation with $r$ and the trace $a_r$ of any local good quadratic twist in place of $q$ and $q+1$:

$$
                    r\,D(\Phi(\mathrm{rec}_F u_w(r)))
                              =\overline{(a_r/P)^2}.                        \tag{3}

$$
Such a twist exists: the finite inertia of order prime to $p$ that is projectively trivial modulo $p$ consists of integral scalars $\{\pm1\}$, and its quadratic inertial character extends over the procyclic unramified quotient. In particular the sign choice in $a_r$ is immaterial.

Indeed $\bar A$ is an exterior, conjugate-linear matrix, with square $-\bar q I$. At a pole $t=\mathrm{tr}(A)=\epsilon_q(q+1)$ and $\det A=q$; at a good place use $t=a_r$. Both traces are zero modulo the full $P$. Cayley–Hamilton gives $A^2=tA-qI$, hence $A^2=-qI\bmod P$. Reading its off-diagonal term by the above first-exit definition gives $-(\bar q)^{-1}\overline{t/P}\,\bar A$. Its determinant is $(\bar q)^{-1}\overline{(t/P)^2}$. The two eigenlines of the residual reflection on $W$ have signs $+,-$; the displayed vector is fixed. It is the image of the local unit-normalized uniformizer as claimed, also at a shallow pole. In fact the square of any lift of rational Frobenius is a Frobenius lift over $F_w$. Its image therefore differs from the local reciprocity image of $q$ by an inertia value. Both images are fixed by the residual reflection: the former by conjugation by the same Frobenius lift, the latter by local reciprocity equivariance since $q\in\mathbf Q_q$. The inertia image is either zero or the negative line because conjugation on the tame $p$-part is the $q$-th power and $q=-1\bmod p$. The difference therefore vanishes. At a good twist inertia is zero. This proves (1)–(3).

## 2. The ranks of the localized first escape

Let $d=-v_qJ$ at a true pole, and call it shallow if $v_p(d)=h$, deep if $v_p(d)>h$. The $W$-extension of $F_w$ has cyclic inertia of rank one at a shallow pole, rank zero at a deep pole. Its **decomposition** rank at a shallow pole is exactly

$$
              1+\mathbf 1_{\{\,v_p(q-\chi_K(q))=h\,\}} .                   \tag{4}

$$
At a deep inert pole its decomposition rank is $\mathbf 1_{\{v_p(q+1)=h\}}$. A deep split pole is totally split in the extension precisely when

$$
 q=1\bmod pP,\qquad
     (q^{-d}J^{-1}\bmod q)\in(\mathbf F_q^\times)^{pP}.                    \tag{5}

$$
If either condition in (5) fails its decomposition rank is one.

For an inert pole these assertions follow from (1) and from the opposite reflection signs on the unramified value and inertia. For a split pole $F_w=\mathbf Q_q$ and, in its Tate basis, the unramified-normalized Frobenius has matrix $\epsilon_q\left(\begin{smallmatrix}q&u\\0&1\end{smallmatrix}\right)$. It is scalar modulo $P$: it belongs to the marked Cartan there and preserves a primitive rational line, whose generator is a unit of the unramified quadratic algebra. Thus $q\equiv1,\ u\equiv0\bmod P$. Let $H=\left(\begin{smallmatrix}1&0\\0&0\end{smallmatrix}\right)$ and $N=\left(\begin{smallmatrix}0&1\\0&0\end{smallmatrix}\right)$ in that actual Tate basis, transported to the Cartan marking. Put $x=\overline{(q-1)/P},\,y=\overline{u/P}$. Frobenius has first-exit value $x\operatorname{pr}_W H+y\operatorname{pr}_W N$. The two displayed vectors are independent: a Cartan matrix $\alpha H+\beta N$ preserves a rational line, so is scalar, and its second row is zero, so it is zero. The possible Frobenius choices differ only by inertia, which at a shallow pole spans $\operatorname{pr}_W N$. This gives (4) in the split case. At a deep pole there is no inertia; both $x,y$ must vanish for complete splitting. When $q=1\bmod pP$, the roots of unity of order $pP$ are rational locally. The Tate Kummer class is zero modulo $pP$ precisely when additionally the Tate parameter is a $pP$-th power. Its valuation $d$ is already divisible by $pP$, the $1+q\mathbf Z_q$ factor is uniquely $pP$-divisible, and the Tate parameter equals $J^{-1}(1+q\mathbf Z_q)$. This is (5). The preceding argument also distinguishes the first exits with full two-dimensional decomposition at shallow primes from those whose local extension is totally ramified of degree $p$.

## 3. A common quadratic form on one computed ray class group

Assume from here that $E$ has a quadratic twist good at $p$. More generally this section only needs the explicit condition that the actual first-exit map vanish on every decomposition group above $p$; it applies to any coefficient-prime type satisfying that condition. Let $S$ be its true shallow poles, and $T$ any of the sets of Hasse-split primes from [the actual-projective-field Hasse and virtual-row theorem](R2119-hasse-splitting-and-additional-virtual-rows-of-the-actual-projective-field.md) (unramified in $F$, inert in $K$, potentially good, $4r<P^2$). Let $C$ be the exponent-$p$ quotient of the ray class group of $F$ of modulus $\prod_{q\in S}\prod_{w\mid q}w$, with the primes above $p$ and $T$ split. The exact Tate inertia conductor, the good-$p$ splitting of the first escape, and the Hasse splitting prove that the **one same** $\Phi$ gives a surjection $C\to W$. Put

$$
                       Q_E(c)=D(\Phi(c)),\qquad c\in C .

$$
It is a $G$-invariant quadratic form of rank two. Its radical equals $\ker\Phi$ since the norm form on $W$ is anisotropic and nondegenerate for odd $p$. The coefficients of the ray elements $[u_w(r)]$ at *all* supplied inert primes in (2),(3) must satisfy

$$
 Q_E([u_w(r)])=
 \begin{cases}
    r^{-1}((r+1)/P)^2 & r\text{ a true pole},\\
    r^{-1}(a_r/P)^2 & r\text{ potentially good}.
 \end{cases}                                                              \tag{6}

$$
This expression uses the usual idèlic class even if $w$ occurs in the modulus. In particular, if two supplied inert poles have equal such ray classes up to a scalar $t\in\mathbf F_p$, with $[u_w(q_1)]=t[u_{w'}(q_2)]$, then

$$
             ((q_1+1)/P)^2=t^2((q_2+1)/P)^2\bmod p.                       \tag{7}

$$
Indeed both primes are $-1\bmod p$. Their Tate-line signs, the scalar signs on their linear Frobenius matrices, and any transport of the separate markings are absent from (6),(7). More generally take any basis of $\operatorname{Hom}_G(C,W)$. Substitution into (6) gives simultaneous explicit quadratic equations for a **single** coefficient vector; full-rank surjectivity means it must be nonzero. This can disprove a proposed marked field even when individual residue tests at the shallow poles have zero values on all of the earlier virtual elements, if the displayed ray equalities in that proposed case fail. This assertion requires the supplied class relation or computed ray values. Nothing here asserts such failure automatically.

For example, if for each deep inert $q\le B$ the class $[u_w(q)]$ is killed by every $G$-homomorphism $C\to W$, then every such $q$ is $-1\bmod pP$. Here $B$ may be the [actual minimized Sturm bound for the first escaping layer](R2119-first-exit-and-all-levels-at-the-lowered-sturm-window.md), including [its common-sign refinement](R2119-even-conductor-atkin-lehner-refinement-of-the-first-exit-window.md). The original-prime alternative of that theorem now forces a genuine good trace of exact $p$-valuation $h$ within $B$, and its same-field product satisfies $\big(\prod_{K_s=K}s^{h_s}\big)^2\le4B$. One tests only the stated classes in the actual ray group. The whole $W$-isotypic part can be nonzero.

The local conditions in (6) can be independent of the old coarse congruence $q=-1\bmod P$ even for an arbitrarily deep pole prescribed *after fixing* $F,S,T,P$. To state this exactly, take the maximal $W$-isotypic quotient of $C$, and let $\mathscr R/F$ be its class field. The field is Galois over $\mathbf Q$. Its abelianization field over $\mathbf Q$ is precisely $F^{\rm ab}$: the $p'$-group $G$ acts on the elementary translation group as a sum of nontrivial irreducibles $W$, so commutators with lifts of $G$ generate that entire group. Thus its cyclotomic intersection with $\mathbf Q(\mu_{p^{h+1}})$ has prime-to-$p$ degree and lies in $\mathbf Q(\mu_p)$. Condition on rational primes of Frobenius conjugate to actual complex conjugation in $\mathscr R$ and $-1\bmod P$. This is a compatible nonempty Chebotarev condition. At each such prime, inert in $K$, the primes of $F$ over it split in $\mathscr R$, since its Frobenius square is one. Exactly one of the $p$ equally frequent lifts of the cyclotomic congruence to $pP$ is $-1\bmod pP$. Thus the other $p-1$ lifts cannot be deep poles of that marked input, by (6). The primes of $S$ stay fixed throughout this conditional calculation. It is not a distribution assertion on the poles of exceptional curves, or an exclusion of every coefficient prime.
