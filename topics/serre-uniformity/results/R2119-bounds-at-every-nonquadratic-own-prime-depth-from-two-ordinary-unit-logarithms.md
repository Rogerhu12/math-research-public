# Bounds at every nonquadratic own-prime depth from two ordinary unit logarithms

Status: **Proved**.

First take the cubic-center cases (own-prime defects three or six) of [the ordinary regulator construction](R2119-the-ordinary-unit-regulator-and-the-exact-possible-deep-own-prime-valuation.md), with $p>37$ and full residual nonsplit normalizer. Use its fixed candidate projective field $F$, local short equation $y^2=x^3+Tx+b_0$, and the actual compatible good marking. Normalize $v(p)=1$, put $N=p^2-1$, and write $t=v(T)=\nu+\theta$, $\theta=1/3$ or $2/3$, $\nu\ge1$. The two weight sums are ordered so that $Y_-$ has first degree one, $Y_+$ first degree two as in [the CM vanishing-order theorem](R2119-the-two-exact-cm-vanishing-orders-for-the-cubic-own-prime-regulator.md). The ordinary units defining $A_\pm$ use these same weights. Define the actual regulator statistic

$$
                 b_F=v(A_+/A_-)-\theta+\frac{2}{p+1}.

$$
For **every integral original $J$** in this entry, including the isolated depth $\nu=1$,

$$
                         b_F\in\mathbf Z,\qquad 1\le\nu\le b_F .      \tag{1}

$$
Thus an incompatible residue of the regulator valuation, or $b_F\le0$, excludes the entire integral entry. Computing the test requires the two ordinary character sums at the candidate field, and uses no unknown local radius or a still higher attained global layer.

There is also an all-denominator conclusion for every original depth with $\nu>b_F$, without requiring (1) for a nonintegral invariant. Use the **actual** sum $\mathcal C=\sum_{q\mid{\rm den}(J)}(m_q/p)C_q$, including every true pole and its marked Tate line, from [the pole-order theorem](R2119-the-exact-deep-coefficient-from-all-actual-pole-orders-and-marked-tate-lines.md). Let $c_1=[T]Y_-$, and $z_1=-A_+c_1$. Then at every such depth,

$$
 v(\mathcal C)=v(A_+)+\nu+\theta-1+\frac1{p+1},\qquad
       T=(Z/z_1)^{-1}(\mathcal C/z_1),\quad Z=A_-Y_+-A_+Y_- .         \tag{2}

$$
The inverse is a bijective isometry already on the disk with
$v(T)\ge\theta+\max\{1,\lfloor b_F\rfloor+1\}$.
In particular when $b_F\le0$ there is at most one candidate $J$ at **all** allowed depths for a specified actual denominator and its markings. Vanishing of the indicated pole sum excludes that entire entry.

At the Gaussian center (defect four), the corresponding required condition at all depths is a two-digit contact with an explicit algebraic tangent. It is proved in the last section, where the active and passive weights are selected by their actual tame exponents. In particular that condition also applies at the isolated first layer.

One additional single **algebraic** coefficient gives an exact integral-depth statement at a threshold independent of $F$. Set

$$
       c_2=[T^2]Y_+,\qquad L_p=v(c_2)+1+\frac1{p+1}
                                 \ \in\mathbf Z_{\ge0}.

$$
This integer is finite by the CM vanishing-order theorem and computable from the finite local model. For every integral original $J$ such that $3(\nu-1+\theta)>L_p$ one has

$$
              \nu=b_F-L_p,\qquad
              T=(R/R_1)^{-1}\big((A_+/A_-)/R_1\big),\quad
                    R=Y_+/Y_-,\quad R_1=c_2/c_1 .                    \tag{3}

$$
In particular $L_p=0$ would give $\nu=b_F$ and at most one candidate on the entry throughout the original range. The theorem does not require this extra coefficient to be a unit at every prime.

## A common quantitative convergence disk

Put $K_0=\mathbf Q_{p^2}$, $M=K_0(\pi)$, $\pi^N=p$, and $s=1/N$. Work over the one-variable integral Tate algebra with $T=p\pi^2 X,\ |X|\le1$, of parameter valuation $D_0=1+2s$. Inequalities for a power series in $X$ mean coefficientwise inequalities in the Gauss valuation. We give the uniform matching estimate needed down to this radius.

Choose the compatible good odd parameter or an integral short formal coordinate at the CM center. A nonzero $p$-point parameter $w_0$ has valuation $s$, and distinct such points have differences of valuation $s$. As in [the torsion matching calculation](R2119-the-own-prime-type-character-on-torsion-cross-ratios-and-neighboring-discriminants.md), all differences of $[p]$-series coefficients are divisible by $T$; through degrees below $p$ they are divisible by $pT$, since the formal logarithm and its inverse to those degrees are integral and $[p]=\log^{-1}(p\log)$. The constant and linear differences vanish. Thus $[p]_{E_T}(w_0)$ has Gauss valuation at least $D_0+ps$. The $p$-preimage of this error with the deep coordinate has valuation at least $D_0-1+ps=(p+2)s>1/(p-1)$. Indeed apply the formal logarithm, divide by $p$, and apply the formal exponential in that disk. These operations converge in the complete Tate algebra: the logarithm has integral differential and coefficient denominators bounded by the degree, and on any closed disk of valuation strictly greater than $1/(p-1)$ it is the identity plus a strictly contracting series, with analytic inverse. Subtracting the deep correction in the integral $E_T$-law matches each $w_0$ uniformly. On specialization the matched points respect addition by uniqueness at distance $>s$ and the integral formal addition comparison; alternatively the torsion addition identities already hold on the germ and hence on this analytic disk.

It follows for every requested four-label cross-ratio that $U(T)/U(0)-1$ has Gauss valuation at least

$$
                       S=D_0-1+(p-1)s=(p+1)s=1/(p-1).

$$
In the $x=w^{-2}$ coordinate its relative variation loses at most $s$ from the displacement; the distinct Kummer labels make each relevant pairwise difference $\pi^{-2}$ times a unit. Changing any auxiliary integral short parameter gives the same estimate. At **equality** $v(u-1)=1/(p-1)>0$, the multiplicative logarithm still converges with valuation at least $1/(p-1)$: $n/(p-1)-v_p(n)\ge1/(p-1)$ for every $n\ge1$. We use an inverse exponential only for the strictly deeper displacement in the preceding paragraph.

The two functions $Y_\pm$ on this disk also have Gauss valuation at least $S$. To see this directly from the full marked tuple, the twelfth power of a scalar norm of a cross-ratio is a product of $v_H$ with an integral line vector, modulo a root of unity. The same connected family identity, divided by its CM value, has trivial root factor. Translates of this vector generate the full integral $W$-summand of the permutation module, by the explicit nonzero finite-field evaluation and Nakayama in the cited calculation. After extending to $\mathcal O_{K_0}$, the two character vectors are therefore integral linear combinations of these projected vectors. The group projector denominators divide the prime-to-$p$ normalizer order. Pointwise one may also use the Iwasawa logarithm on the actual values of the neighbors. The matched torsion gives a smooth quotient at every geometric point of this closed disk. Its nonvanishing discriminant ratio is an analytic unit there: the finite isogeny formulas on the distinct kernel sections have invertible denominators, and the quotient stays smooth since the isogeny degree is invertible in the characteristic-zero analytic algebra. An invertible element of a one-variable Tate algebra, divided by its constant, reduces to one at Gauss norm after extension to an algebraic closure (otherwise its reduction is a nonconstant polynomial). Thus its local logarithm agrees with continuation from the center. Alternatively the marked norm identities at each point directly express the projected Iwasawa logarithms in terms of the convergent cross-ratio logs. This proves the bound on the analytic $Y_\pm$ by their cross-ratio expressions. In particular it holds for the entire Taylor series, not just at the original element $T$.

## Two independent restrictions on the Taylor coefficients

Use the Teichmüller labeling $Z=[z]\pi$ of the good CM points. The local $M/K_0$-rotation $\pi\mapsto[r]\pi$ acts on each labeled torsion germ by taking $z$ to $rz$ and fixing the formal variable $T$. This follows by uniqueness of the algebraic lift over $K_0[[T]]$ and CM labeling. The normed cross-ratio initial coefficient of the local saturation theorem transforms as $r^{p-1}$, and is nonzero. In its notation its valuation at every actual $t$ is exactly $t-1+(p-1)/N$; this is the explicit term linear in $T$ from $w^p/p$. The same calculation applies to the sequence $T_n=p^nT_*$ in each fixed local model with a compatible arbitrary small initial unit part. Consequently the one nonzero derivative $c_1$ is of rotation weight $r^{p-1}$, and

$$
                            v(c_1)=-1+(p-1)/N.                       \tag{4}

$$
To check the normalization of (4), the tested tuple gives an integral permutation vector with nonzero reduction on each of the two conjugate weight vectors. The twelfth and scalar factors and the weight projectors are $p$-units. Its nonzero first derivative is therefore a unit multiple of $c_1$. One also obtains the opposite inequality directly from the Gauss bound above. The active weight is determined by the simultaneous rotation of the leading labeled expression, so relabeling the abstract $\chi,\chi^{-1}$ interchanges their names simultaneously throughout.

All Taylor coefficients $c_{+,n}=[T^n]Y_+$ of the other weight belong to $K_0\pi^{-(p-1)}$: the character is the inverse of the preceding one, and the monomials $1,\pi,\ldots,\pi^{N-1}$ give the distinct tame eigenlines. The active coefficients likewise belong to $K_0\pi^{p-1}$. The cubic automorphisms give the separate restrictions on the **degrees**

$$
          Y_-(T)=c_1T+\sum_{n\ge4,\ n=1(3)}c_{-,n}T^n,\qquad
          Y_+(T)=\sum_{n\ge2,\ n=2(3)} c_{+,n}T^n .                  \tag{5}

$$
Indeed scaling the short equation by a sixth root of unity rotates the marking while multiplying the deleted coefficient by a primitive third root for a generator; the normalized ratios are invariant under simultaneous isomorphism. This applies in the actual short-equation coordinate, in addition to the orders computed on the CM disk in the cited theorem.

The Gauss bound gives $v(c_{\pm,n})\ge S-nD_0$. Intersecting with the indicated tame eigenline improves the bound for every nonzero passive coefficient to

$$
         v(c_{+,n})\ \ge\
             -n+\left\lceil\frac{2(p-n)}{N}\right\rceil-\frac1{p+1}.
                                                                        \tag{6}

$$
In particular $v(c_2)\ge-1-1/(p+1)$. For all $t\ge1+\theta$, the nonleading terms of the active series (5) are strictly smaller in norm on $v(T)\ge t$, relative to the linear term on the boundary, by $v(c_{\!-,n})+nt-[v(c_1)+t]\ge(n-1)(t-D_0)>0$. For every $n\ge2$ in the passive support, (6) gives

$$
       v(c_{+,n})+nt\ \ge\ v(c_1)+t+t-\frac2{p+1}.                 \tag{7}

$$
For $2\le n<p$ the ceiling in (6) is one. For $n\ge p$, use $t-1\ge1/3$ and $(n-2)/3\ge1+2(n-p)/N$; this linear inequality holds already at $n=p$, and its left slope is larger. This proves (7) termwise, including the unbounded tail.

It follows that $v(Y_-(T))=v(c_1)+t$ and $v(Y_+(T)/Y_-(T))\ge t-2/(p+1)$ at every original $T$. On an actual compatible input $T\in K_0^\times\pi^{\theta N}$: the original good scaling gives a rational unit times its fixed tame power, followed by the finite rational unit normalization of the regulator theorem. The supports (5) and the two coefficient eigenlines therefore give

$$
 Y_-(T)\in K_0\pi^{\theta N+(p-1)},\qquad
 Y_+(T)\in K_0\pi^{2\theta N-(p-1)}.

$$
Each value can also be zero if its series permits, but in the integral case (3) of the regulator construction and nonzero $A_\pm,Y_-(T)$ force both to be nonzero. The valuation ratio then has residue $\theta-2/(p+1)$ modulo $\mathbf Z$. Substitution in the integral regulator equality proves (1).

For any denominator, on the disk with $t_0=\theta+\max\{1,\lfloor b_F\rfloor+1\}$ inequality (7) and $v(A_+/A_-)<t_0-2/(p+1)$ show that the terms of $A_-Y_+$ are strictly smaller in Gauss norm than the leading linear term $-A_+c_1T$ of $Z$. The nonleading active terms satisfy the same strict bound. Thus $Z/z_1$ is the identity plus a strictly contracting series after scaling the disk to the unit disk, giving an isometric inverse. The exact marked ideal equation is valid on this disk: the corresponding $\log(v_H(T)/v_H(0))$ at an original $T$ and the global principalization use the same labeled evaluations; the analytic functions were constructed on the full disk above. This proves (2).

Finally $v(c_2)=-1-1/(p+1)+L_p$. For $n\ge5,\ n=2\bmod3$, (6) gives

$$
 v(c_{+,n})+nt -[v(c_2)+2t]\ge3(t-1)-L_p .

$$
For $n<p$ this follows from $n-2\ge3$. For $n\ge p$ use $(n-5)/3\ge1+2(n-p)/N$. At $3(t-1)>L_p$ the quadratic term thus dominates the passive series strictly, just as the active linear term does. Dividing the two normalized series gives $R/R_1=T(1+\text{strictly smaller series})$, hence an isometry on this disk. Equation (4) gives $v(R_1)=L_p-2/(p+1)$, proving (3). No general bound for $L_p$ or for the varying global statistic $b_F$ is inferred from nonvanishing of the corresponding characteristic-zero coefficients.


## The Gaussian contact at every original depth

Now let the original defect be four and use the finite local table $E_T:y^2=x^3+a_0x+T$, where $t=v(T)=\nu+1/2$ and $\nu\ge1$. All the arguments on the common disk $D_0=1+2/N$ above apply: the complete Taylor series of each of the two normalized neighbor sums has Gauss valuation at least $S=(p+1)/N$. Specify the labels by the **good**, untwisted CM inertia on the coefficient field $M/K_0$. Call $Y_a$ the sum whose Taylor coefficients transform by $r^{p-1}$ under $\pi\mapsto[r]\pi$; call $Y_b$ the inverse-weight sum, with coefficients transforming by $r^{-(p-1)}$. Thus their coefficient eigenlines in $M$ are $K_0\pi^{p-1}$ and $K_0\pi^{-(p-1)}$. Use **these same sums in the same order** on the ordinary unit to form $A_a,A_b$. Both derivatives $c_{a,1}=[T]Y_a$ and $c_{b,1}=[T]Y_b$ are algebraic and nonzero by the Gaussian case of the CM vanishing-order theorem. Both series are odd in $T$: scaling by the Gaussian automorphism sends $T$ to $-T$, interchanges the marking by the order-two projective CM rotation, and acts as $-1$ on both weight sums. The live unit ratio and its tangent are

$$
        \lambda_F=A_b/A_a,\qquad
        \lambda_0=c_{b,1}/c_{a,1},\qquad
        b_F^{(4)}=v(\lambda_F-\lambda_0)+\frac{2}{p+1}.

$$
Here $\lambda_F-\lambda_0\ne0$ by Brumer's linear independence on the two fixed algebraic-coefficient forms in ordinary unit logarithms.

The same Gauss/eigenline estimate as (6), now applied to every passive coefficient $c_{b,n}$ of odd degree, gives $v(c_{b,1})\ge-1/(p+1)$. The degree-one coefficient in the explicit normed tuple of the local saturation calculation has valuation $-1+1/(p+1)$ and transforms on simultaneous good CM rotations by $r^{p-1}$. One can also see it by taking $T_n=p^nT_*$ and dividing the tuple by $T_n$ in the limit, using its nonzero initial residue and the unit coefficients of the tuple on both permutation weights. The passive coefficient is strictly deeper by the preceding inequality, so the active one necessarily has

$$
        v(c_{a,1})=-1+1/(p+1),\qquad
        v(\lambda_0)\ge1-2/(p+1)>0 .

$$
For $n\ge3$ the active terms have valuation plus $nt$ strictly greater than $v(c_{a,1})+t$, by the same Gauss bound $S-nD_0$. Thus $v(Y_a(T))=v(c_{a,1})+t$ on each original shell.

Consider $B(T)=Y_b(T)-\lambda_0Y_a(T)$. Its first possible degree is three. Since $\lambda_0\in K_0\pi^{-2(p-1)}$ and $v(\lambda_0)>0$, its coefficients have the same passive eigenline as $Y_b$, and its Gauss valuation on the reference disk remains at least $S$. Therefore its coefficients satisfy (6) as well. For every odd $n\ge3$,

$$
 v([T^n]B)+nt-\big(v(c_{a,1})+t\big)
   \ \ge\ 2(t-1)+1-\frac2{p+1}
   \ =\ 2\nu-\frac2{p+1}.

$$
Indeed for $3\le n<p$ the ceiling is one, and for $n\ge p$ the loss is covered by $(n-3)(t-1)\ge1+2(n-p)/N$, since $t-1\ge1/2$ and $p>37$. This is a Gauss bound term by term. In the original equation $T\in K_0^\times\pi^{N/2}$; its odd powers have the same tame valuation residue $1/2$. Consequently the values of $Y_a(T)$ and $B(T)$ lie in $K_0\pi^{N/2+(p-1)}$ and $K_0\pi^{N/2-(p-1)}$, respectively. At any actual integral $J$, the equality of the true unit line with the geometric line gives $B(T)/Y_a(T)=\lambda_F-\lambda_0$. It is nonzero, hence

$$
                      b_F^{(4)}\in\mathbf Z,\qquad
                             b_F^{(4)}\ge 2\nu .                      \tag{8}

$$
In particular $b_F^{(4)}<2$, or failure of its required integer residue, excludes the full integral entry, including $\nu=1$. It is a valuation of a nonzero algebraic-coefficient linear form divided by a nonzero ordinary unit-log coordinate. Both terms can be computed to sufficient certified precision. A different global unit in the regulator construction scales both $A_a,A_b$ together and leaves it unchanged.

For an arbitrary original denominator use the marked pole equation (3) of the pole-order theorem with the order $b,a$: thus $Z=A_aY_b-A_bY_a$ and $\mathcal C$ has each determinant in the same order $A_aB_{q,b}-A_bB_{q,a}$. Put $z_1=A_a(\lambda_0-\lambda_F)c_{a,1}\ne0$. For $2\nu>b_F^{(4)}$, write

$$
          Z=A_a\bigl(B(T)+(\lambda_0-\lambda_F)Y_a(T)\bigr).

$$
The termwise bounds just proved make its linear term strictly dominate on the disk

$$
    v(T)\ge\tfrac12+\max\{1,\lfloor b_F^{(4)}/2\rfloor+1\}.

$$
Accordingly $Z/z_1$ is an isometric analytic bijection there and

$$
              \mathcal C\ne0,\quad
              v(\mathcal C)=v(z_1)+\nu+\tfrac12,\quad
                       T=(Z/z_1)^{-1}(\mathcal C/z_1).

$$
If $b_F^{(4)}<2$, this specifies at most one $T$ at all positive own depths for every fixed full denominator and its original markings. This proof only needs cancellation of the linear terms and oddness. It makes no claim that the cubic coefficient of $B(T)$ is nonzero.
