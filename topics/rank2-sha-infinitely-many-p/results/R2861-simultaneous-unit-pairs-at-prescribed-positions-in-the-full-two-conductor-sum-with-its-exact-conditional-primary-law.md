# R2861 — Simultaneous unit pairs at prescribed positions in the full two-conductor sum with its exact conditional primary law

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-simultaneous-unit-pairs-at-prescribed-positions-in-the-full-two-conductor-sum-with-its-exact-conditional-primary-law.md)。以下保留全部证明正文。

# Simultaneous unit pairs at prescribed positions in the full two-conductor sum with its exact conditional primary law

Let $A,B,C$ have coefficients $225,2025,25$ as in [the two integral CM traces](../notes/2026-12-13-a-single-additional-prime-attains-all-regular-primary-denominators-at-an-arbitrary-first-conductor-by-two-integral-cm-traces.md). Write $K=\mathbf Q(\sqrt{-3})$, $m=p^a$, $R=\mathbf Z/m$, and take $O$ at one prime of $K$ over $p$. For one or two distinct good split conductors use the groups
$$
         D_q=\mathbf F_q^\times/\mu_3,\qquad
         D_{qr}=(\mathbf F_q^\times\times\mathbf F_r^\times)/\mu_3^{\rm diag}.
$$
The diagonal denotes reduction of the **same** global unit ratio at both chosen places. Let $t(s)$ denote the label of $s/\bar s$ for $s\in\mathcal O_K$ prime to the conductors. Use the full undepleted descending-edge tables $b,c$ of the old weight-one tests on $B,C$, with real origins related by the fixed real CM isomorphism. For $d=q,qr$ set
$$
       T^{d}_j=d\sum_{i\in D_d} b_i c_{i+j},\qquad
       S^{d}_j=T^{d}_j+\eta\sqrt{-3}\,(T^{d}_{j+t(\beta)}-T^{d}_{j-t(\beta)}),
                    \qquad \eta\in\{0,1\}.
$$
All these coefficients lie in $K$ and are integral at the study place outside fixed exclusions, with $p\nmid d$. In fact the two projective torsion actions differ by a single sixth-root twist at both conductors. Thus the double lists transform by the same translations and the assertion follows from the old integral evaluations. No integrality at $q,r$ is used here.

**Theorem.** Fix any positive integer $h$. There are fixed generators $\alpha_1,\ldots,\alpha_h,\beta$ of degree-one primes at distinct rational primes, a choice of $\eta$, and a positive-density family of ordinary study primes $p$ with the following properties at **every** depth $a$.

Choose arbitrary images in $R$ for all these labels at $q$ and at $r$. There is a positive-density set of $q$ and, for each such $q$, a positive-density set of $r$ realizing them in marked order-$m$ angles. Both primes are regular for all three curves, and $r$ is an [involution prime](../notes/2026-12-13-a-class-two-frobenius-condition-kills-every-first-obstruction-and-a-single-new-prime-prescribes-all-mixed-pairings-at-full-depth.md) with the two angles split at each other's conductors. For every $i$ one has
$$
  S^{qr}_{t(\alpha_i)}+S^{qr}_{-t(\alpha_i)}
       \equiv -4\big(S^q_{t(\alpha_i)}+S^q_{-t(\alpha_i)}\big)
                          \in (O/m)^\times .                                \tag{1}
$$
Let $x_j,y_j$ be the two projected coordinates of $j\in D_{qr}$. Form the complete sums
$$
                D=\sum_j x_j S^{qr}_j,\qquad M=\sum_j x_j y_j S^{qr}_j .
$$
Put $\ell=\nu_a([X]T_{\{q\}})$ for the original cubic period and $v=\frac12\log_p|\Sha(A/\mathbf Q)[p^\infty]|$, with $v=\infty$ in the infinite case. Conditional on the specified Frobenius sets at $r$ constructed below, for each fixed allowed $q$ one has
$$
          \nu_a(D)=\ell,\qquad
          \min(\ell,\nu_a M)\ \overset{\rm law}{=}\ 
                         \min(\ell,v+\nu_a z),\qquad z\text{ uniform in }R .   \tag{2}
$$
Here valuations are truncated at $a$ and the law is a relative natural density. In particular one may give the $h$ pairs distinct positions up to sign with both coordinates units. Each pair then contributes a unit to $M$, with its value specified modulo $m$ by the one-prime table and the chosen positions. One can even use positions $(1,i)$, $1\le i\le h$, to make their **combined** contribution a unit, as the one-prime pair values will all agree modulo $m$ and $p$ may be taken greater than $h+1$.

## The fixed-slope comparison at a second prime

Use the [fixed product forms at one prime](../notes/2026-12-13-the-mixed-old-cm-correlation-on-each-fixed-algebraic-slope-is-a-fixed-weight-two-cuspidal-hecke-trace.md) for any finite list of slopes $s$. The same forms work for the two-prime slope $t(s)$. Indeed after the first pair of lines on $B$ is chosen, its two partners on $C$ must be the images by the same old isogeny $us$ following the real identification, with $u\in\mu_6/\{\pm1\}$. There are three choices in total, by the diagonal quotient. Expanding the old summands gives exactly the same finite list of fixed weight-two cusp forms $F$ at fixed marked sources as for $q$. The evaluations now sum over descending lines at both primes with factor $1/(qr)$, since both weight-one tables used that normalization before multiplication by $qr$. All introduced level primes are fixed. Take a fixed modular Jacobian product $J$ realizing their good Hecke systems, including also $A,B,C$ as factors. Take a finite normal field $L$ containing $K$, the cubic field, all old data, and the ray class field over $K$ at an integer level determining all these markings and the CM Hecke characters' finite parts.

Suppose $r$ splits completely in $L$ and acts on $J[m]$ as $-I$. We have $r\equiv1\bmod m$. On the fixed forms $T_r F\equiv-2F\bmod m$. Indeed all the good Hecke traces are $-2$ modulo $m$, and the finite decompositions and integral models exclude only finitely many study primes. Evaluation preserves this congruence at every marked $q$-neighbor since the isogenies have degree prime to $p$ and preserve integral differential bases. Use the good Hecke normalization with transported old markings as in the one-prime proof, taking $r$ trivial at the old level. There are two horizontal $r$ lines to subtract. Write $r=\pi\bar\pi$ with $\pi$ congruent to one at the chosen old level. The endomorphisms $\pi,\bar\pi$ preserve the old markings and permute the descending $q$ lines, which need only be preserved as a set. The weight-two differential factors, including normalization, thus contribute
$$
                           (\pi^2+\bar\pi^2)/r\equiv2\bmod m
$$
times the original sum at $q$. Here $\pi,\bar\pi\equiv-1\bmod m$ by the scalar condition on the CM curve and the chosen trivial ray class. This calculation can be made before quotienting by the $q$ line, by commutation of the two quotients. Subtracting gives
$$
                       T^{qr}_{t(s)}\equiv-4T^q_{t(s)}\pmod m.             \tag{3}
$$
In particular it applies to both signs and all the translations in (1), using products of generators and conjugates for the slopes.

## A common witness for the even readings

Take the good split witness $q_0$ with a nonzero large prime-order Fourier component in the fixed-slope argument. If the even part is nonzero take $\eta=0$. Otherwise the table is odd, and taking a difference of translations by a label generating that prime quotient and its negative gives a nonzero even array by evaluation at the primitive character. Take $\eta=1$ in this case. Lift the needed translating label to $\beta$, and the same label where the even reading is nonzero to all the $\alpha_i$, using split residue classes at $q_0$ and degree-one primes in the corresponding ray classes. Choose distinct prime supports avoiding the old bad set. In the unchanged case take any additional such $\beta$. All the even readings are now equal and nonzero at $q_0$. As in the fixed-slope proof, $q_0$ is a good prime for the chosen product forms and the one-prime trace identities apply there.

Use the [common homotheties and Kummer argument](../notes/2026-12-13-a-single-true-mixed-cm-slope-is-a-unit-at-positive-density-study-primes-with-arbitrary-prescribed-angular-labels-and-depth.md) with all the chosen slopes and products at once. More explicitly take a common exponent $C_0$ such that the image over $L$ contains every scalar $u^{C_0}I$ for large $p$, and restrict to study primes splitting completely in a fixed normal field containing $K,\mu_{2C_0}, q_0^{1/(2C_0)}$ and the finite coefficient fields, outside fixed exceptions including the divisors of the common nonzero reading. For $z_0^{2C_0}=q_0$ take the scalar $z_0^{-C_0}I$ over $L$ times a Frobenius lift at $q_0$. The resulting joint action on $L,J[m]$ gives multiplier one, regularity on all three curves, and scales the common even reading by $z_0^{-C_0}$ modulo $m$. All prescribed $q$ positions are permitted by the Kummer argument there, since each radicand has its own valuation-one place and the central scalar with multiplier nontrivial modulo $p$ rules out a common Kummer quotient. This proves the first-prime assertion by Chebotarev. We can discard all $q$ in the fixed levels or radicand supports.

## Compatibility at the second prime and the complete sum

The action $-I$ over $L$ on $J[m]$ exists by the same scalar theorem since $2C_0\mid p-1$. Write $D_0=K(A[m])$. Adjoin to $D_0$ the class-two field of the involution test, the order-$m$ angular field at $q$, and $m$th roots of the ratio of a generator of the chosen prime at $q$ to its conjugate. Call the resulting normal field $V_0$. It is a $p$-extension of $D_0$, unramified away from $p,2,3,5,q$. On $V_0 L(J[m])$ the preimage of the order-two group generated by the specified scalar over $L$ has kernel of odd order, so it has an involution lifting the scalar. Its actions on the $q$ angular field and the ratio radical are trivial, since it fixes $K,\mu_m$ and the remaining actions there have odd order. This gives the required mutual splitting.

All the extra Kummer positions at $r$ are still free. For a radicand $u=s/\bar s$ with $s=\alpha_i$ or $\beta$, take inertia over its distinguished place inside $G_L$. It fixes $V_0$ and $\mu_m$, acts trivially on the other radicals and acts surjectively by translations on $u^{1/m}$ by its prime-to-$p$ valuation over $L$. It need not fix $J[m]$. Commute it with an element of $G_L$ scalar on $J[m]$ with multiplier $c\not\equiv1\bmod p$. The commutator fixes $V_0$ by normality, fixes $L(J[m])$ by centrality, and multiplies the chosen translation by $c-1$, up to sign and a unit from the commutator convention. This proves full independence with the entire involution test retained. We may therefore impose the indicated images at $r$, using the Kummer coordinates at selected places. Individual marked Frobenius restrictions mean their conjugacy saturations for rational primes, allowing a choice of place. This gives (1) by (3).

Project from $D_{qr}$ to the two angles of order $m$. Group-algebra projection commutes with inversion and multiplication, so the projected correlation is precisely $qr$ times the inverted Artin table times the Eisenstein table. The translation operator defining $S$ is a unit by augmentation one. As in the two integral traces proof, the norm-sum corrections there are also units at $p$ and can be omitted. The augmentation and the $r$-axis derivative vanish modulo $m$. Thus the valuation of $D$ and the ideal $(D,M)$ are unchanged by all these units or inversion. They are the original one-prime valuation and the joint ideal of [the arbitrary-first-prime theorem](../notes/2026-12-13-every-regular-first-conductor-tests-the-whole-primary-with-one-additional-involution-prime-and-the-exact-joint-law-of-the-two-coefficients.md).

Finally its uniform translations of the mixed obstruction still apply in every additional Frobenius fiber used above. In the triple commutator $[[\gamma,u],w]$ take $\gamma$ in inertia at the chosen prime of $K$ over $q$ giving a generator in the $q$ angle. This is possible by total ramification. It fixes $L(J[m])$ and every extra slope radical by good reduction and unramifiedness at $q$. The triple commutator therefore fixes those fields as well, while the choices of $u,w$ for the original point evaluations are unrestricted. It fixes the original class-two and mutual splitting data as in that theorem. The same permutation count works for each marked fiber, hence for their conjugacy union since the valuation test is invariant. This proves (2), including when $\ell\le v$ and the law is constant.

For the final example sum (1) with multipliers $i$. The result is a unit times $h(h+1)/2$. Thus even a nonzero subtotal at arbitrarily many fixed marked positions is compatible with the entire conditional law. When the usual primary is infinite, (2) forces the remaining entries to cancel that subtotal at the full requested precision. Noncancellation of the complete sum for infinitely many different study primes is still required.
