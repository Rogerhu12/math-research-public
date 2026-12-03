# R37 — The original central jets as annular residues and the signed slope as a logarithmic pairing

**已证明（中间结论）。** Fix one of the marked reference charts of R23, with $(d,b,\ell)=(137,1,137)$ or $(219,3,73)$, and a sufficiently large inert $p$. Put $M=p+1$, $e_n=Mp^{n-1}$ for $n\ge1$, $T=tU$, $X=T/B$, and take the simultaneous unramified Frobenius markings of R26, R27 and R31. The theta section and the full Robert reference are denoted by $F_\theta,F_b$. The assertions about an individual reference chart apply to the corresponding original Robert section $F_d$ on its own chart too. Write $\kappa_m(F)=[X^m]BF$ as a germ at its marked square center. A closed disk residue means the coefficient of $dt/t$ on an outward-oriented boundary annulus.

Let $t_v$ be the actual normalized target of a cyclic isogeny from the canonical square lift, for a vertex $v$ of depth $n$ in the $p$-isogeny tree. There is one source vertex at depth zero. The full Newton polygon determines all the poles of
$$
             \Omega_{F,m}=F B X^{-m-1}dX,\qquad m\ge0.
$$
For $1/e_{2H+2}<v_p(t)<1/e_{2H}$ ($1/e_0=+\infty$), on **every** such annulus,
$$
 \operatorname{Res}_{A_H}\Omega_{F,m}=(-p)^H\kappa_m(F).
 \tag{1}
$$
This is an identity of the original geometric jets separately for $F=F_\theta,F_b,F_d$, in compatible component conventions. Thus for every original signed index with nonzero reference, the actual boundary ratio on any of these annuli is
$$
 R_m^\theta=c_\theta\bar u^m
    \frac{\operatorname{Res}_{A_H}\Omega_{\theta,m}}
         {\operatorname{Res}_{A_H}\Omega_{b,m}}.
 \tag{2}
$$
The same roots are ratios of two complex cusp-path *differences* with a fixed CM puncture. There is also a secondary rigid pairing which recovers the signed slope itself.

## The entire Newton polygon

Write $z=c t^2$, $c=27/(4b^6)$, a $p$-unit, with the same assertion for the other charts. Then
$$
 U(t)=\sum_{k\ge0}\frac{(7/12)_k(11/12)_k}{(3/2)_k\,k!}c^k t^{2k}.
$$
The Newton polygon has all and only the vertices
$$
       (2k_h,-h),\qquad
       k_h=\frac{p(p^{2h}-1)}{2(p-1)},\quad h=0,1,\ldots .
 \tag{3}
$$
In particular its consecutive slopes are $-1/e_{2h}$, of horizontal length $e_{2h}$.

Here are the digit details. For $q=p^j$, let $s=k\bmod q$. For $a=7,11$ put $A_a(q)=1+(b_aq-a)/12$, with $b_a\in\{1,5,7,11\}$ chosen by $b_aq\equiv a\bmod12$. Counting complete blocks in the four products leaves the following contribution to the coefficient valuation at $q$:
$$
 \epsilon_q(s)=1_{s\ge A_7(q)}+1_{s\ge A_{11}(q)}
                     -1_{s\ge(q-1)/2}.
$$
The $k!$ threshold is $q$ and never occurs in the residual block. If $j$ is odd, the two $b_a$ are $1,5$ in some order. Both thresholds are at most $(q-1)/2$ already at $p\ge7$. Thus $\epsilon_q\ge0$, and $\epsilon_q=1$ for $s\ge(q-1)/2$. If $j$ is even, then $b_7=7,b_{11}=11$; $\epsilon_q\ge-1$, and equality requires $s\ge(q-1)/2$.

For completeness, among nonnegative $k$ satisfying all the $h$ even-place conditions $\epsilon_{p^{2j}}=-1$ and all $h$ odd-place conditions $\epsilon_{p^{2j-1}}=0$, the smallest is at least $k_h$. This follows by induction. For $q=p^{2h-1}$ and $k<pq$ the even-place condition gives $k\ge(pq-1)/2$. If its leading digit in base $q$ were $(p-1)/2$, then $k\bmod q\ge(q-1)/2$ and its odd-place contribution would be positive. Hence $k\ge (p+1)q/2+(k\bmod q)$, and the remainder obeys all lower-place conditions, so is at least $k_{h-1}$. This sum is $k_h$. The case $k\ge pq$ already exceeds $k_h$, and the induction starts at $k_0=0$. Now if $k<k_h$, all even places above $2h$ contribute nonnegatively since $(p^{2h+2}-1)/2>k_h$. Valuation at most $-h$ would force all first $h$ even-place conditions and all first $h$ odd-place conditions just excluded. Thus the valuation for $k_h\le k<k_{h+1}$ is at least $-h$.

At $k=k_h$, its residue modulo $p^{2j}$ is $p(p^{2j}-1)/(2(p-1))$ for $j\le h$. This lies between $(p^{2j}-1)/2$ inclusive and $A_7(p^{2j})$ exclusive, since $p/(2(p-1))\le7/12$. Its residue modulo $p^{2j-1}$ is $p(p^{2j-2}-1)/(2(p-1))=(p^{2j-1}-p)/(2(p-1))< p^{2j-1}/12$ for $p\ge7$. Both odd-place numerator thresholds exceed $p^{2j-1}/12$ and the denominator threshold exceeds the residue. All higher places contribute zero: at the smallest subsequent odd place $q=p^{2h+1}$ the same inequality $k_h<q/12$ holds, and each larger threshold exceeds $k_h$. This proves the endpoint valuation $-h$. Together these estimates prove (3). Newton polygon theory on closed disks exhausting the open unit disk now counts precisely $e_{2h}$ zeros of valuation $1/e_{2h}$, with multiplicity. R31 supplies the actual cyclic targets with this valuation, at which $T=0$ and $B\ne0$. They are distinct: the $e_n$-element Galois-stable set counted with the cyclic kernels has unramified field of definition for its unordered coefficients, whereas the valuation $1/e_n$ of each parameter forces its ramification degree, hence its number of conjugates, to be at least $e_n$. The Wronskian $BT'-B'T=(1-z)^{-1}$ also gives simplicity. This exhausts all zeros of $T$ together with its simple zero at the origin. At a zero of $B$ the differential is regular, as is also seen from $F B X^{-m-1}dX=F B^m\,dt/((1-z)T^{m+1})$. At positive even nodes a vanishing residue need not mean a removable pole when $m>0$.


The same count proves the complementary assertion for $B={}_2F_1(1/12,5/12;1/2;ct^2)$ needed for the logarithmic pairing below. Its vertices are $(2k'_h,-h)$ with
$$
           k'_h=(p^{2h}-1)/(2(p-1)),\quad h=0,1,\ldots .
$$
Here the denominator threshold is $(q+1)/2$; numerator thresholds are again $1+(b_aq-a)/12$, now $a=1,5$. At even places the multipliers are $1,5$, the thresholds are at most $(q+1)/2$, and the contribution is nonnegative and equals one beyond that denominator threshold. At odd places the multipliers are $7,11$, the contribution is at least $-1$ and to attain $-1$ one must cross the denominator threshold. For $k<k'_h$ valuation $\le-h$ would therefore require all odd places through $2h-1$ negative, and all lower even places zero; no higher odd denominator threshold has yet been reached. With $Q=p^{2h-2}$, once $k\ge (pQ+1)/2$ the initial base-$Q$ leading digit $(p-1)/2$ would force a positive even-place contribution at $Q$. Thus $k\ge (p+1)Q/2+k'_{h-1}=k'_h$ by induction on the lower digits. At $h=1$ this follows directly from $k\ge(p+1)/2$. If $k\ge pQ$ the lower bound already holds. At the asserted endpoint the residue at each odd $q=p^{2j-1}$ ($j\le h$) is $(pq-1)/(2(p-1))$, between the denominator threshold and the earlier numerator threshold, exclusive at the latter. At even $q=p^{2j}$ ($j\le h$) it is $(q-1)/(2(p-1))<q/12$, strictly below the first numerator threshold. At subsequent places none of the thresholds is reached. This proves equality. Its successive negative slopes are $-1/e_{2h-1}$ with multiplicities $e_{2h-1}$. By the same distinctness and Wronskian argument its zeros are precisely the actual odd nodes.

## Actual tree, primitive frames and individual cylinders

For a cyclic chain $v$ write $t_v(s)$ for its locally analytic target parameter as the source varies near zero, and $\lambda_v(s)$ for its primitive multiplier. R31 gives on the true one-step tube
$$
             \lambda B_s=L_p T_t,\qquad
             \lambda T_s=-p B_t/L_p
$$
with the same $L_p$ at every step. At every even chain of depth $2h$ this gives $X(t_v(s))=X(s)$ and $\lambda_v B_s=(-p)^h B(t_v(s))$. The first equality and the Wronskian exhibit a local isomorphism in the two $X$ coordinates. Pulling back the differential therefore gives the actual residue
$$
 r_m(v):=\operatorname{Res}_{t_v}\Omega_{F,m}
   =(-p)^{-h}\kappa_m\bigl(\lambda_v(s)F(t_v(s))\bigr).
 \tag{4}
$$
The same formula holds at $h=0$.

The outgoing weight-one trace $\sum_C\lambda_C F(t_C)=0$ is R26 for theta and R29 for the original Robert sections. For $b=1,3$ the R29 proof is unchanged: multiplication by $-p\equiv1\bmod4$ permutes the primary ray-point labels with the fixed signs because $N(-p)=p^2$, and permutes prime-to-$p$ smoothing torsion. Thus $[-p]$ preserves the reference divisor with its own smoothing. In the theta case the central finite character is $\eta=\chi_{-4}$ by R23. Multiplying both tame labels by $-p$ acts on the theta section by $\eta(-p)^{\pm1}=1$ (either convention agrees). This uses the scalar diamond on the full finite test vector, not a determinant-component identification without its labels. Indeed central units at the tame places act by its central character; the unramified scalar units elsewhere act trivially, and the product on that tame principal scalar is $\chi_{-4}(-p)=1$. In an iterated quotient the normalized backtracking composite has kernel $E[p]$ and special map $\operatorname{Frob}^2=[-p]$. The underlying primitive chart returns to the source and the composite is exactly $[-p]$: quotienting by $E[p]$ gives the source via $[-p]$, with this required special identification. The normalization fixing the unit coefficient of $x$ has a unique fourth-root rescaling with the prescribed reduction. Hence its multiplier is $-p$, with tame labels also transported by $-p$. The degree-$p$ outgoing component itself always has the transported Weil pairing raised to $p$ as in R26; no intermediate markings are replaced independently.

For an even vertex $v$ and one of its forward odd children $w$, the zero trace on the moving family at $w$ contains one return. The return weighted germ is $-p$ times the weighted germ at $v$, by the preceding composite. The sum of the $p$ forward weighted germs is consequently $p$ times that at $v$. Applying (4) at the two even depths gives
$$
             \sum_{u\text{ forward child of }w} r_m(u)=-r_m(v).
 \tag{5}
$$
The root has $M$ forward neighbors and any later even vertex has $p$. Hence the depth-$2h$ shell sum of residues is $(-1)^h Mp^{h-1}\kappa_m(F)$ for $h\ge1$. Adding the center and the shells through $2H$ gives $(-p)^H\kappa_m(F)$. On a closed disk with boundary in $A_H$, the outward Laurent residue equals the sum of residues inside, by finite partial fractions; any holomorphic remainder has zero residue. This proves (1), and R23 proves (2).

There is a finitely additive distribution on locally constant functions on the actual tree boundary $\mathbf P^1(\mathbf Q_p)$, using the fixed Gaussian Tate basis to identify its cylinders. Write $V_v$ for the ends passing through $v$. Define
$$
 \nu_{F,m}(V_{\rm root})=\kappa_m(F),\qquad
 \nu_{F,m}(V_v)=\frac pM(-p)^{-h}r_m(v)\quad (|v|=2h>0).
 \tag{6}
$$
Define the odd masses by summing their even forward children. Equation (5) gives $\kappa_m(F)/M$ on each first cylinder, and $\nu_{F,m}(V_v)/p$ on each forward odd child of a positive even $v$. Thus all partitions are consistent. For $m=0$ the individual positive even masses are $p^{1-2h}\lambda_v F(t_v)/M$. By R25 the raw $F_\theta(t)$ starts in degree four with a fixed nonzero coefficient. By R27 the reference starts at a unit $a_0$. Away from the finitely many primes of the fixed coefficients and frames, R31 gives on every even cylinder of depth $n>0$ the exact valuations
$$
 v_p(\nu_{\theta,0}(V_v))=1-n+l_n+4/e_n,\qquad
 v_p(\nu_{b,0}(V_v))=1-n+l_n,\qquad
 l_n=\frac p{p^2-1}(1-p^{-n}).
 \tag{7}
$$
In particular these distributions are unbounded on every nonempty open boundary ball.

## One actual primitive and its logarithmic trace at every depth

Use the target marking of the original $I_{*,F_\theta}$ in R27. When viewing its odd vertices as children, start the tree at the conjugate marked source; all even and odd target labels in the following formulas are obtained by whole Frobenius transport. In (1)–(6) on this particular target disk, one can equivalently start a fresh even-coordinate tree with this target marking. Its parameters do not depend on the tame marking. This fixes the meaning of $F(t)$ as the indicated single germ throughout that disk.

Here $F=F_\theta$, $F(0)=0$, and $\Omega_{F,0}=F B\,d\log X$. It has at most simple poles at the positive even nodes and their residues are $r(a)=F(a)B(a)$. Its residue at the origin is zero and its singularity there is removable. Its primitive $I$, based at zero, is the actual primitive in R27 on the first disk. If $A$ encircles the first $M$ true odd nodes and lies inside the convergence disk of this primitive before the first positive even shell, then
$$
             \operatorname{Res}_A I\,d\log B
         =-\operatorname{Res}_A I\,d\log X
         =M I_{*,F}.
 \tag{8}
$$
This follows from the actual simple zeros of $B$, the absence of any nonzero zero of $T$ inside, and $I(0)=0$. Thus the original coefficient $[m^2]A^{\rm geom}_{d,p}(\vartheta^m)$ equals $C\sqrt\ell\, c_\theta^2(\operatorname{Res}_A I\,d\log B)^2/(M^2F_b(0)^2)$ by R33. This calculation uses the primitive of the signed theta section itself.

There is a logarithmic continuation with an elementary construction. Fix a branch of $\log$ on $\mathbf C_p^\times$ throughout. On any closed disk strictly inside the unit disk, subtract from $\Omega_{F,0}$ the finite sum $\sum_a r(a)d\log(1-t/a)$ over the even poles there. Take a slightly larger disk containing the same poles, to ensure that the analytic remainder can be integrated termwise on the original closed disk. Then
$$
            I(t)=H(t)+\sum_a r(a)\log(1-t/a),\qquad H(0)=0.
 \tag{9}
$$
These values agree on nested disks away from the poles, since for an additional exterior $a$ the function $\log(1-t/a)$ is its usual power series on the smaller disk. This defines one primitive on their union with the actual finite poles removed. In particular $I(t_w)$ is defined at every odd node.

For a varying source $s$, every neighbor uses the same transported target germ. At source points where the target values are regular, the derivative of their trace is
$$
 d\sum_C I(t_C(s))=-\sum_C F(t_C(s))B(t_C(s))\,d\log X_s
       =\frac{L_p T_s}{p}\sum_C\lambda_C(s)F(t_C(s))\,d\log X_s=0.
$$
The equality initially holds away from all relevant zeros and poles by the one-step identities. To prove that this yields the same constant on **all** the disks, choose any source closed disk and enlarge it slightly within the open disk. The degree-$p$-line scheme is finite étale over this characteristic-zero chart, and every target reduces to the chosen supersingular Frobenius target. Its preimage of the enlarged closed disk is affinoid and maps into the union of strictly smaller closed target disks. Quasicompactness puts all these target parameters in a single such disk. One may use a slightly larger target disk for (9). The trace of $H$ is analytic on the source, and the sum of the logs belonging to a fixed $a$ is the log of the analytic norm $\prod_C(1-t_C(s)/a)$. No such norm is identically zero, since the target projection is nonconstant on each component (it too is étale in characteristic zero). On the source disk each norm factors as a constant times its finite linear zero factors over $\mathbf C_p$, times a unit with an analytic logarithm after scalar normalization. This follows by Weierstrass factorization; an invertible element of a one-variable Tate algebra over $\mathbf C_p$ is constant times $1+$ a term of norm less than one. The trace is therefore an analytic function plus a finite linear combination of $\log(s-z)$. The sum of the coefficients at each $z$ is the residue of its derivative there and hence is zero. The trace extends as an analytic function with zero derivative on the disk. Its value at the source center is $M I_{*,F}$ by R27, proving globally
$$
                 \sum_C I(t_C(s))=M I_{*,F}
 \tag{10}
$$
whenever all target values are regular. The proof keeps the chosen logarithm branch in both norm and trace at every level. At an even vertex all its neighbors are odd, and the backward neighbor agrees with the previously normalized target since the two-step scalar $-p$ preserves the theta germ as above. Thus their full, unweighted sum of primitives is $M I_{*,F}$. In particular
$$
              \sum_{|w|=2j+1} I(t_w)=e_{2j+1} I_{*,F}
                       \qquad (j\ge0).
 \tag{11}
$$
For the induction, summing (10) over a positive even shell counts every forward odd neighbor once and each previous odd vertex $p$ times. The initial equality at depth one gives (11).

Choose now an outward annulus $D_H$ *after* shell $2H+1$ and *before* shell $2H+2$. The coefficient of $\log t$ in (9) on this annulus is $\sum_a r(a)=0$ by (1), because $\kappa_0(F_\theta)=0$. Thus $I$ is analytic on the annulus after rewriting each logarithm in (9) as $\log(-t/a)+\log(1-a/t)$. The finite-depth identity is
$$
 \boxed{\quad
 \operatorname{Res}_{D_H} I\,d\log B
     = M\sum_{j=0}^H p^{2j} I_{*,F}
          -\sum_{\substack{|v|=2,\ldots,2H\\ |v|\ {\rm even}}}
                                r(t_v)\log\lambda_v .
       \quad}
 \tag{12}
$$
Here each $\lambda_v$ denotes the actual multiplier along the degree-$p^{|v|}$ cyclic isogeny from its square center, in the primitive frame. To see the formula, factor $B$ on the corresponding disk into its finite simple odd zeros and a unit with analytic logarithm after normalization. Use the annular double index $\langle f,g\rangle$, whose value when $f$ is analytic is $\operatorname{Res} f\,dg$ and which is bilinear and alternating for analytic functions plus constants times $\log t$. See [Besser and de Jeu, *The syntomic regulator for $K_4$ of curves*, §7, Definition 7.1](https://msp.org/pjm/2012/260-2/pjm-v260-n2-p03-s.pdf) for the double-index convention. In this application the boundary double index equals the sum of the local double indices directly. To verify, expand (9) and $\log B$ into analytic functions on the disk and the linear factors $\log(t-a)$, $\log(t-b)$. Two disk-analytic functions give zero at the boundary and in the interiors. For an analytic $H$ paired with $\log(t-b)$ both sums give $H(b)$, and the reversed order gives its negative. Finally two distinct factors $\log(t-a),\log(t-b)$ have zero outer index: both are $\log t$ plus a series of strictly negative powers with zero constant term there. Their inner terms sum to $\log(b-a)-\log(a-b)=0$. All odd/even pairs here are distinct. This proves the sum. Each odd node contributes $I(t_w)$ and each positive even node contributes $-r(t_v)\log B(t_v)$. R31 gives $\lambda_v=(-p)^h B(t_v)$ at depth $2h$. Since the total $r$ on every single even shell is zero, the scalar $h\log(-p)$ disappears. Formula (11) now proves (12).

The correction in (12) also has a Hodge–Tate expression with the *same* individual isogenies. For $x\in T_p E$ nonzero, let $H_0(x)$ denote its polarized Hodge–Tate differential in the primitive frame, and $H_v(q_v x)$ the corresponding scalar on the quotient for the image under $T_p q_v$. The nonzero value $H_0(x)$ follows for this inert canonical CM source from the quadratic nonrational Hodge–Tate slope; the target is then nonzero by functoriality. For an elliptic curve the Weil-polarized map sends a compatible torsion vector to an invariant Hodge–Tate differential, and for an isogeny $q$ of degree $N$ satisfies $q^*\operatorname{HT}_{E'}(T_pq\,x)=N\operatorname{HT}_E(x)$. Indeed the dual-polarized naturality gives the composite $q^\vee q=[N]$. Thus
$$
          \lambda_v H_v(q_v x)=p^{2h}H_0(x) .
$$
It follows shell by shell, using again $\sum r=0$, that the last term of (12), including its minus sign, equals $+\sum_v r(t_v)\log H_v(q_v x)$. The arbitrary scalar used to remove the common Tate twist from the two Hodge–Tate frames cancels on each shell. Thus (12) is independent of the particular nonzero $x$. The numbers $r(t_v),\lambda_v$ are algebraic at each finite node under the fixed embeddings, because the marked CM source, its torsion quotient, the primitive-frame rescaling, and $F_\theta$ are algebraic there.

## The complex cusp paths and the scope of the comparison

In the period-one complex frame put $Z=(\tau-i)/(\tau+i)$ and $h_m(\tau)=(\tau+i)^m/(\tau-i)^{m+1}$. The two paths $P_+,P_-$ go from the rational cusp $0$ to the rational cusp $\infty$ along the imaginary axis, detouring around $i$ on a fixed small right or left semicircle. Their difference is positively oriented around $i$. With the notation of R23, the exact equality is
$$
 A_m(F)=\frac1{2\pi i}\left(\int_{P_+}F(\tau)h_m(\tau)\,d\tau
                      -\int_{P_-}F(\tau)h_m(\tau)\,d\tau\right)
$$
because $h_m\,d\tau=Z^{-m-1}dZ/(1-Z)$. In the noncuspidal reference the two integrals are taken with identical endpoint cutoffs before subtraction. The paths coincide near both cusps, so the difference is independent of the cutoffs. R23 gives $\kappa_m(F_\theta)/\kappa_m(F_b)=A_m(F_\theta)/A_m(F_b)$ in the same primitive markings. For $\alpha=a+ib\ne0$ the rational matrix $g=\left(\begin{smallmatrix}a&-b\\ b&a\end{smallmatrix}\right)$ transports both paths and both rational endpoints while fixing the puncture $i$. The actual pullback integrand is
$$
 F(g\tau)h_m(g\tau)d(g\tau)
  =\alpha(\alpha/\bar\alpha)^m
               \frac{F(g\tau)}{b\tau+a}\,h_m(\tau)d\tau .
$$
In particular the determinant from changing the variable supplies precisely the native Gaussian character, including its weight-one factor. The two paths define the same endpoint divisor, so an unpunctured modular symbol depending only on that divisor forgets their difference.

Equation (7) also distinguishes (6) on every open ball from the bounded spherical cusp distributions in the ordinary Hodge–Tate construction, even after multiplying a fixed bounded symbol test by a bounded analytic function. Equations (8) and (12) perform a concrete primitive and logarithmic pairing, and identify the required scalar on the actual $p$-power quotient frames. An identification with the chosen bounded cusp-symbol functional would need to send its secondary cohomology class to this primitive pairing, with the same signed residues, markings and logarithmic terms. These computations do not supply that comparison or prove that $I_{*,F_\theta}$ is nonzero at infinitely many primes.

