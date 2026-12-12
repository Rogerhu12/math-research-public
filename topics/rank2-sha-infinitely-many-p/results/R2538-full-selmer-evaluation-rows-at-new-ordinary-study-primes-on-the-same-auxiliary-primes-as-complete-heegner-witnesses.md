# R2538 — Full Selmer evaluation rows at new ordinary study primes on the same auxiliary primes as complete Heegner witnesses

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-12-full-selmer-evaluation-rows-at-new-ordinary-study-primes-on-the-same-auxiliary-primes-as-complete-heegner-witnesses.md)。以下保留全部证明正文。

# Full Selmer evaluation rows at new ordinary study primes on the same auxiliary primes as complete Heegner witnesses

Take $E:y^2=x^3+225$, with CM field $K_0=\mathbf Q(\sqrt{-3})$, and fix the old study data $p,m,q,r$ of the [dyadic ideal-class theorem](../notes/2026-12-12-dyadic-ideal-classes-of-a-full-heegner-witness-at-every-prime-splitting-a-fixed-finite-extension.md). Suppose an admissible maximal field $F_0$ has an original complete two-prime derivative reading of valuation $v<m$. Its discriminant is $-d_0$. Here and below all the quadratic fields described as witnesses have a complete reading of valuation at most $v$ at these same old data.

Fix distinct good primes $\ell_i>5$ split in $K_0$, unramified in $F_0$, and outside the old $Npqr$. These are **new study primes**; the list may be any finite size and their depths $k_i\ge1$ are arbitrary. For each $i$ put $R_i=\mathbf Z/\ell_i^{k_i}$ and choose any two homomorphisms
$$
  \operatorname{Sel}_{\ell_i^{k_i}}(E/\mathbf Q)\longrightarrow R_i,\qquad
  \operatorname{Sel}_{\ell_i^{k_i}}(E^{F_0}/\mathbf Q)\longrightarrow R_i .          \tag{1}
$$
No hypothesis on the primary groups or cyclic-factor lengths of either Selmer group occurs. There is a positive density of good rational primes $L$ at which both maps are the finite localization rows, after choosing the place and generators of the two finite lines. Such $L$ are inert in $F_0$, split in the target CM field $K_0$, and satisfy simultaneously
$$
                     v_{\ell_i}(a_L(E))=v_{\ell_i}(L+1)=k_i.                        \tag{2}
$$
Every sufficiently large $L$ in this set is also split in a genuine complete old witness $F(L)$ with
$$
                |\operatorname{disc}F(L)|\le4\cdot2^hL,\qquad
                     [\mathfrak l_L]=[\mathfrak p_2]^{-h}                          \tag{3}
$$
for a fixed $h$ determined before $L$. Thus (2) supplies true Kolyvagin primes for $F_0$ at each new depth, while (3) is a complete nonzero old reading for a different maximal field. The two actions of $L$ on the fields are opposite.

More generally choose finitely many pairs of rows (1) for each $i$, indexed by $j=1,\ldots,b$. One can take distinct primes $L_1,\ldots,L_b$ realizing all the prescribed rows and exact depths on $F_0$, and a **single** complete old witness split at every $L_j$. At each new choice the eligible primes have positive density after the previous choices are fixed. The final witness has the ideal-class conclusion for the last prime as in (3). The [one-study-prime simultaneous localization theorem](../notes/2026-12-11-simultaneous-full-selmer-localization-and-the-two-marked-euler-operators-at-an-auxiliary-prime.md) treats full Selmer evaluation with marked Euler operators. Here the extra ingredients are independence of the entire finite evaluation extensions at distinct study primes, disjointness from the definite Hecke field detecting complete Hilbert packets, and the single actual old witness with prescribed split places.

## Removing any finite set of good primes from the auxiliary frame support

We require the following extension of the dyadic theorem. Given a seed $F$ and any finite forbidden set $J$ disjoint from $Npqr$ and from any additionally imposed split/inert masks $V$, we may require that its finite Hecke field be unramified at $J$ as well as at all divisors of $|\operatorname{disc}F|$. As usual the masks in $V$ preserve unramified types of the seed. No condition on the splitting behavior of $J$ in the seed is necessary.

At a good prime $s$, put $\epsilon=(\operatorname{disc}F/s)\in\{0,\pm1\}$, and let $A_j=a_{s^j}(E)$, $A_{-1}=0$. In a closed dyadic prime-power shell belonging to the seed, omitting the maximal-order test at $s$ sums all optimal-conductor exponents from zero through $e=v_s([\mathcal O_F:\mathbf Z[\alpha]])$. Its full ring-class transfer factor is precisely
$$
                                  A_e-\epsilon A_{e-1}.                              \tag{4}
$$
In fact the first conductor packet contributes $a_s-(1+\epsilon)$ because there are $1+\epsilon$ horizontal neighbors, all full-orbit translates. The degree down to that first packet is $s-\epsilon$. The second packet thus has scalar $a_s(a_s-1-\epsilon)-(s-\epsilon)$, and each later transfer follows $u_{j+1}=a_su_j-su_{j-1}$. These initial values show $u_j=(A_j-\epsilon A_{j-1})-(A_{j-1}-\epsilon A_{j-2})$ for $j\ge1$, using $A_{-1}=0$ in the first difference. Their sum together with $u_0=1$ proves (4). Full Hilbert and all other coprime conductor traces and cyclic derivatives commute with this calculation modulo $p^m$.

Start with a generator $\alpha$ of a positive power of the selected dyadic prime. First raise it to a common positive power so that $\alpha/\bar\alpha$ is one in every residue component above every prime of $J$ and the seed discriminant. This is possible since $\alpha$ is a unit there, and $\alpha/\bar\alpha$ is never a root of unity. With this preliminary choice, writing $c_t=[\mathcal O_F:\mathbf Z[\alpha^t]]$ gives
$$
                          v_s(c_t)=v_s(c_1)+v_s(t)
$$
at each of these primes. At an unramified prime this follows from the unit binomial expansion in each unramified completion; in the split case the two valuations of the ratio difference are equal. At a ramified prime it is the quadratic-completion argument of the dyadic theorem. All primes concerned exceed five. Since the good coefficient recurrence is invertible modulo $p^m$, there is a period carrying $(A_0,A_{-1})=(1,0)$ back to itself. Specify $v_s(t)$ independently so $v_s(c_t)$ is a multiple of that period. Formula (4) is then one modulo $p^m$ for all these primes, including inert and split ones. At the remaining odd divisors of $c_t$ the usual finite frame removes the whole scalar depth. The proof of the dyadic theorem now gives its identity $\Lambda(U_2^h)=S_{F,m}$ and its propagation unchanged at this level. No place of $J$ has entered the frame support. An output field need not be unramified at a forbidden unframed prime; the unramified assertion here is for the finite Hecke field.

## Faithful evaluation on both CM components of the full finite groups

Write $B=K_0F_0$, a biquadratic field. First fix one $\ell=\ell_i$, $k=k_i$, $R=R_i$. Put $T=E[\ell^k]$, $T'=E[\ell^{k+1}]$, and let
$$
               H=\operatorname{Sel}_{\ell^k}(E/\mathbf Q)
                        \oplus\operatorname{Sel}_{\ell^k}(E^{F_0}/\mathbf Q).
$$
Identify the twist with $E$ over $F_0$ and restrict these classes to $B$. The two summands embed, since $[B:\mathbf Q]=4$ is prime to $\ell$ and restriction-corestriction gives injectivity. After identification they lie in opposite eigenspaces for the automorphism that fixes $K_0$ and acts nontrivially on $F_0$. We thus view their direct sum in $H^1(B,T)$. Use the two $\mathcal O_{K_0}\otimes R$-idempotents to write $T=T_1\oplus T_2$, each free of rank one over $R$.

Both component projections $H\to H^1(B,T_j)$ are injective as maps of $R$-modules. Indeed the automorphism of $B$ nontrivial on $K_0$ and trivial on $F_0$ interchanges the two idempotents and fixes the restricted classes of both rational curves under the chosen twist identification. Vanishing of one projection therefore implies vanishing of the other. The preceding separation by the $F_0$ sign then gives vanishing of the original two classes.

The image of $G_B$ on $T'$ is the full split Cartan $((\mathbf Z/\ell^{k+1})^\times)^2$. The $\ell$-adic CM decomposition splits the ordinary connected and étale characters. At a chosen place over the first CM prime, inertia acts trivially on the étale line and by the cyclotomic character on the connected line by the determinant. This last image is all the units because $B$ is unramified at $\ell$. The opposite CM prime gives the other complete axis. For the CM splitting argument see [Conrad, *Gross–Zagier revisited*, discussion of ordinary CM Tate modules](https://virtualmath1.stanford.edu/~conrad/papers/gzfinal.pdf) and [Serre–Tate, *Good reduction of abelian varieties*](https://wstein.org/papers/bib/Serre-Tate-Good_Reduction_of_Abelian_Varieties.pdf).

The Cartan contains a central scalar with scalar minus one a unit, for example the scalar $2$. The standard cocycle identity for a central element shows that its difference from the identity annihilates $H^1$ of this finite Cartan with coefficients in $T_j$. Thus that $H^1$ is zero. By inflation-restriction each projected module $H$ still restricts injectively to $G_{B(T')}$. The action on $T$ is trivial there. Evaluation on this group has an additive image
$$
                M\subset\operatorname{Hom}_R(H,T_1)\oplus
                                      \operatorname{Hom}_R(H,T_2).
$$
For either component the annihilator in $H$ of the projected image is zero by injectivity. The finite perfect pairing between $H$ and $\operatorname{Hom}_R(H,R)$ then implies that each component projection of $M$ is onto. This pairing is perfect for every finite $R$-module, as is seen on each cyclic factor or by Pontryagin duality after identifying $R$ with the $\ell^k$-torsion in $\mathbf Q/\mathbf Z$. There is no freeness assumption. The Cartan acts on $M$ by its coordinate action, since the restrictions of global cocycles intertwine conjugation with the action on their values. In particular an element acting as $(2,1)$ separates the first coordinate by subtraction, and $(1,2)$ separates the second. Hence
$$
                             M=\operatorname{Hom}_R(H,T).                          \tag{5}
$$

Let $D_\ell/B$ be the finite Galois extension specified by $T'$ and the joint kernel of these restricted evaluations. It is Galois over $\mathbf Q$ as well: $B$ and the division field are normal, the rational and twist classes transform by their respective signs after restriction, and the pair of CM components is allowed to interchange. There is an exact sequence with kernel $M$ and Cartan quotient over $B$. The following stronger independence will be used. **The normal subgroup generated by the inertia groups over $\ell$ in $\operatorname{Gal}(D_\ell/B)$ is the entire group.** Its projection contains the two full Cartan axes just described. Commuting an inertia lift of $(2,1)$ with translations in $M$ puts the whole first translation axis into that normal subgroup by (5), and similarly for the second. The kernel and the quotient are both accounted for. In particular there is no nontrivial Galois quotient unramified over all primes above $\ell$.

At a prime $\ell'\ne\ell$ where $E$ and its twist have good reduction, the division data are unramified, and the finite local conditions on $H$ are unramified. The evaluation field is therefore unramified there. Explicitly, the inertia restriction of each cocycle is cohomologically zero and any coboundary on that inertia is zero since it acts trivially on $T$. These observations apply to every other $\ell_j$. Hence the $D_{\ell_i}$ are **jointly** linearly disjoint over $B$ from each other, also after adjoining any finite Galois extension of $B$ unramified at all the $\ell_i$. Indeed the compositum of the other fields and this last extension is unramified at the chosen $\ell_i$, whereas any intersection is Galois and the preceding normal-generation argument kills it. This argument allows $\ell_i\mid(\ell_j-1)$.

## Selecting the primes and the two finite lines

Apply the first section to the seed $F_0$ with the $\ell_i$ forbidden from the frame level. Let $K$ be the resulting Hecke field enlarged by $K_0$. It is unramified at all the $\ell_i$ and at every divisor of $d_0$. Therefore $F_0\cap K=\mathbf Q$, and $BK$ admits an automorphism trivial on $K$ and nontrivial on $F_0$. The fixed Hecke identity (6) of the dyadic theorem holds at every prime splitting in $K$.

Lift this automorphism to the compositum of $BK$ and all the $D_{\ell_i}$. It is trivial on $K_0$, so its action on each $T'_i$ is diagonal. By joint disjointness and the full Cartan quotients we can adjust those actions independently to
$$
                         \operatorname{diag}(1,-1+\ell_i^{k_i})
                                  \pmod{\ell_i^{k_i+1}} .                          \tag{6}
$$
The trace is $\ell_i^{k_i}$ and the determinant is $-1+\ell_i^{k_i}$ at that precision. On $T_i$ the two Frobenius eigenvalues are $1,-1$. On the twist they are $-1,1$, since the chosen automorphism is nontrivial on $F_0$. At an unramified prime having that Frobenius, finite localization is cocycle evaluation modulo $(\mathrm{Frob}-1)T_i$ (and the analogous quotient on the twist). The rational finite line reads the first CM component, and the twist finite line reads the second.

For any lift with (6), these two finite rows are $R_i$-linear on their respective cohomology groups. Multiplying the lift on the left by a translation over $B(T'_i)$ adds its evaluation directly to the two components: the multiplier acts trivially on both coefficient modules. Formula (5) prescribes the corrections to both rows simultaneously. The correction for every $i$ can be made independently, leaving the action on $BK$ and the matrices (6) unchanged. Chebotarev now gives a positive density of primes with the joint conjugacy class of this element. One may choose the prime over $L$ giving the specified representative and choose generators of the finite lines. Without such choices the rows are identified up to the corresponding changes of bases. The trace, determinant and splitting assertions are invariant, giving (2). The dyadic identity for those very primes gives (3) with a genuine complete reading.

For the assertion about $b$ distinct primes, suppose a current complete old witness $F$ is split at $L_1,\ldots,L_{j-1}$. Start it with masks $V$ at those previous primes. Force its Hecke field to be unramified at all $\ell_i$ and at every divisor of $d_0$, using the arbitrary forbidden set just proved in addition to the current seed's own discriminant. The previous $L_a$ are unramified in $F_0$ and avoid these forbidden primes. Thus this new Hecke field, after adjoining $K_0$, again permits $F_0$ to be inert independently, and the **same** $D_{\ell_i}$ for the original $F_0$ are jointly disjoint as above. The next positive-density choice realizes the next set of rows, and its output witness stays split at all previous primes and is split at the new prime. The old valuation never increases. Induction proves the assertion.

There is also a splitting-table consequence without any new-study row prescriptions. One can choose an infinite sequence of primes so that for every initial segment **every** prescribed split/inert pattern occurs on a genuine complete old witness. For the induction keep one seed for every existing pattern, and use the previous primes as unramified masks for each. In constructing all their Hecke fields forbid the divisors of **all** their discriminants. These forbidden primes avoid the masks. The compositum of the resulting Hecke fields is unramified at the entire discriminant union. It is linearly disjoint from the compositum of the current seeds, since the two ramification supports are disjoint. Choose the next prime completely split in the Hecke compositum and acting as complex conjugation on the seed compositum. Each existing seed supplies the inert continuation of its pattern. Its dyadic output supplies the split continuation preserving its previous pattern. The allowable next primes have positive density at every finite stage, and all reading valuations remain at most $v$.

The input is one complete seed at the old $p$. The freedom of (1)–(2) concerns the complete Selmer groups at arbitrarily many distinct new primes; the complete nonzero Heegner reading furnished by (3) is still at the old $p$. No bound for the dimensions of the groups in (1) follows merely from prescribing these rows.
