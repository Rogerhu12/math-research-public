# R2119. A compulsory positive quadratic factor and almost full scalar CM Frobenius at a genuine numerator contact

Let $d=11,19,43,67,163$, $k=\mathbf Q(\sqrt{-d})$, and $A=A_d$ be the fixed CM curve of minimal discriminant $-d^3$. Use the original five-field branch of the exact-level theorem: $E/\mathbf Q$ is non-CM, has a pole, $N\ge82$ is its actual pole gcd, $E[N]\simeq A[N]$, and every prime factor of $N$ is inert in $k$. Write $J=j(E),\ j_0=j(A)$ and $H=h(J)$, the absolute logarithmic height. One actual pole has prime $v\ge N-1$ and order at least $N$, so $H\ge N\log(N-1)$. Use the common quadratic normalization of the bare-cubic theorem: twisting by $-d$ if necessary gives the exponent three at $d$, preserves the comparison by the rational $d$-isogeny $A^{(-d)}\to A$, and preserves $J$. The resulting curve is good away from $d$ and the actual poles, including at 2 and 3.

Use the coprime integers $(X,Z)$ of the bare cubic record. Define the one explicitly given positive factor
$$
 \alpha_d=A'_dX+B'_d Z+\sqrt{-d}\,Z,\qquad
 Q_d=\mathrm N_{k/\mathbf Q}(\alpha_d)=(A'_dX+B'_d Z)^2+d Z^2 .
$$
The pairs $(A'_d,B'_d)$ in the five successive fields are
$$
 (-4,31),\quad(-12,171),\quad(-120,8127),\quad
 (-660,130851),\quad(-80040,272570067).
$$
At a prime $q$ split in $k$ put
$$
 4q=a_q(A)^2+d s_q^2,\quad s_q>0,\qquad n_q=N/(N,s_q).
$$
A contact is such a split prime with $v_q(J-j_0)>0$. It is never a pole. The actual good Frobenius of $A$ is scalar modulo $c\mid N$ precisely if $c\mid s_q$. Let $\mu(q)=v_q(Q_d)\log q$. The following constants are effective and absolute:
$$
 \sum_{\substack{q\mid Q_d\\q\ {\rm contact}}}\mu(q)=H/3+O(1),\qquad
 \sum_{\substack{q\mid Q_d,\ q\ {\rm contact}\\g\mid n_q}}\mu(q)
       \ll\frac{2^{\omega(g)}(1+H)}{g}\quad(g\mid N).                 \tag{1}
$$
Consequently for $0<\delta<1$, outside at most $\delta H/3+O(1)$ of the compulsory mass $H/3+O(1)$, the very same $q$ satisfies
$$
 n_q\le(2+\log(3N))^{C/\delta},\quad
 (N,s_q)\ge\frac{N}{(2+\log(3N))^{C/\delta}},\quad
 q\ge\frac d4\frac{N^2}{(2+\log(3N))^{2C/\delta}}.                   \tag{2}
$$
In particular such a genuine contact exists for every sufficiently large $N$. For each $P=p^h\parallel N$, the full $P$-scalar contact condition fails on at most $O((1+H)/p)$ of the mass, *independently of the exponent*. For large $p$, a positive fraction therefore consists of contacts $P\mid s_q,\ q\ge dP^2/4$. For any $p$ there is an absolute $C_1$ such that once $P$ is sufficiently large a positive fraction consists of actual primes scalar on a divisor of $P$ at least $P/C_1$, yielding $q\gg P^2$. These include the small inert prime-power factors of the exact level. A large pole, a prime with nontrivial twist alone, or a prime suggested by Chebotarev outside the numerator does not give this assertion.

## The quadratic factor and its exact height contribution

The fixed minimal equation is $y^2+y=x^3+a_2x^2+a_4x+a_6$ as in the [bare cubic theorem](R2119-five-bare-binary-cubic-perfect-powers-and-the-original-cm-comparison-in-both-directions.md) (formal commit be830a5382f1b96d5fe356ba2b725830c3b61780). Write $a=-c_4(A)/48,\ b=-c_6(A)/864$. Its short roots $r_i$ satisfy $r_i^3+ar_i+b=0$, and the integral generators are $\theta_i=2(r_i-a_2/3)$. The matched original roots before passage to the short equation have double $x$-coordinates $u\theta_i+v\theta_i^2$ up to a common integer, where $v=2Z,\ u=X-v\,\operatorname{Tr}\theta=X+2a_2v$. Substitution and the trace-zero translation give
$$
 e_i=t r_i+z(r_i^2+2a/3),\qquad
             t=X+4a_2 Z/3,\quad z=4Z .
$$
The two conjugate signed contact factors are
$t+z(3b/(2a)\pm d\sqrt{-d}/(24a))$ by the [six-component theorem](R2119-each-oriented-contact-component-and-all-moving-directions-at-the-full-cm-level.md), §3 (source 6fd62c9ff270cbfc93a834026315c51512ee3668). Multiplication by $6a/d$ gives exactly the displayed factors, since
$$
 A'_d=2(3a_4-a_2^2)/d,\qquad B'_d=(36a_6+9-4a_2a_4)/d .
$$
The resulting norm $Q_d$ is positive definite: the fixed real linear map $(X,Z)\mapsto(A'_dX+B'_dZ,\sqrt d\,Z)$ is invertible. Thus with $M=\max(|X|,|Z|)$ one has $\log Q_d=2\log M+O_d(1)$.

More explicitly $F=G_d(X,Z)$, the bare index cubic, satisfies
$$
                   J-j_0=\kappa_d Q_d D_4/F^2                         \tag{3}
$$
for a nonzero rational constant and the integral homogeneous quartic formed by clearing denominators in the remaining four linear factors. Indeed the product of the two signed $c_6$ cubics is $c_6(E)^2-w^2c_6(A)^2=\Delta_E(J-j_0)$, and $\Delta_E=-d^3F^2$. The six factors have distinct projective roots on the pencil and are disjoint from the three roots of $F$. In particular a cusp and contact would give zero $c_4,c_6$, forcing all three $e_i$ to vanish, and substitution into the three distinct $r_i$ gives $t=z=0$, not a projective point. The distinctness among the signed factors themselves follows from the opposite norm terms and the three distinct roots, one rational linear factor and the conjugate pair recorded in the six-component theorem.

Both numerator and denominator of (3) have degree six; their homogeneous resultant is nonzero. After clearing fixed constants their values on a primitive integer pair have gcd bounded by a fixed integer, by the Bézout identities on both affine charts and primitivity. Their maximum absolute value lies between fixed positive multiples of $M^6$, by homogeneity and compactness on $\max(|u|,|v|)=1$; explicit lower constants also follow from the Bézout identities. Translation by $j_0$ changes height by at most $\log(1+|j_0|)$. Hence $H=6\log M+O_d(1)$ and $\log Q_d=H/3+O_d(1)$.

Away from a fixed effective set a divisor of $Q_d$ splits in $k$ and has $v_q(J-j_0)=v_q(Q_d)$, by primitivity, the discriminant of $Q_d$, and its resultants with $D_4,F$. We account for every fixed prime as well. A nonsplit prime has no projective $\mathbf Q_q$-root of this norm quadratic, so its valuation on primitive pairs is bounded. Effectively remove the common power of $q$ in $A'_dX+B'_dZ,Z$, which divides $A'_d$; then a square congruence to $-d$ at arbitrarily high powers is impossible (valuation parity and the unit square test, modulo eight at 2). At a fixed split prime the resultant bounds $\min(v_q(Q_d),v_q(F))$. Since $D_4$ is integral, (3) gives
$$
                    v_q(Q_d)\le\max(0,v_q(J-j_0))+C_q.                \tag{4}
$$
Indeed once $v_q(Q_d)$ exceeds the resultant bound, $v_q(F)$ is bounded. The constants vanish outside a finite set. These statements give the first part of (1), including the bounded loss at noncontacts.

## Testing every divisor on the same original comparison

Every split $q$ is good ordinary for $A$: it is good outside $d$, and $k\otimes\mathbf Q_q=\mathbf Q_q^2$ cannot embed in the local division algebra of a supersingular reduction. Its Frobenius $\pi_q\in\mathcal O_k$ has norm $q$; writing $\pi_q=u+w\omega,\ \omega=(1+\sqrt{-d})/2$ gives $|w|=s_q$ and the stated trace formula. Its integrality and membership in $\mathcal O_k$ follow because at ordinary reduction the endomorphism algebra is the embedded CM field and $\mathcal O_k$ is maximal. At any inert $p$, $T_p(A)$ is free of rank one over the unramified quadratic DVR $\mathcal O_k\otimes\mathbf Z_p$. Since $\omega$ is nonscalar mod $p$, this proves the exact scalar criterion at $p^h$, including $p=2$.

We apply the [ordinary CM determinant](R2119-ordinary-contacts-with-the-actual-cm-companion-and-projective-frobenius-depths.md), §§1–4 (formal commit 56644787785278c71a22fac6ee32ee4069634a5a). Its form for a divisor $g\mid N$ bounds the contact mass when $g\mid N/(N,s_q)$; imposing $g\mid s_q$ here would give a different condition. Three verifications allow every split prime and every small inert modulus in the present application.

First, split $q$ never divides $N$. No split $q\ge5$ divides $j_0(j_0-1728)$: its ordinary reduction would acquire an order-three or four automorphism, forcing the quadratic endomorphism algebra $k$ to equal $\mathbf Q(\sqrt{-3})$ or $\mathbf Q(i)$, neither of the five possibilities. The prime 2 is inert in all five fields; 3 is inert except when $d=11$, where $j_0=-32768\not\equiv0\bmod3$. At a split contact both curves are good by the original normalization. The Frobenius on the good model, even after a totally ramified extension of residue degree one, is the actual $A$-Frobenius used above.

For the complete local thickness even at $d=11,q=3$, use
$$
 C_j:\ y^2+xy=x^3-\frac{36}{j-1728}x-\frac1{j-1728}.
$$
It has $c_4=j/(j-1728)$, $\Delta=j^2/(j-1728)^3$ and invariant $j$. The two units $j,j-1728$ give a good integral model for $j=J,j_0$. The two equations agree modulo $q^m$, $m=v_q(J-j_0)$. Since the characteristic-zero invariants are non-special, the original curve with either invariant is a quadratic twist of its $C_j$; the twist is unramified because both curves have good reduction, as seen on their prime-to-$q$ Tate modules. Isomorphisms extend on good models after a common unramified extension. Thus the actual curves are geometrically isomorphic all the way modulo $q^m$, without any division by three. The transported $\omega$ gives a geometric endomorphism of degree $e=(1+d)/4$ over this whole thickening.

Second, for $p^h\parallel N,\ v_p(s_q)=a<h$, the same scalar $u$ above is subtracted from both good Frobenius matrices under the original comparison. It gives on $T_p(E)$ a matrix $(\operatorname{Frob}-uI)/p^a$, regular nonsplit mod $p$ and identified modulo $p^{h-a}$ with the unit multiple $(w/p^a)\omega$ of the companion. This follows by lifting the change of basis and dividing the actual congruence. Its centralizer modulo $p^{h-a}$ is the unramified quadratic algebra, by a cyclic basis. The globally transported $\omega$ commutes with that matrix at the remaining depth. The locally transported endomorphism also commutes, since the ordinary special fibre has commutative endomorphism algebra. Both solve $T^2-T+e=0$ in this centralizer. The two roots are distinct and simple at **every** inert prime, including 2 (there $T^2+T+1$) and 3 when inert. Hence each is one of the two CM conjugates of the other modulo $p^{h-a}$. Since $q\nmid N$, finite étale specialization identifies these on the entire $q^m$-thickening. When $a\ge h$ the component is already scalar on the full level and gives no factor of $n_q$. Thus for each $g\mid n_q$ the truncated endomorphism agrees on $E[g]$, at each place, with one of at most $2^{\omega(g)-1}$ pairs of simultaneous conjugate global graph matrices (for $g>1$). Conjugation means $1-\omega$, with no inverse assumption.

Third, the geometric and height constants of the graph bound are uniform in $p,h,N,g$. Here is the dependence. For a tuple on $E[g]$, trace is 1, determinant $e$, and its reduction is nonscalar at every factor. On the quotient of $E^2$ by its graph an effective curve pulls back to a symmetric positive semidefinite integral matrix $g\bigl(\begin{smallmatrix}u_1&v\\v&w_1\end{smallmatrix}\bigr)$. Independence of 1 and the matrix over each residue field gives divisibility by $g$; the theta commutator gives $g\mid u_1+e w_1+v$, a positive linear functional at most $(e+2)(u_1+w_1)$. The adjunction and pushforward argument of the ordinary CM determinant therefore gives an injective evaluation in degree $l=2\lfloor g/6\rfloor$ for $g$ above a threshold depending only on $e$. In the good special fibre the graph $Z_0$ of the local endomorphism satisfies $Z_0^2=0,\ (D_1+D_2)\cdot Z_0=1+e$. The sections vanishing along $bZ_0$, $b<l/(1+e)$, have dimension $l^2-lb(1+e)$ and zero first cohomology. The integral colon filtration for the graph ideal $(q^m,f)$ yields a local normalized sum of Smith valuations at least $ml/(8(1+e))$ after division by $l^2$. The marked Moret–Bailly model and the archimedean evaluation estimate bound the total logarithmic cost per global determinant by $H/12+O(1)+\log(l+H+20)\ll1+H$. Here $g\le N\le 1+H$ via the actual pole; no period theorem for small primes is being assumed. These arguments from the cited determinant proof use primeness to the *contact* characteristic, nonscalarity and simple quadratic roots at the *modulus* primes; they impose no lower bound 37 on those primes in this application. Summing one selected representative per pair over the actual local degrees gives
$$
 \sum_{\substack{q\ {\rm contact}\\g\mid n_q}}v_q(J-j_0)\log q
                  \ll_e 2^{\omega(g)}(1+H)/g .
$$
For the bounded $g$ below the degree threshold, use the height of the nonzero numerator of $J-j_0$ directly. The five values of $e$ are fixed. By (4) passage to $\mu$ adds just $O(1)$, absorbed since $g\le1+H$. This proves the second part of (1) uniformly even at $g=p^i$ with varying $i$.

## Concentration at nearly the full level and a small exceptional norm

Expand $\log n_q$ into the contributions $\log p$ for every $p^i\mid n_q$. Applied separately with $g=p^i$, (1) gives
$$
 \sum_{q\mid Q_d,\ q\ {\rm contact}}\mu(q)\log n_q
  \ll(1+H)\sum_{p\mid N}\sum_{i=1}^{v_p(N)}\frac{\log p}{p^i}
  \ll(1+H)\log(2+\log(3N)).
$$
For the last inequality separate $p\le\log(3N)$, where partial summation with the elementary Chebyshev estimate gives $\sum_{p\le x}\log p/(p-1)\ll\log(2x)$, from larger $p$, where $\sum_{p\mid N}\log p\le\log N$. Markov's inequality and the total mass (1) prove (2). The last lower bound in (2) uses $q\ge d s_q^2/4$. No independence of primes or of their orientations enters the moment calculation.

At a specific $P=p^h\parallel N$, $P\nmid s_q$ is exactly $p\mid n_q$, even if $h$ is large. Thus (1) at $g=p$ costs $O((1+H)/p)$. For a bound uniform down to $p=2$, choose the least positive $b$ with $p^b\ge C_1$, with $C_1$ an absolute constant large compared with the implied constant in (1). For $h\ge b$ the mass $p^b\mid n_q$ is then $<H/6$ once $H$ is large. All remaining contacts have $p^{h-b+1}\mid s_q$ and $p^{b-1}<C_1$. If $h<b$ then $P<C_1$. This proves the claimed local prime-power conclusions.

There is a concrete ring-order form of the single-prime assertion. The five fields have class number one and units $\{\pm1\}$. For the above $P$ factor $\alpha_d=\xi\eta$ in $\mathcal O_k$, putting in $\xi$ exactly the prime-ideal factors above scalar contacts with $P\mid s_q$, with their actual multiplicities. Such a prime ideal is generated by $\pi_q$ or $\bar\pi_q$ up to sign, and both lie in $\mathbf Z+P\mathcal O_k$. Consequently
$$
 \xi\in\mathbf Z+P\mathcal O_k,\quad (\mathrm N\xi,P)=1,\qquad
 \log|\mathrm N\eta|\ll (1+H)/p .
$$
The last inequality uses the single-prime estimate and the $O(1)$ total norm contribution of all noncontacts; $H\ge P$ absorbs the fixed constant. In particular the explicit $\alpha_d$ is congruent modulo $P\mathcal O_k$ to an integer unit times this small residual factor. This does not force the residual factor itself to be a unit. For a bare nontrivial solution of the five norm-power equations at large prime exponent, the converse theorem gives an actual curve, so (1)–(2) and this norm statement apply to those same primitive integer parameters. Neither the original pole support nor the set of contacts has been assumed bounded.


## A primitive norm and exact consumers of the original level

The displayed $Q_d$ is not primitive as an integral binary form: its content is $4$. It is therefore necessary to remove the actual integer content of its algebraic factor before using a prime-power hypothesis. Write
$$
 x=A'_dX+B'_dZ,\qquad
 c=\gcd(A'_dX+(B'_d-1)Z,\,2Z)>0,\qquad
 \theta={x+Z\sqrt{-d}\over c}.
$$
The gcd is taken in absolute value. Since $(X,Z)=1$, $c\mid2|A'_d|$. With $\omega=(1+\sqrt{-d})/2$, the two integral coefficients of $\theta$ in the basis $1,\omega$ are coprime. An inert prime cannot divide its norm: otherwise it divides $\theta$ in $\mathcal O_k$ and both coefficients. At the ramified prime $d$, the norm valuation is $e\in\{0,1\}$, since the square of the prime ideal above $d$ is $(d)$. Define
$$
 \xi={\theta\over(\sqrt{-d})^e}\in\mathcal O_k,\qquad
 Q^*=\operatorname N(\xi)={Q_d\over c^2d^e},\qquad
 I={\xi-\bar\xi\over\sqrt{-d}}\in\mathbf Z.                            \tag{5}
$$
The element $\xi$ is still primitive. Every prime factor of $Q^*$ splits in $k$, and at most one of its two prime ideals divides $\xi$. All factors removed in (5) have norm bounded absolutely over the five fields, so
$$
                         \log Q^*=H/3+O(1).                           \tag{6}
$$

Every prime divisor of $Q^*$ is in fact a genuine positive contact, without a further exceptional-prime filter. Here is an exact polynomial verification which also fixes all normalizations. Let $G$ be the bare cubic and let $C(X,Z)=c_4(E)$ in its integral pencil. Directly from the trace-zero roots in the proof,
$$
\begin{split}
 C(X,Z)={}&(16a_2^2-48a_4)X^2
 +(64a_2a_4-576a_6-144)XZ\\
 &+(256a_4^2-768a_2a_6-192a_2)Z^2 .
\end{split}                                                         \tag{7}
$$
For the five stated rows, exact polynomial division and the Sylvester determinant give
$$
 {Q_d\over4}\mid C^3-c_4(A)^3G^2\quad\hbox{in }\mathbf Z[X,Z],
 \qquad
 \operatorname{Res}_X(Q_d(X,1),G(X,1))=2^6d^3,
 \qquad
 \operatorname{Res}_X(C(X,1),G(X,1))=2^{16}d^6.                       \tag{8}
$$
The first divisibility also follows from the already proved signed factorization over $\mathbf Q$ and Gauss's lemma, since $Q_d/4$ is primitive. All inputs of (8) are explicit: $G=X^3+4a_2X^2Z+16a_4XZ^2+16(4a_6+1)Z^3$ and the five Weierstrass rows are those of the bare cubic theorem. For example the five quadratic coefficient triples $(A_d'^2,2A'_dB'_d,B_d'^2+d)$ are
$$
\begin{gathered}
(16,-248,972),\quad(144,-4104,29260),\\
(14400,-1950480,66048172),\\
(435600,-172723320,17121984268),\\
(6406401600,-43633016325360,74294441424384652).
\end{gathered}
$$
Their contents are all $4$. The root verified (8) using integer pseudo-division with zero remainder and fraction-free determinants, without reduction modulo a test prime.

If $q\mid Q^*$, it is split and so $q\nmid2d$; the resultant and the primitive pair imply $q\nmid G(X,Z)$. Using
$$
             J-j_0={C(X,Z)^3-c_4(A)^3G(X,Z)^2\over-d^3G(X,Z)^2}
$$
in (8) now gives $v_q(J-j_0)\ge v_q(Q_d)\ge v_q(Q^*)$. This includes the split prime $3$ for $d=11$; its full integral thickness was proved above. The moments and divisor tests therefore hold with
$$
                  M_q=v_q(Q^*)\log q,\qquad q\mid Q^*,
$$
and their total is exactly $\log Q^*$.

There is an effective absolute constant $K$ such that, for every one of these actual primes $q$,
$$
 N\ \mid\ s_q\,
 \operatorname{lcm}\left(1,\ldots,
       \max\left(1,\left\lfloor{K(1+H)\over M_q}\right\rfloor\right)\right).
                                                                         \tag{9}
$$
To prove it, fix $p^h\parallel N$. If $a=v_p(s_q)<h$, take the *same original comparison* at $g=p^{h-a}\mid n_q$ in (1). The summand $M_q$ is positive, and $2^{\omega(g)}=2$, so
$p^{h-a}\le K(1+H)/M_q$ after choosing $K$ to cover the uniform graph constant. That missing prime power divides the lcm in (9). If $a\ge h$ there is nothing to supply. This proves (9) simultaneously at all prime factors.

Several consequences retain the whole original modulus.

* There is an effective absolute integer $C_{\mathrm{lev}}$ such that
$$
                  N\mid C_{\mathrm{lev}}\,
                    \operatorname{lcm}_{q\mid Q^*}s_q.                \tag{10}
$$
For large $H$ the total mass in (6) exceeds $H/4$. Choose an absolute $C_0$ so large that the bound in (1) at $g=p^b\ge C_0$ is less than $H/4$. If $b$ is the least positive integer with $p^b\ge C_0$ and $h\ge b$, a contact exists with $p^b\nmid n_q$, so $p^{h-b+1}\mid s_q$. If $h<b$, this prime power already divides $p^{b-1}$. For $p\ge C_0$ one has $b=1$ and loses no layer. The product of $p^{b-1}$ over the finitely many $p<C_0$ is fixed. Multiply it by an effective lcm to handle bounded $H$, where $N\le1+H$, to obtain (10).

* If $Q^*>1$ and $\omega(Q^*)\le r$ for a fixed integer $r\ge1$, some one genuine contact has
$$
                        N\mid C_r s_q,\qquad q\gg_r N^2              \tag{11}
$$
with an effective $C_r$. Indeed its largest block has $M_q\ge\log Q^*/r$, and (6),(9) bound the lcm by an absolute function of $r$. The trace identity gives $q\ge d s_q^2/4$. The bounded-height cases can again be absorbed. This is the same prime for the entire modulus.

* Fix $\delta>0$ and suppose every prime-power block of $Q^*>1$ satisfies $M_q\ge\delta\log Q^*$. Then
$$
                              N\mid C_\delta I                       \tag{12}
$$
for an effective absolute integer $C_\delta$. Equations (6),(9) give $N\mid C_\delta s_q$ for all its prime divisors after enlarging the constant at bounded height. At each $p^h\parallel N$, put $b=\max(0,h-v_p(C_\delta))$. Every generator $\pi_q$ or $\bar\pi_q$ of its prime-ideal factors is an integer modulo $p^b\mathcal O_k$. Class number one and units $\{\pm1\}$ factor $\xi$ into these actual generators. Hence $\xi$ is an integer modulo $p^b\mathcal O_k$, which is precisely $p^b\mid I$. This proves (12). In particular, if $I$ has no prime factor inert in $k$, then $N\mid C_\delta$; this is an absolute whole-level bound on this explicitly specified subfamily. The other contact blocks and true pole primes are unrestricted.

For a single prime power $Q^*=q^m>1$, one can remove the divisibility already supplied by the exponent $m$. The actual factorization is
$\xi=\pm\pi_q^m$ or $\pm\bar\pi_q^m$, because $\xi$ is primitive and the field has class number one. In particular $I\ne0$. There is an effective absolute $C$ such that
$$
                  \boxed{\displaystyle
                       N\ \mid\ C\,{|I|\over\gcd(|I|,m)}.}            \tag{13}
$$
Indeed (10) becomes $N\mid C_{\mathrm{lev}}s_q$. At an inert prime $p\mid N$ with $v_p(s_q)>0$, the ratio $\pi_q/\bar\pi_q$ is a unit congruent to one modulo $p$ in the unramified quadratic local ring. The binomial expansion gives
$$
 v_p(\pi_q^m-\bar\pi_q^m)\ge v_p(\pi_q-\bar\pi_q)+v_p(m).
$$
For odd $p$ this is the usual equality: first handle exponents prime to $p$, whose first binomial term is the unique lowest term, and then each multiplication of the exponent by $p$. At $p=2$ the lower bound alone follows by successive squaring and the same odd-exponent step. Dividing by the unit $\sqrt{-d}$ yields $v_p(I)\ge v_p(s_q)+v_p(m)$, so the integer on the right in (13) has valuation at least $v_p(s_q)$. When $v_p(s_q)=0$, the layer $p^{v_p(N)}$ was already bounded by $C_{\mathrm{lev}}$. This proves (13) without imposing an incorrect equality at $2$.

For every sufficiently large original prime $p$, the stronger local conclusion above gives the full $p^h\mid s_q$. Thus for odd such $p$
$$
                 v_p(I)=v_p(s_q)+v_p(m)\ge h+v_p(m).                 \tag{14}
$$
In the original parameters,
$$
 I=\begin{cases}
  2Z/c,&e=0,\\
  -2(A'_dX+B'_dZ)/(dc),&e=1.
 \end{cases}
$$
All prime factors of $c$ are at most $29$, and $d$ is ramified rather than inert. Thus (14), for example, excludes a large original prime exponent whenever $v_p(I)\le v_p(m)$. In the unramified-content case $e=0$ this implies $p\mid Z$; in the other case it implies $p\mid A'_dX+B'_dZ$. The divisibility test concerns the same primitive bare-cubic parameters, not an unmarked curve.

The primitive normalization has a nonempty varying arithmetic domain: for each split $q\ne d$, choose a generator $\pi$ of one prime ideal above $q$. Its two coefficients in $1,\omega$ are primitive. The image lattice of $(X,Z)\mapsto\alpha_d$ has index $2|A'_d|$. Take the least positive $c$ with $c\pi$ in that lattice. Its preimage is primitive, for a common divisor would divide $c$ and contradict minimality. Hence the normalization in (5) has $e=0$ and $Q^*=q$. This does not claim that those parameters solve the bare-cubic power equation; when they do, the original comparison and all the consequences above apply by the converse theorem. In particular a growing prime base has not been ruled out merely by keeping a fixed integer content in $Q_d$.

The root and the height reader checked all 15,330 characters of the source, its cited signed factorization and the five normalized coefficients. The explicit exact-polynomial checks and the whole-level consumers (5)–(14) are included here in full. Neither the nearly scalar contact conclusion nor these subfamily bounds supplies the remaining absolute bound on the full original branch with unrestricted $Q^*$ and $I$.


For completeness, in the original bare-cubic branch the ramified exponent $e$ in (5) is always zero. Direct substitution of the five rows gives
$$
 (A'_d)^3G(X,Z)\equiv(A'_dX+B'_dZ)^3\pmod d,\qquad d\nmid A'_d.
$$
The original record has $d\nmid G(X,Z)$, so $d\nmid A'_dX+B'_dZ$ and then $d\nmid Q_d$. Consequently $e=0$ and $I=2Z/c$ on every such original record. The general normalization formula in (5) does not add a ramified branch to the original input. The contact-existence assertion (11) explicitly assumes $Q^*>1$; when $Q^*=1$, (6) bounds $H$ and the original level is already bounded, but an empty support supplies no prime.
