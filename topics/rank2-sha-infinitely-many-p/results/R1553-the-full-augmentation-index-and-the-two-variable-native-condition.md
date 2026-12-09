# R1553 — The full augmentation index and the native local smallness

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-09-the-local-index-and-the-native-smallness-inside-the-full-two-point-augmentation-condition.md)。以下保留全部证明正文。

# The local index and the native smallness inside the full two-point augmentation condition

Take the fixed function $W(P,R)=G(P+R)-G(P)$ on $E^2$, where $E:y^2=x^3+225$ and $G$ has the original primitive level-$90$ residues. Use the full old ray, old coefficient field $F$, fixed finite set $S$, and torsion markings of [the full two-point criterion](../notes/2026-12-09-a-fixed-function-of-two-division-points-and-the-integral-augmentation-condition-on-the-full-ordinary-fields.md). We compute the size of its integral linear condition and distinguish the positive valuation of the native projection from that of one value of $W$.

For a single good split prime $p=\pi\rho$, let $\widetilde L_n=F(E[\rho^n])$, $D=[\widetilde L_n:F]=(p-1)p^{n-1}$, and let $\tau$ generate the full cyclic group, with wild generator $1+\rho$. At a place $v$ of $F$ write $\Lambda_v=\mathcal O_{\widetilde L_n,S}\otimes_{\mathcal O_{F,S}}\mathcal O_{F,v}$ for the semilocal integral algebra (using completed local integers) and $U_v=\ker(\operatorname{Tr}_{\widetilde L_n/F}:\Lambda_v\to\mathcal O_{F,v})$. Normalize valuation by $v(p)=1$ at both split markings. The old field is split at these places. For $s\ge1$ one has
$$
 \operatorname{length}_{\mathcal O_{F,v}}\big(U_v/(\tau-1)^s\Lambda_v\big)
   =
 \begin{cases}
      (s-1)(n-1),&v\mid\pi,\\
      s(n-1),&v\mid\rho.
 \end{cases}                                                        \tag{1}
$$
These indices are for the full integral orbit lattice over one base embedding. They do not posit independent vanishing of each entry of a conjugate orbit. The increase from $s=3$ to $s=5$ at either marking is exactly $2(n-1)$. In the two-point criterion these exponents correspond respectively to the known order at least two and to the fourth-order condition.

## The trace ideal and cyclic determinant

The map $\tau-1$ on the characteristic-zero trace-zero part has determinant of absolute algebraic value $D$ up to sign. After scalar extension the full semilocal Galois representation is regular; deleting its constant character leaves the factors $\zeta-1$ for all nonidentity $D$th roots of unity. In particular
$$
 \operatorname{length}(U_v/(\tau-1)^s U_v)=s\,v(D).
$$
The kernel of $(\tau-1)^s$ on $\Lambda_v$ is the diagonally embedded base ring. Applying trace gives
$$
  (\tau-1)^s\Lambda_v/(\tau-1)^s U_v
  \simeq \Lambda_v/(U_v+\mathcal O_{F,v})
  \simeq \operatorname{Tr}\Lambda_v/D\mathcal O_{F,v}.
$$
Consequently the length wanted in (1) is
$$
        (s-1)v(D)+v(\operatorname{Tr}\Lambda_v).                    \tag{2}
$$

Above $\pi$ the entire division algebra is finite étale. Its trace ideal is the unit ideal: in an unramified field factor the residue trace of the separable finite field extension is surjective, and lifting an element of residue trace one gives a unit trace. Above $\rho$ it is the fully ramified height-one formal division tower. To check its trace ideal without ignoring the tame factor, extend the base DVR faithfully flatly to its completed maximal unramified integers. In an integral ordinary multiplicative frame the full tower then has integers $W[\zeta_{p^n}]$ with $\Phi_{p^n}(1+T)$ Eisenstein; the $\rho$-torsion and the $p$-torsion groups at each depth agree on this connected formal group since their endomorphisms differ by a unit. The elementary cyclotomic sum over the units modulo $p^n$ gives
$$
 \operatorname{Tr}(\zeta_{p^n}^j)=
 \begin{cases}
    0,&p^{n-1}\nmid j,\\
    -p^{n-1},&p^{n-1}\mid j,\ p^n\nmid j,\\
    (p-1)p^{n-1},&p^n\mid j.
 \end{cases}
$$
These traces of integral power-basis elements lie in $p^{n-1}W$; already the trace of one has exactly this valuation. The trace ideal commutes with this scalar extension and hence equals $p^{n-1}\mathcal O_{F,v}$ before extension. For the fixed field of the tame subgroup its trace ideal to the old base is the same: the trace from the full to the wild field is onto on integers since $p-1$ is a unit. This proves (1) and its wild-subfield analogue (replace $D$ by $p^{n-1}$, of unchanged valuation).

## The price per full orbit in one and in several prime towers

Normalize the logarithm of an integral lattice index by the absolute field degree, as for the finite term in a height or a determinant estimate. For (1) the total contribution above the rational prime $p$ is
$$
       \frac{(2s-1)(n-1)}{2(p-1)p^{\,n-1}}\log p.                   \tag{3}
$$
Indeed half of the split old embeddings give each marking. In particular summing this quantity over all $n\ge2$ and all possible study primes converges, since
$$
          \sum_{n\ge2}\frac{n-1}{(p-1)p^{\,n-1}}
                         =\frac{p}{(p-1)^3}.
$$

For the mixed grids with $p_i\nmid p_j-1$ for $i\ne j$, put $D_{\mathbf n}=\prod_i(p_i-1)p_i^{n_i-1}$. At a place over $p_i$ the projector onto the trivial character of all tame factors and all wild factors except $i$ is integral. On the other summands the full augmentation ideal $I$ acts as the unit ideal. The invariant summand of the integral algebra is the integral algebra of the single wild $i$th field: invariants are integers in the fixed field, and division by the subgroup order is integral. Its trace-zero lattice is the intersection with the trace-zero lattice of the full algebra, since the factor between the two traces is a $p_i$-unit. The image of $I^s$ there is exactly the image of $(\sigma_i-1)^s$. Thus (1) holds at each of these places with $n_i$ in place of $n$ and the corresponding ordinary marking. The normalized contribution from all study places is
$$
                   \sum_i\frac{(2s-1)(n_i-1)\log p_i}{2D_{\mathbf n}}.
 \tag{4}
$$
At other finite places outside $S$ the input $W(P,R)$ in this criterion belongs exactly to the complement of the joint wild-trivial projector in the sense that its projection on the latter is zero. The projector is integral there; on the complement $I$ acts as the unit ideal. Thus these places contribute no order-dependent condition for the actual input. This assertion about $W$ does not claim that an arbitrary trace-zero element of the full field satisfies all the tame-prime divisibilities.

If only active depths $n_i\ge2$ are counted, the sum of (4) over *all* finite prime sets and all these depths is still finite. For a distinguished $i$ the others introduce at most the Euler product
$\prod_q(1+\sum_{n\ge2}1/((q-1)q^{n-1}))=\prod_q(1+(q-1)^{-2})$, which converges. The distinguished factors have the convergent sum after (3). This computation measures the index of the stated raw lattice condition. It does not estimate the size of any further arithmetic constraint from the fixed polar function.

## The extra local valuation and the independent variable at depth two

Return to a single $p$, with $R=[\rho]Q_n$ and $\gamma=1+p$. Let $H(T)=\sum_{u\in\mu_{p-1}}G([u]T)$ be the full tame sum in an integral ordinary multiplicative parameter at $\rho$, and $H_U=H-\pi^{-1}[\rho]^*H$ its unit-supported part. If the native characteristic-zero order is at least $k\ge1$, then
$$
          \operatorname{ord}_T(\bar H)\ge (k+1)(p-1),
 \qquad
 v_\rho\left(\sum_{u\in\mu_{p-1}}W([u]Q_n,[u][\rho]Q_n)\right)
       \ge\min\left(1,\frac{k+2}{p^{n-1}}\right).                   \tag{5}
$$
Bars mean reduction of the integral formal germ. The additive transform of the tame-invariant generator is a unit multiple of $\sum_{u\in\mu_{p-1}}(1+T)^u$; its nonconstant terms below degree $p-1$ vanish in the residue field. Indeed for $1\le j<p-1$ the coefficient is the sum of $\binom uj$, a polynomial of degree $j$ with zero constant term. Any tame-invariant bounded unit measure is a principal-unit Iwasawa multiple of this generator. The operator $[\gamma]^*-1$ kills a constant and raises every positive residual order by at least $p-1$, since $[\gamma]T=T+T^p+T^{p+1}$ in this coordinate modulo $p$. Applying $k$ differences to the unit measure proves the first bound for $\bar H_U$. The pullback $[\rho]^*$ multiplies the order of a nonzero positive residual germ by $p$, and $H(0)=0$. Thus $\bar H$ has the same bound. A final difference $[1+\rho]^*-1$ raises it once more by at least $p-1$. A primitive connected parameter has valuation $1/\varphi(p^n)$, giving (5), including the possibility of terms divisible by $p$ in earlier degrees. In particular the fourth-order condition gives the genuine bound $6/p$ at depth two. This concerns a sum of $p-1$ terms. The unaveraged fixed rational function has the separate, explicitly nontrivial-tame leading term computed in (5) of the two-point criterion.

There is also an exact redundancy in counting the many choices of $R$ at depth two. Set $P=Q_2$ and $R=[x\rho]P$ with $x\in\mathbf Z/p$; these are all the points of $E[\rho]$. In the wild group of order $p$ use the generator $s=1+\rho$. Then $[1+x\rho]P=[s^x]P$, since $\rho^2P=0$. For $0\le j<p$, form the integral moments of $W$ and $G$ on their actual conjugate orbits in this coordinate, before dividing by $p$:
$$
 \begin{aligned}
 M_j(W_x)&=\sum_{u\in\mu_{p-1}}\sum_{t=0}^{p-1}
          \binom tj W([us^t]P,[us^t]R),\\
 M_i(G)&=\sum_{u\in\mu_{p-1}}\sum_{t=0}^{p-1}
               \binom ti G([us^t]P).
 \end{aligned}
$$
Changing index in the first argument $P+R$ gives
$$
           M_j(W_x)\equiv\sum_{i=0}^{j-1}\binom{-x}{j-i}M_i(G)
                              \pmod p.                              \tag{6}
$$
Representatives can wrap because $j!$ is a $p$-unit. Thus all the $x$ at this level supply one polynomial of degree at most $j$ in $x$, with its coefficients given by the original lower moments. The fixed polar curves in (1) of the two-point criterion are present throughout this identity. Their existence and the density of the torsion grids do not alone supply an independent vanishing condition for every $R$. Divergence of a global height or capacity argument would have to use more of that fixed function than the normalized indices (3) and (4).


## 补证：Both original Katz directions and one rational sequence at split and inert primes

完整补证原稿见 [来源笔记](../notes/2026-12-09-the-two-ordinary-division-directions-of-the-original-katz-measure-and-a-common-rational-sequence-for-both-reduction-types.md)。以下保留全部证明正文。

# The two ordinary division directions of the original Katz measure and a common rational sequence for both reduction types

Let $K=\mathbf Q(\delta)$, $\delta^2=-3$, and use the Néron differential $dx/(2y)$ on $E:y^2=x^3+225$. Its period lattice is $\Omega\mathcal O_K$. Write $M=90$, $\psi((\alpha))=\eta(\alpha)\alpha$ for the arithmetic CM character and $\chi=\eta^{-1}$. We use the elliptic function with all its primitive old residues
$$
 G(z)=\frac16\sum_{d\in(\mathcal O_K/M)^\times}
            \chi(d)Z(z+d\Omega/M),\qquad
 Z(z)=\zeta(z)-\bar z/A_\Lambda,\quad A_\Lambda=\operatorname{area}(\Lambda)/\pi .
$$
Here and below $\pi$ in $A_\Lambda$ is the usual real constant. The two sums $\sum_d\chi(d)$ and $G(0)$ vanish, the latter by the original central zero. All poles of $G$ are primitive old points. Fix the original full split ray of good primes $p=\pi\rho$ with $\pi,\rho=\bar\pi\equiv1\bmod M^2$ and the fixed old field split at $p$. Exclude the fixed primes of bad integral model and old denominators. Denote by $\mathfrak p=(\pi)$ the connected marking and use $v_{\mathfrak p}(p)=1$. For $\alpha=\pi,\rho$ we have
$$
 \sum_{T\in E[\alpha]}G(z+T)=\alpha G([\alpha]z).
 \tag{1}
$$
Indeed the corresponding distribution of $Z$ has the indicated residues, antiholomorphic part and odd normalization. Multiplication by $\alpha$ fixes the old translations. Every torsion point below is disjoint from those poles in the good reduction, since its reduction is $p$-primary and the poles have order divisible by $2,3,5$.

## One connected finite Fourier transform

Use the identifications at the two marked places with $\mathbf Z_p$. Let $P_n\in E[\pi^n]$ and $Q_m\in E[\rho^m]$ be primitive points with $[p]P_{n+1}=P_n$ and $[\rho]Q_{m+1}=Q_m$. Equivalently the complex markings can be represented by $d_1\rho^{-n}\Omega/\pi^n$ and $d_2\Omega/\rho^m$, taking the numerators in the indicated residue rings, where $d_1,d_2$ are fixed units of the corresponding copies of $\mathbf Z_p$. A coherent choice of ordinary formal multiplicative coordinate over the completed unramified integers sends $P_n$ to a coherent system of primitive $p^n$th roots $\zeta_n$. These choices may rescale the unit markings. Let $x\bmod p^n,\ b\bmod p^m$. Define
$$
 \beta_{n,m}(x,b)=\frac{\rho^{-m}}{p^n}
   \sum_{a\bmod p^n}\zeta_n^{-ax}\,
        G([a\rho^{-m}]P_n+[b]Q_m).
 \tag{2}
$$
The scalars $[a\rho^{-m}]$ on $E[\pi^n]$ use the inverse of the unit $\rho$ in that residue ring. Formula (2) defines a bounded integral measure in the two independent variables over the completed unramified integer ring at $\mathfrak p$. To see integrality, expand $G$ at $[b]Q_m$ along the connected formal group, after the integral automorphism $[\rho^{-m}]$. The translate and the coordinate lie over those unramified integers. Its power series in the formal multiplicative coordinate has integral coefficients because the entire reduced disk is regular for $G$. By Amice transformation its inverse finite additive Fourier transform gives integral masses of residue balls; their values are precisely the sum in (2) before multiplication by the unit $\rho^{-m}$. Summing over $x$-children uses additive orthogonality and $[p]P_{n+1}=P_n$. Summing over $b$-children uses (1) for $\rho$, including the change from $\rho^{-m-1}P_n$ to $\rho^{-m}P_n$. Both parent relations thus hold as equalities of algebraic masses. Denote by $\mathcal B$ the restriction to units in both variables on their simultaneous trivial tame component, using pushforward from each unit group to its principal units. Its algebra is the completed group ring in two independent principal-unit variables.

For primitive wild characters $\nu,\kappa$ of conductors $p^n,p^m$, respectively, $n,m\ge2$, define
$\tau(\nu)=\sum_{x\in(\mathbf Z/p^n)^\times}\nu(x)\zeta_n^{-x}$. Let $\varphi$ on ideals prime to $Mp$ be characterized on principal ideals by
$$
 \varphi((\alpha))=\psi((\alpha))\,\nu(\alpha_{\mathfrak p})\,
                                  \kappa(\alpha_{\bar{\mathfrak p}})^{-1}.
$$
Both new factors are trivial on the six global units. The finite evaluation of (2), in the indicated pair of complex and $p$-adic embeddings, is
$$
 \mathcal B(\nu,\kappa)=
   \nu(Md_1)\kappa(Md_2)^{-1}
   \frac{M}{\Omega}\,\frac{\tau(\nu)}{p^n}\,
    \big(\pi\nu(\rho)^{-1}\kappa(\pi)^{-1}\big)^n
         L^{(Mp)}(\varphi^{-1},0).
 \tag{3}
$$
Changing the coherent primitive system for the Gauss sum contributes one further fixed group element in $\nu$. We specify the lattice calculation. Summing in $x$ gives zero for $p\mid a$ and gives $\nu(a)^{-1}\tau(\nu)$ for $a$ a unit. Put $\lambda=\pi^n\rho^m$. The argument of $G$ in (2) is represented by $c\Omega/\lambda$ with
$$
 c\equiv a d_1\rho^{-n}\pmod{\pi^n},\qquad
 c\equiv b d_2\pi^n\pmod{\rho^m}.
$$
An old translation and a lattice translate give $\Omega\alpha/(M\lambda)$, with $\alpha\equiv Mc\pmod{\lambda}$ and $\alpha\equiv d\lambda\pmod M$. Hence $\chi(d)=\chi(\alpha)$ and the two additional character weights are $\nu^{-1}(\alpha_{\mathfrak p})\kappa(\alpha_{\bar{\mathfrak p}})$ times $\nu(Md_1)\kappa(Md_2)^{-1}(\nu(\rho)\kappa(\pi))^{-n}$. The first Eisenstein–Kronecker value at a nonlattice point is $Z$, obtained by continuation of $\sum (z+u)^{-1}|z+u|^{-2s}$ to $s=0$. Group the sums first for $\operatorname{Re}s>1/2$. Multiplication by $M\lambda/\Omega$ accounts at $s=0$ for all lattice scaling. The six generators of each ideal have the same integrand since $\chi(\epsilon)=\epsilon$ for $\epsilon\in\mu_6$. These six copies cancel the original denominator. The remaining ideal sum is $L^{(Mp)}(\varphi^{-1},0)$ and $\lambda\rho^{-m}=\pi^n$. This proves (3) including both primitive conductor factors.

Formula (3) is the weight $(1,0)$ interpolation of Bannai–Kobayashi, Theorem 3.11, with ideal period $\Omega_0=\Omega/M$. In their Gauss factor one strips $\nu\circ N_{K/\mathbf Q}$ at $\mathfrak p$. The extension of $\varphi/(\nu\circ N)$ to the principal ideal $(\pi)$ has value $\pi\kappa(\pi)^{-1}\nu(\rho)^{-1}$: the remaining finite factors there are both unramified at $\mathfrak p$. Both primitive local characters have positive conductor, so neither removes a nontrivial unramified Euler factor. The sign of the primitive root used in the Gauss sum is immaterial for these wild characters. Thus (2) is the two-variable Katz measure at the original CM branch, times the fixed unit $\Omega_p^{-1}$, a fixed group element in each slot, and with the second finite character read inversely on ideals. Here $\Omega_p$ is the ordinary Igusa period, an unramified unit. Formula (3) determines the whole bounded branch: fixing one deep character, zero evaluations at all deep characters in the other slot imply constant child masses at all sufficiently large levels by finite Fourier inversion. Boundedness forces every parent to vanish since it is divided into arbitrarily many equal $p$-power parts. Apply the argument successively in the two slots. It identifies the low characters and both axes without dividing by the Gauss factor at an imprimitive character. See [Bannai–Kobayashi, Algebraic theta functions and the $p$-adic interpolation of Eisenstein–Kronecker numbers, §§1,3, Theorem 3.11](https://arxiv.org/pdf/math/0610163).

## The ordinary Selmer determinant in both variables

Write $r_p=\operatorname{corank}_{\mathbf Z_p}\mathrm{Sel}_{p^\infty}(E/\mathbf Q)$ and let $I=(X-1,Y-1)$ be the full principal-unit augmentation ideal, taking $1+p$ as generator in each slot. Then
$$
                            \mathcal B\in I^{r_p}.                  \tag{4}
$$
In particular all mixed coefficients of total degree below four vanish if the usual $p$-primary Tate–Shafarevich group is infinite. Here $r_p=2$ plus its corank, and the corank is even by the $p$-parity theorem for this curve with root number $+1$. This is the ordinary Selmer group, with no modified local condition at an old prime.

For clarity we give the determinant argument since a characteristic ideal by itself can omit a contribution of codimension two. Take the CM type $\Sigma=\{\mathfrak p\}$ and work on the finite ray component of the physical character $\psi_{\mathfrak p}$ on $T_{\mathfrak p}E$. Use arithmetic Frobenius, or apply inversion to both the Iwasawa character and its specialization if using inverse Artin. The discrete representation paired with the compact Selmer complex specializes to $E[\mathfrak p^\infty]$. Its compact Tate dual rational specialization is therefore
$$
 V=\mathbf Q_p(1)\psi_{\mathfrak p}^{-1}=V_{\bar{\mathfrak p}}E .
$$
This prescription fixes which of the two primes has the zero compact local condition. In Büyükboduk–Sakamoto's Definition 2.4 it is $\mathfrak p$, and the condition at $\bar{\mathfrak p}$ is unrestricted. On $V$ these are the ordinary finite conditions. Indeed at $\mathfrak p$ the representation is étale with Frobenius unit root different from one, so the unramified finite group is zero. At $\bar{\mathfrak p}$ it is the connected CM line. Its $H^0$ and the $H^0$ of its Tate dual are zero, the latter because the opposite Frobenius eigenvalue is different from one. The local Euler characteristic gives a one-dimensional $H^1$, and the local Kummer map on the formal points already has that dimension. Away from $p$ one uses the unramified conditions. The primitive old primes have nontrivial finite inertia; these local complexes are rationally acyclic. There is no extra $H^0$ term at either split marking in the extended Selmer group.

Here are the details of the square presentation in this component. The finite reduction of $\psi_{\mathfrak p}$ can be tamely ramified at $p$. In particular it need not be an Artin character of conductor prime to $p$ of the special kind assumed in §§2–3 of Büyükboduk–Sakamoto. Use the actual ordinary CM division tower and its prime-to-$p$ finite idempotent. Alternatively form the compact complex with coefficient $T_{\bar{\mathfrak p}}E$ times the inverse universal principal-unit character. Translation of the weight variables is an algebra automorphism, and inverting Artin reciprocity inverts the weight parameter too. The following local argument yields the required presentation at the translated arithmetic point without imposing a prime-to-$p$ conductor on the full residual CM character.

The complex is the fibre of the map from unrestricted global continuous cochains to local continuous cochains at the strict place, with the usual unramified quotient complexes at the other old places. Global and local cochains of a free Iwasawa representation are perfect here and commute with derived specialization, as in Pottharst's base-change theorem and Nekovář's Selmer-complex construction. The old primes have nontrivial inertia of order prime to $p$ in the marked character, so one may omit their acyclic rational local complexes. Work in the regular local ring at the central arithmetic point after inverting $p$. Its residue-field Selmer complex has zero degree-zero cohomology by global nonscalarity of $V$ and zero degree-three cohomology by global duality and the corresponding absence of global invariants for $V^*(1)$. There are no terms outside degrees zero through three. Splitting unit entries in any finite free representative over this local ring therefore leaves just degrees one and two. Its Euler characteristic is zero: global Euler characteristic for this one-dimensional representation over an imaginary quadratic field is $-1$ and the quotient by the local complex at exactly one split degree-one $p$-adic place subtracts $-1$. Thus its two free modules have equal rank. This is the argument of Proposition 2.7, Lemma 2.9 and Corollary 2.10 there; the extreme fibre groups have been checked for the actual specialization. See [Büyükboduk–Sakamoto, Definitions 2.1,2.4, the base-change formula (3) and the square presentation (6), including references to the general control theorem](https://arxiv.org/pdf/2006.02264).

For the characteristic ideal take the discrete, Tate-dual side. After adjoining the full CM division tower the discrete coefficient becomes constant. The coinduced corrections between its ordinary complex and the dual of the maximal abelian pro-$p$ module unramified outside $\mathfrak p$ have support in codimension at least two at the weight component. More explicitly, finite-level Poitou–Tate duality followed by the direct limit identifies the compact degree-two group dually with the extended degree-one discrete Selmer group. Its difference from the ordinary discrete degree-one group comes from local $H^0$ at the discrete strict place and global invariants. The decomposition group there contains independent open ramified and unramified $\mathbf Z_p$ directions: local CM on the connected factor is open ordinary inertia, and the unit root on the étale factor has infinite order, since its complex absolute value is $\sqrt p$. Thus this decomposition group has finite index. Local invariant corrections, induced from such a group, are finitely generated over $\mathbf Z_p$; their characteristic divisors in two variables are zero. The global constant correction has the same property. The local residue field at the discrete strict place already contains the unramified $\mathbf Z_p$-extension of its finite residue field, so every unramified pro-$p$ class there restricts to zero. The discrete condition at the ramified place is unrestricted. At good places away from $p$ use the unramified classes, and at the old bad places their inertia-invariant correction on the marked component vanishes by the finite nontrivial old inertia character. Equivalently these comparisons follow by Shapiro and the local terms in the class-field-theoretic proof of Proposition 2.12 in the above source, performed on the finite CM component. The prime-to-$p$ idempotent is exact. These facts identify the degree-two characteristic ideal with that of the one-sided ramified CM module in the component acting on $E[\mathfrak p^\infty]$. The square presentation proved above identifies the localized characteristic ideal with its determinant. Rubin's two-variable main conjecture identifies that one-sided characteristic ideal after unramified extension with the central Katz branch in (3), up to a unit, in precisely the central chart of the linked ordinary height comparison. See [Rubin, The “main conjectures” of Iwasawa theory for imaginary quadratic fields](https://doi.org/10.1007/BF01239508) and [Bleher et al., §3.3, Theorem 3.3.1, with the one-sided Katz conventions](https://www.math.ucla.edu/~sharifi/publ/ChernIwasawa.pdf).

Over the rational residue field at the translated augmentation the degree-one cohomology is $\mathrm{Sel}_f(K,V)$ and has dimension $r_p$. In fact restriction from $\mathbf Q$ identifies the usual Selmer group with the conjugation-invariants over $K$ up to prime-to-$p$ index. Complex conjugation interchanges the two ordinary CM summands, and projection from the invariant pairs to either summand is an isomorphism. The same dimension results on passing to the rational compact Selmer group. Splitting off an invertible minor of the specialized matrix leaves a square $r_p$ by $r_p$ block all of whose entries are in the maximal ideal of the rational local ring. Its determinant lies in the $r_p$th power of that ideal. Translation back and (3) give the asserted containment for the rational germ. Since (2) is integral, this precisely says its integral Taylor coefficients of total degree below $r_p$ vanish. This proves (4) over the integral completed group ring.

## Two local Euler operators on one genuine grid of division points

There is a finite group-ring consequence which keeps the actual study prime in both division directions. Fix $n,m\ge2$, and let $a,b$ independently range over the units modulo $p^n,p^m$. Put $S(a,b)=[a]P_n+[b]Q_m$ and form the algebraic array
$$
 H_{n,m}(a,b)=pG(S(a,b))-\pi G([\pi]S(a,b))
             -\rho G([\rho]S(a,b))+G([p]S(a,b)).
 \tag{5}
$$
The four functions are evaluated with the same Néron and old markings. Put the unweighted sum over each pair of tame orbits into the coefficient of its pair of principal-unit classes. With $\Gamma_n=(1+p\mathbf Z_p)/(1+p^n\mathbf Z_p)$, the resulting polynomial $D_{n,m}$ belongs to
$$
 I_{n,m}^{r_p}\,\mathcal O_{L,S_0}[\Gamma_n\times\Gamma_m],
 \quad I_{n,m}=(X-1,Y-1),
 \tag{6}
$$
where $L$ contains the old field and the two torsion groups for these levels and $S_0$ is the fixed old set of denominators. No prime over the study prime is inverted. The group ring here is a coefficient array with translations of its indices. Equation (6) does not assert a normal integral basis in a ramified division field.

For the proof, first work at $\mathfrak p$. Inverse additive Fourier transformation in the first slot, with only the frequencies $x$ prime to $p$, gives at $(a,b)$
$$
 \sum_{x\ {\rm unit}}\beta_{n,m}(x,b)\zeta_n^{ax}
 =\rho^{-m}\left(G(S')-\rho^{-1}G([\pi]S')\right),
 \qquad S'=[a\rho^{-m}]P_n+[b]Q_m .
 \tag{7}
$$
The missing frequencies are the average of $G(S'+T)$ over all $T\in E[\pi]$. Formula (1) gives their scalar $\pi/p=1/\rho$. Inverse transformation (7) is integral, and translation of the first unit index before the transform rescales its index $a$ afterwards, with inversion of the group element according to the pullback convention. Translation of the second slot commutes with the transform. Thus each factor of either augmentation ideal maps to the corresponding factor of the output augmentation ideal. This statement also holds after the two tame sums: one can first average input coefficients in the full unit groups (the two tame orders are units here) and then apply (7), or sum the output values around the tame orbits. The two procedures differ only by invertible fixed normalizers for the choice of summation versus averaging. Reindexing by $\rho^{-m}$ or multiplying by the unit $\rho^m$ preserves the ideal.

Write $E_\pi G=G-\rho^{-1}[\pi]^*G$. This proves the local assertion for the tame sums of $E_\pi G(S(a,b))$. It also proves it for $E_\pi G([\rho]S(a,b))$: use the $(n,m-1)$ statement, reindex $a$ by the unit $\rho$ and pull back the second index to the next level. Pullback here means repeating coefficients in every child. It is a module map for the finite group actions and transports products of $r_p$ augmentation generators by lifting the generators. The proof of (7) works also at $m-1=1$ using the whole bounded measure. Taking the integral linear combination $\rho\big(\pi E_\pi G(S)-E_\pi G([\rho]S)\big)$ gives exactly (5). At the other marking perform the conjugate calculation interchanging the primes. Conjugating the old marked function changes it by a fixed unit on this rational CM curve (in the purely imaginary period convention $G/\delta$ is rational in $x^3$), and changing either torsion generator is a unit reindexing. Conjugation exchanges the two Euler operators in (5). All possible embeddings over the same marking permute the indices or apply a simultaneous conjugation to coefficients; equivalently the divisibility established over the complete unramified coefficient extension with connected roots descends to the finite local coefficient ring by faithful flatness. This proves (6) at $p$.

Finally, $D_{n,m}$ has zero total coefficient sum in characteristic zero since $r_p\ge2$. The involved coordinates have fixed old integral denominators and the $p$-power translates avoid the old polar divisors away from $p$ as well: at a good prime different from $p$, the $p$-division groups are finite étale and their intersection with the primitive old divisor on the reduction is empty. Outside $S_0$ and $p$ the coefficient group has order prime to the residue characteristic. The augmentation ideal then is the image of the integral complementary projector to the average over $\Gamma_n\times\Gamma_m$ and equals each of its positive powers. This proves the full assertion. Both sums of last children in (5) separately vanish identically by (1); this additional fact includes the lower conductor terms and accounts for the elementary mixed divisibility already present at the first wild level. In particular the mere presence of a mixed term cannot certify a new rank jump.

## The same rational sequence at split and inert primes

Retain the fixed unit $u_0\in\mu_6$ making $u_0\Omega$ purely imaginary. For every $h\ge0$ write
$$
 I_h=\frac{h!}{\delta u_0^{2h+1}}\frac{M}{\Omega}
       \left(\frac{\bar\Omega}{\Omega A_\Lambda}\right)^h
                 L^{(90)}(\bar\psi^{2h+1},h+1)\in\mathbf Z[1/30].
$$
The integral sequence and its simultaneous inert test at $p+1,2(p+1)$ are [the two central values, (1)–(3)](../notes/2026-12-09-two-central-hecke-values-and-a-sequence-integral-away-from-thirty-for-the-quadratic-robert-residue.md). For every positive $h$ divisible by $p-1$ there are fixed $p$-adic units $c_0,c_1$, independent of $h$, such that
$$
 \int x^h b^h\,d\mathcal B(x,b)=
      c_0c_1^h
          \left(1-\frac{\pi^h}{\rho^{h+1}}\right)^2 I_h .           \tag{8}
$$
The integral is over units. In fact the finite-order identification (3) specifies how multiplying by the two group characters changes the arithmetic CM character. On a principal ideal $(\alpha)$ congruent to one on the old ray, simultaneously raising both unit variables to $h$ multiplies the arithmetic character by $\alpha^h\bar\alpha^{-h}$. Since $6\mid h$, the primitive old character is unchanged. The Hecke character is $\varphi_h=\psi^{h+1}/\bar\psi^h$, of type $(h+1,-h)$, and $L^{(90)}(\varphi_h^{-1},0)=L^{(90)}(\bar\psi^{2h+1},h+1)$. This is an anticyclotomic weight, with the original rank-two curve in the same slot at every $h$.

In Theorem 3.11 the finite $\mathfrak p$-Gauss factor at this weight is $1-\varphi_h(\mathfrak p)/p$, and the missing $\bar{\mathfrak p}$-Euler factor in its imprimitive $L$-value supplies $1-\varphi_h^{-1}(\bar{\mathfrak p})$. In the chosen full old ray both are $1-\pi^h/\rho^{h+1}$. The remaining complex coefficient is
$$
 h!\left(\frac{2\pi_{\mathbf R}}{\sqrt3}\right)^h
       \left(\frac{M}{\Omega}\right)^{2h+1}
       L^{(90)}(\bar\psi^{2h+1},h+1)
       =M^{2h}\delta u_0^{2h+1} I_h ,
$$
where $\pi_{\mathbf R}$ denotes the real circle constant and $A_\Lambda=|\Omega|^2\sqrt3/(2\pi_{\mathbf R})$. The $p$-adic period factor is $\Omega_p^{2h+1}$ for the Katz measure; (3) divides it by $\Omega_p$. Translation by the fixed two group elements contributes their unit powers. These are all the constants in (8), and no algebraicity of the ordinary period is required. The two Euler factors are $p$-adic units for $h\ge1$ and tend to one along the positive integers $h\to+\infty$. One must take this last limit as an estimate of the displayed factors; their nonunit powers have not been interpolated at $h=0$.

Write $d_p$ for the order of the diagonal specialization of $\mathcal B$ in the group parameter $T$, sending both $X,Y$ to $1+T$. This specialization is not identically zero. For a proof, fix any one sufficiently large inert prime $t$ to which [the original degree-fourteen section, (4)–(6)](../notes/2026-12-09-the-fixed-degree-fourteen-polynomial-of-the-coefficient-225-theta-section-and-its-full-inert-order.md) applies. Its restricted function $M_t$ is nonzero. Along the positive integers $a_i=(p-1)t^i$ tending to zero $t$-adically, $M_t(a_i)$ is nonzero for large $i$, by its finite order at zero. It is a nonzero scalar multiple at that argument of the angular coefficient $[z^{(t+1)a_i}]S_{225}$. The [absolute primitive central-value equality (1)](../notes/2026-12-08-the-absolute-primitive-central-values-in-the-supersingular-newton-formula.md) identifies the vanishing of each such coefficient with that of $I_{(t+1)a_i}$; the six-divisible weights, old finite tests and spherical seven slot there are the original ones. Thus (8) has a nonzero value in the prescribed ordinary branch, independently of what the usual primary group does at the ordinary prime. The fixed auxiliary inert prime only establishes this characteristic-zero nonidentity.

Equations (4), (8) now give an unconditional divisibility and two exact readings of the local order from rational numbers:
$$
\begin{aligned}
 v_p(I_h)&\ge r_p(1+v_p(h)),&&h>0,\quad p-1\mid h,\\
 v_p(I_{h_j})&=d_p(j+1)+O_p(1),&&h_j=(p-1)p^j,\\
 \lim_{j\to\infty}\frac{I_{2h_j}^{\,2}}{I_{h_j} I_{3h_j}}
    &=\left(\frac43\right)^{d_p}&&\text{in }\mathbf Q_p .
\end{aligned}                                                       \tag{9}
$$
In the second line the error is a constant for all large $j$. Indeed the point $T_j=(1+p)^{h_j}-1$ has valuation $j+1$, and a fixed nonzero series with order $d_p$ is $T^{d_p}$ times a germ nonzero at zero. For the last line $T_{ih_j}/T_{h_j}\to i$ for $i=2,3$, and the quotient of the residual germs tends to one. All instances of $c_0,c_1$ cancel *exactly* in this ratio. The remaining Euler factors tend to one. The denominators are nonzero for sufficiently large $j$ by the finite analytic order. The limit uses one sequence in $\mathbf Z[1/30]$ and does not require any choices of complex or $p$-adic periods at the evaluation stage.

Finally (10) of [the ordinary mixed-height comparison](../notes/2026-12-09-the-mixed-height-of-two-rational-points-and-the-ordinary-hamilton-derivative-of-the-coefficient-225-curve.md) gives $d_p=2$ exactly when the entire usual $p$-primary Tate–Shafarevich group is finite. Its input is the nondegenerate anticyclotomic mixed height for the two original rational points and the same two-variable central characteristic series. The anti direction here has nonzero differential: on ideals its factor is exactly $(\psi/\bar\psi)^h$. Thus at each covered ordinary prime the rational limit in (9) is $16/9$ exactly in the finite case. Distinct nonnegative integer powers of the rational number $4/3$ remain distinct in $\mathbf Q_p$. In the infinite case all the valuations in the first line of (9) are at least $4(1+v_p(h))$. For the inert prime class the cited two-central-value source gives a different, integral first-layer sufficiency test using this same $I_h$. Neither the positive-degree nonvanishing used above nor existence of the rational limit determines the number of ordinary primes at which it equals $16/9$.
