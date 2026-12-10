# The exact CM space of the centered first moments and their 108 old coordinates

Use $K=\mathbf Q(\sqrt{-3})$, $\delta=\sqrt{-3}$, the original rigidified sections $C,B$ on $E_1$ for the arithmetic curve $E_{225}$, and the signed old action $\rho$ at level $180$. Keep $w_c,D,F,g_p,r=p+1$ and the complete rows $M_{L,c}, E_{L,c}$ of [the weight-two Hecke descent](2026-12-10-the-full-weight-two-hecke-descent-and-the-exact-minus-p-component-of-the-primitive-first-moment.md). A quaternion means $Q(\alpha,\beta)$ for $(\alpha,\beta)\in\mathcal O_K^2$, with norm $NQ=N_K\alpha+N_K\beta$. The subscript $c$ runs over $(\mathbf Z/180)^\times$. The prime $p$ is good and inert and outside fixed finite exclusions.

For every even $L$ the centered, integral first moment at *all* Fourier indices is itself a classical weight-two form with CM by $K$, of level dividing
$$
                              N_0=3\cdot180^2 .
$$
For odd $L$ there is only an explicit $p$-degeneracy of the preceding even row. The full normalized $p$-adic limit is in the same fixed tame CM space. Its old residue expression has 108 possible coordinates. We identify the coordinate giving the original derivative with its exact marking.

## An inert spherical identity on the entire evaluation functional

Write $\operatorname{ev}$ for evaluation at $(O,O)$ on the complete tensor section space $\mathcal H=H^0(E_1^2,L\boxtimes L)$, with $L=\mathcal O(90[O])$. For every sufficiently large inert prime $\ell$,
$$
 \frac1{12}\sum_{\substack{NR=\ell^2\\R\ {\rm primitive\ at}\ \ell}}
          \operatorname{ev}\,\rho((R/\ell)^{-1}\bmod180)
                       =-(\ell+1)\operatorname{ev}.                 \tag{1}
$$
Indeed the twelve left unit multiples represent the same line and give the same evaluation. For each primitive line the actual graph operator is $-\rho((R/\ell)^{-1})$ by [the phase calibration](2026-12-10-the-exact-level-one-hundred-eighty-action-and-the-sign-of-every-old-quaternion-graph.md). On a pure tensor $R_1\otimes R_2$ its evaluation is
$$
     \ell^{-1}\sum_{x\bmod\ell}
                   R_1(x/\ell)R_2(\vartheta x/\ell)
$$
in the rigid frames. Sum over the full set of norm-minus-one slopes $\vartheta\bmod\ell^2$. At $x=0$ this gives $(\ell+1)R_1(O)R_2(O)$. If $x\ne0$ fix the reduction of $\vartheta$ modulo $\ell$ and sum over its $\ell$ principal lifts. Incrementing the lift by the generator $(1+\ell\delta)/(1-\ell\delta)$ changes the second argument by an integral period congruent to $2\delta\vartheta x$ modulo $\ell$. Its multiplier is the additive character furnished by $d[2\delta\vartheta x,\vartheta x]/2$ on the cyclic lifts, where $d=90$ and $[\, ,\,]$ is the integral area pairing. It is nontrivial: $[\delta y,y]$ is a fixed unit away from $2,3$ times $N_Ky$, and the norm of $y=\vartheta x$ is nonzero modulo the inert prime. The lift sum is zero. Pure tensors span $\mathcal H$, proving (1) on every old test, including the tests after any fixed old intertwiner.

For this step $\ell$ is independent of the study marking. In the following argument it is permitted to put $\ell=p$.

## A fixed Hecke identity and the CM type

Recall that the $q^n$ coefficient of $E_{L,c}$ is
$$
 \frac1{12}\sum_{NA=n}\ \sum_{\substack{NQ_0=p^L\\Q_0\ {\rm primitive}}}
                    j_L(Q_0)\,w_c(AQ_0),
$$
where $j_L$ uses the right kernel of $Q_0$. The rank-four integral lattice giving the theta functions in this series is the orthogonal sum of two copies of $180\mathcal O_K$ with form $N_K$. Its bilinear Gram matrices are $180^2$ times a Gram matrix of $A_2$. The level of its discriminant form is $3\cdot180^2$ by inversion of that Gram matrix. For even signature the finite Weil representation is trivial on the corresponding principal congruence subgroup; the integral exponents also give translation by one, hence the individual theta functions here belong to $M_2(\Gamma_1(N_0))$. See [Bruinier and Stein, §2, equation (2.7)](https://www.mathematik.tu-darmstadt.de/media/algebra/homepages/bruinier/publikationen/weil5.pdf).

For $n>0$ prime to an inert $\ell$ as in (1) one has
$$
                 [q^{\ell^2 n}]E_{L,\ell c}
                        =-\ell [q^n]E_{L,c}.                        \tag{2}
$$
For this factorization only the left variable $A$ changes. An $\ell$-primitive $A$ of norm $\ell^2n$ is a product $R A'$ with $R$ primitive of norm $\ell^2$ and $NA'=n$, in exactly twelve ways. This is the right-kernel factorization of the Hecke descent applied to its adjoint; $A'$ is invertible at $\ell$. An imprimitive $A$ is precisely $\ell A'$ and is counted once. For fixed $A',Q_0$, if $t=A'Q_0/c\bmod180$ lies in $S_0$, the pullback law gives
$$
 \rho\big(((R/\ell)t)^{-1}\big)
        =\rho((R/\ell)^{-1})\rho(t^{-1}).
$$
Apply (1) to the full section $\rho(t^{-1})(C\otimes B-B\otimes C)$. If the normalized residue is outside $S_0$, every term remains outside and the extended weight is zero. The primitive sum gives $-(\ell+1)$ times the original evaluation. The scalar $\ell A'$ contributes it once. This proves (2), also when $\ell=p$: the right variable and all its integer labels remain fixed in this calculation. The zeroth Fourier coefficient vanishes by the norm condition modulo $180$.

Let $(\sigma_u\mathbf f)_c=f_{uc}$. The tame Fourier formula for $T_{\ell^2}$ extracts the coefficient with index $\ell^2 n$ when $\ell\nmid n$. A fixed finite initial set of Fourier coordinates separates $M_2(\Gamma_1(N_0))$. Therefore for every inert $\ell$ larger than that fixed index bound, (2) implies the characteristic-zero identity
$$
                  T_{\ell^2}\sigma_\ell\mathbf E_L
                                  =-\ell\,\mathbf E_L.               \tag{3}
$$
The bound is independent of $L$ and $p$. The Hecke and diamond formulas are those in [Diamond and Im, Modular forms and modular curves](https://wstein.org/edu/Fall2003/252/references/diamond-im/Diamond-Im-Modular_forms_and_modular_curves.pdf).

Diagonalize the finite action of the $\sigma_u$ and the tame Hecke operators away from $N_0$. On a nonzero newform component write $\varepsilon$ for the character of the index permutations, $\chi_f$ for the nebentype and $a_\ell(f)$ for the trace. The Hecke recurrence and (3) give
$$
              a_\ell(f)^2
                    =\ell(\chi_f(\ell)-\varepsilon(\ell)^{-1}).     \tag{4}
$$
All the coefficient fields and character values belong to one fixed number field. At sufficiently large $\ell$ it is unramified, and each nonzero difference of the finitely many character values is a unit. Its product with $\ell$ cannot be a square there. Thus $a_\ell(f)=0$ and $\varepsilon(\ell)\chi_f(\ell)=1$ for every sufficiently large inert $\ell$. The Eisenstein traces, sums of a root of unity and $\ell$ times a root of unity, cannot be zero. The retained systems are cuspidal and agree with their twists by $\chi_K$ at all sufficiently large primes, since the split-prime twist leaves the trace unchanged. Strong multiplicity one and the self-twist criterion give precisely forms with CM by $K$ among the possible systems. This characterization is due to [Ribet, Galois representations attached to eigenforms with Nebentypus, §4](https://doi.org/10.1007/BFb0063943). Moreover $\varepsilon\chi_f=1$ as a full Dirichlet character. Indeed by Dirichlet's theorem it is trivial on the entire inert coset at the common modulus. Every element in the split subgroup is a product of two elements of that coset.

In particular, using (3) at the study prime, for every actual $\mathbf E_L$ one has
$$
                \sigma_p U_p^2\mathbf E_L=-p\,\mathbf E_L .
                                                                    \tag{5}
$$
On every retained tame system $T_pf=0$ and $\sigma_p\langle p\rangle f=f$. The tame Fourier formula gives $U_pf=-p V_p\langle p\rangle f$, and $U_pV_p=1$ gives (5), including all fixed tame multiplicities.

## The centered correction and the entire signed limit

Choose each $j_L$ in the symmetric interval of length $p^{L-1}$ about zero. Above a centered index $j_0$ modulo $p^{L-b-1}$ its $p^b$ lifts are exactly
$$
    j_0+p^{L-b-1}k,\qquad
    -(p^b-1)/2\le k\le(p^b-1)/2.
$$
Their ordinary integer sum is $p^b j_0$. In the proof of the previous weight-two descent this was the only reduction modulo $p^{L-1}$ needed when collecting the imprimitive factorizations. Therefore one has literal equalities of coefficient sequences
$$
                M_{L,c}=E_{L,c}-p V_p E_{L-1,c/p},\qquad E_{1,c}=0 .
                                                                    \tag{6}
$$
The comparison with the local logarithm $U_p^LS_c$ still has the precision $p^{L-1}$.

The definition of $E_{L,c}$ gives support only at $n$ with $p^L n=c^2\bmod180$, hence $(n,30)=1$. When $L$ is odd this support has $\chi_K(n)=-1$. At such $n$ the coefficients of every newform with CM by $K$ vanish: some inert prime must occur to an odd exponent. A nonidentity tame degeneracy $V_s$ has $s$ supported on $2,3,5$ and gives no coefficient at these indices either. Since these forms span the possible systems in $\mathbf E_L$, we obtain for every $h\ge1$
$$
 E_{2h-1,c}=0,\qquad M_{2h,c}=E_{2h,c},\qquad
 M_{2h+1,c}=-p V_p E_{2h,c/p}.                                    \tag{7}
$$
In particular the even finite rows of integer labels already belong to the fixed tame CM space before any normalization or limit.

Write $\mathcal T=\sigma_p U_p^2$. Then the full limit
$$
 \mathbf V_p=\lim_{h\to\infty}(-p)^{-h}\mathcal T^h\mathbf S
             =\lim_{h\to\infty}(-p)^{-h}\sigma_p^h\mathbf E_{2h}
                                                                    \tag{8}
$$
exists in the coefficient supremum norm and belongs to the fixed tame CM space at level $N_0$ together with its fixed $c$-index space. To check convergence put $\mathbf e_h=\sigma_p^h\mathbf E_{2h}$. The marked logarithm gives $\mathcal T^h\mathbf S-\mathbf e_h\in p^{2h-1}\mathcal O_{K,p}[[q]]$ componentwise. The operator $\mathcal T$ is bounded by one on these coefficient sequences, while $\mathcal T\mathbf e_h=-p\mathbf e_h$ by (5). Thus $\mathbf e_{h+1}+p\mathbf e_h$ has coefficients divisible by $p^{2h-1}$. Successive normalized differences have valuation at least $h-2$ uniformly on the whole expansion, proving (8). The same complete old space is closed in this norm because it is finite dimensional.

The unextracted input itself has a fixed-weight interpretation in Serre's space of $p$-adic modular forms. Take $m_j=(p^2-1)p^j$. In the coefficient supremum norm
$
            T_{c,m_j}/m_j\ \longrightarrow\ (\log_p g_p)S_c .
                                                                    \tag{8a}
$
For a local unit $x=\alpha\beta$, subtract the conjugate monomial using the exact antisymmetry of the old weight. Then $(x^{m_j}-\bar x^{m_j})/m_j$ differs from $\log_p(x/\bar x)$ by an element of valuation at least $j+2$. A nonunit monomial divided by $m_j$ has valuation at least $m_j-j$. These estimates are uniform in the Fourier index because finite summation preserves each lower bound. The constant test vanishes by the same conjugation. The classical weights $2m_j+2$ converge to two in weight space and the tame level stays fixed. This proves the assertion in Serre's sense and gives the normalization in (8a). A uniform bound on a strict neighborhood would require additional information beyond (8a).

## The norm-one support of the fixed binary expansion

Each weight-two primitive CM form in this space comes from an ideal character of $K$ of infinity type $(1,0)$ upon choosing the given complex embedding. Its conductor $\mathfrak f$ satisfies $3N_K\mathfrak f\mid N_0$. At $2$ and $5$ there is a single inert place, and at $3$ a single ramified place, so $\mathfrak f\mid180\mathcal O_K$. Class number one gives $\psi((\alpha))=\alpha\eta(\alpha)$ on the old units, for a character $\eta$ of $(\mathcal O_K/180)^\times$ with $\eta(e)=e^{-1}$ for $e\in\mu_6$. The nebentype is $\chi_f(c)=\chi_K(c)\eta(c)$ on rational units. Using the index character found after (4), and retaining only indices coprime to $30$ as required by support, one obtains a function $L_p$ on $(\mathcal O_K/180)^\times$ such that
$$
 (\mathbf V_p)_c(q)=\frac{\chi_K(c)}6
      \sum_{(\alpha,30)=1}\alpha L_p(\alpha/c\bmod180)q^{N_K\alpha},
 \qquad L_p(ea)=e^{-1}L_p(a).                                      \tag{9}
$$
The $\frac16$ counts the six generators of each ideal. Tame degeneracies of index greater than one vanish on the retained indices. At indices meeting $30$ both sides are zero. Exactly the same argument represents every finite row $\sigma_p^h\mathbf E_{2h}$; denote its function by $L_{p,h}$. Thus (9) also describes the finite, unnormalized rows.

Set $\mathcal N=\ker(N:(\mathcal O_K/180)^\times\to(\mathbf Z/180)^\times)$. Both $L_p$ and $L_{p,h}$ are supported on $\mathcal N$ and are unique. For any unit residue $a$ choose two generators $\alpha_i\equiv a\bmod180$ of ideals of distinct split rational prime norms. They exist by the prime ideal theorem in ray classes: the prime ideals of residual degree two are negligible, and a principal generator in the desired ray class can be changed by a sixth root of unity to give the specified residue. At $c=1$ the two prime coefficients in (9) are
$$
        \alpha_i L_p(a)+\bar\alpha_i L_p(\bar a)\qquad(i=1,2).
$$
Their two rows are independent, since proportionality would identify the nontrivial divisors of $\alpha_i/\bar\alpha_i$ at two distinct rational primes. If $a=\bar a$ the same equations still determine that one coordinate. This proves uniqueness; actual coefficients in $\mathbf Q_p$ determine values in $K_p$ by these equations. The normalized limit has support only at $n=1\bmod180$ when $c=1$, as does $\sigma_p^h\mathbf E_{2h}$. If $N_Ka\ne1\bmod180$, both prime coefficients vanish, proving the asserted support. The two determining auxiliary primes for each $a$ may be fixed once for all study primes. For the finite rows the same equations use rational integer-label coefficients and give values in $K$.

The three local norm kernels modulo $4,9,5$ have orders $6,18,6$. At the two unramified places the unit norm is surjective. Modulo $9$ there are $54$ units in $\mathcal O_K/9$ and their norms are precisely $1,4,7$: the norm is one modulo $3$, and rational-unit squares give all three residues. Hence $|\mathcal N|=648$. Sixth roots of unity act freely, leaving $108$ coordinates with the specified equivariance in (9). This count arises from the norm-one group at level $180$.

Finally the coefficient of $q^1$ at $c=1$ in (9) is $L_p(1)$. The characteristic-zero calibration in the Hecke descent gives
$$
              L_p(1)=-\frac{24D(p+1)}{p\delta}F'(0).                \tag{10}
$$
For any fixed split auxiliary prime $\ell_0=\alpha_0\bar\alpha_0$ with $\alpha_0=1\bmod180$, its coefficient in every finite row at $c=1$ equals $(\alpha_0+\bar\alpha_0)$ times its first coefficient, in characteristic zero. Equations (8)–(10) identify the arithmetic scalar remaining in the usual-primary question. Its $p$-adic value is a limit of the indicated actual centered integer-label rows. The prime-to-$p$ auxiliary coordinates determining the binary form are fixed, while the convergent sequence at those coordinates still depends on $p$. Nonvanishing of (10) for infinitely many study primes has not been established.
