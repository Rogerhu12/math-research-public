# R2917 — The exact denominator of a bounded horizontal CM principal part in a cyclic integral Hecke quotient

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-13-the-exact-denominator-of-a-bounded-horizontal-cm-principal-part-in-a-cyclic-integral-hecke-quotient.md)。以下保留全部证明正文。

# The exact denominator of a bounded horizontal CM principal part in a cyclic integral Hecke quotient

Let $g=\theta(\Omega)$, $M$, $K$, $A,B,C$ be as in [the scalar first-power construction](../notes/2026-12-13-one-nonliftable-weight-one-class-at-first-power-level-gives-the-original-horizontal-derivative-with-exact-precision.md). Fix an old coefficient number field $H$ containing the old test data, all old curves, isogenies, markings and differentials, and the values of $\Omega$. Enlarge $H$ once if necessary. Use sufficiently large good split $q$ with $\Omega(\mathfrak q)=1$. Write
$$
       N=(q-1)_{\rm reg}
$$
for the factor of $q-1$ retaining **full powers** outside fixed old exclusions and removing every prime dividing one of the three point counts of $A,B,C$ at $q$. Take $N>1$. Let $B_0$ be the semilocal ring of integers of $H$ at all primes above divisors of $N$. We give a single obstruction before choosing a study prime, with no angular coordinate in its definition.

Use the compact modular curve $X$ for $\Gamma_1(M)\cap\Gamma_0(q)$ over $B_0$. Let $\mathcal H$ be $H^1(X,\omega)$ in the old character component Serre dual to the cusp character $\chi_K$ (also $\chi_K$). Here $\omega$ is the weight-one sheaf. Use the transpose operators on this group, denoted by a superscript $t$, i.e. adjoints to the operators on weight-one cusp sections. Let $I\mathcal H$ be the sum of the images of the following operators:
$$
 \begin{split}
    U_3^t,\qquad U_q^t-1,\qquad
    T_r^t\ (r\text{ inert in }K),\qquad
    (T_r^t-a_r(g))(T_s^t-a_s(g)).
 \end{split}                                                             \tag{1}
$$
In (1) the good primes range over all $r,s\nmid 3qN$ (including equal pairs). Let $P_1$ be the projected principal part giving the first coefficient at infinity. Then
$$
        \mathcal C_q=\mathcal H/(I\mathcal H+B_0 P_1)
                         \simeq B_0/N B_0 .                               \tag{2}
$$
Let $P_{\rm CM}$ be the projected simple principal parts of the original single horizontal old test at $\mathfrak q$, using the original coefficients. Their number is bounded **independently of $q$**. In this module put
$$
                  d_q=\operatorname{ord}_{\mathcal C_q}(P_{\rm CM})
$$
for the additive order, with order one for zero. It has the following exact formula, where $b=v_p(q-1)$ at $p\mid N$:
$$
                  v_p(d_q)=b-\nu_b([X_q]T_{\{q\}}).                      \tag{3}
$$
On the right the logarithm for the original downward bounded table can have either convention, of full order $p^b$. The valuation is taken at a marked study place (or the minimum over the places for the integer order). Equivalently $d_q$ is the least positive integer $d$ for which $dP_{\rm CM}$ can be realized over $B_0$ by an integral meromorphic weight-one section modulo (1) and the one cusp part, in the precise sense below.

## The integral quotient

The old marking is fine and its finite character projector is integral after fixed exclusions. The new marking is a subgroup, with no choice of generator. Kodaira–Spencer identifies the Serre dual sheaf of $\omega$ with $\omega(-\mathrm{cusps})$. For a place over $p\mid N$ pass to its completion $O$. The modular curve is proper smooth there. For every $m\ge1$ the reduction of $\mathcal H$ modulo $p^m$ after this base change pairs perfectly over $O/p^m$ with the actual weight-one cusp sections modulo $p^m$ in the indicated character. Indeed $H^1$ commutes with this reduction since $H^2=0$; relative Serre duality on the reduced curve gives the pairing since the Artin ring $O/p^m$ is self-injective. This uses the entire torsion of $\mathcal H$. In particular it would be insufficient to dualize just the characteristic-zero weight-one forms. All correspondences in (1) are integral here since their degrees of isogeny are units at every retained prime, and transposition is compatible with reduction.

The annihilator of (1) consists exactly of
$$
                (O/p^m)g_0\ \oplus\ (O/p^a)p^{m-a}D_a,\qquad
           g_0=g-V_qg,\quad a=\min(m,b).                                 \tag{4}
$$
To justify using [the cyclic torsion calculation](../notes/2026-12-13-killing-the-inert-hecke-operators-leaves-exactly-one-cyclic-torsion-summand-of-order-the-full-p-part-of-q-minus-one.md), first observe that its displayed forms satisfy (1), since each good Hecke difference maps the second form into the old line and kills the old line. Conversely the square conditions put all residual systems at the one Artin trace system away from the finite set $3qN$. They determine the same residual representation by density and absolute irreducibility. More explicitly the trace construction in that proof, restricted to this simultaneous kernel, uses only good traces outside any prescribed finite enlargement of $3qp$. The closure of the algebra generated by those traces contains the traces of every global element, by Chebotarev in the higher-weight ordinary integral algebra. Therefore the omitted good operators away from $3qp$ also act by the traces of the same representation. In particular every omitted inert trace is zero because the full nonidentity coset of $G_K$ has zero trace by density. This gives the required localization and all the inert conditions of that calculation. The quotient on imposing (1) is dual to (4).

The first coefficient functional takes value one on $g_0$ and zero on $D_a$. Killing its class therefore leaves dual exactly the second cyclic summand in (4). It follows that the finite-type module in (2) after completion at each place is $O/p^b$, since this identifies its reductions for all $m$. The semilocal ring $B_0$ is a principal ideal domain, proving (2). The isomorphism needs no canonical generator.

## What the denominator means

At a noncuspidal CM section a functional on the fiber of $\omega(-\mathrm{cusps})$ specifies canonically a simple principal part of $\omega$ by residue duality: multiply by a local dual test section, use Kodaira–Spencer and take the residue. Its connecting class pairs by this functional. At infinity the dual section vanishes to order at least one, and Kodaira–Spencer gives the logarithmic parameter differential. Thus the appropriate normalization of $Q^{-1}$ in the weight-one frame gives $P_1$ by the same procedure. These constructions can also be made over a fixed fine old cover with the old character projector. All the CM sections are defined over the fixed field because the horizontal subgroup is stable under the old CM action and Galois, and all old isogenies are fixed. They extend over the retained primes by good reduction. The fixed differentials and coefficients are integral there with the differential frames nonvanishing. Sum the resulting classes with their given weights, allowing repetitions. There is no conductor-dependent sum over generators.

In particular membership $dP_{\rm CM}\in I\mathcal H+B_0P_1$ has this principal-part description. Permit subtracting a multiple of the one cusp part and finite sums of transposes (1) applied to auxiliary integral principal parts. The remainder must be the principal part of a meromorphic weight-one section integral away from the allowed horizontal divisors and with the prescribed polar data over $B_0$. The transposes can be taken on connecting classes, or realized by the dual pullbacks and traces. To check the equivalence, every auxiliary class has a representative by principal parts: twist by a sufficiently high multiple of the cusp divisor so that $H^1$ of the twist vanishes by relative ampleness, and take the exact sequence. Choose a common sufficiently large effective divisor for the finitely many parts involved. Zero connecting class is exactly the existence of the stated section by the same exact sequence. The bounded support assertion refers to the input $P_{\rm CM}$, with no bound claimed on auxiliary principal parts.

## Evaluation and the whole primary

At $m=b$ a generator of the dual in (2) is $D_b$ itself. The residue pairing with $P_{\rm CM}$ is exactly $Z_q(D_b)$, with no extra local degree. Its ideal equals that of the original first coefficient by the scalar first-power identity. This proves (3) place by place, since the additive order of an element of truncated valuation $j$ in $O/p^b$ is $p^{b-j}$. At the two split coefficient places one may equivalently use their common intrinsic valuation from the usual Selmer ideal (or conjugate the downward table using its reversal). The order as an integer uses the maximum of the local orders.

For every sufficiently large $p$, the entire usual $\Sha(A/\mathbf Q)[p^\infty]$ is finite exactly when $p$ divides at least one $d_q$. Indeed for finite half-length $v$ use a scalar regular conductor attaining it at a prescribed depth $a>v$. The valuation is then still $v$ at the full depth $b\ge a$ by compatibility. Conversely the infinite case gives zero at every depth. Thus the original infinitude amounts to infinitely many prime divisors in these principal-part denominators. The ambient cyclic module having large order does not establish that the specific bounded principal part has large order.
