# An inert trace form of weight twice the prime plus three halves

Let $p>37$, $j=(p-1)/2$, $\chi=(-1)^j$, and use $J$ for the classical elliptic invariant of constant coefficient $744$. Write $\Theta=q\,d/dq$ on series with $q=\exp(2\pi i\tau)$. All reductions below allow unramified integral coefficients, with extension to $\overline{\mathbf F}_p$ by linearity. An inert index is a positive integer $d$ with $(-d/p)=-1$.

For a polynomial $P$ put
$$
 t_d(P)=\sum_{[Q]}P(J(\alpha_Q))/w_Q ,
$$
where $[Q]$ runs over all positive integral binary quadratic forms of discriminant $-d$ up to proper equivalence, $\alpha_Q$ is the CM point and $w_Q$ is the order of the stabilizer in $\mathrm{PSL}_2(\mathbf Z)$. This convention includes imprimitive forms.

**Theorem (proved).** Suppose $P$ is integral at $p$ of degree less than $p$, the constant coefficient of $P(J)$ at infinity is zero, and $P$ vanishes modulo $p$ at every supersingular invariant. Then
$$
         \boxed{\quad
           X_P=4\sum_{d\text{ inert}}d\,\overline{t_d(P)/p}\,q^d
               \ \in\ S_{2p+3/2}^{+}(\Gamma_0(4);\overline{\mathbf F}_p).
                    \quad}                                         \tag{1}
$$
In particular all the inert traces vanish modulo $p^2$ if and only if those with $d\le p$ do. The same equivalence holds for the primitive traces, obtained by restricting to primitive forms. The cusp assertion includes all three cusps.

For the first lift direction of [the affine CM theorem](R2119-a-splitting-on-the-first-lift-direction-and-many-independent-inert-cm-traces.md), there is a linear map
$$
     f\in S_{p-1}\longmapsto X_f\in S_{2p+3/2}^{+}(\Gamma_0(4))
                                              \quad\text{over }\overline{\mathbf F}_p
$$
whose kernel is exactly the forms for which $U_f+U_f\circ\iota$ kills every inert CM trace of conductor prime to $p$. Thus the first lift direction has an exact finite trace criterion with discriminant bound $p$. This assertion does not require knowing the rank of the full trace map.

## 1. The trace series and the differential

Use [D. Zagier, *Traces of singular moduli* (2002), §6, Theorem 5(ii), (16)–(19)](https://people.mpim-bonn.mpg.de/zagier/files/tex/TracesSingModuli/fulltext.pdf#page=10). There is a weakly holomorphic form $G$ of weight $w=3/2$ in the level-four plus space with integral coefficients at $p$, whose positive coefficients are $t_d(P)$ and whose negative terms have indices $-m^2$ with $1\le m<p$. In fact expand $P(J)$ in the monic Faber functions $J_m=q^{-m}+O(q)$ using the constant-term hypothesis. For $J_m$ take the negative of the Hecke translate of Zagier's $g_1$ in that theorem. The negative terms are at $-b^2$ for $b\mid m$ by the same half-integral weight Hecke formula, and are integral. The positive coefficients are integral by the trace or Hecke formulas. We have $t_d(P)\equiv0\bmod p$ for inert $d$, by supersingular reduction of the CM invariants. All these assertions concern series at infinity.

Let $H=E_{p-1}$ be the normalized integral lift of the Hasse invariant and let $B=\partial H$, with the Serre derivative $\partial_v=\Theta-v E_2/12$ in weight $v$. We use
$$
      L_v=\partial_v+v B/H,\qquad
      C=B^p/H^{p+2},\qquad T=E_2/12 .
$$
Subscripts are omitted when determined by weight, and powers of $L$ raise the weight by two at each step. The formulas apply also in half-integral weight with the ordinary theta multiplier. Since $H$ is a unit at the cusps, the only possible new poles away from the original cusps are supersingular.

We recall the algebraic conventions for these computations. One can use a prime-to-$p$ fine level above $\Gamma_0(4)$ and the usual Tate expansions. Half-integral weights may equally be handled using the weight-$1/2$ theta function $\vartheta=\sum_{m\in\mathbf Z}q^{m^2}$. It has no zero on the smooth elliptic locus, by the eta product $\eta(2\tau)^5/(\eta(\tau)^2\eta(4\tau)^2)$. Dividing a form by a matching power of $\vartheta$ gives a modular function there. The Serre derivative follows the product rule, extends across the cusps on holomorphic expansions, and is integral at $p$ here. These facts follow by the classical transformation of $E_2$ and by using $12$ and the level invertible at $p$. Alternatively on the framed smooth locus $\partial$ is the derivation $6b\partial_a-(4a^2/3)\partial_b$ in short coefficients $(a,b)$, extended over the étale marking and a square root of the frame. This gives the same operators by the level-one Ramanujan identities, the chain rule, and separability of the marking. A form integral away from cusps with expansion divisible by $p$ can be divided by $p$ there when its reduction vanishes by the expansion principle. For weakly holomorphic forms this follows by first clearing all cusp poles with a power of $\Delta$. Integrality at the other cusps at this tame level follows from integrality at infinity, since after taking an integral model with poles allowed at the cusps the special fibre is geometrically irreducible. One may work on the component containing the specified cusp after adjoining the tame roots of unity.

Two observations about expansions will be useful. First, at a framed supersingular point $H$ has a simple zero and $B$ is nonzero, by the usual Hasse count and transversality in [the disjoint Hecke support theorem](R2119-disjoint-hecke-support-of-the-shallow-symbol-and-the-supersingular-module.md). For a meromorphic modular form $F$ of weight $v$ and order $m$ at such a point, $L_v F$ modulo $p$ has order at least $m-1$. The leading coefficient in this order is $(m+v) B$ times that of $F$ in the parameter $H$. This follows by the product rule. Also $L_v$ reduces to $\Theta$ on expansions, since $H\equiv1$ and $B/H\equiv T$ there.

Second, for the meromorphic forms modulo $p$ used below, support in exponents $0,3$ modulo four at infinity and regularity there imply regularity at all cusps. To see this use the four translates $F(\tau+a/4)$ for $0\le a<4$. Their expansions belong to the two-dimensional span of the vectors $(1)_a$ and $(i^{3a})_a$ with $i^2=-1$. These are identities of meromorphic forms on a common tame cover by the expansion principle. The entries $a=1,3$ determine the other two over the coefficient ring. At $\tau=0$, those two translates are regular in the weight trivialization, since $1/4,3/4$ are cusps equivalent to infinity. Hence the other two are regular there too, proving regularity at $0,1/2$. The same argument gives vanishing if the constant at infinity is zero. In detail the translates are pullbacks by rational matrices of determinant one with denominators powers of two. Their slash operators use matching local square roots of the automorphy factor, with unit constants at $p$. One can take principal level a sufficiently high power of two so that these translated multipliers agree, or divide all four by a common half-weight frame. In the latter description the ratios $\vartheta(\tau+a/4)/\vartheta(\tau)$ are modular units on such a level, since their transformation quotients for deep principal matrices are one by the theta transformation formula. For example for a matrix congruent to the identity modulo $64$, conjugation by an upper translation $a/4$ keeps the lower left entry $c$ and changes the lower right entry $d$ to $d-ca/4$. The latter has the same residue modulo eight and modulo every odd prime dividing $c$, so the theta multiplier is unchanged by quadratic reciprocity. The square-root factor is the same as well. This justifies the translated identities also after reduction.

## 2. A second-order congruence of the Hasse lift

The following identities are at infinity, with the final congruence also holding for modular forms on the framed elliptic locus:
$$
 \begin{split}
    a_0=\frac{\Theta H}{pH}&\equiv T-T^p\pmod p,\\
    B/H&=(1-p)T+p a_0\equiv T-p T^p\pmod{p^2},\\
    \partial^2 H&\equiv -E_4 H/144\pmod{p^2}.                     \tag{2}
 \end{split}
$$
Indeed $H\equiv1-2p\sum_{n>0}\sigma_{p-2}(n)q^n\bmod p^2$ by the Bernoulli denominator formula. The coefficient $n\sigma_{p-2}(n)$ modulo $p$ equals $\sigma_1(n)$ for $p\nmid n$ and zero for $p\mid n$. This gives the first assertion, and the second is immediate. For the third use
$$
        \partial B/H=\Theta(B/H)+(p a_0-(p+1)T)(B/H).
$$
Substituting the second assertion gives $\Theta T-T^2$ modulo $p^2$, equal to $-E_4/144$. The two modular forms in the final congruence have the same weight, so the expansion principle proves it globally.

It follows that for a modular input of weight $v$ we have on expansions
$$
             \Theta F=L_v F+p v C F \pmod{p^2}.
$$
In fact $C$ has weight two and expansion $T^p$ modulo $p$. Its derivative is zero modulo $p$. Thus on an input of weight $w$,
$$
       \Theta^r G=L^r G+
                 p r(w+r-1) C L^{r-1}G\pmod{p^2}                 \tag{3}
$$
for $r\ge1$. Indeed the first-order corrections sum the weights $w,w+2,\ldots,w+2(r-1)$, and a derivative hitting the correction factor gives zero modulo $p$.

## 3. The first and second trace operators

Modulo $p$ one has an identity of meromorphic forms
$$
                           L^j G=\chi H G .                        \tag{4}
$$
In fact the difference $V$ has expansion supported on multiples of $p$ by Euler's criterion and the vanishing at inert indices. Its negative terms cancel since $-m^2$ is prime to $p$ and $(-m^2)^j=\chi$ modulo $p$. Thus $V$ has no cusp poles, by the second observation in §1. Its weight is $p+1/2$ and its order at each supersingular point is at least $-j$. Since $L V=0$ modulo $p$ by the expansion principle, its order there, if finite, must be congruent to $-1/2=j\bmod p$ by the first observation of §1. Therefore it is at least $j$, as the next smaller choice is $-j-1$. Consequently $V/H^j$ is holomorphic of negative weight, forcing zero. This proves (4), including coefficients at multiples of $p$.

Now the desired series in (1) is
$$
                 X_P=\frac{\Theta(\Theta^j-\chi)^2G}{p}\pmod p .    \tag{5}
$$
Indeed at $p$-unit indices in the split class the squared factor is divisible by $p^2$, including the polar indices. At inert indices the factor is four modulo $p$ and the coefficient is divisible by $p$. At multiples of $p$ that coefficient is again divisible by $p$ by (4), so the additional $\Theta$ kills the term after division. The constant term is zero.

Formula (3) gives a modular representative of weight $2p+3/2$:
$$
  X_P=\frac{L^pG-2\chi H L^{j+1}G+H^2 L G}{p}
                                  +\frac{B^p G}{2H^p}\pmod p .      \tag{6}
$$
For the uncorrected numerator, the insertions of $H,H^2$ do not change the expansion modulo $p^2$. Their first-order differences cancel by $L^{j+1}G\equiv\chi L G$ on expansions modulo $p$. For the correction in (3), $r=p$ gives zero after division, $r=j+1$ gives $(j+1)(w+j)=1/2$ modulo $p$, and $r=1$ gives $3/2$. With the weights aligned the combined contribution is
$-\chi H C L^j G+(3/2)H^2 C G=H^2 C G/2$ by (4). This proves (6). For the division by $p$, multiply the first numerator by $H^p$ before reducing, so that it is integral away from the cusps. Its expansion is divisible by $p$ by (3)–(5), hence so is the form in this cleared presentation by §1. This also shows that the expansion (5) has come from a meromorphic form with no poles except possibly at supersingular points and the cusps. All cusp poles vanish by the support and the last assertion of §1.

## 4. Removing every supersingular pole

Set $R_i=H^i L^i G$. The exact recurrence is
$$
        R_0=G,\qquad
        R_{i+1}=(H\partial+(w+i) B)R_i .                           \tag{7}
$$
In (7) each $R_i$ is integral near every supersingular point. We will show
$$
                     R_p\equiv -p B^p G/2\pmod{p^2,H^j}            \tag{8}
$$
locally at every such point.

To compute these jets, lift the framed point to $H=0$ over an unramified ring with the chosen tame marking. This is possible by simplicity of the zero and smoothness in the frame. Write $b$ for the value of $B$ there, a unit. Through degree $j$ use the formal Taylor parameter $z$ along $\partial$ by sending a local expression $U$ to $\sum_{i=0}^j(\partial^i U)(0)z^i/i!$. This is a homomorphism modulo $z^{j+1}$ since all factorials are units, and identifies $\partial$ with $d/dz$ through degree $j-1$. Since $H(0)=0$ and $H'(0)=b$, it reads the local jets transverse to the scaling direction. Equivalently a trivialization of the frame on this arc identifies it with the local parameter on the marked modular curve. In (7) the factor $H$ in front of the derivative ensures that jets through degree $j-1$ are preserved throughout all $p$ iterations.

By (2), $H=bz+O(z^3)$ modulo $p^2$. Hence in the truncated parameter ring one can choose $y=z+O(z^2)$ such that
$$
             H^2\frac{dy}{dz}=b^2y^2 .
$$
Here and below the identity is needed through relative degrees $<j$. To see existence integrate $d(-1/y)/dz=b^2/H^2$. The expansion starts with $z^{-2}$ and has zero coefficient at $z^{-1}$ modulo $p^2$. All other divisions up to the required relative order are by units. Put $H=byu(y)$, $u(0)=1$. Then
$$
      H\frac{d}{dz}=b y u^{-1}\frac{d}{dy},\qquad
              B=b u^{-1}(1+y u'/u).
$$
On taking $P_i=b^{-i}u^{w+i}R_i$, the recurrence becomes
$$
                          P_{i+1}=(y\partial_y+w+i)P_i .
$$
All fractional powers are taken in the truncated unit series with constant term one. For $0\le m<j$, the multiplier of $[y^m]P_0$ in $[y^m]P_p$ is
$$
                      \prod_{i=0}^{p-1}(m+3/2+i).
$$
Exactly one factor is divisible by $p$, namely $p/2$ at $i=j-1-m$. The others have product $-1$ modulo $p$ by Wilson. Therefore $P_p=-p P_0/2$ in this truncated ring modulo $p^2$. This gives $R_p=-p b^p u^{-p}G/2$ there. Since $u^{-p}=1$ and $B^p=b^p$ modulo $(p,y^j)$, this is (8).

In (6) multiply by $H^p$. The other two terms in the divided numerator involve $H^{p-j}=H^{j+1}$ and $H^{p+1}$ respectively by (7). Consequently (8) implies that $H^p X_P$ vanishes to order at least $j$ at the supersingular point. More explicitly the cleared integral numerator is divisible by $p$ on the entire arc, and (8) shows its coefficients in degrees below $j$ become divisible by $p^2$ after adding the correction $pB^pG/2$. Hence the pole order of $X_P$ is at most $p-j=j+1$.

Finally the support in (5) gives
$$
                         L^j X_P=-\chi H X_P\pmod p
$$
by the expansion principle. If the pole order were $m\in[1,j+1]$ at a supersingular point, the leading multipliers on the left would be $2p+3/2-m+i$ times $B$ for $0\le i<j$. Modulo $p$ the scalar parts are $j+2-m+i$, between $1$ and $p-1$. Thus the left side has pole order $m+j$ and the right side at most $m-1$, a contradiction. This proves holomorphy everywhere and establishes (1).

For the finite bound, the fourth power is a full integral-weight form on $\Gamma_0(4)$ of weight $8p+6$ with trivial multiplier. The index is six, so a nonzero such fourth power has order at infinity at most $4p+3$ by the valence bound in characteristic $p$. One can also take the product over all six cosets and apply the level-one bound, since all cusp orders are nonnegative and the level is tame. Thus a nonzero $X_P$ has a nonzero coefficient at some $1\le d\le p$. The equivalence for primitive traces follows by the triangular decomposition over square divisors of $d$, as every discriminant in this decomposition has the same inert sign and the CM unit factors are invertible at $p$.

## 5. A zero-constant representative for the first lift direction

Let $S(J)$ be the monic polynomial of all supersingular invariants in characteristic $p$, of degree $s$. We first prove that at least one of
$$
                       [q^0]\, S(J)^2 J^m,\qquad
                       0\le m\le p-1-2s                         \tag{9}
$$
is nonzero modulo $p$. Here $2s<p$ by the supersingular count.

Otherwise use $\Theta J=-J E_6/E_4$ to read these constant terms as coefficients of $J^{-m}$ in the Laurent expansion of $S(J)^2 E_4/E_6$ at $J=\infty$. Explicitly this is formal change of parameter in the residue with differential $dq/q=-E_4\,dJ/(J E_6)$. Let $A_0(J)$ be the polynomial part of that Laurent expansion. It has leading coefficient one, degree $2s$ and zero constant term by the assumption. Thus
$$
                   R=\frac{A_0(J) E_6}{S(J)^2 E_4}
                                  =1+O(q^p).
$$
Indeed the error before division by $S(J)^2 E_4/E_6$ has order at least $p-2s$ in $1/J$. The meromorphic form $R$ has weight two. The product $H^4 R$ is holomorphic of weight $4p-2$. At a nonelliptic supersingular point the pole order is at most two. At $J=0$ the factor $A_0(J)$ contributes at least three in the framed local order and the factor $E_4$ has order one, so the pole order is at most four, and there is no pole if this invariant is ordinary. At $J=1728$ the denominator $S(J)^2$ has order at most four and the numerator has the factor $E_6$. These are all possible poles.

For a holomorphic modular form of weight $v$ write $\Theta_v^{\rm mod} F=H\partial_v F+v B F$ modulo $p$. This is holomorphic of weight $v+p+1$ with expansion $\Theta F$. Thus $\Theta_{4p-2}^{\rm mod}(H^4 R)$ has weight $5p-1$ and vanishes by the level-one valence bound and the expansion above. At a supersingular point, vanishing of this operator in weight prime to $p$ implies divisibility by $H$. Divide by $H$ twice, since the first two weights are $4p-2$ and $3p-1$, retaining the same expansion. In weight $2p$ the resulting form has zero Serre derivative and is killed by the weight field modulo $p$. The two fields span the tangent plane of the smooth framed locus, so the polynomial in $E_4,E_6$ is a $p$th power as in the disjoint Hecke support theorem. Its root would have weight two, which is impossible. This contradiction proves (9).

Now take $f\in S_{p-1}$ over $\overline{\mathbf F}_p$, with coefficients in a finite field. Use any integral lifts of $f$ and $f^\sharp$, where $f^\sharp$ denotes inverse Frobenius on coefficients. In the notation of the affine CM theorem, form the weight-zero expression
$$
                 R_f=\frac{(f^\sharp)^p H}{B^{p-1}}
                                  -p\frac{\partial f}{B}.            \tag{10}
$$
It is regular at the supersingular points, since $B$ reduces to $\beta$ there. It has an integral rational presentation in $J$ with denominator invertible at every supersingular invariant. Indeed combine the two terms over $B^{p-1}$ and divide numerator and denominator by $\Delta^{(p^2-1)/12}$, using the level-one polynomial presentation.

Choose a monic integral lift $\widehat S$ of $S$. Represent (10) modulo $\widehat S^2$ by an integral polynomial of degree less than $2s$, using the inverse of the denominator in this quotient, which exists by reduction. By (9) we can add an integral multiple of $\widehat S^2 J^m$ so that the resulting polynomial $P_f$ has exact constant coefficient zero in its expansion at infinity. We have $\deg P_f<p$, and $P_f$ reduces to zero at every supersingular invariant. On every unramified lift of such an invariant, $P_f(J)\equiv R_f\bmod p^2$ because $\widehat S(J)$ is divisible by $p$.

On a good scalar-Frobenius lift with a short frame we have, by R1763 (5) and the formula for $G_{p-1}$ there,
$$
      \theta(E)^p=\beta_E\overline{H(E)/p},
          \qquad \beta_E\in\mathbf F_p^\times .
$$
In fact $G_{p-1}=-B_{p-1} E_{p-1}/(p-1)!$, with $B_{p-1}$ here the Bernoulli number, and $p B_{p-1}/(p-1)!\equiv1\bmod p$. Consequently
$$
       \overline{P_f(J(E))/p}
            =\frac{\theta(\iota E) f(\iota E)}{\beta_E}
                       -\frac{\partial f(E)}{\beta_E}.              \tag{11}
$$
In particular, summing over a CM class group with $p$ inert and unramified in the order, the right side sums to the trace of $U_f$ in the affine CM theorem. Indeed the multiset is invariant under $\iota$ and $\beta_{\iota E}=\beta_E$. The sum of $U_f+U_f\circ\iota$ is twice this. The unit weight $w_Q$ is constant on each primitive discriminant and is a unit modulo $p$.

Apply (1) to $P_f$ and write $X_f=X_{P_f}$. Formula (11) and the decomposition into primitive discriminants show that the result is independent of all choices and linear in $f$, including after extending scalars. This proves the claimed kernel description with the finite discriminant bound.

## 6. Exact Hecke and Shimura series

Use the usual level-four plus Hecke convention, including the plus operator at two. For every prime $\ell\ne p$ we have
$$
                      T(\ell^2)X_f=\ell^3 X_{T_\ell f}.             \tag{12}
$$
For clarity this statement can be read entirely with the following coefficient convention in weight $k+1/2$ for $k=2p+1$:
$$
 (T(\ell^2)a)_d=a_{d\ell^2}
            +\left(\frac{-d}{\ell}\right)\ell^{k-1}a_d
            +\ell^{2k-1}a_{d/\ell^2},
$$
where the symbol is Kronecker and unallowed indices are zero. Indeed for inert $d$ write $t_d(U_f)$ for the weighted CM sum including imprimitive forms as in §1. Equation (11) gives $a_d(X_f)=4d t_d(U_f)$. The cyclic-isogeny correspondence on the weighted CM divisor of index $d$ is
$$
               [d\ell^2]+\left(\frac{-d}{\ell}\right)[d]
                                  +\ell[d/\ell^2].
$$
This is the divisor identity in the proof of Zagier Theorem 5(ii) cited above, and is unchanged on the unramified lifts by the uniqueness and base-change argument of [the angular edge injection theorem](R2119-the-unsmoothed-angular-edge-on-supersingular-lifts-and-the-normalizer-curve.md). Applying the Hecke formula for $U_f$ in the affine CM theorem gives (12), since $\ell^{k-1}\equiv\ell^2$ and $\ell^{2k-1}\equiv\ell^5$ modulo $p$. When $d$ is not inert all the indicated coefficients are zero.

For $-D$ a negative fundamental discriminant define the formal Shimura series by
$$
          [q^n]\operatorname{Sh}_D(X_f)=
             \sum_{b\mid n}\left(\frac{-D}b\right)
                          b^{k-1} a_{D(n/b)^2}(X_f),\qquad n>0,
$$
with zero constant. If $f$ is a normalized eigenform, then
$$
              \operatorname{Sh}_D(X_f)=a_D(X_f)\,\Theta^3 f .      \tag{13}
$$
This is an identity of series, requiring no lifting of half-integral weight eigenvectors. When $p\mid n$ each term is zero by either its scalar factor or the support in (1). At $\ell\ne p$, let $a_r=a_{D m^2\ell^{2r}}(X_f)$ with $m$ prime to $\ell$. For $r\ge1$ the middle symbol of (12) is zero. At $r=0$ it is $(-D/\ell)$ and the last index gives zero by fundamentality, with the same assertion at two because if $4\mid D$, then $-D/4$ is not a discriminant. The local generating series is therefore
$$
      \sum_{r\ge0} a_r t^r
        =a_0\frac{1-(-D/\ell)\ell^{k-1}t}
                       {1-\ell^3 a_\ell(f)t+\ell^{2k-1}t^2}.
$$
Here $(-D/\ell)$ in the numerator means the Kronecker symbol. The divisor sum cancels the numerator. The denominator is exactly that for $\ell^{3r}a_{\ell^r}(f)$ since $\ell^{2k-1}\equiv\ell^{6+p-2}$ modulo $p$. Iterating over the prime factors proves (13).

In particular for a normalized eigenform the vanishing criterion can be restricted to **fundamental** negative discriminants $-D$ with $D\le p$. Indeed if the corresponding coefficients are zero, the same recursion kills all coefficients through $p$ since every negative discriminant is a fundamental one times a square, and the support excludes multiples of $p$. The bound in §4 then applies.
