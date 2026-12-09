# The large prime in the reduction order of a same-index Mordell generator is inert in the Eisenstein field

Use the four $d,G,M_d,A_d$ and the actual perfect power $B_p(G)=Z^p>1$ of the [divisor-gap theorem](R2119-a-divisor-gap-for-the-four-original-mordell-indices-and-the-reduction-order-at-the-coefficient-prime.md). Here $p\equiv5\bmod6$ is sufficiently large. Put $k=\mathbf Q(\sqrt{-d})$, $K=\mathbf Q(\sqrt{-3})$, $\mathcal O=\mathbf Z[\zeta_3]$, $L=kK$, and $n=(p+1)/6$. If $t=\operatorname{ord}(\bar G)$ in $M_d(\mathbf F_p)$, the divisor-gap theorem gives

$$
              \ell=t/\gcd(t,2)\ \text{prime},\qquad \ell\mid n,
              \qquad \ell\longrightarrow\infty .

$$
In fact

$$
                              \boxed{\ell\equiv2\bmod3.}                 \tag{1}

$$
In particular, both possibilities $t=\ell$ and $t=2\ell$ with a large split $\ell$ are excluded on the actual original input. The proof compares two conjugate divisions of the same fixed rational generator. It uses the prime-to-$p$ coefficient $\ell$ only in its reduction group at $p$; it does not presume that $\ell$ is another exceptional prime of the original curve.

## 1. Fixed residues of norms from the two division lines

Suppose that $\ell=\alpha\bar\alpha$ splits in $\mathcal O$. For any generator $\alpha$ of one of the two ideals of norm $\ell$, write $P=[\alpha]G$, $P'=[\bar\alpha]G$ on $M=M_d:y^2=x^3+27d^3$. These are $K$-points interchanged by the automorphism of $L/k$. The differential action is normalized so $\zeta_3$ acts by multiplication of $x$ by a primitive cube root with $y$ unchanged. The proof works for each associate of $\alpha$.

Put $T=(-3d,0)$, $c=9d\sqrt{-d}$, and

$$
                    V(Z)=\frac{y(Z)-c}{y(Z)+c}.

$$
On $M$ its zeros and poles are simple nonzero three-torsion points. We use four products

$$
 \begin{array}{ll}
    K_0=V(P)V(P'),&K_2=V(2P)V(2P'),\\
    K_T=V(P+T)V(P'+T),&
    K_{T,2}=V(2(P+T))V(2(P'+T))=K_2 .
 \end{array}                                                           \tag{2}

$$
The $K_i$ are elements of $k$ of norm one to $\mathbf Q$: the automorphism fixing $K$ and reversing $\sqrt{-d}$ inverts each factor. At the inert prime $p$ of $k$ they are units. We claim that their reductions all belong to the reductions of a **fixed finite subset** $\mathcal W\subset k^\times$ of norm-one elements, uniformly in $\ell,\alpha,p$.

Only split primes $q$ of $k$ can have nonzero valuation of a product in (2). Thus $q\nmid6dp$. Over a place of $L$ above $q$, normalize $v(q)=1$. If the absolute valuation of a product is $a>0$, at least one factor has absolute valuation $\ge a/2$. It follows that the corresponding point is congruent to a three-torsion point at this depth: near its specified ordinate $y=\pm c$, one has $x^3=-108d^3$, so $3x^2$ is a unit and the fixed smooth model supplies the matching section by Hensel. Whether the argument is $P$, $P+T$, or $2P$, multiplication by $6,6,3$, respectively, shows that $[6\alpha]G$ is congruent to zero at depth at least $a/2$. The same applies with $\bar\alpha$. Since $\ell\mid n$, all of $n/\alpha,n/\bar\alpha$ lie in $\mathcal O$. These CM endomorphisms extend on good reduction and preserve the lower bound on depth, even if a differential vanishes in the residue field. Hence $[6n]G$ is congruent to zero at depth $\ge a/2$. The actual comparison curve has $J=(-4x([p]G)/d)^3,\ j_0=(-4x(G)/d)^3$, and $[p]G=-G+[6n]G$. The original $G$ is integral; the $x$-coordinate is regular in the good chart at its reduction. Therefore

$$
                             v_q(J-j_0)\ge a/2.                         \tag{3}

$$
This use of doubling costs no extra divisor of $n$.

For clarity, at (3) we only need a graph commuting with the **square** of CM Frobenius. This avoids assuming a fixed orientation of the three-torsion section after conjugate CM division. Outside finitely many $q$ the common family $y^2=x^3-3z x-2z,\ z=j/(j-1728)$ identifies its finite étale $p$-torsion over the integral thickening at the full depth $v_q(J-j_0)$; compare the actual curves by their two quadratic twists. At the finitely many exceptional split $q$, first twist this family by the fixed local class of $A$, then apply one fixed rational coordinate change giving the good model at $j_0$. Sufficiently close fibres agree over $\mathbf Q_q$ on good integral models after a bounded loss of depth, exactly as in the directional contact proof. The true local map on $E[p],A[p]$ is equivariant on the common kernel of the two quadratic characters and consequently commutes, relative to the given global identification, with the square of an arithmetic Frobenius of $A$. If $\pi_q^2\bmod p$ is nonscalar, its centralizer is the CM Cartan. There are then at most two global graphs at the conjugate places. The optimized directional estimate (2)–(3) of the divisor-gap theorem, with $H=6p^2\widehat h(G)+O_d(1)$, bounds $a\log q$ absolutely. All residual losses at the fixed primes are included in this constant. If $\pi_q^2\bmod p$ is scalar, $\pi_q/\bar\pi_q\bmod p$ equals $1$ or $-1$: its square is one in the unramified quadratic field.

Using class number one and the units $\pm1$ in $k$, factor each product as in (8) of the divisor-gap theorem. At all primes in the latter case the residual factors are just signs. The nontrivial remaining valuations run over the bounded set just established. This proves the claim for one common finite set $\mathcal W$. In particular the conclusion is not an orientation claim that each of the constituent $L$-prime generators is scalar.

## 2. Two moments and the finite lifts

Write bars temporarily only for complex conjugation of coefficients, and specify reduction when used. Over the residue field let $G_\ell$ be the $\ell$-primary component of the reduction of $G$. Its order is exactly $\ell$. It has a nonzero component on each of the two CM eigenspaces of $M[\ell]$: $G_\ell$ is $\mathbf F_p$-rational and $p$ is inert in $K$, so Frobenius exchanges those two eigenspaces. They therefore both occur. Multiplication by $\alpha,\bar\alpha$ now shows that the reductions of $P,P'$ have nonzero $\ell$-primary components on **opposite** lines. This remains true after adding $T$ to either point or doubling, and $\ell>3$. In particular their $V$-coordinates are finite and nonzero. Over $L$ choose any place above $p$ for reading all the residues; the two CM operators are then interpreted on the same special fibre.

The duplication formula gives

$$
 V(2Z)=F(V(Z)),\qquad F(z)=\frac{2z^3-1}{z(2-z^3)}.
\tag{4}

$$
Indeed, with $b=27d^3,\ c^2=-3b$,
$y(2Z)=(y^4+18b y^2-27b^2)/(8y^3)$; substitution into $V$ gives (4). The formula applies both before and after translation by $T$. Let $v_1,v_2$ be either pair of residues in (2), let $K_* =v_1v_2$, $D_*=F(v_1)F(v_2)$, and $A_*=v_1^3+v_2^3$. Then

$$
               K_*D_*=\frac{4K_*^3-2A_*+1}{4-2A_*+K_*^3}.
\tag{5}

$$
The denominator is nonzero since the doubled points have nonzero $\ell$-component. If $K_*D_*=1$, then $K_*^3=1$. The fixed number field $k\ne K$ contains no nontrivial cube root of unity; for sufficiently large $p$ the only possibility from the fixed list $\mathcal W$ is $K_*=1$. But $v_2=1/v_1$ would imply the ordinates of the two points are negatives. Thus one is minus a $\mu_3$-multiple of the other. This contradicts the opposite nonzero $\ell$-lines, also after translation by $T$. This proves $K_*D_*\ne1$ for both pairs.

Consequently (5) determines $A_*$ as a rational function of two members of $\mathcal W$ in the residue field. Exclude the finite set of primes at which a nonzero denominator from the finite list vanishes. The unordered pair $\{v_1^3,v_2^3\}$ then reduces from the pair of roots of the fixed quadratic

$$
                       X^2-A_*X+K_*^3,
\tag{6}

$$
where now the coefficients are the corresponding elements of $k$. The finite lists of preimages under the morphism $V^3:M\to\mathbf P^1$ thus give a finite set of **geometric** candidate points. This alone does not place them in $M(K)$ or $M(\mathbf Q)$.

We can lift $P,P'$ to an ordered pair $Z_1,Z_2$ from this finite geometric list, and simultaneously enforce (6) for their translates by $T$. More explicitly, take a fixed normal number field in which all the points and values from the finite lists, including both lists of translates, are defined. After choosing a place over $p$, each reduced root comes from a geometric root in that field; all the finitely many distinct values or points involved stay distinct save at a fixed finite set of primes. For $p$ outside this set, the pair matches the required characteristic-zero identities of unordered values for both $Z_1,Z_2$ and $Z_1+T,Z_2+T$. Dropping finitely many spurious intersections is legitimate because the lists are fixed before $p,\alpha,\ell$. We can also require good reduction for every fixed comparison used here.

## 3. Galois descent of the sum using the opposite lines

For $\sigma\in G_{\mathbf Q}$ fixing $k$, (6) is fixed in characteristic zero. For $\sigma$ reversing $k$, the two chosen norm-one constants $K_*,D_*$ are inverted. Solving (5) shows that $A_*$ goes to $A_*/K_*^3$; this is also the sum of the two reciprocal roots. Thus the unordered roots are taken to their reciprocals. Simultaneously the coefficients of $V$ are conjugated to those of $1/V$. Consequently

$$
 \{V(\sigma Z_i)^3:i=1,2\}=\{V(Z_i)^3:i=1,2\},
\quad
 \{V(\sigma Z_i+T)^3:i=1,2\}=\{V(Z_i+T)^3:i=1,2\}.
\tag{7}

$$
These are identities on the chosen characteristic-zero lifts, not a claim that an arbitrary global conjugation fixes the selected $p$-adic place.

The fibres of $V^3$ consist of triples of translates of $\mu_3$-orbits. In fact the explicit three-isogeny $\eta:M\to C$ of the divisor-gap theorem gives $V^3=U\circ\eta$, up to inversion, with $U$ a fractional linear function of the ordinate on $C:S^2=T_C^3-d^3$. Points of $C$ with the same ordinate differ by $[\zeta_3]^j$, including the point at infinity. The displayed isogeny commutes with $\mu_3$. Hence equality of the $V^3$-values of two geometric points says that one is a $\mu_3$-multiple of the other up to a point of $\ker\eta$, of order dividing three.

Given either $i$, (7) now gives exact equalities

$$
 \sigma Z_i=[\zeta^a]Z_e+D,\qquad
 \sigma Z_i+T=[\zeta^b](Z_{e'}+T)+D',\qquad D,D'\in\ker\eta,
\tag{8}

$$
for some $e,e'\in\{1,2\}$. Subtract and then reduce at the **same** chosen place above $p$. The translates on the right have orders dividing six, so the $\ell$-primary parts of $[\zeta^a]Z_e,[\zeta^b]Z_{e'}$ agree after reduction. The two selected reductions have nonzero $\ell$-parts on opposite CM lines. Thus $e=e'$; then $a=b\bmod3$, because the difference of two distinct cube roots of unity is an $\ell$-adic unit. Substituting in (8) gives $T-[\zeta^a]T=D'-D$ in characteristic zero. The orders on the two sides are coprime, so $T=[\zeta^a]T$. Its $x$-coordinate is $-3d\ne0$; consequently $a=b=0\bmod3$.

It follows for each $\sigma$ that $\sigma Z_i=Z_e+D$. The two images cannot select the same $e$, since this would give $[3](Z_1-Z_2)=O$ before reduction, contradicted by the opposite nonzero $\ell$-components at $p$. Therefore

$$
                          S=[3](Z_1+Z_2)\in M(\mathbf Q).

$$
All such $S$ come from the one fixed finite set of geometric lifts. Write each rational $S=bG+T'$ in the known rational Mordell group, where $[2]T'=O$. Reduction at the chosen place gives

$$
                      3\,\operatorname{Tr}_{K/\mathbf Q}\alpha
                                    \equiv b\pmod\ell .
\tag{9}

$$
Only this descended rational sum is used; the separate $Z_i$ need not be rational.

The trace of $\alpha$ has absolute value at most $2\sqrt\ell$. Since $b$ ranges over a fixed finite list, for large $\ell$ the congruence (9) is an equality of integers. Apply the entire argument also to $\zeta\alpha$, using the same lists and bounds. If $\alpha=u+v\zeta$, its two traces are $2u-v$ and $-u-v$. They are bounded independently of $\ell$, so $u,v$ are bounded, contradicting $\operatorname N\alpha=\ell\to\infty$. This proves (1). The remaining possibility is a large prime inert in the CM endomorphism field of the fixed Mordell sequence, with the two possible factors of $2$ in its rational reduction order.
