# R15. A one-sided Hilbert diagonal realizing the original 219 product on the conductor-32 Hecke line

**Status. Proved intermediate result.**

For each eligible auxiliary $Q$ and odd study $p\mid Q-1$, there is an explicitly specified mod-$p$ weight-two cusp form $G_Q$ of level dividing $NQ$ for a fixed power $N$ of two, with trivial rational diamond character, satisfying
$$
            2(1+U_Q)G_Q=\operatorname{ind}_Q(\mathcal B_Q)f_{E_1}.
$$
Here $\mathcal B_Q$ is the exact signed, unsquared four-colour product of R3, including its exceptional rows; $f_{E_1}$ is the normalized conductor-32 form of $y^2=x^3-x$. The equality includes every Fourier coefficient. Its scalar still requires a nonvanishing proof for infinitely many study primes. Write $K=\mathbf Q(i)$, $F=\mathbf Q(\sqrt{219})$, $L=FK$, and $\chi=\chi_8\circ N_{F/\mathbf Q}$. Use R3 and R11 with $Q=1\bmod8$, $(3/Q)=1$, $(219/Q)=-1$. Choose one Gaussian place $\pi$ above $Q$. For an odd study prime $p\mid Q-1$ let $\nu:\mathbf F_Q^\times\to\mu_p$ be an order-$p$ character with $\nu(x)=1+\varpi \operatorname{ind}_Q(x)\bmod\varpi^2$. Write $\varpi=\zeta_p-1$. For a Gaussian ideal prime to $\pi$ set $\theta((\alpha))=\nu(\alpha\bmod\pi)$. This is independent of its generator, since $\nu$ kills the Gaussian units. It is ramified only at $\pi$, including at most degree-one tame conductor there. The other prime $\bar\pi$ is unramified for $\theta$. Retain the fixed Hecke character $\epsilon$ of R11. The elliptic Fourier coefficient systems below are depleted at even indices.

## A local ideal identity

Let $\mathfrak d=(2\sqrt{219})$ be the different of $F$ and $\mathfrak q_2$ the prime over 2. For any odd $n$ and odd signed $b$ with $b^2<219n^2$ put
$$
 v_{n,b}=(n+b/\sqrt{219})/2,\qquad I_{n,b}=(b+n\sqrt{219})/\mathfrak q_2,\qquad
 m_{n,b}=N(I_{n,b})=(219n^2-b^2)/2.
$$
The integral ideal $I_{n,b}$ is odd: the numerator has norm $2\bmod4$. The totally positive elements in the Fourier lattice $\mathfrak c=\mathfrak q_2/\mathfrak d$ of trace $n$ are exactly these $v_{n,b}$, and $I_{n,b}=(v_{n,b})/\mathfrak c$.

For a Gaussian Hecke character $\psi$ write $g(\psi)$ for the coefficient system over $F$ with
$$
 g(\psi)(I)=\sum_{N_{L/F}\mathfrak B=I}\psi(N_{L/K}\mathfrak B),
$$
using zero on ideals divisible by the conductor. These normalized ideal coefficients are those of the primitive Hilbert theta system. Indeed quadratic automorphic induction of $\psi\circ N_{L/K}$ has the Hecke $L$-series of this character of $L$ (Jacquet–Langlands, §12, Proposition 12.1 and its proof). Its finite-order archimedean character is trivial at both complex places, so the real Weil parameters are $\mathbf1\oplus\operatorname{sgn}$ at both real places. In their weight-one holomorphic limits of discrete series choose the lowest-weight vector at each place. Equivalently the positive definite binary norm theta kernel at each real place uses its Gaussian with no harmonic polynomial, of holomorphic weight $2/2=1$. When the character factors through $N_{L/F}$ the two norm characters instead give the corresponding parallel-weight-one Eisenstein series; its positive ideal coefficients are the same ideal convolution (Dasgupta–Darmon–Pollack, §2.2). Nontrivial one-sided twists used for the derivative are cuspidal since their conductors on the two split $L/F$ factors at $Q$ differ.

For the classical component use Dasgupta–Darmon–Pollack, §2.1, (45)–(47), with their representative $t_\lambda=\mathfrak c$. Their actual Fourier coefficient on a component of parallel weight one is its normalized ideal coefficient times $N(\mathfrak c)^{1/2}$. Define $\Delta$ by scaling this component by $N(\mathfrak c)^{-1/2}=\sqrt{438}$ and substituting $(z,z)$. Thus the coefficient at each $v\gg0$ is exactly the ideal coefficient at $(v)\mathfrak c^{-1}$; twisting before restriction uses the same scalar. Each exponential becomes $q^{\operatorname{Tr}(v)}$, and the weight is $1+1=2$ by the transformation law on rational matrices. At each positive odd $n$ the diagonal coefficient is consequently $\sum_b g(\psi)(I_{n,b})$. This gives the trace-of-index restriction of Darmon–Pozzi–Vonk, Lemma 1.1 and §1.2, on the specific component and normalization needed here. Each rational cusp is also a Hilbert cusp, so the diagonal of a Hilbert cusp form vanishes at every elliptic cusp. [Jacquet–Langlands](https://publications.ias.edu/node/60) · [Dasgupta–Darmon–Pollack](https://doi.org/10.4007/annals.2011.174.1.12) · [Darmon–Pozzi–Vonk](https://pure.mpg.de/pubman/item/item_3262046_8/component/file_3400701/Darmon-Pozzi-Vonk_Diagonal%2Brestrictions%2Bof%2Bp-adic%2BEisenstein%2Bfamilies_Preprint.pdf)

Let $g_A=\chi g(1)$ and $g_D=g(\epsilon)$. Away from 2 these are quadratic base changes of classical systems with coefficients $A'(m)=\chi_8(m)A(m)$, $D(m)$ from R11 and central characters $\chi_{-4},\chi_{-8}$ respectively. Explicitly, for either classical coefficient $a$, with central character $\omega$, its base change satisfies for odd $n,b$
$$
        a_F(I_{n,b})=\sum_{c\mid(n,b)}(\chi_F\omega)(c)\,
                            a(m_{n/c,b/c}),\qquad \chi_F=(876/\cdot). \tag{1}
$$
At an odd unramified split prime with $r=\min(v_l(n),v_l(b))$, the two exponents of $I_{n,b}$ have the form $r,r+s$. The elementary identity for the complete symmetric polynomials in the two Satake parameters is $a_r a_{r+s}=\sum_{j=0}^r\omega(l)^j a_{2r+s-2j}$. At an inert prime both $n,b$ are divisible by $l^r$ and no further residual norm remains, giving $a_r(\alpha^2,\beta^2)=\sum_{j=0}^r(-\alpha\beta)^j a_{2r-2j}(\alpha,\beta)$. At a ramified odd prime $3$ or $73$ there is just one degree-one local prime, so $a_F(I)=a(NI)$ locally and $\chi_F(l)=0$. This proves (1). It also proves its tame-twisted analogue away from $Q$, replacing $\omega$ by $\omega\nu$ for a one-sided $\theta$-twist. In particular for $Q\nmid b$, $n=Q$, one has $\gcd(n,b)=1$ and exactly the Gaussian sums of R11 occur with the actual twists.

## Vanishing on every odd sphere

For an odd $t$ put $\mathcal J_t=\{J=Ai+Bj+Ck:A^2+B^2+C^2=219t^2\}$. These coordinates are odd. Define the dyadic mark by transporting the norm-219 element $J/t$ at 2 and let $w(J/t)=4\,1_{c(J/t)=0}-1$. Let $S(t)$ be the sum of these weights on all signed triples in $\mathcal J_t$. Then $S(t)=0$ for every odd $t$, and the same is true of the sum on primitive triples, and after replacing the evaluation at zero by any of the four marked rows. In fact the old norm-219 vector sum vanishes at all eight dyadic evaluation arguments, as in R3 and the vanishing of the old toric period in R31.

Here are the global and local details. Take left Hurwitz ideals of norm $t$, choosing a generator $\beta$ of reduced norm $t$ for each, using class number one. For each $\beta$ the transported sum over norm-219 signed $J$ of the evaluation at $\beta^{-1}J\beta$ is zero by the preceding all-eight assertion. Map these pairs to $J'=\bar\beta J\beta$. For fixed $J'$ its preimage count factors over $l\mid t$, and depends only on the rational integral content $e=\gcd(A',B',C')\mid t$ (219 is squarefree). Indeed the local left ideals correspond to integral overlattices $\Lambda'\supset\Lambda=\mathbf Z_l^2$ of index $l^{v_l(t)}$, namely $\beta^{-1}\Lambda$; a preimage is precisely such an overlattice stable under $J'/t$. The primitive residual matrix $J'/l^{v_l(e)}$ is nonscalar mod $l$ for $l$ odd, hence it has a cyclic vector mod $l$ lifting to an integral cyclic basis. Its integral conjugacy class is fixed by its trace and determinant. This proves the dependence just asserted, also at the ramified odd primes $3,73$. At a prime $l$ with $v_l(e)=0$ the overlattice is unique: $\Lambda+(J'/t)\Lambda$ already has the required index by the elementary divisors of $J'$, and is stable since $(J'/t)^2=-219$. The full preimage number for primitive $J'$ is consequently one. Changing the chosen left generator permutes the entire source set of marks by a Hurwitz unit. Partition the zero sum by $e\mid t$ and induct on $t$; the weight is that of $(J'/e)/(t/e)$ and the primitive term has coefficient one. This proves the assertion, verbatim also for evaluation at each old argument.

For the fixed $B=b>0$ slice of $\mathcal J_t$ write $E_{t,b}=\sum w(J/t)$ over all signed other coordinates. The calculation of R11 gives, for every odd $t$,
$$
 E_{t,b}=4\{\chi_8(m_{t,b})A(m_{t,b})-2\chi_8(t)D(m_{t,b})\}.
$$
Indeed when $\chi_8(b)=\chi_8(t)$ the weight is always $-1$, $m=5\bmod8$, $D(m)=0$. Otherwise $m=1\bmod8$ and the weight on the four unit multiples with primary generator $u+iv$ is $1-2\chi_8(t)\epsilon((u+iv))$. Put
$$
 T_t=\prod_{b>0,\ b^2<219t^2}(219t^2-b^2)^{E_{t,b}},\qquad T_1=T.
$$
The product is over odd $b$; all $T_t$ are positive rationals fixed independently of the auxiliary prime.

Writing $\Delta$ for the chosen diagonal and indicating odd-index depletion by a superscript $(2)$, (1) gives on every odd $n$
$$
                h_1=(\Delta g_A)^{(2)}-2\,\chi_8\otimes\Delta g_D=0,   \tag{2}
$$
since its coefficient is $\frac14\sum_{c\mid n}\chi_{-219}(c)S(n/c)$. The twist written after $\Delta$ is the ordinary output-index twist by $\chi_8(n)$. This is a cancellation of the entire series on this component.

## The one-sided derivative and the complete coefficient

Write $(1+\chi)g=g+\chi g$, not a scalar multiple. Set
$$
 h_\nu=(\Delta\,\chi g(\theta))^{(2)}
                    -\chi_8\otimes\Delta[(1+\chi)g(\epsilon\theta)] .
$$
The term $\chi g(\epsilon)$ equals $g(\epsilon)$, since conjugation of the Gaussian coefficient permutes ideals and multiplies $\epsilon$ by $\chi_8\circ N$. The same holds after composing with $N_{L/K}$. Thus at the trivial character this specializes to (2). At $\mathfrak Q=(Q)$ the field $F$ is inert over $\mathbf Q$ and $L$ splits over $F$. The untwisted Satake parameters for each of the three terms are $(1,1)$: for $\epsilon$, the local contributions are $\epsilon(\pi)^2=\epsilon(\bar\pi)^2=1$, and $\chi_8(Q^2)=1$. The one-sided twist is ramified at precisely one of the two, so in characteristic zero its remaining Euler parameter is $\alpha_\nu=\theta(\bar\pi^2)$ (a Gaussian unit does not affect it). Modulo $\varpi$ the untwisted Euler factor $(1-X)^{-2}$ is changed to $(1-X)^{-1}$. All other odd-prime Euler coefficients reduce to their untwisted values (the dyadic components are removed). Hence on the diagonal $h_\nu\bmod\varpi=(1-V_Q)h_1=0$ on all odd indices. We may form the integral positive coefficient system $G_Q=h_\nu/\varpi\bmod\varpi$. A common fixed dyadic level suffices away from $Q$ and the original characteristic-zero level has just $Q^1$ at $Q$ by the foregoing single-sided principal-series calculation. The rational restriction there has tame central character $\nu^2$, whose reduction is trivial. The integral modular-form argument below gives a single weight-two cusp form for these coefficients.

For $\gcd(b,Q)=1$, differentiate a Gaussian ideal sum by $\theta$. If $S_\psi(m)=\sum_{N\mathfrak a=m}\psi(\mathfrak a)\operatorname{ind}_Q(\alpha\bmod\pi)$ with $(\alpha)=\mathfrak a$, conjugating the ideals shows
$$
       2S_1(m)=A(m)\operatorname{ind}_Q m,\qquad
       (1+\chi_8(m))S_\epsilon(m)=D(m)\operatorname{ind}_Q m.
$$
For the second identity use $\epsilon(\bar{\mathfrak a})=\chi_8(m)\epsilon(\mathfrak a)$; Gaussian units have index zero. For every fixed odd $n$ prime to $Q$, after excluding the zeros of the finitely many integers $m_{n/c,b/c}$ (in fact $Q$ inert in $F$ prevents such zeros for $Q\nmid n$), the twisted local identity (1) and the preceding equations give
$$
             a_n(G_Q)=\frac14\sum_{c\mid n}\chi_{-219}(c)
                        \operatorname{ind}_Q T_{n/c}.                    \tag{3}
$$
Terms involving $\operatorname{ind}_Q c$ cancel by $S(n/c)=0$. The factor $2$ in $219t^2-b^2=2m_{t,b}$ likewise disappears. At $n=1$ this gives $a_1(G_Q)=\operatorname{ind}_Q(T)/4$.

At $n=Q$, terms with $Q\nmid b$ give $\frac12\operatorname{ind}_Q(\mathcal B_Q/T)$ by (1) of R11 and $m_{Q,b}=-b^2/2\bmod Q$. Terms with $b=Qk$ give $\alpha_\nu a_1(h_\nu)$ before division by $\varpi$, since $I_{Q,Qk}=(Q)I_{1,k}$; here $\alpha_\nu=1\bmod\varpi$. Consequently
$$
                   \operatorname{ind}_Q(\mathcal B_Q)
                              =2(a_Q+a_1)(G_Q).                          \tag{4}
$$
In particular the exceptional rows supplying the fixed seed $T$ have been included with their exact coefficient.


**Integral classical realization.** Let $\mathfrak N$ be a common Hilbert level for the inputs. The one-sided conductor and the splitting at $\mathfrak Q=(Q)$ give level exponent one there. Away from $2,Q$ the Gaussian characters and $L/F$ are unramified. At 2 the fixed characters $\epsilon$ and $\chi$ have finite conductor, and $\theta$ is unramified for every $Q,\nu$, so a single dyadic exponent bounds the local levels. On the component used in (45) of Dasgupta–Darmon–Pollack, the transformation group contains the determinant-one matrices with diagonal entries in $O_F$, upper right entry in $(\mathfrak c\mathfrak d)^{-1}=\mathfrak q_2^{-1}$, and lower left entry in $\mathfrak N\mathfrak c\mathfrak d=\mathfrak N\mathfrak q_2$. Only this subgroup is needed here. Thus after rational diagonal restriction the group contains $\Gamma_0(N_0Q)$ with its nebentypus for some fixed dyadic $N_0$. In particular the odd primes $3,73$ dividing the *absolute* different do not occur in this elliptic level. The restricted determinant character at 2 is trivial: the quadratic extension character of $L/F$ is $\chi_{-4}\circ N_F$, and the other finite-order factors on a rational dyadic unit are the Gaussian characters $\epsilon,\theta$ evaluated on its square, with $\epsilon^2=1$ and $\theta$ unramified at 2. The only rational nebentypus is $\nu^2$ at $Q$. The output $\chi_8$-twist and odd-index depletion preserve it and enlarge only the dyadic level by a bounded power. For example both operators are finite combinations of translates $z\mapsto z+u/8$ on Fourier expansions. Fix one resulting dyadic $N$, divisible by 32.

Work on $\Gamma_1(NQ)$ after adjoining prime-to-$p$ roots of unity needed to define the cusp at infinity. This has good reduction since $p\nmid NQ$ and is geometrically connected. By (2) and the $Q$-Euler factor computation the entire expansion of the characteristic-zero cusp form $h_\nu/\varpi$ at this cusp is integral, with constant term zero. Deligne–Rapoport, Théorème VII.3.9, gives integrality on the connected curve; equivalently use Katz, §1.6, Theorem 1.6.1 and Corollary 1.6.2 on the connected full-level component, or the $\Gamma_1$ version in Diamond–Im, Theorem 12.3.4. Directly, multiplying by a minimal power of $\varpi$ to extend the section on the smooth proper model would, if that power were positive, yield a reduction zero at the cusp to all orders and hence zero on the geometrically integral special fibre. This contradicts its minimality. Every characteristic-zero cusp value is zero, so its extended section vanishes along the cusps as well. The reduction is the claimed cuspidal $G_Q$, with its diamonds trivial since $\nu^2\equiv1$. The $q$-expansion principle consequently identifies the entire forms once all their coefficients have been compared. [Katz, §1.6](https://doi.org/10.1007/978-3-540-37802-0_3) · [Diamond–Im, §§9.3, 12.3](https://wstein.org/edu/Fall2003/252/references/diamond-im/Diamond-Im-Modular_forms_and_modular_curves.pdf)

## Genuine unramified Hecke propagation

For $t$ odd prime to $Q$, define $b_{t,Q}$ by the index of the product in R3, formed with $\mathcal J_t/\{\pm1\}$, the transported evaluation $w(\beta^{-1}(J/t)\beta)$, and the same $F_J(x_\beta)$ in the fixed matrix convention. Its projective scaling is harmless by the all-argument weight sums above; orientations and sign factors have zero index at odd $p$. Inertness of $-219$ and $Q\nmid t$ ensure that no factors vanish. Put $b_{1,Q}=\operatorname{ind}_Q(\mathcal B_Q)$. For each odd prime $l\ne Q$,
$$
 a_l(E_1)b_{t,Q}
 =b_{lt,Q}
        +{\bf1}_{l\nmid t}\chi_{-219}(l)b_{t,Q}
        +{\bf1}_{l\mid t}l\,b_{t/l,Q}.                                  \tag{5}
$$
Indeed take all $24(l+1)$ Hurwitz elements $\alpha$ of norm $l$. Together with the actual normalized $\beta$ of norm $Q$, they biject with $(\beta',\alpha')$ in reverse order by $\alpha\beta=\beta'\alpha'$. Find $\beta'$ from the left kernel at $Q$ and recover $\alpha'=\beta'^{-1}\alpha\beta$ integrally (Smith bases, or the image-line criterion); conversely find $\beta$ from the right kernel and recover $\alpha$. Allowing all $\alpha$ avoids a normalization issue at $l=3\bmod4$. One has $x_\beta\bar\alpha\sim x_{\beta'}$ and exactly $F_{\bar\alpha J\alpha}(X)=F_J(X\bar\alpha)$, by multiplying the two determinant rows using $\alpha\bar\alpha=l$. Any projective scale cancels upon summation over the old marks. The transported weight becomes that of $\alpha'^{-1}\beta'^{-1}(J/t)\beta'\alpha'$. Averaging over the norm-$l$ $\alpha'$ and dividing by 24 is the actual spherical old Brandt operator at the identity evaluation; on the old six-dimensional representation and this fixed global old form it gives $a_l(E_1)$ times the same evaluation (R3's old Hecke identity, valid at every odd unramified $l$). Thus it gives the left side of (5). Conversely for an output $J'$ primitive at $l$ its multiplicity divided by 24 is 1 by the overlattice argument. For $J'=lJ_0$ the multiplicity is the number of lines stable under $J_0\bmod l$. It is $1+\chi_{-219}(l)$ when $l\nmid t$, including a nonzero nilpotent at $l=3,73$ if applicable. When $l\mid t$ it is 1 for a nonzero nilpotent and $l+1$ if $J_0=0\bmod l$. These give exactly the right side of (5).

The usual Euler recursion for the weight-two newform now yields, for odd $n$ prime to $Q$,
$$
              \sum_{c\mid n}\chi_{-219}(c)b_{n/c,Q}
                       =a_n(E_1)\operatorname{ind}_Q\mathcal B_Q .       \tag{6}
$$
This is a statement about the full original weighted sums. It does not supply their scalar when $t=1$.

In extending (4) to $a_{nQ}$ one must include imprimitive-at-$Q$ marks at norm $219(nQ)^2$ and the residual seed from the two Gaussian exceptional directions. For $Q\nmid n$ and $Q$ inert in $F$ the same Gaussian calculation applies to every $t=n/c$; the total signed angular reduction on the $Q$-primitive part is $b_{t,Q}-\operatorname{ind}_Q T_t$. More explicitly the imprimitive row $b=Qk$ contributes the untwisted one-sided factor $\alpha_\nu a_n(h_\nu)$ as above; the $Q$-primitive sphere is obtained from the normalized $Q$-isogenies, with no split eigenline for $J/t$. The two exceptional $j$-axis isogenies have label zero and contribute seed $T_t$ as at $t=1$. The resulting odd good coefficients satisfy
$$
        2(a_{nQ}+a_n)(G_Q)=\sum_{c\mid n}\chi_{-219}(c)b_{n/c,Q}
             =a_n(E_1)\operatorname{ind}_Q\mathcal B_Q.                 \tag{7}
$$
The following calculation handles the coefficients at higher powers of the auxiliary prime; $G_Q$ still depends on the true tame prime and character.

## All bad coefficients at $Q$

The good-coefficient relation actually extends to the whole modular form, without a Fricke sign calculation. Fix $t$ odd prime to $Q$, one orientation per pair $\{J,-J\}\subset\mathcal J_t$, and define $P_r(t)$ to be the index of the product of positive coordinates $b=B'$ with $Q\nmid b$ on the scaled sphere $\mathcal J_{tQ^r}$, including the transported dyadic weights. For $r\ge1$ the corresponding triples are primitive at $Q$. The index-$Q^r$ overlattice proof used above gives a bijection from all pairs consisting of a $Q$-primitive normalized norm-$Q^r$ element and a mark in $\mathcal J_t$. The overlattice has cyclic quotient and therefore its intermediate lattices give a unique chain of successive norm-$Q$ isogenies, equivalently a product $\beta_1\cdots\beta_r$ of the norm-$Q$ normalized elements with $\beta_{i+1}\ne\bar\beta_i$. To see this condition, reducing matrices modulo $Q$, the pair product vanishes precisely when the second image equals the first kernel. The normalized generator for that next line is exactly the adjugate generator. An allowed product stays rank one since its left column and right row come from the first and last factors. Products preserve the quaternion normalization since $Q=1\bmod8$. Conversely for a primitive element the initial normalized factor is recovered by its image line and the chain by iteration. Dyadic translation labels add. The left row of the product is that of $\beta_1$ and its right kernel is that of $\beta_r$. The coordinate $B'$ vanishes modulo $Q$ exactly if $\beta_r$ is one of the two exceptional $j$-axis generators. For all other chains the factorization of R11 gives $B'$ as a nonzero chain-specific scalar times $F_J(x_{\beta_1})$, and the scalar cancels across all marks of $\mathcal J_t$ by the all-argument vanishing. Signs have zero index.

Expand the signed mark as the sum of the three nontrivial characters of the dyadic four-group. For a fixed such character put $s_\beta=\lambda(h(\beta))\in\{\pm1\}$, and write $e_\beta$ for the indicator of the two exceptional generators. We have $\sum_\beta s_\beta=a_Q(E_1)=a$, $s_{\bar\beta}=s_\beta$, and $s_\beta=1$ on the exceptional rows. For each possible first generator let $v_r(\beta)$ be the sum of products of the $s$'s over allowed chains of total length $r$ with that initial generator and nonexceptional last generator. Then $v_1=s(1-e)$, and, writing $\sigma_r=\sum_\beta v_r(\beta)$,
$$
 v_{r+1}(\beta)=s_\beta(\sigma_r-v_r(\beta)),\qquad
 v_{r+2}(\beta)=s_\beta\sigma_{r+1}-\sigma_r+v_r(\beta).
$$
In particular $\sigma_1=a-2,\ \sigma_2=a(a-2)-(Q-1)$ and $\sigma_{r+2}=a\sigma_{r+1}-Q\sigma_r$. Write $v_r=d_r s+\text{constant}+(-1)^r e$; the indicated coefficients do not depend on the chosen nontrivial character. With $D(X)=\sum_{r\ge1}d_rX^{r-1}$, the recurrence gives
$$
 D(X)=\frac{1-X}{(1+X)(1-aX+QX^2)} .
$$
Indeed $d_1=1,d_2=a-2$, and $(1-X^2)D=1+X\sum_{r\ge1}\sigma_r X^{r-1}$.

When multiplying against the angular indices $F_J(x_{\beta_1})$, the $s$-part gives the genuine $b_{t,Q}$. The constant part is zero: the product of each nonsplit quadratic $F_J$ on the entire projective line, using $(x,1),(1,0)$, is minus its discriminant, independent of the mark for this fixed $t$; the character weights on the marks sum to zero. The $e$-part gives $\operatorname{ind}_Q T_t$ by the two exceptional rows. This proves
$$
                  P_r(t)=d_r b_{t,Q}+(-1)^r\operatorname{ind}_Q T_t .
$$

Now for $(n,2Q)=1$ and $r\ge1$, let $A_r=a_{nQ^r}(G_Q)$. The portion of the Hilbert diagonal with $Q\mid b$ is precisely $\alpha_\nu a_{nQ^{r-1}}(h_\nu)$ before reduction: multiplication by $(Q)$ multiplies every one-sided local coefficient by the sole unramified Euler parameter $\alpha_\nu$, also when $I$ is already divisible by $Q$. Terms with $Q\nmid b$ give the primitive contribution just calculated. In carrying out the local identity (1) at divisors $c\mid n$, derivatives of the factors $\nu(c)$ vanish against the zero constant sum on that primitive sphere excluding the exceptional lines; each of its generator chains has zero total mark weight before any individual angular readout. Therefore
$$
 A_r=A_{r-1}+\tfrac12\sum_{c\mid n}\chi_{-219}(c)P_r(n/c),\qquad
 A_0=\tfrac14\sum_{c\mid n}\chi_{-219}(c)\operatorname{ind}_Q T_{n/c}.
$$
Twice $A_r+A_{r+1}$ has zero coefficient of each $\operatorname{ind}_Q T_{n/c}$, since $1+2\sum_{j=1}^r(-1)^j+(-1)^{r+1}=0$. Its multiplier on $b_{n/c,Q}$ is $2\sum_{j=1}^r d_j+d_{r+1}$; the generating function over $r\ge0$ of these multipliers is $(1+X)D(X)/(1-X)=1/(1-aX+QX^2)$. They are thus the genuine $a_{Q^r}(E_1)$. Combining with (6) and prime-to-$Q$ multiplicativity proves the entire $q$-expansion identity
$$
                  2(U_Q+1)G_Q=\operatorname{ind}_Q(\mathcal B_Q)\,f_{E_1}.
$$
At even indices both sides are zero by the construction and the conductor-32 CM newform. This actual fixed-line identity leaves its scalar undetermined. For instance a nonzero $G_Q$ with $U_Q=-1$ contributes nothing. A fixed prime not dividing the level with $a_l(G_Q)\ne0$ does not force the displayed scalar to be nonzero.
