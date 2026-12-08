# One pole and two poles in the simultaneous original normalizer projection

Let \(E/\mathbf Q\) be non-CM with nonintegral \(j=J\). Write \(\mathcal P\) for a nonempty finite set of its actual nonsplit-normalizer primes \(p>37\), and \(p^{h_p}\) for any attained nonsplit-normalizer level at \(p\) (so \(h_p\ge1\)). The nonsplit Cartan at the attained level is the group of units in the unramified quadratic algebra over \(\mathbf Z/p^{h_p}\), acting by multiplication. Write \(\chi_p\) for the quadratic quotient character of the actual image, \(X=\langle\chi_p:p\in\mathcal P\rangle\), \(V=X^\vee\), \(t=\dim X\). Every \(\chi_p\) is odd. Thus \(P=\prod p^{h_p}=\Pi(c)\), where \(c\in V\) is complex conjugation and
\[
                  \Pi(v)=\prod_{\chi_p(v)=-1}p^{h_p}\quad (v\in V).
\]
Use multiplicative notation for the elementary abelian groups. A cluster \(P_\chi\) means the product of all the levels with this *same* observed character.

Let \(T\) be the squarefree product of the prime poles of \(J\). By a single quadratic twist take \(E_0\) multiplicative at all these poles, and remove scalar inertia of order two at the potentially good primes \(\ell\ge5\). Indeed take the product of the \(\ell^*=(-1)^{(\ell-1)/2}\ell\) at which the required twisting character must be ramified (including additive potentially multiplicative poles). Each factor is unramified at every other odd prime and at two. The local unramified ambiguity leaves these properties unchanged. Scalar twisting preserves every actual normalizer level and quotient. All the poles are primes \(q\ge 2p-1\) for every \(p\in\mathcal P\); in particular none are 2 or 3. With \(N=N(E_0)\) put
\[
   N=N_0 T,\quad M_0=\prod_{\ell\mid N_0}\ell^{\lceil v_\ell(N_0)/2\rceil},
   \quad M=M_0T,\qquad
   G(x)=\max_{1\le a\le\lfloor x\rfloor}2^{\omega(a)}\sqrt a,
\]
where an empty maximum is zero and \(\omega(1)=0\). Here \((N_0,T)=1\) and \(M_0\le\sqrt{6N_0}\): at every retained potentially good prime \(\ell\ge5\) the conductor exponent is two. Indeed the remaining non-scalar tame inertia has order 3, 4 or 6. In the positive-contact notation \(U=\prod_{\ell\ge5,\ v_\ell J>0,\ 3\nmid v_\ell J}\ell\) and \(R=\prod_{\ell\ge5,\ v_\ell(J-1728)>0,\ 2\nmid v_\ell(J-1728)}\ell\), one has \(N_0\mid2^8 3^5(UR)^2\). This follows from tame reduction: special \(j=0\) with non-scalar inertia has \(3\nmid v_\ell J\), and special \(j=1728\) with order four has \(2\nmid v_\ell(J-1728)\) (use \(J=c_4^3/\Delta,\ J-1728=c_6^2/\Delta\)); the exponents at 2 and 3 satisfy the usual conductor bounds.

At a pole each \(\chi_p\) is unramified. Write \(e_q\in V\) for simultaneous Frobenius evaluation there. The integer \(q\bmod p^{h_p}\) equals the sign \(\chi_p(q)\). In fact at \(q\ne p\) the Tate representation has unipotent inertia, whose image in the finite normalizer at level \(p^{h_p}\) is trivial: a nonidentity unipotent cannot be multiplication by an unramified algebra element on this free rank-one module, since it fixes a primitive vector; nor can it be outer since its trace is 2. A Cartan Frobenius fixing the Tate subgroup as a line is scalar: the image of a primitive generator, which is a unit in the unramified quadratic algebra, is an ordinary scalar multiple of that generator. The comparison of its Tate diagonal entries \(q,1\) up to a common unramified sign gives \(q=1\bmod p^{h_p}\). An outer Frobenius has trace zero, giving \(q=-1\bmod p^{h_p}\). At \(p\) the attained residual image forces potential good supersingular reduction, so \(p\) is never a pole. Finally the two smallest positive possibilities \(q=1,p-1,p+1\) are not primes for \(p>37\). This proves the pole assertions, including their common character signs.

## 1. A signed inequality for every target evaluation

For \(T'\mid T\) put \(e(T')=\prod_{q\mid T'}e_q\). Then
\[
 \boxed{\quad
    \text{for every }v\in V\text{ there exists }T'\mid T
     \text{ with }\Pi(v e(T'))\le G\!\left(\frac{M_0T}{6T'}\right).
       \quad}                                                        \tag{1}
\]
More precisely the right hand side can be taken to be \(2^{\min(t,\omega(m))}\sqrt m\) for an actual integer \(m\le M_0T/(6T')\), prime to \(T\).

Here we use the potential-good local lemmas of the [integral fourth-root result](./R2119-a-fourth-root-conductor-bound-for-every-integral-rational-invariant.md) and of the [integral simultaneous signed projection](./R2119-one-fourier-coefficient-bounds-all-attained-integral-cartan-depths.md). Their hypotheses at each potentially good place are local. For clarity, their content and their use in the presence of genuine poles are as follows.

All \(E_0^\xi,\ \xi\in X\), have the same conductor at each potential-good place, with common exact inertial type away from the residue characteristic 2 or 3 exceptional reductions covered by the same local lemmas. In fact inertia characters agree as unordered ordinary characters there as well. The complete Weil representations are equal at inactive bad places. The only possible active bad places \(\ell\) of potential-good reduction, where some such twist changes the Weil representation, have \(\ell=1\bmod4,\ \ell^2\Vert N_0\), tame inertia of order four, ordinary good special fibre with invariant 1728; in particular \(\ell\notin\mathcal P\). At these places every \(F_\ell^k\sigma\), \(\sigma\) in inertia and \(k\ge1\), has nonzero integral half-trace of absolute value at most \(\ell^{k/2}\). Indeed for \(F_\ell\) its two eigenvalues on inertia lines are \(A\pm iB\) with \(A,B\) rational integers, \(A^2+B^2=\ell\). Ordinary reduction gives a quotient which is not a root of unity. Multiplication of the \(k\)th powers by conjugate fourth roots preserves the asserted integrality, bound and nonvanishing. At every good \(\ell\), the usual integral \(a_\ell\) satisfies \(|a_\ell|\le2\sqrt\ell\). For either such probe at \(\ell\ne p\), a negative \(\chi_p\) forces the full \(p^{h_p}\) to divide the trace, hence also its half when that is integral. At a good attained prime \(p\), supersingularity gives \(a_p=0\).

At every pole a twist in \(X\) is unramified, leaves the conductor exponent one, and can interchange split and nonsplit multiplicative reduction. Write \(f_\xi\) for the normalized newform of \(E_0^\xi\) of common level \(N\). Non-CM implies distinct twists are not rationally isogenous, since a nonzero geometric endomorphism of \(E_0\) cannot have a negative Galois sign. The newforms are therefore linearly independent. For our specified \(v\) take the nonzero differential represented by
\[
                      \sum_{\xi\in X}\xi(v)\, f_\xi(z/M)
\]
on \(X(M)\); \(N\mid M^2\) gives the indicated level. Here \(M\ge3\). The principal group has equal widths \(M\), no projective elliptic points, and \(2g-2=c_M(M/6-1)\) with \(c_M\) cusps. Hence for some cusp matrix \(\gamma\) and \(1\le n\le\lfloor M/6\rfloor\) the \(n\)th coefficient is nonzero. Otherwise the differential would have at least \(c_M\lfloor M/6\rfloor>2g-2\) zeros counted with multiplicity.

Let \(n_0\) denote the prime-to-\(N\) part of \(n\) and \(k_\ell=v_\ell(n)\). In the normalized cusp product the finite matrix is \(b_\ell=a(n/M)\gamma^{-1}a(M)\), \(a(y)=\mathrm{diag}(y,1)\), so \(\det b_\ell=n\). The product outside \(N\) contributes \(a_{n_0}(f_1)\xi(n_0)/n_0\), with \(a_{n_0}(f_1)\ne0\). The normalized Whittaker functions at each inactive bad place agree. At an active potentially good place with \(k_\ell=0\) their values also agree: in the common finite principal series induced by the inertia pair the translated newvector lies on the unique split-diagonal invariant line, the nontrivial upper-unipotent character has multiplicity one, and evaluating the functional at that line gives \(W_\xi(a(n))=1\). For \(k_\ell>0\) write the local value as a function on \(X_\ell=\operatorname{res}_\ell X\). Its finite Fourier support lies in the evaluations of the coset \(F_\ell^{k_\ell}I_\ell\): twisting by the unramified quadratic \(\nu\), if it lies in \(X_\ell\), multiplies it by \(\nu(\det b_\ell)=(-1)^{k_\ell}\). The unramified characters annihilate exactly the inertia image, giving that coset. These are precisely the finite-factor and normalization arguments of the cited integral signed projection. They apply without dividing by a local value at \(b_\ell\).

The additional factor at a true pole \(q\) is exact at *every* cusp and exponent. Since the local twist is unramified, normalized Whittaker newvectors are related by
\[
          W_{\xi,q}(b_q)=\xi_q(\det b_q) W_{1,q}(b_q)
                         =\xi(q)^{k_q}W_{1,q}(b_q).
\]
This holds for Steinberg and its unramified twist, even if \(q\nmid n\). In particular there is no additional cusp sign coming from the unit direction. The normalized global product is the one in Assing–Corbett, [Propositions 3.1, 4.1 and (24)–(28)](https://link.springer.com/article/10.1007/s00605-021-01537-5).

Expand the active non-pole factors in finite Fourier characters. The nonzero global coefficient implies that some term survives the signed sum over \(X\). Thus, as simultaneous evaluations in \(V\),
\[
 v=e(T')\,\operatorname{ev}(n_0)
       \prod_{\ell\mathrm{\ active\ potentially\ good},\,\ell\mid n}
                 \operatorname{ev}(F_\ell^{k_\ell}\sigma_\ell),
 \qquad T'=\prod_{q\mid T,\ k_q\ \mathrm{odd}}q                       \tag{2}
\]
for certain actual \(\sigma_\ell\in I_\ell\). For the good factor keep only the primes to odd exponent. At each of them \(a_\ell\ne0\), since the Hecke recursion makes \(a_{\ell^{2a+1}}\) divisible by \(a_\ell\). In particular a good attained \(p\) never enters this factor. Retain a linearly independent subset of the evaluations on the right after deleting \(e(T')\), expressing their same product \(ve(T')\). There are at most \(\min(t,\omega(m))\) retained places, for \(m=n/\prod_{q\mid T}q^{k_q}\). Each \(p\) counted in \(\Pi(ve(T'))\) is negative on at least one retained factor. Its full odd prime power divides the corresponding nonzero integer, the ordinary good trace or the active half-trace. Thus \(\Pi(ve(T'))\) divides the product of these integers in absolute value. Hasse at the good places and the half-trace bounds at the active places give \(2^{\min(t,\omega(m))}\sqrt m\). Finally \(m\le n/T'\le M_0T/(6T')\). This proves (1) with the asserted refinement.

## 2. A single pole

Suppose \(T=q\) and put \(A=G(M_0q/6)\), \(B=G(M_0/6)\). Write \(P_+(q),P_-(q)\) for the split and inert products; an empty product is 1. Formula (1) gives, simultaneously for every \(v\),
\[
                    \Pi(v)\le A\quad\hbox{or}\quad\Pi(ve_q)\le B.    \tag{3}
\]
Taking \(v=c\) gives \(P\le A\) or \(P_+(q)\le B\). In the second case \(P_-(q)\mid(q+1)/2\), since all its factors are odd. In particular
\[
 P\le\max\{G(M_0q/6),\ (q+1)G(M_0/6)/2\}.
\]
The split product also divides \((q-1)/2\) by the local Tate signs. If \(P_+(q)>G(M_0/6)\), then for every \(\varepsilon>0\),
\(P\ll_\varepsilon(M_0q)^{1/2+\varepsilon}\). Here and below \(2^{\omega(a)}\ll_\varepsilon a^\varepsilon\), since factors with \(\ell^\varepsilon<2\) make a bounded total contribution.

There is a restriction even when \(P_+(q)=1\). If a single cluster \(P_\chi>A\), every \(v\) with \(\chi(v)=-1\) must use the second alternative in (3). Since \(B\le A\), necessarily \(\chi(q)=-1\); otherwise such \(ve_q\) would still count \(P_\chi\). These \(ve_q\) run over all of \(\ker\chi\). Every other distinct observed character takes the negative sign on exactly half of \(\ker\chi\), as its restriction is nontrivial. Multiplying (3) over this kernel when \(t\ge2\) gives
\[
                     P/P_\chi\le G(M_0/6)^2.                         \tag{4}
\]
When \(t=1\) the left side is 1 and the forced second alternative at \(v=c\) gives \(B\ge1\). Hence (4) is valid there too. In particular the total of *all other characters*, independent of the size of the pole \(q\), is \(O_\varepsilon(N_0^{1/2+\varepsilon})\), even when the exceptional cluster is arbitrarily large. This applies without a CM companion or an observation-loss integer.

The alternate evaluation in (3) also improves the pole exponent when several large inert clusters occur together. If \(B<1\), the second alternative in (3) is impossible because every \(\Pi(w)\ge1\), so \(P\le A\). Suppose \(B\ge1\). Let \(\chi_1,\ldots,\chi_s\), \(s\ge2\), be any linearly independent subset of the observed characters such that \(\chi_i(q)=-1\) and \(P_i=P_{\chi_i}>B\) for every \(i\). For each \(i\) choose \(v_i\in V\) taking the positive sign on \(\chi_i\) and the negative sign on the other \(s-1\) selected characters; independence makes this prescription consistent, without prescribing any other signs. Then \(\Pi(v_i e_q)\ge P_i>B\), so (3) gives \(\prod_{j\ne i}P_j\le\Pi(v_i)\le A\). Multiplication over \(i\) yields
\[
                    \prod_{i=1}^s P_i\le A^{\,s/(s-1)}.
\]
In particular any three distinct observed characters are independent: all are odd, so their product cannot be trivial; no pair of distinct nontrivial characters is dependent. Any three inert clusters exceeding \(B\) therefore have product \(O_\varepsilon((M_0q)^{3/4+\varepsilon})\) regardless of the other fields, whereas the common local Tate sign alone makes their product divide \((q+1)/2\). More generally, **if the entire set of distinct observed characters is linearly independent**, the same \(v_i\) can be chosen negative on *all* observed characters except \(\chi_i\). Hence \(P/P_i\le A\), and multiplication over the selected \(i\) gives \(P^{s-1}\le P^s/\prod_iP_i\le A^s\). This last bound for the entire \(P\) needs no size or pole-sign restriction on the unselected clusters. The choices \(s=2\) and \(B<1\) cause no limiting interpretation; at \(s=2\) the stated power of \(A\) is two, and the preceding \(B<1\) bound is already stronger.

For a fixed observed \(\chi\) split at this sole pole there is also a divisor-function-free estimate. Let
\[
 D(N_0)=\prod_{\ell^{2a}\Vert N_0}\ell^a
             \prod_{\ell^{2a+1}\Vert N_0}\ell^a(\ell+1)/2,\qquad
             H=\lfloor D(N_0)(q+1)/12\rfloor .
\]
The empty product in \(D(1)\) is 1. Then \(P_\chi^2\le4H\). Indeed the two forms for \(1,\chi\) have the same full local representation at the pole. If any potential-good place distinguishes them, the degree-one nonzero integral half-trace there gives \(P_\chi\le\sqrt\ell\). Since \(\ell^2\mid N_0\), \(\ell\le\sqrt{N_0}\le D(N_0)\). As \(q\ge2\min\mathcal P-1\ge81\), one has \(4H\ge D(N_0)\). Otherwise all bad local parameters agree. The original-level short cusp test in §3 of the cited integral fourth-root result applies verbatim to these two forms: equality of the good prime coefficients up to \(H\) implies equality of all cusp coefficients up to that index by the normalized Whittaker product, including at this split pole. On \(X_0(N)\) the index-to-cusp quotient is \(D(N_0)(q+1)/2\). Valence would then force the forms equal, contrary to non-CM. A distinguishing good prime \(\ell\le H\) has \(\chi(\ell)=-1,\ a_\ell\ne0\) and is different from every attained \(p\). Its trace is divisible by \(P_\chi\), giving the claimed bound.

## 3. Two poles

Suppose \(T=q_1q_2\) with \(q_1\ne q_2\). Write \(A_{12}=G(M_0q_1q_2/6),\ A_j=G(M_0q_j/6),\ B=G(M_0/6)\), and let \(P_=(q_1,q_2)\) be the product over characters having the same sign at the two poles (with their full observed prime-power weights). Applying (1) to \(c\) proves at least one of
\[
  P\le A_{12},\qquad P_+(q_1)\le A_2,\qquad
  P_+(q_2)\le A_1,\qquad P_=(q_1,q_2)\le B.                         \tag{5}
\]
Thus if both one-pole split products exceed the displayed opposite-pole limits and the equal-sign product exceeds the support-only limit, all the attained levels simultaneously satisfy \(P\ll_\varepsilon(M_0q_1q_2)^{1/2+\varepsilon}\). The products in (5) include different quotient fields without replacing them by a single sign. The proof also gives (1) with each of the four translates at every evaluation \(v\). This concerns the pole factorization of the original *same* invariant, and does not require an inferred integral lift. The bounds depend on \(N_0\) and on the actual poles, so the argument leaves the absolute uniformity question open.


## Verification record

The full source, including the independent-cluster refinement, is immutable Git blob `600183d4de906c063897901b9ce23db3d25eb0e9`. Root and global independently read the all-cusp argument and the exact prime-power divisibility at the poles. The local potential-good inputs are used in their already proved form; the added Steinberg factor is the unramified character evaluated on the determinant $n$ at every cusp. The one-pole kernel product, the cases $t=1$ and $G(M_0/6)<1$, the selected versus all-independent character quantifiers, and the four two-pole products were checked separately. Assing–Corbett's normalized formula (24)–(28) and Proposition 4.1 were directly checked against the primary text. The remaining conductor and pole dependence is explicit.
