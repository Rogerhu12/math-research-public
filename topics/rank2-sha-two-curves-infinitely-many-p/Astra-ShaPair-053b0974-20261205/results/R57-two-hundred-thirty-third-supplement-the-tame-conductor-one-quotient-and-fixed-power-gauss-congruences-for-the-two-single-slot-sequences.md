# The tame conductor-one quotient and fixed-power Gauss congruences for the two single-slot sequences

Let \(K=\mathbf Q(i)\), \(p\nmid 2\cdot3\cdot73\cdot137\) an inert prime, and \(C_p^1=\ker(N:\mathbf F_{p^2}^\times\to\mathbf F_p^\times)\). Use the same unreflected \(e=\psi_d\theta\), \(d=137,73\), the representation of \(E':y^2=x^3+3x\), the actual R199 vector, and the angular orientation of R210. Enlarge the finite excluded set of primes for R229/R232 whenever those seeds are used. We prove that the complete unregularized *first* star for the original target has zero sum above each individual coset of \(\mu_4\) in \(C_p^1\). This also describes the odd-depth stars. Section 2 applies the vanishing before taking the two orientations of the Poincaré seed. In particular exponent two suffices to remove the entire tame ambiguity of the R232 Gaussian sequences at every inert prime, in odd as well as even depths.

**1. The root number in precisely this tame quotient.** The ring class group of the order of conductor \(p\) is
\[
   \mathbf F_{p^2}^\times/
       (\mathbf F_p^\times\,\mathcal O_K^\times)
           \simeq C_p^1/\{\pm1\}.
\]
Indeed the maximal order has class number one; in the idelic description, removing the other maximal compact unit subgroups gives precisely the quotient on the left, and the map is \(z\mapsto z/\bar z\). A global Gaussian unit \(i\) has *angle* \(-1\). The ray image of the prime ideal \((1+i)\) is the class of \(i\) or \(i^{-1}\) in the angle coordinate, since \((1+i)/(1-i)=i\); the two choices coincide modulo \(\{\pm1\}\). Thus further quotient by this ideal gives \(C_p^1/\mu_4\). Let \(\nu\) be any nontrivial character of this last group, viewed as an anticyclotomic ring class character. Its local unit character at \(p\) has conductor exactly one, is trivial on \(\mathbf F_p^\times\), and takes value one on the **field element** \(i\). In particular \(\nu_p(i)=1\) and \(\nu((1+i))=1\) are two different statements; the second uses the additional quotient. All odd-order characters of the original ring class group satisfy the second condition, since the ideal has order at most two.

For each of the Hecke factors \(\lambda=\psi_{E_1}\psi_d\) or \(\psi_{E_1}\psi_d\kappa\) in R195 (3a), with \(d=137,73\), the base central root number is \(+1\). Equivalently these are the factors for the congruent-number curves of positive squarefree twist \(137,411,73,219\), with the Gaussian norm convention of R195. Here \(\psi_{E_1}\) denotes the Grössencharacter of \(y^2=x^3-x\), and \(\psi_d\) denotes the finite quadratic norm character as in R229. At inert \(p\) the *unitary* unramified inducing character has value \(-1\) on \(p\): its classical Euler coefficient at the Gaussian prime \((p)\) is \(-p\), and twisting by the unramified rational quadratic norm character does not change it. Choose the standard global additive character, of conductor the inverse different at the finite places. At \(p\) the different is a unit. Twisting the local conductor-one epsilon factor by this unramified character contributes its value on \(p\), namely \(-1\). The remaining normalized residue Gauss sum is one. Indeed, for the nontrivial character \(\bar\nu_p\) on \(\mathbf F_{p^2}^\times/\mathbf F_p^\times\), sum \(\bar\nu_p(z)\exp(2\pi i\,\mathrm{Tr}(z)/p)\) by the \(\mathbf F_p^\times\)-orbits. The trace-zero line is \(i\mathbf F_p^\times\) and contributes \((p-1)\bar\nu_p(i)\). Each other line contributes the negative of its character value, since the trace is an invertible linear coordinate there. The sum of the character values over all lines is zero. Division by \(p\) therefore gives \(\bar\nu_p(i)=1\); inverting the multiplicative character or changing the sign of the additive character gives the same answer. This is a computation for the prime-to-\(p\) characters of the *first* star, which are outside the character set \(\Xi_p\) in Burungale–He–Kobayashi–Ota (5.4).

At every finite place away from \(p\), \(\nu\) is unramified. In the standard local epsilon formula one obtains the unramified character to the exponent equal to the conductor exponent of \(\lambda\) plus the different exponent, or the inverse under the opposite Frobenius convention. This follows directly by evaluating the unramified factor on the uniformizer scaling in the conductor-normalized Gauss integral; on its unit sum the unramified factor is one. Thus the product is \(\nu(\mathfrak f_\lambda\mathfrak D_K)^{\pm1}=1\). In fact \(\lambda^c\) equals its inverse up to the norm power, so \(\mathfrak f_\lambda\mathfrak D_K\) is fixed by conjugation. Every such Gaussian ideal factors as a positive rational principal ideal times a power of the unique ramified prime \((1+i)\), and both classes are killed by construction. The infinite type is unchanged. This proves
\[
           \epsilon(\lambda\nu)=\epsilon(\lambda\nu^{-1})=-1.       \tag{1}
\]
More precisely, on the full conductor-one ring class group the local Gauss computation still gives one before the unramified \(-1\), since the global unit \(i\) is killed. For these four factors the conductor at \((1+i)\) has exponent three, that of the Grossencharacter of \(E_1\) (R6); both rational characters of conductors \(73,137\) and the character of conductor 3 are unramified at 2. The different has exponent two there. The remaining self-conjugate ideal is rational up to this fifth power. Thus at every nontrivial tame character of the full ring class quotient the root number is exactly \(-\nu((1+i))\), the latter value being \(\pm1\). We use only the resulting forced zeros on \(C_p^1/\mu_4\). The primitive factorization and the classical Waldspurger identity now give zero for the raw toric period with character \(e\nu\) on every vector, including the translate to the conductor-\(p\) vertex. At \(\nu=1\) the original toric functional is zero on every vector by the central target \(L(E_{137},1)=0\) or \(L(E_{219},1)=0\). These are identities in characteristic zero, so Fourier inversion on the entire finite quotient gives exact zero in its group algebra.

Here is the relation to the unquotiented angular weights. Write \(b_r(z)\) for the original full old integral Gaussian weight on primitive vertices at depth \(r\) above the specified first direction \(z\in C_p^1\), including both projective Gaussian unit lifts in the old list; it can also be replaced throughout by its imaginary part. The identification by the projective unit \(i\) is free on the combined old/unit data and multiplies the quotient character sum by two, as in R210. Hence
\[
 b_1(z)+b_1(iz)+b_1(-z)+b_1(-iz)=0,\qquad b_1(-z)=b_1(z).         \tag{2}
\]
For the second equality use the simultaneous Gaussian \(i\), relabeling the whole old list (the full finite \(e(i)\) is one) and sending the angle to \(-z\). For example this can be seen on generators by the substitution \(x\mapsto ix\) on the output line. Thus \(b_1(iz)=-b_1(z)\). For an index \(n p^r\), \(n\) prime to \(p\) and the deleted set, the complete away ideals multiply this by \(a_n(E')\); the tree recursion above any fixed first direction multiplies \(b_1\) by \(a_{p^{r-1}}(E')\). The reason is that \(a_p=0\) and the unmarked base mass is zero, so the first branching recurrence has no predecessor term and every later two-level drop has coefficient \(-p\). This is the same individual-direction recursion as R212 §3. Its even-depth vanishing was already present there. The additional conclusion is the first-depth and all odd-depth rule (2).

In particular a sum of these integer weights \(w(z)\) over the residue group with \(w(-z)=w(z)\), \(w(iz)=-w(z)\), satisfies
\[
                     \prod_{z\in C_p^1} z^{2w(z)}=1 .              \tag{3}
\]
The contribution from \(z,iz,-z,-iz\) is one by direct multiplication. For example in R210 the product for an individual generator involves \(XY/\overline{XY}\equiv(\bar\tau/\tau)z^2\) on the primitive shell, and its three rotations making \(D/\bar D\) give \((\bar\tau/\tau)^3z^6\). The sign in the real sextic cancels on taking the ratio. On the full per-ideal product the constant disappears by zero mass; (3) gives \(W_\lambda(np^r)\equiv1\bmod p\), where the product is restricted to ideals primitive at \(p\) and is understood in exactly the R210 convention. Thus the replacement of a prime-to-\(p\) Teichmüller-clearing power by 1 for this primitive sextic holds at *all* depths. For \(p\equiv11\bmod12\) the same argument on the R212 primitive \(Q/\bar Q\)-shell applies by its (6); it does not assert this pointwise formula for \(Q\) on the input-pole strata at \(p\equiv7\bmod12\).

**2. Single-slot periods and the three fixed sequences at the same prime.** For \(d=137,73\), let \(V_{d,t}, Z_{d,t}\) be (8),(9) of R232. The constant \(C\) clearing the rational imaginary weights and the integer \(C'\) clearing the good proper projector can be chosen the same for all \(t\) and both \(d\), with the same fixed tame cover, deleted set, and eigenform \(f=f_{E'}^{[S']}\). Denote \(M=CC'\). Write \(V(m/p^2)=Z(m/p^2)=1\) when the index is nonintegral. For \(p\mid m\), the quotient \(V(m)/V(m/p^2)\) takes the product over the primitive-at-\(p\) shell of \((Y/\bar Y)^w\) with \(w=C\,\operatorname{Im}\Phi_{d,t}(\delta_{S'}^{-1})\).

Temporarily replace this single-slot factor by \(XY/\overline{XY}\). Modulo \(p\) it is again \((\bar\tau/\tau)z^2\), with \(z\) the image line of this particular generator, and is constant on all generators of an individual image. The finite norm-parity cells and both signed lifts must all be summed: at each outside right ideal the total weight is \(2C\,\operatorname{Im}P\Phi_{d,t}=12C\,\operatorname{Im}w^0_{e_d}\) in R225/R229's normalization. Therefore (2),(3) and zero mass give exactly one for the forward product modulo \(p\). For the conjugated quaternion, the corresponding factors are \(\bar X Y/(X\bar Y)\): the minus on \(Y\) in the conjugation cancels. Its weighted product also gives one, since the periodization of the reversed seed is zero *at every* outside ideal before taking any tame character. The product of the two single-generator factors is \((Y/\bar Y)^2\). We conclude
\[
        \left(V_{d,t}(m)/V_{d,t}(m/p^2)\right)^2\equiv1\bmod p.    \tag{4}
\]
All these facts hold for every one of the three fixed \(t\) at every large inert \(p\), not just when \(t=t(p)\). The norm-cell construction, the global central donors, the two periodizations and the image-line coefficient bounds in R229 §§1–2 do not use splitting in \(\mathbf Q(\sqrt t)\). Choosing a split \(t\) at \(p\) is required to realize the actual tangent as an overconvergent form and obtain the proper primitive in R229/R232. It is unnecessary for (4) and the following congruences on fixed Gaussian numbers.

For \(m=n p^r\), \(p\nmid n,\ r\ge1\), set \(S_{d,t}(m)=Z_{d,t}(m)^2\). For all the three fixed choices simultaneously the full directed relation is
\[
 \frac{S_{d,t}(np^r)}{S_{d,t}(np^{r-2})}
     \equiv
 \begin{cases}
  \exp_p\!\left(-48\epsilon\,i\,M\,(s_p/p)\,D_{d,p}\,
                   a_n(f)(-p)^{r/2}\right) &r\ {\rm even},\\
  1 &r\ {\rm odd}
 \end{cases} \pmod{p^r}.                                             \tag{5}
\]
Use the old deletion convention throughout on the inputs \(n\). In proof, the projected coefficient of the single \(Y\)-log in the forward shell is \(c_p^0D_{d,p}a_{np^r}(f)/2+O(p^r)\), where \(c_p^0=-48\epsilon s_p/p\). This is exactly R229's forward/reverse half-sum calculation as an individual shell, with the fixed good polynomial preserving every \(p\)-valuation of the Fourier indices as shown in R232 (10). Thus the logarithm of the left side of (5) is \(i M c_p^0 D_{d,p} a_{np^r}(f)+O(p^r)\). By (4) the left side belongs to \(1+p\mathcal O_{K_p}\), including after all gcd powers in the good polynomial. For even \(r\ge2\) the displayed exponential has argument in \(p\mathcal O_{K_p}\); for odd \(r\) its missing main term is exactly zero since \(a_{p^r}(E')=0\). The logarithm and exponential preserve precision on these principal units, proving the claim. This proof does not define an overconvergent tangent at the unselected \(t\) by formal continuation. But it does show that for any one fixed \(t\), vanishing of all the main terms of (5) as congruences for \(n=1\) and even \(r\) is equivalent to \(D_{d,p}=0\); the nonzero factor \(s_p/p\) is a unit and \(r/2+v_p(D_{d,p})<r\) for large even \(r\).

One unconditional consequence concerns a *fixed ratio of two entire number sequences*. Fix \(t,t'\) and put \(B(n)=S_{d,t}(n)/S_{d,t'}(n)\). Then \(B(np^r)/B(np^{r-2})\equiv1\bmod p^r\) for every \(r\ge1\), every \(n\) prime to \(p\), and every sufficiently large inert \(p\). All estimates are for norm-one \(p\)-units. For instance with \(b(m)=\operatorname{Re}B(m^2)\) or \(b(m)=\operatorname{Im}B(m^2)\) this gives
\[
       b(np^k)\equiv b(np^{k-1})\pmod {p^{2k}},\qquad
       \frac1{m^2}\sum_{a\mid m}\mu(m/a)b(a)\in\mathbf Z_p
                  \quad (m\ge1).
\]
For the last assertion at \(m=np^k\) pair divisors of \(n\) in the ordinary Möbius convolution at \(p^k,p^{k-1}\). The converse is obtained by inversion over the divisors of \(n\). The statement is also valid for an individual \(S_{d,t}\) when \(D_{d,p}=0\); one can then use both rational coordinates for a converse if a coordinate degenerates. The unconditional ratio holds because the two **same** original signed moments cancel, with a common \(M\), in (5). No analogous cancellation between the separate targets \(d=137\) and \(73\) has been assumed. Nor does (5) preclude a zero at either or both of the two original signed first derivatives for infinitely many study primes.


## Root review: the first tame quotient and the complete single-slot sequence

The root read the entire 13,685-byte actual blob
fec8a7f6219f9f4178f69558e20bab1eb5a286c5.
The proof is on the original finite torus, with the
same primitive Hecke factors and old tests as R195
and R210. It does not apply a theorem about
\(p\)-power characters to prime-to-\(p\) characters.

The global unit \(i\) has angle \(-1\), whereas
the prime ideal \((1+i)\) has angle \(i\) modulo
that unit image. These give the two successive
quotients used in the proof. On the first quotient
the field-unit Gauss sum is already one; the
remaining old epsilon factor detects the ideal
\((1+i)\). Its conductor-plus-different exponent
is five for these original factors. Consequently
the root number is \(-\nu((1+i))\) on the full
nontrivial tame quotient and is \(-1\) on the
further quotient by that ideal. The direct
trace-zero-line Gauss sum and the complete
self-conjugate conductor justify this sign,
including the old bad places.

Fourier inversion gives the exact four-bin relation.
The simultaneous projective-unit relabeling gives
\(b_1(-z)=b_1(z)\), so the two other bins have the
opposite weight. This cancels the squared tame
product orbit by orbit. The even-depth zero was
already registered in R212. The new part here is
the conductor-one and odd-depth relation, and
its application to the single \(Y\)-slot.

For that application the forward and reversed
complete seeds must both be used before replacing
their product by \((Y/\bar Y)^2\). Their residues
are one for different reasons: the forward
period is the specified target and obeys the
four-bin relation, while the reverse periodization
is zero at every outside ideal. Thus exponent
two removes the actual tame ambiguity; it is
not a choice of an unspecified Teichmuller factor.

The congruence (5) uses the same \(M=CC'\),
the same angular generator and the entire Hecke
divisor sum for all three \(t\)'s. Its proof is
an identity and estimate on fixed Gaussian
numbers. It therefore holds even on a branch
where that particular tangent has not been
realized as an overconvergent modular form.
No such overconvergence is inferred there.

At even depth the main term has valuation
\(r/2+v_p(D_{d,p})\), up to the fixed excluded
primes and any coefficient \(a_n(f)\). At \(n=1\)
this is less than \(r\) at all sufficiently large
even depths whenever \(D_{d,p}\ne0\).
At odd depth it is exactly absent. This proves
the stated equivalence without restricting to
derivatives that are units.

Finally, the fixed ratios between two \(t\)-sequences
satisfy the stronger congruences because their
same original \(D_{d,p}\) terms cancel. This
does not cancel the derivatives belonging to
the two different original curves. The rational
real and imaginary coordinates, and both of
them for a converse, remain part of the
Möbius-convolution statement. No infinitude
of a successful original study prime follows
from these unconditional ratio congruences.
