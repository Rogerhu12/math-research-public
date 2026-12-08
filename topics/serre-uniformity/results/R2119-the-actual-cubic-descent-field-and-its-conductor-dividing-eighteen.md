# R2119 — The actual cubic descent field, its conductor dividing eighteen and the joint splitting bound

Full source: commit `98e9e90f7b15c5d99bb6f4466a1baaf6bf23b0af`, blob `0fdd2610ede3123d5e29eb56f733d14152eae9a0`, 21,855 characters. Root reviewed every section, including the attained matrix layer, the one-integer simultaneous bound, and the dyadic Newton polygon; the latter also has independent height/global review.

Let $p>37$ be an actual nonsplit-normalizer prime of a non-CM $E/\mathbf Q$ and $p=5\bmod12$. Write
$$
 b=46656 p^3/\Delta,\quad F=\mathbf Q(\sqrt b),\quad
 k=\mathbf Q(\sqrt{-3b}),\quad
 W_p=(X,Y)\in B_b(\mathbf Q),\quad s=\sqrt b,\quad\gamma=Y-s .
$$
Here $W_p$ is precisely the rational point above the particular half $Z_p$ of the signed neighbor $Y_p$ in [the marked three-isogeny theorem](./R2119-the-marked-three-isogeny-and-the-virtual-unit-of-the-actual-neighbor.md). Names $X,Y$ in this note always mean the coordinates of $W_p$, while $Y_p$ is the original elliptic-curve point. Both $X$ and $Y-s$ are nonzero because $W_p$ has infinite order. The original $p$ ramifies in $F$ and in $k$. The two fields and $\mathbf Q(\sqrt{-3})$ are three distinct quadratic fields.

Either the actual signed point belongs to $6C_p(\mathbf Q)$, or its specific preimage supplies a cubic number field $T$ of discriminant
$$
                     \operatorname{disc}(T)=d_k f^2,\qquad f\mid18,
                                                                        \tag{1}
$$
where $d_k$ is the signed fundamental discriminant of $k$. Every original pole and every $q\ge5$ of positive $J$-contact with $3\nmid v_q(J)$ which splits in $k$ splits completely in $T$ (here and below a split rational prime is unramified in the indicated quadratic field). Its normal closure is a cyclic cubic extension of $k$ with a character inverted by the nontrivial automorphism of $k/\mathbf Q$. The splitting restrictions hold for this **one** character of the ordinary ray class group modulo $18\mathcal O_k$. A generating set test below rules out the second alternative, independently of the size of the numerator and denominator. The theorem does not give a nonzero three-isogeny class solely from the infinite order of $W_p$.

## 1. The cubic and its local splitting

Take $P(Z)=Z^3-3XZ-2Y$. Its polynomial discriminant is $-108b$, including sign, by $Y^2=X^3+b$. The cubic has a rational root if and only if $\gamma$ is a cube in $F$. Indeed for $\alpha^3=Y-s$ in $F$, its conjugate has cube $Y+s$ and $\alpha\bar\alpha=X$ by the rational norm. Then $\alpha+\bar\alpha$ is a rational root. Conversely given a root $r$, $r^2\ne X$ since otherwise $r^3-3Xr=2Y$ would give $Y^2=X^3$. Directly
$$
  (r^2-4X)(r^2-X)^2
        =(r^3-3Xr)^2-4X^3=4b .
$$
Hence the two roots of $U^2-rU+X$ lie in $F$, their difference is $\pm2s/(r^2-X)$, and their cubes are $Y-s,Y+s$. The same computations over local fields apply with the quadratic étale algebra there. Alternatively a local preimage of $W_p$ under the incoming three-isogeny gives a local root over the ground completion via the rational sum of these two quantities. This also follows directly from $u+v=2Y'/(3X')$ in the explicit inversion of the marked three-isogeny theorem §1, for its normalized preimage $(X',Y')$.

If $P$ has a rational root, that theorem gives $Y_p\in6C_p(\mathbf Q)$. In the other case $P$ is irreducible with nonsquare discriminant (odd $p$-valuation). Adjoin one root to obtain $T$; write $N$ for its normal closure. Then $\operatorname{Gal}(N/\mathbf Q)=S_3$, its quadratic field is $k$, and $\operatorname{Gal}(N/k)$ is inverted under conjugation. With $H=F(\mu_3)=k(\mu_3)$, the compositum $NH$ is obtained from $H$ by adjoining a cube root of $\gamma$: all three polynomial roots are $\zeta_3^j\alpha+\zeta_3^{-j}X/\alpha$, and the reverse inclusion follows from the displayed quadratic inversion. The class cannot become trivial in $H$ since $[H:F]=2$.

For $q\ge5$ the valuations of $\gamma$ at the places of $F$ are multiples of three, by the marked theorem (the statement includes $q=p$). Its Kummer extension over $H$ is therefore unramified there: after removing a uniformizer cube power the residue characteristic is different from three and the polynomial of a cube root of a unit is étale. The base extension $H/k$ has degree two, so cannot remove nontrivial inertia of a cyclic cubic extension of $k$. Thus $N/k$ is unramified over every $q\ge5$, including at the original $p$, though $k/\mathbf Q$ itself ramifies there.

At an actual pole, or at a positive nonmultiple-of-three-order contact of residue characteristic $q\ne p$, the original $W_p$ is locally three-divisible over $\mathbf Q_q$. Consequently the polynomial $P$ has a $\mathbf Q_q$-rational root by the explicit descent above. When $q$ splits in $k$ its discriminant is locally a square; a separable cubic with a root and square discriminant splits fully. This proves the asserted splitting of $N$ and $T$. At $q=p$ the quadratic field ramifies, so it does not enter this split-prime test.

## 2. The modulus and the ray-class test

At a prime of $k$ over two, a cubic character is trivial on the pro-two principal units. At a prime over three with normalized valuation $v(3)=e\in\{1,2\}$ it is trivial on $1+\mathfrak p^{2e}$. Indeed on depth $e>e/(3-1)$ the local logarithm and exponential are inverse, and cubing carries $1+\mathfrak p^e$ onto $1+\mathfrak p^{2e}$. Local class field theory now bounds the conductor by $18\mathcal O_k$. The real places add no cyclic cubic ramification. The conductor is $f\mathcal O_k$ and $\operatorname{disc}(T)=d_k f^2$ by the cubic conductor/discriminant theorem; alternatively $\operatorname{Ind}_k^{\mathbf Q}\chi$ is the degree-two standard Artin representation of the cubic field, its conductor is $|d_k|N\mathfrak f_\chi$, and the squareclass of the cubic discriminant is $d_k$. Since $\mathfrak f_\chi\mid18\mathcal O_k$, equation (1) follows. See Cohen and Morra, *Counting cubic extensions with given quadratic resolvent*, Journal of Algebra 325 (2011), §1.1, pp. 461–462. [Published paper](https://doi.org/10.1016/j.jalgebra.2010.08.027)

Let
$$
 A^-=(\operatorname{Cl}_{18\mathcal O_k}(k)/3)^-
$$
denote the minus eigenspace of quadratic conjugation on the ray class group modulo cubes. Finite and narrow versions give the same odd quotient. For each true split place from §1 take one of its prime ideals $\mathfrak q$; its minus projection is $\frac12([\mathfrak q]-[\bar{\mathfrak q}])$ in this $\mathbf F_3$-space. Either prime ideal above $q$ gives the same line. If such projections span $A^-$, then $Y_p\in6 C_p(\mathbf Q)$. Indeed an irreducible $P$ would supply a nonzero cubic character on $A^-$ vanishing on all these ideals. The zero-dimensional case requires no pole or contact. The same criterion can be applied by listing cubic number fields with (1) and, for each one, finding a true split place of $k$ where it fails to split. No identification of the choices at different primes with independent cubic fields is involved.

## 3. Dyadic reductions and the case of original two-division sign minus three

There are further situations in which $2\nmid f$. If $k_2$ is split or ramified, every residue field above 2 is $\mathbf F_2$. It has no tame cubic character, so the assertion follows directly. Also $2\nmid f$ whenever $3\nmid v_2(\Delta)$, irrespective of the splitting of $k$. It suffices to address the case $k$ inert at 2. Then $F_2=\mathbf Q_2\times\mathbf Q_2$, since $\mathbf Q_2(\sqrt{-3})$ is the unramified quadratic extension. Choose the square root $m$ of $p^3/\Delta$ in $\mathbf Q_2$. The receiving curve there is isomorphic to $y^2=x^3+m^2$ by the rational scaling 6. Over $\mathbf Q_2(\mu_3,\sqrt[3]{4m^2})$ the substitutions $y=2mY'+m$, $x=\sqrt[3]{4m^2}\,X'$ identify this with $Y'^2+Y'=X'^3$, of good reduction at two.

If $v_2(\Delta)=2\bmod3$, the valuation of $4m^2$ is divisible by three, and all dyadic rational units have cube roots. The model already has good reduction over $\mathbf Q_2$. By the unramified Kummer argument $\gamma$ has valuation divisible by three on both factors of $F_2$; the unit groups there are pro-two up to sign, hence consist of cubes. If $v_2(\Delta)=1\bmod3$, the good change just given has true cubic tame inertia on the Mordell curve. The original $E$ has potentially good reduction at 2 (it cannot have an original denominator prime at two), and its good inertia also contains an element of order three because the good ramification index $e_0$ satisfies $12\mid e_0v_2(\Delta)$. Its prime-to-two inertia has projective order-three part on $E[p]$, acting fixed-point-freely on its $p$-lines. One can use the same tame generator on both curves: the wild inertia is pro-two and the prime-to-two quotient of inertia is procyclic. More explicitly on the joint finite image on $p$-lines, the two-torsion labels, and good special fibers take an odd-order lift of a generator of the common cyclic three-quotient, or take the three-primary part of a tame generator's lift in this finite group. Each image on the $p$-lines or special fibers has three-part exactly three. The image on the two-torsion labels has order one or three. The same orbit-of-three reduction calculation as in the marked theorem §3 applies. In particular the automorphism of the good dyadic Mordell fiber is the fixed order-three action on $X'$, with fundamental relation $1+\zeta+\zeta^2=0$, and it fixes the kernel of $\pi$. The reduction of $W_p$ is the identity, and it is locally three-divisible over $\mathbf Q_2$ since the formal residue characteristic is two. In both cases the Kummer extension over $H$ is locally split at two, and cannot have a cubic inertia group over $k$.

For $[\Delta]=[-3]$ the mirror field is exactly $k=\mathbf Q(\sqrt p)$. Every original denominator prime $q$ is $+1$ or $-1$ modulo $p$; both are squares since $p=1\bmod4$. Quadratic reciprocity gives $(p/q)=1$, so **all** original denominator primes give split-place tests of §2. An irreducible cubic would be totally real, of discriminant $p f^2$, and all those primes would split completely in this one field. If $p=17\bmod24$, two splits in $k$ and $f\mid9$, independently of $v_2(\Delta)$. If $3\nmid\#\operatorname{Cl}(k)$ and a fundamental unit of $k$ is not a cube in $(\mathcal O_k/9)^\times$, then $A^-$ (with modulus reduced to nine) is zero. To verify this, three is inert in $k$. The tame group $(\mathcal O_k/3)^\times$ has order eight. Modulo cubes the units modulo nine are the additive group $\mathbf F_9$ of principal units $(1+3a)\bmod9$, an $\mathbf F_3$-space with one plus and one minus dimension under conjugation. The unit and its conjugate multiply to $\pm1$, a cube, so its class lies in the minus line. By hypothesis it spans this line. The ray exact sequence and the ordinary class-number assumption kill the full minus quotient. This supplies the actual six-division without requiring an imaginary quadratic class number test. When $p=5\bmod24$, two is inert in $k$ and contributes a possible extra tame cubic line; deleting it in this latter case requires a further argument, such as the dyadic argument above.

The marked theorem §4 also gives virtuality at a split ternary place whenever $3\mid v_3(\Delta)$, as a direct refinement of its finite-support statement. Indeed at a split place use the local square root $m$ of $b$ and, here alone, first divide the coordinates by a rational local square and cube so that $m$ is a unit (its valuation is divisible by three). For an integral point, $y-m$ and $y+m$ cannot both have positive valuation at 3. Their product is $x^3$, so both valuations are multiples of three. For negative $v(x)$ both valuations equal $v(y)=3v(x)/2$, also a multiple of three. This refinement concerns valuations only; the wild cubic local residue symbol at 3 need not vanish.
## 4. All ordinary zero-reductions up to the scalar-Frobenius threshold

Let $q\ge5$ with $q=1\bmod3$ and $v_q(J)>0$, and suppose $q$ splits in $k$. Then $q\ne p$ and $\Delta$ has local squareclass $-3$: by $(J-1728)\Delta=c_6^2$ the local squareclass is $[J-1728]=[-1728]=[-3]$. Thus $q$ splits in $\mathbf Q(\sqrt p)$, equivalently $(q/p)=1$, since $p=1\bmod4$. When $3\nmid v_q(J)$ the split conclusion is already in §1. Suppose $3\mid v_q(J)$. Then the original curve is quadratically potentially good at $q$. Indeed its tame geometric inertia has order dividing six on a good $j=0$ fiber, while the minimal discriminant exponent is a multiple of three. The tame defect formula $12/\gcd(12,v_q(\Delta_{\min}))$ gives only one or two: order four would require a fiber with an automorphism of order four, whereas its actual reduction is $j=0$ in characteristic $q\ge5$. Twist locally to get good reduction. This preserves the projective marking and rationality of local division on the targets (the change $\Delta\mapsto d^6\Delta$ gives variable scalings to powers $d^{\epsilon}$ on them).

The reduced curve has the genuine automorphism $\omega:(x,y)\mapsto(\zeta_3x,y)$ over $\mathbf F_q$ and is ordinary since $q=1\bmod3$. Its geometric endomorphism algebra is $\mathbf Q(\sqrt{-3})$ and its order contains the maximal order $\mathbf Z[\zeta_3]$, thus is precisely that maximal order. Its Frobenius is $\pi=(a+m\sqrt{-3})/2$ for integers $a,m$ with
$$
                         4q=a^2+3m^2.
$$
Here $m\ne0$ since $q$ is prime. The trace $a$ cannot vanish modulo $p$: otherwise $p\nmid m$ and $(q/p)=(3/p)=-1$, contrary to the split assumption. If $p\nmid m$ then $\pi$ on $E[p]$ is nonscalar. In fact its eigenvalues differ by $m\sqrt{-3}$, since $p$ is prime to six and the two $\mathbf F_{p^2}$ CM characters on the Tate module are distinct. The nonzero mod-$p$ trace excludes the exterior normalizer coset, hence $\pi$ is a nonscalar in the actual nonsplit Cartan. Its $\mathrm{GL}_2(\mathbf F_p)$ centralizer is that Cartan. The reduced $\omega$ commutes with $\pi$, so its action belongs to the same Cartan. It has determinant one, preserves both signed half-sets (a Cartan rotation acts on the labels by the quadratic character of its norm), and has only orbits of length three on the $p$-lines.

This time use that **special-fiber** automorphism on those lines, rather than an inertia generator. The equalities expressing the scaled points $P_U(i)$ in terms of the quotient with pullback differential and the normalized $a_U$ specialize at $q$: after base change to a fine level and trivializing the differential, $a_U^6=\Delta_U/\Delta^\epsilon$ is an integral unit on the smooth normal moduli of prime-to-$q$ isogenies. Both $a_U$ and $a_U^{-1}$ are therefore integral there, and the functorial identities in characteristic zero specialize. Under $\omega$ the point (2) before quotient is scaled by $x\mapsto\zeta_3^2 x$, $y\mapsto y$; equivalently it has weights four and six under differential change. After the quotient the target transformation is this order-three transformation to the power $\epsilon$, by weight $2(1-\epsilon)$ of $a_U$. It still fixes the order-three isogeny kernel pointwise and its geometric sum with its square and the identity is zero. Applying the orbit-of-three identity of the marked theorem to $\omega U,\omega^2U$ and the transported labels now proves $W_p$ reduces to the identity at $q$. It is locally three-divisible there. In particular if $\gamma$ is nontrivial this prime must split completely in its cubic field $T$, and may be included in the ray-class spanning test.

The condition $p\nmid m$ holds automatically when $q<3p^2/4$. Thus all split positive contacts at $q=1\bmod3$ below this explicit threshold provide tests, with no restriction on their multiplicities. For larger ordinary contacts the same conclusion holds whenever their actual CM Frobenius is nonscalar modulo $p$.

## 5. The full attained layer, a joint bound at one prime and the dyadic point

In §4 let $P=p^h$ be any attained actual nonsplit-normalizer level of the original representation. Thus the matrices on $E[P]$ are in the normalizer of an unramified Cartan order modulo $P$. The local quadratic twist in §4 preserves this property, since it changes the matrices only by scalars. In each application the sign and the three-isogeny point are the original ones at level $p$.

At a split ordinary contact in §4 it is enough that $P\nmid m$. Indeed the full Frobenius $\pi$ modulo $P$ lies in the Cartan, as can already be checked by reduction modulo $p$: its trace is nonzero there, and every exterior element reduces to an exterior element of trace zero. Write $\pi=a/2+(m/2)\sqrt{-3}$ in the actual geometric endomorphism ring tensored with $\mathbf Z_p$. If $s_0=v_p(m)<h$, divide $\pi-a/2$ by $p^{s_0}$ before reduction modulo $p$. The result lies in the mod-$p$ Cartan algebra. To check the division, lift the actual matrix Cartan to the unramified quadratic order in $M_2(\mathbf Z_p)$ in a lifted integral basis. Its additive lattice is saturated (in a basis $1,\theta$ it acts by the regular representation on itself, and evaluation at $1$ is a left inverse). An error divisible by $p^h$ disappears modulo $p$ after the indicated division. The resulting element is nonscalar: it is a $p$-unit multiple of the CM endomorphism $\sqrt{-3}$, whose characteristic roots are distinct modulo $p$. It commutes with the reduced geometric automorphism $\omega$. The centralizer and the orbit argument of §4 therefore apply without requiring a nonscalar original Frobenius on $E[p]$. In particular the automatic range extends to
$$
                               q<3P^2/4 .
$$
This uses an actual matrix normalizer at the specified depth, so it applies without any inference about a deeper level from traces alone.

There is one integer for simultaneous failures at this prime $q$. Fix the original curve, an ordinary $q=1\bmod3$ of positive $J$-contact, and all distinct actual primes $p=5\bmod12$ under consideration for which $q$ splits in the corresponding mirror $k_p$. Any locally good quadratic twist in §4 gives the same absolute value $|m|$, since two good quadratic twists differ by an unramified character and their Frobenii agree up to sign. If a given actual marked field $T_p$ exists and fails to split completely at $q$, then $3\mid v_q(J)$ by §1 and $P_p=p^{h_p}$ divides this common $m$. For the set $\mathcal B(q)$ of such primes, at any chosen attained depths,
$$
                  \prod_{p\in\mathcal B(q)}p^{h_p}
                       \ \mid\ |m|,\qquad
                  \prod_{p\in\mathcal B(q)}p^{h_p}
                       \ \le\sqrt{4q/3}.
$$
Only the fields constructed from their respective actual points occur here. The bound follows from $4q=a^2+3m^2$ and the coprimality of the different prime powers.

At two the point itself gives another splitting test. Whenever $j_2=v_2(J)<8$, it is locally three-divisible over $\mathbf Q_2$ and its specific class $\gamma$ is a cube at every place of $F$ over two. In particular $2\nmid f$. Here $j_2\ge0$ because two is never a genuine original pole. We use the unique deep two-torsion label, as in the dyadic calculation suggested by the height investigation.

Work over a finite extension giving good reduction to the original curve, with a good integral long Weierstrass equation and $v(2)=1$. If $0<j_2<8$, its reduction is supersingular in characteristic two. Then $a_1$ reduces to zero and $a_3$ is a unit (use smoothness in characteristic two when $a_1=0$). The unit discriminant gives $v(c_4)=j_2/3$. From $c_4=b_2^2-24b_4$ and integrality we get $v(b_2)=j_2/6$. From $b_2=a_1^2+4a_2$ we then get $v(a_1)=j_2/12$ and from $b_4=a_1a_3+2a_4$ also $v(b_4)=j_2/12$. The constant $b_6=a_3^2+4a_6$ is a unit. The two-torsion polynomial
$$
                     4x^3+b_2x^2+2b_4x+b_6
$$
therefore has root valuations $d=j_2/6-2$ (once) and $-j_2/12$ (twice), with $d<-j_2/12$. For $j_2=0$ one still has $b_2$ a unit. The Newton polygon has exactly one root of valuation $d=-2$ and the other roots are integral, since all the other coefficients are integral and the leading coefficient has valuation two. Choose the mark $i$ whose $x$ has this unique smallest valuation. The same mark works on every quotient by a $p$-line: an odd isogeny gives an isomorphism on integral formal groups with unit linear coefficient. If $v(x)<0$, the good formal parameter has valuation $-v(x)/2$. Thus all negative root valuations are preserved, and a point outside the formal group cannot enter it under this isogeny on two-torsion, by the reduction of its dual. With the quotient differential normalized by pullback, the quotient has unit discriminant. Taking the associated good long equation does not change any valuation of pairwise $x$-coordinate differences. Therefore on each quotient
$$
                   v(u_{U,i})=
             v((z_{U,i}-z_{U,j})(z_{U,i}-z_{U,k}))=2d ,
$$
where $z$ denotes the coordinate on the associated short model; the shift from the long model is common to all three roots.

From the marked-point formula, scaling the receiving curve on that quotient to $B_1:y_1^2=x_1^3+1$ gives $x_1=4u_{U,i}/\sqrt[3]{\Delta_U}$. All sixth-root and differential choices in the transport to the common good model differ only by units. Now put $x_1=2^{2/3}X'$, $y_1=2Y'+1$. The resulting integral curve $Y'^2+Y'=X'^3$ has good reduction, and
$$
                       v(X')=4/3+2d=(j_2-8)/3<0 .
$$
Each summand in the marked half-set $W_p^0=-\sum_{h(U)=-1}P_U(i)$ thus reduces to the origin on the same good Mordell curve. The quadratic transport to $W_p$ uses an odd unit at two, hence has the same property. Over a finite Galois good extension the kernel of reduction is a formal group in residue characteristic two. It has a unique third part for this point. Galois descent of that unique formal third part is legitimate because the reduction kernel at the origin is preserved under the descent action (isomorphisms of good models extend over the valuation ring). This proves $W_p\in3B_b(\mathbf Q_2)$, and hence the cube assertion for the actual Kummer element. The argument is for a strict inequality at eight; at equality the displayed point need not lie in the formal group.


## 6. The resulting ordinary class-group test with fewer splitting conditions

Retain the original point, prime and field \(F=\mathbf Q(\sqrt{p\Delta})\). Suppose that \(F\) is imaginary, \(3\nmid h(F)\), and that both of the following disjunctions hold:
\[
 \begin{split}
 &2\text{ has one place in }F
       \quad\text{or}\quad 3\nmid v_2(\Delta)
       \quad\text{or}\quad v_2(J)<8,\\
 &3\text{ has one place in }F
       \quad\text{or}\quad 3\mid v_3(\Delta).
 \end{split}
\]
Then the same actual point \(Y_p\) belongs to \(6C_p(\mathbf Q)\).

Here is the complete implication. At a nonsplit place the norm-cube identity makes the valuation of \(\gamma\) a multiple of three. At a split dyadic place, §3 supplies a cube when \(3\nmid v_2(\Delta)\), while §5 supplies a cube when \(v_2(J)<8\). At split ternary places the final argument of §3 supplies valuations divisible by three when \(3\mid v_3(\Delta)\). Every place of residue characteristic at least five has already been dealt with in the marked theorem. Thus \((\gamma)\) is an ideal cube in the ordinary ring of integers of \(F\). The hypothesis on its class group makes the corresponding ideal principal. The remaining unit is a cube, because \(F\) is imaginary and \(F\ne\mathbf Q(\sqrt{-3})\) (the original \(p\) ramifies in \(F\)). Hence \(\gamma\in F^{\times3}\), and the two actual dual isogenies give \(Y_p\in6C_p(\mathbf Q)\). No assertion that \(\gamma\) must be nontrivial enters this argument.

The conductor identity used in §2 is stated in [Cohen–Morra, §1.1](https://arxiv.org/pdf/1003.1869): the conductor of the cyclic cubic extension is extended from the base and the cubic discriminant is the quadratic discriminant times its square. The local conductor bound here was proved separately by the two-adic principal-unit argument and the three-adic logarithm. It therefore controls this particular cubic field, even when the ordinary ray class group has arbitrarily large three-rank.

The scope of the integer \(m\) in §5 is also fixed: it is the Frobenius coefficient of the good \(j=0\) reduction of one original curve at one original contact prime \(q\). Its sign may depend on the local quadratic twist, but its absolute value does not. The product bound uses actual attained normalizer levels \(p^{h_p}\); it introduces no extra depth from a trace congruence and chooses no separate auxiliary contact for different \(p\).
