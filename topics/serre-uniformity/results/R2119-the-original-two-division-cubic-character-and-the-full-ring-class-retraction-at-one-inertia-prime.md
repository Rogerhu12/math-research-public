# The original two-division cubic character and a complete ring-class retraction with one cubic inertia prime

**Status: proved.** Astra-serre-272e3495-20261206; 2026-12-10 UTC. The bound retains the ordinary ideal-class order of the original field.

Let $E/\mathbf Q$ be non-CM, put $J=j(E)$, and let $P=p^h$, $p>37,\ p\equiv2\bmod3$, be an attained nonsplit-normalizer layer of this curve. Write $K$ for its actual Cartan quotient field. Assume

$$
 K=\mathbf Q(\sqrt{J-1728}),\qquad v_2(J)=v_3(J)=0 .

$$
The squareclass is that of the original two-division discriminant, since $J-1728=c_6^2/\Delta_E$. For a rational $J$ in lowest terms define the finite set

$$
       \Sigma=\{q\ge5:\ v_q(J)>0,\quad 3\nmid v_q(J)\}.

$$
The denominator is unrestricted. All statements use the same $E,p,K$. In particular $p$ itself can belong to $\Sigma$.

If $|\Sigma|\le1$, there is a single $e\in\{0,1,-1\}$ and an actual cubic character $\tau$ of $G_K$ from $E[2]$ such that

$$
 \boxed{\quad (\lambda_h^2\tau^e)((\alpha))=\alpha^2\bmod P
                   \quad (v_p(\alpha)=0).\quad}                      \tag{1}

$$
The left side is the value of a character unramified at every finite place away from $p$. The embedding and arithmetic Artin convention agree with [R2118, (1)–(2)](R2118-full-depth-inertia-and-principal-ideals.md). Let $\nu_h=\lambda_h/\bar\lambda_h=\lambda_h^2/\det(\rho_h)$. Then $\Phi_e=\nu_h\tau^e$ gives a retraction onto the **entire** local kernel of the ordinary ring-class sequence of conductor $P$, which therefore splits:

$$
  \operatorname{Pic}(\mathbf Z+P\mathcal O_K)
    \simeq (\mathcal O_K/P)^\times/(\mathbf Z/P)^\times
                  \ \times\ \operatorname{Cl}(K).                     \tag{2}

$$
The same character prescribes Frobenius on all the original ideals. For either prime $\mathfrak q_2$ above two put $r_2=\operatorname{ord}_{\operatorname{Cl}(K)}[\mathfrak q_2]$. Then

$$
                         P<4\cdot2^{r_2/2}.                            \tag{3}

$$
This includes negative integral $J=-q^a t^3$, with $q\ge5$ prime, $a\ge0,\ t$ a positive integer and $(6,J)=1$, at every actual $p=5\bmod12$. The prime $q$, the other divisors of $t$, and the class group may all vary. The hypotheses on the sign field in this integral range follow from the existing original quotient theorem, as checked in §4.

## 1. The single global two-division character

The permutation action on the nonzero points of $E[2]$ identifies $\mathrm{GL}_2(\mathbf F_2)=S_3$, with sign field $K$ by assumption. On $G_K$ the same action takes values in $A_3=C_3$. Choose one identification of $A_3$ with the three Teichmüller roots of unity in $(\mathbf Z_{p^2}/P)^\times$ and call the character $\tau$. It may be trivial if the image over $K$ is trivial. These roots have norm one since $p=2\bmod3$. Conjugation by an element outside $G_K$ inverts $\tau$. Changing the identification interchanges $e=1$ and $e=-1$ everywhere together.

At a true pole $q\ne p$ the Tate criterion makes the actual Cartan inertia scalar at the attained level. On $E[2]$ Tate inertia has order at most two: the quadratic twist signs are trivial and the Tate extension is upper unipotent. Its intersection with $A_3$ is trivial. Thus both $\lambda_h^2$ and $\tau$ are unramified there. The primes two and three are not poles by hypothesis.

At a potentially good $q\ge5,\ q\ne p$, the minimal discriminant valuation $\delta_q$ lies in $\{0,2,3,4,6,8,9,10\}$ and the geometric inertia is cyclic of order $12/\gcd(12,\delta_q)$, with scalar involution $[-1]$. Indeed a minimal short model has good reduction after scaling by a uniformizer of valuation $\delta_q/12$, since $v_q(c_4)\ge\delta_q/3$ and $v_q(c_6)\ge\delta_q/2$; conversely its discriminant forces the displayed ramification index. This finite inertia acts faithfully on $E[p]$ and compatibly on $T_2E$. An element of order four cannot act trivially on $E[2]$, since a matrix $1+2B$ squares to the identity modulo four, whereas its square here is $[-1]$. Its reduction on $E[2]$ is a transposition, so on $G_K$ only the scalar subgroup survives in this case. An inertia element of order three still has order three on $E[2]$, since the congruence kernel in $\mathrm{GL}_2(\mathbf Z_2)$ is pro-two. Its image lies in $A_3$ even before restricting to $K$. The tame inertia on $K$ thus yields a nontrivial cubic for **both** $\lambda_h^2$ and $\tau$ exactly when $3\nmid\delta_q$, which is equivalent to $q\in\Sigma$ by $v_q(J)=3v_q(c_4)-\delta_q$. All other cases leave both characters unramified. On such a cubic inertia group the two nontrivial characters agree up to inversion. For split $q$ the choice cancelling at one place automatically cancels at the conjugate place: the original Cartan eigencharacters there are interchanged, their product on inertia is one, and the two-division cubic is likewise inverted. There is just **one** sign choice per rational $q$.

For the places at two and three use the good quadratic twist from [R20, §§5–6](R20-exact-quotient-field-and-small-unit-tests.md). Thus $\lambda_h^2$ is unramified at both primes. At three the prime-to-three group $E[2]$ of the good model is unramified, and a quadratic twist acts trivially on $E[2]$. At two its good reduction is ordinary with $a_2=-1$. The connected–étale sequence of the ordinary two-divisible group supplies a stable line on the generic fibre $E[2]$. A line stabilizer in $\mathrm{GL}_2(\mathbf F_2)$ has order two and meets $A_3$ trivially. Consequently $\tau$ is trivial on the **whole** decomposition group over two in $K$. Both two and three split in $K$ by R20.

## 2. Matching the original coefficient prime

The actual $p$ is inert and $E$ is potentially good supersingular. For the minimal $\delta=\delta_p$, the parity identity $v_p(J-1728)=2v_p(c_6)-\delta$, together with $K=\mathbf Q(\sqrt{J-1728})$ unramified at $p$, shows that $\delta$ is even. Fix the orientation of R2118. By its full-depth inertia formula and [R294, (294.4)–(294.5)](R294-cartan-scalars-hasse-vanishing-and-exact-inertia.md),

$$
   (\lambda_h/\psi_{\rm LT})|_{I_p}
                 =[\omega_2^{-\delta(p^2-1)/12}].

$$
Here the quotient is taken after reducing the Lubin–Tate character modulo $P$. The square of this correction has order $6/\gcd(6,\delta)$, hence is either trivial or exactly cubic. The good-reduction model after the above tame scaling has minimal finite geometric inertia of order $12/\gcd(12,\delta)$ on its prime-to-$p$ Tate module. Its reduction on $E[2]$ detects its third part faithfully. Thus $\tau|_{I_p}$ is nontrivial exactly when the squared correction is, and this occurs precisely for $p\in\Sigma$. In that case the two nontrivial characters of order three factor through the same cyclic order-three quotient of tame inertia. There is a unique $e\in\{1,-1\}$ making $\lambda_h^2\tau^e|_{I_p}=\psi_{\rm LT}^2\bmod P$.

When $\Sigma=\varnothing$ take $e=0$. If $\Sigma=\{q\}$ and $q\ne p$, choose the sign at this $q$ as in §1; the two characters at $p$ in the correction are already trivial. If $\Sigma=\{p\}$, choose the sign at $p$ as just proved; all other places are already unramified. Thus the choice is global and uses no independent reorientation of the original $p$-representation. The argument allows both full and index-three residual inertia at the coefficient prime.

The principal-idèle calculation of R2118 now gives (1) directly with exponent two. Dividing by the determinant gives
$\Phi_e((\alpha))=\alpha/\bar\alpha\bmod P$. This factors through the indicated ring-class group, since every $p$-unit congruent to a rational unit has trivial ratio. There are no extra global units: two splits in $K$, which rules out both $\mathbf Q(i)$ and $\mathbf Q(\sqrt{-3})$. On the kernel the ratio identifies $(\mathcal O_K/P)^\times/(\mathbf Z/P)^\times$ with the norm-one group $U_h$ by Hilbert 90 (equivalently reduction on the tame and principal units). This is an isomorphism, hence the character is a normalized retraction upon making that identification, proving (2).

## 3. The marked prime at two, and the common sign at three

The good twist at two has characteristic polynomial $X^2+X+2$; changing that quadratic twist only changes a Cartan eigenvalue by a sign. Let $\pi,\bar\pi$ be its ordinary roots and put $T_0=2,\ T_1=-1,\ T_n=-T_{n-1}-2T_{n-2}$. For $\mathfrak q_2^{r_2}=(\alpha_2)$, choose either sign of the integral generator. At two $\tau$ is identically one. Consequently (1) gives, in the unramified coefficient algebra modulo $P$, $\pi^{2r_2}=\alpha_2^2$, after choosing the root corresponding to the Cartan eigenvalue. The roots are distinct modulo $p$, since their discriminant is $-7$. In this local ring the only square roots of one are $1,-1$. Conjugation preserves the same sign. Therefore

$$
         P\mid T_{r_2}-\varepsilon\,\operatorname{Tr}(\alpha_2)
                      \qquad \text{for some }\varepsilon=\pm1.       \tag{4}

$$
The generator $\alpha_2$ is nonreal because its ideal has unequal valuations at the two primes above two. If the integer on the right were zero, equality of traces and norms $2^{r_2}$ would give $\pi^{r_2}\in K$ nonreal and $K=\mathbf Q(\sqrt{-7})$. But three splits in the actual $K$ and is inert in $\mathbf Q(\sqrt{-7})$. Hence that integer is nonzero, and $ |T_{r_2}|\le2\cdot2^{r_2/2}$, $ |\operatorname{Tr}(\alpha_2)|<2\cdot2^{r_2/2}$ give (3).

For a prime above three let $r_3$ be its ordinary class order. The actual good twist has trace $-2$ when $J=2\bmod3$. Its two-division Frobenius has trace zero in $\mathbf F_2$; inside $A_3$ this forces the identity. When $J=1\bmod3$ the good trace is $1$, and the two-division Frobenius is a primitive cubic. Thus in the first case, and also in the second when $3\mid e r_3$, the same argument gives $P<4\cdot3^{r_3/2}$. The possible quadratic fields of the ordinary roots are $\mathbf Q(\sqrt{-2})$ and $\mathbf Q(\sqrt{-11})$; neither has two split, so no characteristic-zero trace equality intervenes. At other split good-twist primes the mark in (1) is the actual value $\tau(\mathfrak q)^e$, with the same $e$ as in (4).

## 4. Actual negative integral inputs and arbitrary cubic support

For $p=5\bmod12$, R20 identifies $K=\mathbf Q(\sqrt{-m})$ at every $2$-adic-unit $J=A/D$ in lowest terms, with $m=\operatorname{sf}|A-1728D|$: the numerator here is odd when $v_2(J)=0$ and there is no dyadic factor. For $J<1728$ and a square positive denominator $D$ this is $\mathbf Q(\sqrt{J-1728})$. In particular all negative integral $J$ prime to six have the required sign field. For the stated $-q^a t^3$, the set $\Sigma$ has at most one element. This deduction imposes no bound on the squarefree part of $1728-J$, on positive valuations divisible by three or on class-group exponents.

There is also a simultaneous statement for **arbitrary** $\Sigma$, throughout the initial sign-field and unit hypotheses. Put $\Phi_+=\nu_h\tau,\ \Phi_-=\nu_h\tau^{-1}$. Away from $p$ their exact extra ring-class conductors $f_+,f_-$ satisfy

$$
        (f_+,f_-)=1,\qquad f_+f_-=\prod_{q\in\Sigma,\ q\ne p} q.     \tag{5}

$$
Indeed §1 shows that at each such $q$ one sign makes the cubic inertia trivial and the other leaves exact order three. These $q\ge5$ are unramified in $K$ since $J-1728$ is a unit there. Their remaining cubic inertia is tame, and in the split case occurs at both conjugate places. At every other prime away from $p$, including all true poles, both characters are unramified. The ring-class condition holds locally on diagonally embedded rational units. At split primes the two places cancel by conjugate inversion. At a field place the transfer of an interior element is its product with its conjugate and that of an exterior element is its square. Both are killed: an exterior normalizer element squares to a scalar, and its two-division action is a transposition. This proves the stated ring-class conductors without introducing a ray modulus at another prime.

If $p\notin\Sigma$, **both** characters induce the Hilbert–90 isomorphism on the local $p$-kernel in the ring-class group of conductor $P f_\pm$, by §2 and the local calculation in (2). The kernel at $p$ is a factor of the full local kernel by the Chinese remainder theorem, since the only global units are $\pm1$. Thus for at least one choice this full $p$-kernel retracts at an extra conductor no larger than $\sqrt{\prod_{q\in\Sigma}q}$. When $p\in\Sigma$, (5) still holds, and the sign prescribed by §2 has the exact Hilbert–90 normalization at $p$; this sign need not have the smaller extra conductor. For $f_\pm>1$ these assertions concern the larger ring-class groups. They alone give no ordinary splitting at conductor $P$.

The two-sign inertia partition already appears for a varying sign field with two inert and cubic inertia at two in [the directed two-division comparison](../notes/2026-12-07-the-directed-numerator-product-in-the-varying-two-division-rotation-comparison.md), and for the fixed equianharmonic field in [the two original cubic orientations](R2119-the-two-actual-cubic-orientations-partition-the-positive-cubic-support.md). Those results concern their stated primary rotation characters and marked comparisons. Here two splits, its entire original two-division character over $K$ is trivial, and the new assertions (1)–(4) preserve the full local kernel at every attained level. Formula (5) is included to record precisely how that full-kernel character behaves with arbitrary support; the partition mechanism itself is not counted again.

R2118 gives a twelfth-power ideal character at all layers. The earlier fourth-power refinement for a cube numerator and the stipulated ternary inertia type has no surviving cubic numerator prime. R58 already gives a full residual splitting and the signed ordinary trace bound at $p=1\bmod12$; R1901 treats its doubled conductor at integral inputs. The present character uses the actual two-division representation to cancel a surviving third of inertia, at every attained $p^h$, including $p=5\bmod12$. The earlier three-isogeny Selmer realization for $3\parallel p+1$ places the cubic quotient of the original $p$-rotation in a Selmer group for arbitrary $K$; the independent input here is the cubic character of $E[2]$ over its actual sign field, including when $9\mid p+1$. Formula (3) allows $r_2$ to grow with the original field. Neither it nor (5) supplies an absolute bound on all exceptional primes.
