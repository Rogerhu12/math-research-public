# A common unit exponent and the rank of the Gaussian values

Assume $p>73$, $p\equiv1\bmod4$, $X=X_{\rm ns}^+(p)$, $C=\mathbf Q(\zeta_p)^+$ and $e=(p-1)/2$. Keep the labels $Q_D$ for the $i$-stable Gaussian marks and fields $H',H$ in [the Gaussian collision theorem, §1](R2119-two-independent-characters-at-every-gaussian-mark-and-the-1728-sieve.md). The field calculation there only needs $-1$ square modulo $p$: the projective rotations are all diagonal ratios by ordinary inertia and the Gaussian units act by signs. The projective division field $H'$ over $\mathbf Q(i)$ has degree $p-1$ and $H$ is its quotient field by the projective Gaussian automorphism, the ring class field of conductor $p$. Put
$$
 M=\mathbf Q(\sqrt p),\quad \chi=(\cdot/p),\qquad
 N_-=\sum_{j=0}^{e-1}(-1)^j\tau^j .
$$
Use the cusp notation $c,\theta,\tau$ of [the integral presentation](R2119-the-rational-cusp-invariants-including-two-and-three.md). As $N_-$ has augmentation zero, $N_-\theta c$ is principal by that presentation. Take the modular unit $W_0$ with this divisor, normalized to one on a rational divisor $D_0$ of degree one supported on integral CM points, available by [the degree-one theorem](R2119-a-cm-divisor-of-degree-one-and-nonvanishing-in-the-original-rational-support.md). Since $\tau N_-=-N_-$, the normalized function is defined over $M$ and inverted by its nonidentity automorphism. In fact each identity holds up to a scalar by divisors and the normalization fixes the scalar.
Choose a rational CM trace $Z$ of positive degree $h$ with all its singular moduli integral, for example a maximal-order trace with $p$ inert. Set
$$
               W=W_0^h/W_0(Z),\qquad W_D=W(Q_D).
$$
The nonidentity automorphism of $M$ takes $W$ to $1/W$. Fix a generator $\varepsilon$ of the group of norm-one units of $M$ modulo $\{1,-1\}$.

**Theorem (proved).** For every integral rational source $P$ there is a **single integer $a$** with
$$
                       W(P)=\pm\varepsilon^a.                       \tag{1}
$$
Suppose $r\nmid6p$, $r\equiv3\bmod4$, $(r/p)=-1$ and the reduction is one of the $i$-stable Gaussian marks. In particular this applies whenever $r\mid j-1728$ and $r$ ramifies or splits in the actual Cartan field under the hypotheses of [the integral sign theorem, §4](R2119-the-integral-sign-field-and-all-prime-divisors-at-the-gaussian-fibre.md) (in particular $p\equiv1\bmod8$). At a chosen place write $D=b_r$ for the distinguished Gaussian mark and write $\eta$ for the product of the Cartan and binary signs. Then
$$
                           W_{\eta(r)D}\equiv\pm\varepsilon^a
                            \quad\text{in }\mathbf F_{r^2}^\times         \tag{2}
$$
in those oriented cases, with the very same sign as in (1). For an $i$-stable reduction without the orientation information one of the two labels $D,-D$ must work.

Fix any finite Galois extension $L/\mathbf Q$ containing $CH'$ and any element $s\in\operatorname{Gal}(L/\mathbf Q)$ over a reflection with nonsquare determinant on $E_i[p]$. This can fix the previous quartic ray test as well as any compatible finite splitting conditions. Here and below primes with this prescription are read at a place having Frobenius $s$. The corresponding $D$ is fixed by this choice. For every sufficiently large odd prime $\ell$ depending only on the fixed data, and **every** $k\ge1$, put $m=\ell^k$. Impose $r\equiv-1\bmod m$ in addition to this prescription. Choose a primitive $m$-th root of unity at the place over $r$, and read the exponents
$$
                 v, u_+,u_-\in\mathbf Z/m
$$
of the three $m$-th power residue symbols of $\varepsilon,W_D,W_{-D}$ in $\mathbf F_{r^2}^\times$. The symbol is defined by raising to $(r^2-1)/m$.

1. These three coordinates are jointly uniform for Frobenius lifts of the prescribed element. The tests below are invariant under changing the choice of root of unity. If both labels are allowed they are also invariant under interchanging the labels.
2. Necessarily $u_{\eta(r)}=a v$ in the oriented cases. In particular $v=0$ and $u_+,u_-\ne0$ exclude **both** labels irrespective of the source. This has relative density $m^{-1}(1-1/m)^2$ among the prescribed primes, or $(1-1/m)^2$ after additionally requiring $v=0$.
3. When $v$ is a unit, each prime gives at most two possible residues of the *same* $a\bmod m$. For any prescribed residue $A\bmod m$ there is a positive-density subset with $v$ a unit and $u_+=u_-=Av$. Any two different prescribed residues therefore give two positive-density subsets that cannot both contribute a Gaussian collision to one integral source. This conclusion can be imposed even when the two prime families have exactly the same earlier reflection sign.

The simultaneous assertions concern collisions actually forced into the indicated two marks. They do not assume that an integral source must admit two such prime divisors.

## 1. Arithmetic of the unit

Since $\tau N_-=-N_-$, $W_0$ and $W$ are defined over $M$ and are inverted by its nonidentity automorphism. At every prime away from $p$, on the smooth proper model over the local ring of $M$ the horizontal divisor of $W_0$ is supported on cusps. Its vertical part has a single coefficient because the good special fibre is geometrically integral. At each integral marked point the valuation of $W_0$ is therefore the same, after normalizing by the ramification index at any extension needed for the point. Indeed the map to the invariant line takes the cusps to infinity and an integral point cannot specialize there. The valuation cancels in $W(P)$ by the definition using the trace $Z$. At the unique prime of $M$ over $p$ the valuation is zero by inversion. This proves (1).

The reduction comparison also holds at every good prime in the theorem. More explicitly, on dividing $W_0$ by a uniformizer to its vertical coefficient one obtains a unit on the integral-invariant locus. The corresponding factor in $W_0(Z)$ cancels exactly the same power in $W_0^h$. At a reflection with the stated determinant, Frobenius fixes the two indicated marks and acts nontrivially on $M$. Each of $W_D,W_{-D}$ thus reduces to a norm-one element in $\mathbf F_{r^2}$, as does $\varepsilon$. Evaluation now proves (2) by the oriented local Gaussian theorem.

## 2. Two independent Gaussian values

The two elements $W_D,W_{-D}$ are multiplicatively independent modulo $M^\times$ up to torsion. First consider the functions of $b\in\mathbf F_p^\times$
$$
          w(b)=\log|W(Q_{D_*b^2})|,
$$
where $D_*$ is any fixed nonsquare. The marking formula of [the square-lattice calculation, §2](R2119-all-dyadic-depths-at-actual-gaussian-collisions.md) applies to $N_-$ itself, without taking the two-torsion unit. Indeed that calculation uses just the cusp orders to identify the product of Siegel functions up to a constant. It gives
$$
 w(b)=c_0+\frac{\lambda h}{2}
 \sum_{(x,y)\ne(0,0)}\chi((x^2-D_*b^2y^2)/b)\log|g_{(x,y)}(i)|,\qquad
                  \lambda=\pm1,                                      \tag{3}
$$
where $(x,y)$ are coordinates in the two Gaussian eigendirections in a fixed frame, and $\lambda$ accounts for the determinant and initial label convention. All labels use the same frame, with marking changed by a determinant-one basis change. The common sign in the scaling ambiguity of the form is killed by $\chi$. Equivalently the identity before taking absolute values holds after raising to $24p$ on the left and using exponent $12p\lambda h$ on the right, up to a common multiplicative constant. Indeed the Siegel functions to the power $12p$ have exact transformation by change of frame and are even in the vector. The proof uses only $p\equiv1\bmod4$ for the even quadratic weight.

**Rank claim.** The $e$ numbers $W_D$ have multiplicative rank $e-1$ modulo $M^\times$. Their only relation up to torsion and rational multiples is the product of all of them, which belongs to $M^\times$ since $G_M$ permutes the labels. In particular any proper subset is independent modulo $M^\times$ up to torsion.

For every even $\rho\ne1,\chi$ the multiplicative Fourier coefficient of $w$ is nonzero. In fact the second factor in (3) of the square-lattice calculation is nonzero by its Gaussian ray argument, which requires only that both axis characters be nontrivial and the weight kill the Gaussian units. The first factor is
$$
  \sum_{v\ne0}\rho(v)\chi(v)\chi(1-D_*v^2)
      =\beta(D_*)^{-1}\big(J(\beta,\chi)-J(\beta\chi,\chi)\big),
                       \qquad\beta^2=\rho\chi .
$$
This follows by substituting $v^2$ and using $\chi(D_*)=-1$. Both $\beta$ and $\beta\chi$ are nontrivial. By the elementary Gauss sum identity for Jacobi sums the product of the two Jacobi sums is $p$, since $\chi(-1)=1$. Equality would give $\sqrt p\in\mathbf Q(\mu_{p-1})$, impossible by ramification.

For a relation modulo $M^\times$ apply all rotations of the Gaussian orbit. They act on the function by inversion or identity according to their determinant sign. The absolute logarithms of the translated product computed with the unchanged function therefore depend at most on that sign. The translates are cyclic convolutions with $w$. Thus the relation vector has Fourier support in $1,\chi$ only. It remains to exclude the $\chi$ vector, for which archimedean absolute values alone need not suffice.

Use the product identity underlying (3) and index $b$ up to sign. If $xy\ne0$, then
$$
                 \sum_{b\bmod\pm1}\chi(x^2-D_*b^2y^2)=0
$$
where $b$ runs over nonzero residues up to sign. Indeed the sum over all residues is $-\chi(-D_*)=1$, and the term at zero is one. The two axes instead give $e,-e$. Write $p=\pi\bar\pi$ in the Gaussian integers. For a lattice $\Lambda$ and a line $L$ of order $p$ let $\Lambda_L$ be the enlarged lattice. One has
$$
       \prod_{u\in L\setminus\{0\}} g_u(\Lambda)^{12p}
                      =\left(\frac{\Delta(\Lambda_L)}
                                   {\Delta(\Lambda)}\right)^p
$$
up to roots of unity. To see this put the line in the direction $1/p$ for the basis $1,\tau_0$. The product before exponentiation is up to a root of unity
$$
 p\,q^{(p-1)/12}
       \prod_{n\ge1}\left(\frac{1-q^{pn}}{1-q^n}\right)^2,
                   \qquad q=e^{2\pi i\tau_0},
$$
and the enlarged lattice has basis $1/p,\tau_0$. On the square lattice the two enlarged lattices are $\pi^{-1}\Lambda$ and $\bar\pi^{-1}\Lambda$. Constants in (3) cancel in the alternating product. It follows that
$$
 \left(\prod_{b\bmod\pm1} W_{D_* b^2}^{\chi(b)}\right)^{24p}
                  =(\pi/\bar\pi)^{\pm12p e h}
                     \quad\text{up to roots of unity}.                \tag{4}
$$
No nonzero power on the right belongs to $M$, since $M\cap\mathbf Q(i)=\mathbf Q$ and the two Gaussian valuations are opposite and nonzero. This completes the rank proof.

## 3. Simultaneous power residues

Use $\alpha=(\varepsilon,W_D,W_{-D})$. The entries are independent modulo $\ell$-th powers in $L^\times$ for every sufficiently large $\ell$. Indeed use a finitely generated group of units away from the finite supports and omit the primes dividing the saturation index. A root of such a unit in $L$ must still be a unit away from the same supports. Omit also primes ramified in $L$ and $\ell=2$. Then $L$ is disjoint from $\mathbf Q(\mu_{\ell^\infty})$ by total ramification, and the independence persists over $L(\mu_\ell)$ by the norm and the prime-to-$\ell$ degree. Over $L(\mu_\ell)$ the Kummer extension adjoining the three $\ell$-th roots is therefore elementary abelian of rank three. Its intersection with the higher cyclotomic tower is trivial over this field. Indeed conjugation by $\operatorname{Gal}(L(\mu_\ell)/L)$ is scalar through the nontrivial cyclotomic character on the Kummer group and trivial on the cyclotomic tower group. There is no common nonzero quotient. It follows that the three Kummer characters on the absolute Galois group of $L(\mu_{\ell^\infty})$ have image $\mathbf Z_\ell(1)^3$. Their image is closed and already surjective modulo $\ell$.

Choose a lift $g$ of $s$ acting on $\mu_m$ by inversion. The prescribed $s$ inverts each entry of $\alpha$, since it fixes $Q_D,Q_{-D}$ and restricts nontrivially to $M$. The square $g^2$ therefore fixes the entries and the roots of unity. Its Kummer exponents are the three displayed residue exponents at Frobenius. Indeed for $x^m=\alpha_j$ the ratio $g^2x/x$ reduces to $\alpha_j^{(r^2-1)/m}$. Replacing $g$ by $b g$ with $b$ fixing $L$ and the cyclotomic tower changes those three exponents by twice the Kummer vector of $b$. This follows by conjugation, since the signs from $g$ acting on the entries and the roots of unity cancel. Multiplication by two is invertible. Thus the prescribed coset of lifts has uniform distribution on the three coordinates, by counting in a finite Galois closure.

For the density statements use Chebotarev on this closure. Under conjugation of the prescribed element the marks move to the corresponding pair. The three exponents are simultaneously multiplied by a unit modulo $m$ and possibly the last two are interchanged. Indeed the action on $M$ changes the signs of all three entries together in exponent notation, and conjugation on roots of unity rescales together as well. The tests with both labels are consequently conjugation invariant. Equivalently one counts Frobenius lifts of one representative of the prescribed conjugacy class. All conditional proportions asserted in the theorem follow. Finally $-1$ is an $m$-th power since $m$ is odd, so (2) implies the required congruence on $a$.

## 4. Removing the Gaussian marking hypothesis, even for inert Cartan primes

Let $\mathcal G$ be the **entire geometric fibre** of $X$ over 1728. All its points are defined over $H$. Indeed $G_{H'}$ acts projectively trivially on $E_i[p]$, and the extra projective sign over $H$ is induced by the automorphism $i$. Write $W_Q=W(Q)$ for $Q\in\mathcal G$.

**Lemma.** For every $Q\in\mathcal G$, no nonzero power of $W_Q$ is in $M^\times$.

An arbitrary nonsplit pair has defining form
$$
                      A x^2+Bxy+C_1 y^2
$$
in the Gaussian eigenbasis. Here $AC_1\ne0$ and $B^2-4AC_1$ is nonsquare. The case $B=0$ was proved in §2. Under replacing the marking by its diagonal translate of coordinate ratio $t$, its form of fixed determinant is
$$
                 A x^2/t+Bxy+C_1 t y^2 .
$$
Denote the corresponding point by $Q(t)$, so $Q(1)=Q$. These are Galois translates over the Gaussian field. If $W_Q^m\in M$ with $m\ne0$, then $\log|W(Q(t))|$ takes at most two values, one on each square class of $t$. The restriction of a rotation to $M$ is given by its determinant sign $(t/p)$, so these are the only two possibilities regardless of the norm. It is this weaker conclusion that we use.

Apply the calculation of §2 to $w(t)=\log|W(Q(t))|$, transforming against an even $\rho\ne1,\chi$ with $\chi=(\cdot/p)$. The nonconstant Fourier coefficient is again a nonzero constant times the same nonvanishing Gaussian ray factor, times
$$
                 \sum_{v\ne0}\rho(v) f(v),\qquad
                 f(v)=\chi(v)\chi(A+Bv+C_1v^2).
$$
This follows by the same substitution $v=ty/x$ in the Siegel product. There is no missing factor from the diagonal automorphism, since the transform is taken against an even character.

If all these coefficients vanished then $f(v)+f(-v)$ would be constant on each square class of $v$, by Fourier inversion on the even quotient. Since $f(v)=\pm1$ and $\chi(-1)=1$, its product
$$
        f(v) f(-v)=\chi(G(v)),\qquad G(v)=(A+C_1v^2)^2-B^2v^2
$$
would have the same constancy. The right side would thus be one of $\pm1,\pm\chi(v)$ for all nonzero $v$. But $G$ is squarefree, since it is a product of two separable quadratics with disjoint roots when $B\ne0$, and $G(0)\ne0$. The standard Weil bounds for quadratic character sums (equivalently the Hasse–Weil bounds on the two hyperelliptic curves) give
$$
       \left|\sum_{v\ne0}\chi(G(v))\right|\le3\sqrt p+1,\qquad
       \left|\sum_{v\ne0}\chi(vG(v))\right|\le4\sqrt p,
$$
both strictly less than $p-1$. This contradicts the asserted constancy and proves the lemma.

**Consequence.** Fix *any* Frobenius prescription $s\in\operatorname{Gal}(L/\mathbf Q)$ and let $\mathcal G_s$ denote its fixed marks in $\mathcal G$. Write $\epsilon_s=1$ or $-1$ according as $s$ fixes $M$ or acts nontrivially there. For every sufficiently large odd prime $\ell$ and every $m=\ell^k$, impose $r\equiv\epsilon_s\bmod m$ and this Frobenius prescription. In reading the power residues use $\mathbf F_r$ when $\epsilon_s=1$ and $\mathbf F_{r^2}$ otherwise. Let $v$ be the power residue exponent of $\varepsilon$ and $u_Q$ that of $W_Q$ for each $Q\in\mathcal G_s$. Among primes with $v=0$ the relative fraction for which $r$ **can divide** $j-1728$ for an integral source is bounded above by
$$
                           |\mathcal G_s|/m.                         \tag{5}
$$
In particular this excludes a positive-density set even when $r$ is inert in the Cartan field, with no restriction on the valuation of $j-1728$. More precisely the primes obeying the prescriptions and $v=0$ have relative density $1/m$ in the prescribed coset before conditioning on $v$.

To prove this, compare the actual reduction at $r\nmid6p$. On this fibre the geometric points are exactly the markings modulo $i$, and their identification and Frobenius action specialize without change. This follows by good reduction of $E_i$, étaleness of $E_i[p]$ and the unchanged automorphism group. Thus a rational reduction in this fibre must be some $Q\in\mathcal G_s$. The pair $\varepsilon,W_Q$ is multiplicatively independent by the lemma. Apply the argument in §3 to this pair instead of the triple. Both entries are raised to $\epsilon_s$ by $s$. For $\epsilon_s=1$ use $g$ itself in place of $g^2$, so the Kummer shift is by one copy of the vector. For $\epsilon_s=-1$ use the calculation as written. The pair $(v,u_Q)$ is uniform, with one common threshold on $\ell$ since the geometric fibre is finite. Consequently the chance of $u_Q=0$ conditional on $v=0$ is $1/m$ for each $Q$. A union bound proves (5), since the actual reduction requires $u_Q=a v$ for at least one $Q$. The union of these necessary tests is conjugation invariant. Its relative natural density is bounded as stated, without any assertion that the set of primes admitting an actual source itself has a natural density.

For a reflection of nonsquare determinant, $|\mathcal G_s|=(p+3)/2$. In the coordinate $z$ let the action be $z\mapsto D/z$ for $D$ nonsquare. On unordered conjugate pairs $\{z,z^p\}$ one requires stability by this action or by $z\mapsto-D/z$, since $i$ acts as negation. Besides the two canonical pairs, the possibilities are $z^{p+1}=D$ or $-D$. Each norm equation has $p+1$ solutions, none rational. Pairing conjugates and removing the single canonical pair in that equation leaves $(p-1)/2$ pairs. Negation acts freely on these, leaving $(p-1)/4$ coarse points in each family, which proves the count. This case includes the previously undetermined markings at an inert Cartan reflection.

For a fixed finite set of allowed denominator primes, the same exclusion remains available after imposing $v=0$ for a basis of the norm-one units of $M$ outside that set. Indeed (1) then takes values in that finitely generated group by the same valuation calculation. The lemma gives independence of each $W_Q$ modulo the entire group. Use the same Kummer proof, with the rank of that unit group replacing one in the exponent of the conditioning density.
