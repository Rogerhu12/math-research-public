# R4464 — A weight-three Eisenstein derivative on the actual Fermat Rankin product and its arithmetic Fourier coefficients at discriminant minus three

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-a-weight-three-eisenstein-derivative-on-the-actual-fermat-rankin-product-and-its-arithmetic-fourier-coefficients-at-discriminant-minus-three.md)。以下保留全部证明正文。

# A weight-three Eisenstein derivative on the actual Fermat Rankin product and its arithmetic Fourier coefficients at discriminant minus three

Let $p$ be a sufficiently large inert prime of $K=\mathbf Q(\sqrt{-3})$, let $\epsilon=\epsilon_K$, and take $q=19$ or $37$. In the notation of [the weight-three newspace comparison](../notes/2026-12-14-the-original-supersingular-artin-coefficient-on-a-four-dimensional-weight-three-newspace-with-a-primitive-reference-at-both-steinberg-roots.md), $f=f_\eta$ is the weight-two CM form, $W=\theta_K(1)$ is the weight-one Eisenstein form normalized by its first positive coefficient, and $\sigma$ is the fixed cuspidal Artin representation. Write $V=V_p$ with $Vh(Q)=h(Q^p)$, and $U$ for Fourier extraction at the indices $pn$. We use the conventional $p$-adic logarithm with $\log_p p=0$. The symbol $e_G$ means the characteristic-zero joint projection to an actual eigensystem $G$ of weight three, minimal tame level $3q^2$, trivial nebentypus at $p$, and residual representation $\omega_{\rm cyc}\sigma$. The tame nebentypus is $\epsilon$. Write $\alpha=a_p(G)$, so $\alpha^2=-p$.

There are two formulas here. The eigenspace formula applies to all the specified old translates and trace adjoints of the original Rankin product. The arithmetic Fourier formula below is first given at the unshifted cusp, and then with explicit upper triangular old operations. A new choice of an old test has to be identified with the desired source before using its arithmetic Fourier expression for that source.

### An actual derivative of a family with zero specialization

Let $A_t$ and $B_t$ be the two ordinary Eisenstein families through the $+1$ and $-1$ stabilizations of $W$ in the weight component of $t=1$. Our convention for the positive coefficients is
$$
 \begin{split}
 a_n(A_t)&=\sum_{\substack{d\mid n\\p\nmid d}}\epsilon(d)
                        \langle d\rangle^{\,t-1},\\
 a_n(B_t)&=\sum_{\substack{d\mid n\\p\nmid d}}\epsilon(n/d)
                        \langle d\rangle^{\,t-1}.
 \end{split}                                                          \tag{1}
$$
Here $\langle d\rangle=d/\omega_p(d)$ for $p\nmid d$. At classical weights congruent to one modulo $p-1$ these are the usual ordinary stabilizations of the two holomorphic Eisenstein series for the characters $1,\epsilon$ in the two orders. We use the standard analytic constant of the first family and zero for the second. This is ordinary Eisenstein interpolation, also described with the possible conventions on the order of the two characters in [Darmon–Lauder, the Eisenstein families](https://people.maths.ox.ac.uk/lauder/papers/DL_261121.pdf). In particular
$$
       UA_t=A_t,\quad UB_t=-B_t,\quad
       A_1=W+VW,\quad B_1=W-VW .
$$
The coefficient formulas and the weight-one constants fix the two signs, independently of the names used for the characters.

In weight $2+t$ set
$$
 K(t)=(Vf)(A_t+B_t)/2,\qquad H(t)=f(A_t-B_t)/2,\qquad
 Z(t)=UH(t)+pK(t).
$$
These bounded-slope-input products are families of overconvergent cusp forms on a sufficiently small weight neighborhood. In particular a fixed overconvergence radius can be used after shrinking the neighborhood. The relation $U((Vg)h)=g\,Uh$ gives $UK(t)=H(t)$ identically. At $t=1$ we have $K(1)=(Vf)W$, $H(1)=fVW$, and $UH(1)=-pK(1)$ by $Uf=-pVf$. Thus $Z(1)=0$ in the entire module. Its derivative is a genuine overconvergent form of weight three, independent of how the varying weights are locally trivialized. All these assertions persist for a pure pair of fixed prime-to-$p$ translates and their fixed tame trace, with transported frames, and hence for their finite sums. Work term by term in the adelic tame components, on which the two operations at $p$ commute with the tame actions. A common tame analytic scalar on a pure pair has derivative multiplied by $Z(1)=0$.

For each indicated eigensystem there is the exact identity
$$
                  e_G Z'(1)=p\,\mathcal L_G\, e_G K(1),\qquad
                  e_G H(1)=\alpha e_G K(1).                           \tag{2}
$$
Indeed the slope $1/2$ is strictly less than $3-1$. Coleman's small-slope classicality applies at the center. At the minimal tame level the joint eigensystem is simple, using the $p$-root and sufficiently many good operators in addition to the tame operators. To see the required weight-family assertion, take a finite-slope projective summand on a small disc containing this slope, separate all distinct eigenpackets in its central fiber by the commuting operators, and lift their idempotents after shrinking the disc and extending the coefficient field. For the kernel of all the equations of this one eigensystem, small-slope classicality identifies the *generalized* central eigenspace with the classical one. Its rank is one by multiplicity one and the fixed minimal conductor. The corresponding projective summand is locally free of rank one. The operator $U$ on it has an analytic eigenvalue $\alpha(t)$ with $\alpha(1)=\alpha$. This argument separates the two eigenpackets even when their $U$-eigenvalues alone coincide. Equivalently one may use the noncritical Coleman family through the marked eigenform.

On that summand $Z(t)=(\alpha(t)^2+p)K(t)$. The differentiation of the projection contributes zero at $t=1$ because the complete $Z(1)$ is zero. The factor is $2\alpha\alpha'(1)=p\mathcal L_G$, by the Greenberg–Stevens–Colmez formula in the *integer weight coordinate*, which has derivative one with respect to $t$. See [Colmez, Theorem 0.5 and Corollary 0.7](https://webusers.imj-prg.fr/~pierre.colmez/l-invariant.pdf). A fixed local unramified twist used to normalize $\alpha$ has zero logarithmic derivative. This proves (2).

Here the factor $\mathcal L_G$ is a $p$-adic unit. More precisely $v_p(\mathcal L_G-1)>1/2$ in the semistable normalization of [Chitrao–Ghate, Theorem 1.1 and footnote 1](https://arxiv.org/pdf/2311.03740). For weight three their parameter is $r=1$ and their two harmonic sums are $0,1$. After a fixed unramified twist, the residual characters are cyclotomic times two unramified characters with product one and sum zero on Frobenius. This follows from $\omega_{\rm cyc}\sigma$ and the trace-zero reflection. The reducible case of the theorem requires $v_p(\mathcal L_G-1)\ge1/2$ and gives the unramified sum as the reduction of $-(\mathcal L_G-1)/\sqrt p$. Its vanishing gives strict inequality. This independent local calculation for the two actual Steinberg roots can be used in (2). For the original source in the preceding weight-three comparison, (2) therefore fixes the relative valuation of its projection on *each* actual eigenline.

On a simultaneous collection of these eigenlines, multiplication by the $\mathcal L_G$ has determinant a unit, with no condition on the conductor of the integral Hecke order inside its normalization. Thus if $D$ is the dimension of this packet and $K_j(t)$ are $D$ genuine families as above, the two top exterior products of $p^{-1}eZ_j'(1)$ and $eK_j(1)$ have the same valuation in any fixed determinant lattice. The statement includes vanishing of both products. At a clean prime $D=4$. An assertion that this diagonal multiplier preserves the full form lattice would require a separate integral argument. Formula (2) requires no such assertion.

### Rational prime divisors in each positive coefficient

Write $c(x)=a_x(f)$ and $\rho(n)=\sum_{d\mid n}\epsilon(d)$ for $n>0$, with $\rho(s)=0$ at a nonintegral argument. At the unshifted cusp put
$$
                  b(z)=\sum_{d\mid z}\epsilon(d)\log_p(d^2/z).
$$
For every $n>0$,
$$
 a_n(Z'(1))=\frac12
       \sum_{\substack{x+z=pn\\ x,z>0\\p\nmid xz}}c(x)b(z).           \tag{3}
$$
To prove this, first differentiate the two ordinary families. Among the terms in $U(f(A'_1-B'_1))/2$ with $p\mid x$, necessarily $p\mid z$. Their sum is $-p(Vf)(A'_1+B'_1)/2$, using $Uf=-pVf$, $UA'_1=A'_1$ and $UB'_1=-B'_1$. This also includes the constant term of $A'_1$. It cancels the other summand of $Z'(1)$ in full. For $p\nmid z$, substituting $d\mapsto z/d$ in the second sum of (1) gives precisely $b(z)$. All the coefficients in (3) lie in $p\mathcal O$ in the original integral normalization. In particular the unknown $p$-adic $L$-derivative in an Eisenstein constant is absent.

Let $[v]$ denote the basis element for a rational prime in the free group of rational prime divisors. Define the effective integral divisor
$$
 \mathfrak a(z)=(1+\operatorname{ord}_3z)\rho(z)[3]
       +\sum_{v\ {\rm inert}}(1+\operatorname{ord}_v z)\rho(z/v)[v].
                                                                         \tag{4}
$$
Then
$$
       b(z)=-\log_p\mathfrak a(z)+\rho(z)\log_p3,                       \tag{5}
$$
where $\log_p$ on divisors means linear evaluation $[v]\mapsto\log_p v$. For verification differentiate the product over $v^e\Vert z$ of $\sum_{i=0}^e\epsilon(v)^i\langle v\rangle^{(2i-e)s}$, using $\log_p p=0$ on its formal version when $p\mid z$. A split factor has zero derivative. For inert $v$ the derivative vanishes if $e$ is even and equals $-(e+1)\log_p v$ if $e$ is odd. At 3 the derivative is $-e\log_p3$. Multiplication by the remaining local factors proves (5).

The divisor (4) is the pushforward to $\mathrm{Spec}\,\mathbf Z$ of the finite arithmetic degree divisor of the *untwisted* cycle of special anti-linear endomorphisms of degree $z$ on the CM elliptic stack of discriminant $-3$. We spell out the normalization since the earlier prime-discriminant paper of Kudla–Rapoport–Yang explicitly assumes absolute discriminant greater than three. Use [Kudla–Yang, (2.1)–(2.3), Theorem 2.7 and Proposition 4.1](https://people.math.wisc.edu/~tonghaiyang/2013-Kudla-Yang-ThetaPullback.pdf), with the trivial fractional ideal and $\lambda=r=0$. Their odd discriminant condition includes $-3$. The CM stack has one geometric CM class in each oriented fiber since the class number is one. The weight in (2.2) is $1/6$. At a split place there are no nonzero anti-linear endomorphisms. At an inert $v$ take the $j=0$ reduction over $\mathbf F_v$ with its CM over $\mathbf F_{v^2}$. Frobenius $J$ is anti-linear and has degree $v$. This includes $v=2$ using $y^2+y=x^3$. In the quaternion algebra the anti-linear subspace is $KJ$. Away from $v$, $J$ is a local unit and the CM order is maximal. At $v$ the integral valuation of $uJ$ in the maximal quaternion order is $2v_v(u)+1$. Thus the lattice is $\mathcal O_KJ$ and its degree-$z$ elements number $6\rho(z/v)$. The length in Proposition 4.1 is $(1+\operatorname{ord}_v z)/2$, and the residue degree is two. At 3 the supersingular curve $y^2=x^3-x$ has the order-three automorphism $(x,y)\mapsto(x+1,y)$ and an automorphism $(x,y)\mapsto(-x,\sqrt{-1}\,y)$ conjugating it to its inverse. The second automorphism is an anti-linear generator of degree one. Hence there are $6\rho(z)$ elements. The local length is $1+\operatorname{ord}_3 z$ and the residue degree is one. The factor six cancels at both types of place. These are exactly the multiplicities in (4). Equivalently (4) gives the positive coefficients of the arithmetic degree series in the stack normalization, with the rational prime divisors retained before taking their real or $p$-adic logarithms.

The coherent term on the right of (5) can be removed on the genuine $p$-new target. For two fixed unshifted tame forms $f,W$, their sum over $x,z>0$, $x+z=pn$, $p\nmid xz$, with coefficients $c(x)\rho(z)$, is the $n$th coefficient of
$$
                   (U+pV)(f W).                                        \tag{6}
$$
In fact the removed terms including $z=0$ give $(Uf)(UW)=-pV(fW)$. Both summands on the right of (6) are $p$-old, by the prime-to-$p$ Hecke recurrence on the tame-level classical product. They continue to be old after the prescribed tame trace. Their projection to every $G$ here is zero. Thus (3) can use just the negative of the actual arithmetic degree logarithms after acting on the new eigenspace.

For a positive integer $t_0$ supported on the fixed old primes, the same formula with $W,A_t,B_t$ replaced by their unscaled $V_{t_0}$ translates uses $x+t_0 z=pn$ and the same $\mathfrak a(z)$. Formula (6) becomes $(U+pV)(f V_{t_0}W)$, still old. Finite sums of upper triangular translates work term by term, with their roots of unity at translations and the same transported $p$-frames. In particular a passive old test written as a fixed linear combination of the $V_{3^i q^j}W$ has a literal formula with those same coefficients, including the tame trace if prescribed. For instance the admissible passive old vector
$$
               W^\#=\frac{V_9(V_{q^2}-q^{-1}V_q)W}{1-q^{-1}}
$$
has exactly the two shells with $t_0=9q^2,9q$ and the displayed scalars. This follows immediately as an identity of the actual translated expansions. Choosing this vector makes a particular old test $\Xi^\#$ in the indicated construction. Identifying its result with an earlier prescribed open-flag evaluation would require the separate integral old local comparison. A general independently translated test still satisfies (2) and the shell cancellation in terms of its own two Eisenstein derivatives. Identifying its individual cusp expansions with this particular unshifted arithmetic degree requires its old-vector decomposition. Positivity of (4) does not give positivity after the signed cusp coefficients or the spectral projection in (2).

### The coordinate at the study prime of the very same fixed divisor series

There is also an exact formula *before applying any logarithm*. Put $\mathcal Y(Q)=f(Q)\sum_{n>0}\mathfrak a(n)Q^n$, with coefficients in the free group of rational prime divisors tensored with the fixed coefficient ring. This is a single series for all inert study primes. Its support at every index consists only of 3 and inert primes. Let $\mathcal Y_{[p]}$ be the integer coordinate at $p$, let $c_W=a_0(W)$, and put $W_+=W-c_W$. Then the following coefficientwise identities hold:
$$
 \begin{split}
   \sum_{n>0}\mathfrak a(n)_{[p]}Q^n
       &=2\sum_{j\ge0}V^{\,2j+1}W_+,\\
    (U+pV)\mathcal Y_{[p]}&=-2p(Vf)W_+,\\
    K(1)&=-\frac{(U+pV)\mathcal Y_{[p]}}{2p}+c_W V f.                \tag{7}
 \end{split}
$$
For the middle equality use $U(fV^{2j+1}W_+)=-p(Vf)V^{2j}W_+$. Adding the $pV$ term telescopes in each positive degree. The constant was removed from $W_+$, so the series and telescope are locally finite. The correction $c_WVf$ must be put back before one treats the result as a modular form of weight three. Thus the comparison in (2) pairs the $p$-adic logarithm of the external coordinates of a fixed arithmetic divisor series with its *own* $p$-coordinate. More explicitly,
$$
 e_G (U+pV)\log_p\mathcal Y
   =\mathcal L_G\,e_G\big((U+pV)\mathcal Y_{[p]}-2p c_W V f\big).       \tag{8}
$$
The first argument is modular after expressing it by (3)–(6); the parenthesis on the right is the classical form $-2pK(1)$. Since $\log_p p=0$, the same-coordinate logarithm contributes nothing to the left. To verify the left identity before projection, note that the logarithmically evaluated series $b(Q)=\sum_{n>0}b(n)Q^n$ has $Ub=Vb$: inserting one inert $p$ in an even exponent gives zero since the only possible defect then contributes $\log_p p=0$, while inserting two preserves all the coefficients. Equivalently this follows directly from the local polynomial used in (5). Therefore its double-unit extraction in (3) is $(U+pV)(f b)/2$. Use (5) and the genuine old correction (6), then apply (2). All three identities in (7) and (8) persist for the upper triangular dilation tests above by replacing $W_+$, the constant, and the divisor series by the same translated combinations. The fixed arithmetic divisor series and this exact vertical coefficient do not assert that a single finite Fourier functional realizes $e_G$.

### What finite Fourier information detects

There is no nonzero linear functional supported on a finite set of Fourier coefficients that calculates a specified nonzero $p$-new eigenprojection on the *whole* weight-three overconvergent space. This holds even with arbitrary $\mathbf C_p$ coefficients. Indeed $(U^2+p)$ maps into the simultaneous kernel of those projections. In a fixed Tate cusp an overconvergent cusp form $h$ can be assigned an arbitrary finite prefix: for large $m$ take a classical form of weight $3+m(p-1)$ with the specified jets after multiplication by $E_{p-1}^m$, and divide by $E_{p-1}^m$. Riemann–Roch on a fixed fine tame curve gives the surjection onto those jets and cuspidal vanishing by positivity of the Hodge bundle. One may work over algebraic coefficients for algebraic jets. The denominator is invertible on a strict neighborhood of the ordinary locus. The same cusp-jet surjection holds in the prescribed tame character by equivariance, assigning compatible jets at its diamond translates. The expansions of $(U^2+p)h$ have coefficients $a_{p^2n}(h)+p a_n(h)$. These can in turn be specified arbitrarily for finitely many positive $n$, assigning successively the higher coefficient in each finite $p^2$-chain. Thus no such finite functional can vanish on the image of $(U^2+p)$ without being zero. This does not exclude a different geometric formula specific to the arithmetic source (3).

There is a related obstruction to projecting one external logarithm at a time. For fixed inert $v\ne p$, the coefficients $(1+\operatorname{ord}_v z)\rho(z/v)$ are exactly the positive coefficients of $2\sum_{j\ge0}V_{v^{2j+1}}W$, understood coefficientwise with the constants omitted. At 3 the coefficients $\operatorname{ord}_3(z)\rho(z)$ arise from $\sum_{j\ge1}V_{3^j}W$ in the same fashion. Every finite truncation, multiplied by $f$ and with the same double $p$-unit extraction, comes from (6) at the increased tame level. The constant terms have no influence on that extraction. These finite truncations are therefore genuinely $p$-old, including after common-level pullback of a tested newform. The resulting coefficientwise expansions do not provide a common fixed-level convergent new projection for their individual logarithms. In particular applying Baker–Brumer to a finite Fourier prefix would leave the projection of the arithmetic divisor series uncontrolled. The unresolved nonvanishing and the integral comparison required for the entire usual primary group persist.
