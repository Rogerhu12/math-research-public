# Simultaneous Cartan signs at positive cubic contacts

Let $E/\mathbf Q$ be non-CM, $J=j(E)=m/n$ in lowest terms with $n>0$, and $k$ the sign field of its two-torsion. Write $i$ for the character of $\mathbf Q(\sqrt{-1})$ and $\delta$ for the character of $k=\mathbf Q(\sqrt{J-1728})$. For any finite collection of distinct exceptional primes $p>37$ on this curve write $\varepsilon_p$ for its original Cartan character and put $P=\prod_p p^{b_p}$, where each indicated nonsplit-normalizer depth is attained. Suppose $k\ne\mathbf Q,\mathbf Q(i)$ and put $D=|\operatorname{disc}k|$. In each instance below, an element of $G_{k(i)}$ is exhibited on which every indicated $\varepsilon_p$ is negative. Hence the simultaneous bound of [R2090 (2090.2)](../results/R2090-the-fourth-power-two-division-discriminant-and-all-eligible-cartan-depths.md) gives
$$
                     P^2\ll_\epsilon D^{1/2+\epsilon}.                  \tag{1}
$$
The implied constant is ineffective. Every factor of the product belongs to the same curve.

## One local conjugation action

Call $q\ge5$ a positive cubic contact when $v_qJ>0$ and $3\nmid v_qJ$. For $p\ne q$, the curve has potentially good reduction there and $v_q\Delta=3v_qc_4-v_qJ$ is nonzero modulo three. The discriminant of a good model after extension has valuation zero and scales by a twelfth power. Consequently the inertia image on a prime-to-$q$ Tate module contains a three-subgroup. The good special fiber has $j=0$ and its automorphism group in characteristic $q\ge5$ is cyclic of order six. In particular the subgroup of order three is unique.

On the two-torsion that subgroup acts as a three-cycle. Its action is faithful since the reduction kernel on $T_2$ is pro-two. On $E[p]$ its action is faithful even projectively, since its determinant is one and the order-three geometric automorphism is nonscalar. In the original projective dihedral group its image lies in the rotation group. The action of $D_q$ by conjugation on this single group of order three is read on $E[2]$ as $\delta$ and on $E[p]$ as $\varepsilon_p$. Specialization after good reduction is equivariant for the inertia and Frobenius actions on prime-to-$q$ torsion, so these are equal characters on $D_q$. The local class of $J-1728$ is $[-3]$, as $J-1728$ reduces to $-3\cdot24^2$ and $q\ge5$. Both characters are therefore unramified and take $(-3/q)$ on a degree-one Frobenius.

If the contact is $q=p$, supersingularity at $j=0$ and inertness of the original $p$ in its Cartan field give $p\equiv2\bmod3$ and $\varepsilon_p(\mathrm{Fr}_p)=-1$. The same value for $\delta$ follows from its unit square class at $p$. These are the original residual-prime inputs of R5 and R294. In particular (2) below includes an exceptional residual prime that is itself a contact.

If instead $q=3$ and the actual geometric inertia has a wild subgroup of order three after projection by its scalar signs, that normal $C_3$ furnishes the same equality on all of $D_3$. Indeed the projective good-fiber automorphism group in characteristic three at $j=0$ is $S_3$, with unique $C_3$; the actions on prime-to-three two-torsion and projective $p$-torsion are faithful on this subgroup for the same reasons. Thus $\delta=\varepsilon_p$ on $D_3$ for each original $p$. The character $i$ takes $-1$ on any lift of residue degree one. This works whether or not $k$ ramifies at three.

## Combining residues on the original curve

In the triple $(i,\delta,\varepsilon)$ the last entry denotes a common value for **all** indicated Cartan fields, including when the fields differ. A positive contact of residue $q\bmod12$ contributes the following row at a degree-one Frobenius.
$$
\begin{array}{c|rrrr}
 q\bmod12&1&5&7&11\\ \hline
 i&+&+&-&-\\
 \delta&+&-&+&-\\
 \varepsilon&+&-&+&-
\end{array}                                                            \tag{2}
$$
The wild three case contributes a row $(-,a,a)$ for $a=\pm1$. Each local element can be chosen in $G_{\mathbf Q}$ using a place of the same algebraic closure. The three types of sign are characters on $G_{\mathbf Q}$, so their values multiply on the product of such elements.

* If $J>1728$, (1) holds in the presence of a contact $q\equiv7\bmod12$, or of two contacts in the classes $5$ and $11$. In either case (2) supplies $(-,+,+)$. Multiplying by complex conjugation $(-,+,-)$ gives $(+,+,-)$.
* If an odd prime $\ell$ has $v_\ell n$ odd, (1) holds in the presence of a contact $q\equiv5\bmod12$, or of two contacts in the classes $7$ and $11$. These supply $(+,-,-)$. At the pole $\ell$, $\delta$ is ramified since $v_\ell(J-1728)=-v_\ell n$. Every $\varepsilon_p$ is unramified: the Tate scalar disappears projectively and the projective nonsplit normalizer has order prime to $p$. A pole at the residual prime is excluded by R2. As $i$ is unramified, we can take an element of $I_\ell$ with values $(+,-,+)$ and multiply. This case allows real or imaginary $k$.
* For the nonabelian dyadic row $J=(4u)^3$ locally at two, $u\equiv5\bmod8$, (1) holds for $J>1728$ and arbitrary denominator whenever there is a contact $q\equiv7,11\bmod12$ or there is wild cubic inertia at three. The [dyadic classification](2026-12-07-the-original-dyadic-field-from-the-valuation-and-a-fourth-power-bound-for-all-depths.md) gives a single $\sigma_2$ with values $(-,-,+)$: in the basis $[-1],[5],[2]$ choose $(-,+,-)$, using $\delta_2\in\{[2],[10]\}$ and $\varepsilon_{p,2}\in\{[5],[-2],[-10]\}$. The contact or the degree-one lift at three supplies $(-,a,a)$. Multiply by complex conjugation for $a=+$ and by $\sigma_2$ for $a=-$. This pays the full product, including the local class $-[J-1728]_2$ left out by the dyadic sign alone. The branches $J<1728$ or nonsquare denominator were already obtained in the dyadic note.

A contact $q\equiv7,11\bmod12$, or wild cubic inertia at three, also excludes $\varepsilon_p=i\delta$ as a global identity for every original prime. Indeed at a degree-one lift both characters $\delta,\varepsilon_p$ agree and $i$ is negative. This distinction concerns the global quadratic fields even when their local classes have a prescribed equality at two.

## At three for primes congruent to one modulo three

Here take the product only over the indicated exceptional $p\equiv1\bmod3$. Suppose first that $v_3J>0$. On the good supersingular special fiber in characteristic three, every degree-one Frobenius lift on the original $p$-torsion has integral trace $a\in\{0,3,-3\}$ and determinant three. For each lift one may take the good reduction over a totally ramified extension with residue field $\mathbf F_3$ by the Frobenius-section argument of R1318, §2. Its supersingular trace is divisible by three, and the Hasse bound gives the three listed values. The two possible discriminants $-12,-3$ are nonzero squares modulo $p\equiv1\bmod3$. Therefore no such lift can be in the original nonsplit Cartan. All lifts take the value $-$, so $\varepsilon_{p,3}$ is unramified and inert.

If $k_3$ is ramified, take $\tau_3$ of inertia of values $(+,-,+)$. In the above dyadic row with $J>1728$, $c\sigma_2\tau_3$ fixes $k(i)$ and is negative in all the indicated fields. If $k_3$ is unramified inert, a residue Frobenius at three has values $(-,-,-)$, so its product with $\sigma_2$ suffices. Thus in this dyadic row with $J>1728$ and $v_3J>0$, (1) holds for all the $1\bmod3$ depths whenever $k_3$ is nonsplit. In particular $v_3J>3$ implies $v_3(J-1728)=3$ and automatically gives ramification in $k$. Under a global identity $\varepsilon_p=i\delta$ the preceding result forces $k_3$ split; the original cube-numerator condition of R15 at $p\equiv1\bmod3$ then forces $v_3J=3$.


For $v_3J=0$ the curve has a good ordinary quadratic twist at three. In fact a Weierstrass model with $a_1=1,\ a_2=a_3=a_4=0$ has $c_4=1$ and $\Delta=-a_6-432a_6^2$; Hensel's lemma supplies $a_6\in\mathbf Z_3^\times$ with $\Delta=1/J$. As $J\notin\{0,1728\}$, the original curve has the same projective torsion representation. The reduction is ordinary since its $j$ is nonzero in characteristic three. Its nonzero trace, bounded by $2\sqrt3$, stays nonzero modulo **every** $p>37$. All original Cartan characters are unramified and split at three. The local sign of $k$ on Frobenius is $(J\bmod3\mid3)$, the quadratic character of the unit $J\bmod3$. Whenever this is $\operatorname{sgn}(J-1728)$, the product of complex conjugation with Frobenius at three has signs $(+,+,-)$, proving (1) for the whole original product with arbitrary dyadic behavior and denominator. This last argument uses the ordinary Frobenius test and the simultaneous-product criterion.
