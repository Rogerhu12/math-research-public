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


## 补证：Integral two-index critical values with actual linear-size full-rank minors

完整补证原稿见 [来源笔记](../notes/2026-12-09-linear-size-full-rank-minors-of-the-integral-two-index-table-of-critical-values-of-the-coefficient-225-curve.md)。以下保留全部证明正文。

# Linear-size full-rank minors of the integral two-index table of critical values of the coefficient-225 curve

Write $K=\mathbf Q(\delta)$, $\delta^2=-3$, $E:y^2=x^3+225$ and $\Lambda=\Omega\mathcal O_K$ for its marked Néron period lattice. Let $A_\Lambda=\operatorname{area}(\mathbf C/\Lambda)/\pi_{\mathbf R}$, $M=90$, and choose $u_0\in\mu_6$ such that $u_0\Omega$ is purely imaginary. Let $\psi$ be the arithmetic CM character and $\mathcal A$ the actual $648$ marked points. Every ideal $\mathfrak a$ prime to $M$ has exactly one generator $\alpha=\psi(\mathfrak a)$ with residue in the kernel of the finite CM character. We use nonnegative exponents $a\ge b$ both divisible by six and define
$$
 J_{a,b}=\frac{a!}{\delta u_0^{a+b+1}}
  \left(\frac M\Omega\right)^{a-b+1}
  \left(\frac{\bar\Omega}{\Omega A_\Lambda}\right)^b
         L^{(90)}(\bar\psi^{a+b+1},a+1).
 \tag{1}
$$
The diagonal is the fixed rational sequence $I_a$ from [the two central values](../notes/2026-12-09-two-central-hecke-values-and-a-sequence-integral-away-from-thirty-for-the-quadratic-robert-residue.md). We prove that (1) is a single table in $\mathbf Z[1/30]$. It has rectangular submatrices of rank $d$ with $d$ consecutive admissible first exponents and $O(d)$ consecutive admissible second exponents, all $O(d)$. Keeping $a$ as the first matrix index is essential: its factorial then scales an entire row, so the rank proof applies to the original arithmetic entries. We also compute which low-order minors detect the additional ordinary augmentation condition.

## The rational functions and the two differentiations

Put $u=a-b$. At $u=0$ use the cited diagonal result. At $u\ge6$, use on the marked Weierstrass family the value
$$
           \sum_{A\in\mathcal A'}\bigl(-D^{u-1}x\bigr)(A),
   \qquad D=d/\omega' .
$$
Here $D^{u-1}$ is iterated differentiation of the elliptic function in the invariant direction. The chosen coordinate $x$ is taken in the standard Weierstrass normalization associated with the differential (equivalently $\wp$). In the flat Hodge family with periods $v\mapsto v-w\bar v/A_\Lambda$, the translated old points are carried with their labels. This rational function evaluates the $u$th elliptic derivative of the marked zeta sum, because $\zeta'=-\wp$. Its $b$th ordinary derivative with respect to the horizontal parameter $w$ at zero is
$$
 (-1)^u a!\,A_\Lambda^{-b}
  \sum_{A\in\mathcal A}\sum_{\ell\in\Lambda}
         \frac{\overline{\ell+A}^{\,b}}{(\ell+A)^{a+1}}
   =(-1)^u\,\delta u_0^{a+b+1}J_{a,b}.                            \tag{2}
$$
In fact differentiating first in the elliptic variable contributes $(-1)^u u!$ and the horizontal expansion of $(t-w\bar t/A_\Lambda)^{-u-1}$ contributes $\binom{u+b}{b}$. The ordinary horizontal derivative contributes $b!$. The $\zeta$ linear subtraction is gone since $u\ge6$. The series and all its required horizontal coefficients are absolutely convergent, the absolute exponent in the lattice being $u+1>2$. Uniform convergence on any sufficiently small horizontal disk follows from the real-linear period map being bounded below. Substitute $\ell+A=(\Omega/M)\psi(\mathfrak a)$ to obtain (1). In particular the ideal sum itself, with its actual CM phase, is
$$
             \sum_{(\mathfrak a,M)=1}\alpha^{-a-1}\bar\alpha^b .
 \tag{3}
$$
For $u\to\infty$ this tends to one exponentially, uniformly in $b$. This follows by separating the unit ideal and bounding the rest by $\sum_{N\mathfrak a>1}(N\mathfrak a)^{-(u+1)/2}$.

For the integral derivative statement use the enhanced short Weierstrass family and the vector field giving the derivatives of the flat Hodge lift in the integral proof of the cited diagonal formula. Its algebraic vector field is defined with $6$ and the discriminant inverted, and extends to the finite étale marked levels there after their primes have been inverted. The identity of the vector-field flow with $w$ uses the horizontal pair $e_0, e_1$ at the point, with differential $e_0+w e_1$. The derivation $D$ on a Weierstrass fibre is likewise integral after these same inversions, since for $Y^2=X^3+D_0 X+B_0$ it takes $X$ to $2Y$ and $Y$ to $3X^2+D_0$. All the transported primitive torsion points avoid the zero section in the good reductions. Thus iterating both derivatives in the stated order in (2) gives elements of the ring of old integers with only $2,3,5$ inverted. The Galois-invariant trace over the old orbit lies in $K$, with all the initial Hodge data defined over $K$. Finally the complex $L$-value in (1) is real by conjugating ideals, and $\bar\Omega/(\Omega A_\Lambda)=(2\pi_{\mathbf R}/\sqrt3)/\Omega^2$. Since $a+b+1$ is odd and $u_0\Omega$ purely imaginary, division by $\delta u_0^{a+b+1}$ gives a real value. It is therefore in $\mathbf Q$, and integrality just proved puts it in $\mathbf Z[1/30]$.

## A finite interpolation argument retaining the primitive old coefficients

There exist positive integers $L,C$ independent of $d$ such that, with $B=Ld+1$ and $A=B+Cd$, the matrix
$$
        \bigl(J_{6(A+i),\,6(B-j)}\bigr)_{
                  0\le i<d,\ 0\le j\le Ld}
               \quad\hbox{has rank }d\quad(d\ge1).                 \tag{4}
$$
We give the proof over the chosen complex embedding. Every gamma, period and orientation factor in (1) separates as a product of a nonzero row factor and a nonzero column factor, including $a!$. Additional positive row and column scalings by powers of $d^3$ present (3) in the form
$$
    \sum_{\alpha} w_\alpha z_\alpha^i\bar z_\alpha^j,\qquad
       z_\alpha=d^3/\alpha^6,\qquad
       w_\alpha=\bar\alpha^{6B}/\alpha^{6A+1}.                     \tag{5}
$$
The distinct ideals give distinct nodes because the only sixth roots of unity are the units of $K$ and associates generate the same ideal. The weights are complex in general. We keep them intact and use interpolation in the column variable to isolate one of them.

Here are elementary lattice estimates with constants independent of $d$. There is a fixed $c>1$ such that one can choose $d$ nodes with $d\le N\alpha\le cd$. Indeed ideals prime to $(90)$ correspond to lattice points in a fixed union of nonempty congruence classes modulo $90$ with one generator per ideal, or one may count points in all admissible residue classes and divide by six. Each congruence class in a fixed annulus of radii comparable to $\sqrt d$ has its area main term and $O(\sqrt d+1)$ boundary error by comparison with translates of a lattice cell. Increasing $c$ handles bounded $d$ as well. For any fixed $K_0>c$ the number of nodes $N\alpha\le K_0d$ is at most $L_0d$, for an absolute integer $L_0$ depending on $K_0$. All these nodes in the $z$-plane are separated by at least $c_0d^{-1/2}$ with $c_0>0$ depending only on $K_0$. For a proof assume $|\alpha|\ge|\beta|$. The ratio $t=\beta/\alpha$ lies in the closed unit disk and $|1-t^6|\ge c_1\min_{\epsilon\in\mu_6}|t-\epsilon|$ there, by the six simple zeros and compactness. Distinct ideals give $|\beta-\epsilon\alpha|\ge1$. Therefore
$$
 |z_\beta-z_\alpha|=d^3|\beta|^{-6}|1-t^6|
          \ge c_1d^3|\beta|^{-6}|\alpha|^{-1}
          \ge c_0 d^{-1/2}.
$$

Consider coefficients of a possible row relation in the scaled matrix. Normalize their polynomial $P$ of degree at most $d-1$ to have maximal coefficient one in complex absolute value. Among the $d$ annular nodes just chosen there is a $\beta$ such that $|P(z_\beta)|\ge\exp(-c_2d)$. In fact those nodes lie in $|z|\le1$, and for any one of them the product of its distances to the others is at least $\exp(-c_3d)$. To see this, disjoint disks of radius $c_0/(2\sqrt d)$ about points show that the $j$th nearest neighbor is at distance at least $c_4\sqrt{j/d}$, decreasing the constant also for the first few neighbors. Multiplication and $d!\ge(d/e)^d$ prove the product estimate. The numerator polynomials of the Lagrange basis have coefficients bounded by $2^d$. Interpolation of $P$ now proves the lower bound.

Choose $K_0>c$ so large that $K_0^{-3}<1/2$, then $L\ge L_0$. For this $\beta$ form the column polynomial
$$
       Q(t)=\prod_{\substack{N\alpha\le K_0d\\ \alpha\ne\beta}}
                      \frac{t-\bar z_\alpha}{\bar z_\beta-\bar z_\alpha}.
$$
It has degree at most $Ld$ and equals the individual indicator of $\beta$ on the entire truncated set. For $|t|\le K_0^{-3}$ one has $|Q(t)|\le\exp(c_5d)$ with $c_5$ depending only on $K_0$. Indeed for $|z_\alpha|>3$ each quotient is bounded by $2$. The other numerator factors are bounded by $4$ and their denominator product has the preceding disk-packing bound, using the same separation and at most $L_0d$ nodes. This gives the asserted exponential bound. Also $|P(z)|\le2$ on this small disk.

If the rows were dependent evaluating the entire untruncated sum on the pair of test polynomials would give $\sum_\alpha w_\alpha P(z_\alpha)Q(\bar z_\alpha)=0$. The contribution of $\beta$ has absolute value at least $\exp(-c_2d)(cd)^{-3(A-B)-1/2}$. The absolute value of the entire tail is at most
$$
 c_6\exp(c_5d)(K_0d)^{1-3(A-B)-1/2}.
$$
For this estimate use the elementary $O(x)$ count of ideals of norm $\le x$ in successive dyadic annuli; the exponent is sufficiently large and the geometric tail constant is uniform. Taking $A-B=Cd$ with one sufficiently large fixed integer $C$ makes the tail smaller than the isolated term for every $d$, since $K_0/c>1$. This proves (4). Positivity of the weights at different ideals is not needed. In particular ordinary vanishing conditions on long blocks of this table confront actual nonzero rational minors on a linear index window.

## The ordinary augmentation condition and a minor nonzero in every large weight

At each ordinary prime on the full old ray in [the two-direction Katz comparison](../notes/2026-12-09-the-two-ordinary-division-directions-of-the-original-katz-measure-and-a-common-rational-sequence-for-both-reduction-types.md), take $p=\pi\rho$ with connected marking $\pi$, $\rho=\bar\pi$, and let $r_p$ be the usual Selmer corank over $\mathbf Q$. For $a\ge b>0$ divisible by $p-1$, the original bounded unit measure satisfies
$$
 \int x^a y^b\,d\mathcal B
   =c_0 c_1^a c_2^b
        (1-\pi^a/\rho^{b+1})(1-\pi^b/\rho^{a+1}) J_{a,b},
 \qquad
 v_p(J_{a,b})\ge r_p\bigl(1+\min(v_p a,v_p b)\bigr).              \tag{6}
$$
The constants are fixed $p$-adic units at the given marking. Indeed the Hecke character is $\psi^{a+1}/\bar\psi^b$ and its primitive value at zero is exactly the $L$-value in (1). Bannai–Kobayashi Theorem 3.11 gives the complex factor $a!(2\pi_{\mathbf R}/\sqrt3)^b(M/\Omega)^{a+b+1}$ and the ordinary factor $\Omega_p^{a+b+1}$. The extra power $M^{2b}$ relative to (1) is a column factor. The two Euler factors in (6) are units. The unramified-period normalization in the cited measure divides out the single leading $\Omega_p$. Each coordinate rescaling in the finite Fourier comparison gives a fixed unit power separately in $a,b$. Hence one can take each of $c_1,c_2$ to be $\Omega_p$ times a unit in $\mathbf Z_p^\times$ at the selected full-ray embedding, and $c_0$ is a unit. Since $\mathcal B$ lies in the $r_p$th power of the two-variable augmentation ideal, evaluation at the two powers of $1+p$ proves (6). If the entire usual primary group is infinite, $r_p\ge4$ by the original parity and CM Selmer comparison.

One explicit noncentral minor is
$$
        C_h=J_{3h,h}J_{4h,2h}-J_{3h,2h}J_{4h,h},\quad 6\mid h,\ h>0.
 \tag{7}
$$
It is nonzero for every sufficiently large such $h$. Divide both terms by the common product of their two row and two column factors from (1), retaining the four ideal sums. Let $\lambda_7=\psi(\mathfrak l)$ for either prime above seven, and take $\theta=\arg\lambda_7$. The resulting complex determinant equals
$$
       -2\,7^{-(h+1)/2}\cos((5h+1)\theta)
                     + O(13^{-h/2}+7^{-h}).                         \tag{8}
$$
Indeed the $a-b$ gaps in the four entries are $2h,2h,h,3h$, respectively. On the first two and last entries the remaining ideal sum after the unit ideal is $O(7^{-h})$. The entry $(3h,2h)$ has the two indicated conjugate norm-seven terms, and all remaining admissible ideals have norm at least $13$. Summing by dyadic shells bounds their absolute contribution by $O(13^{-h/2})$, uniformly for large $h$. The complex number $\lambda_7/\bar\lambda_7$ has infinite order by its two opposite nonzero ideal valuations. In particular $(\lambda_7/\bar\lambda_7)^{5h+1}\ne-1$. A nearest odd multiple of $\pi_{\mathbf R}i$ to $(5h+1)\log(\lambda_7/\bar\lambda_7)$ has multiplier $O(h)$, with a fixed branch of the logarithm. The lower bound for a nonzero linear form in logarithms of the two fixed algebraic numbers $\lambda_7/\bar\lambda_7$ and $-1$ gives $|\cos((5h+1)\theta)|\gg h^{-c}$ for a fixed $c$; when the angular distance is bounded away from zero this is immediate. See [Baker–Wüstholz, Logarithmic forms and group varieties](https://doi.org/10.1515/crll.1993.442.19). This proves the assertion from (8). On the arithmetic side (6) yields $v_p C_h\ge2r_p(1+v_p h)$ for every covered $p$ with $p-1\mid h$. Thus $v_p C_h<8(1+v_p h)$ would give finiteness of the entire usual $p$-primary group. The archimedean expansion proves nonidentity; by itself it gives no such valuation upper bound.

## Returning the original diagonal from arbitrarily remote noncentral weights

The central value has the following integral expression modulo an explicit power, using only the fixed noncentral table. Suppose $(p-1)^2\mid h$, $h>0$, and put $e=1+v_p(h)$. For every integer $k\ge1$ one has
$$
 I_h\equiv\sum_{j=1}^k(-1)^{j-1}\binom{k}{j}J_{(j+1)h,h}
                   \pmod {p^{\min(ke,h)}} .                         \tag{9}
$$
All coefficients and entries displayed in this congruence are rational, with denominators supported at $30$. The squared tame period in the hypothesis makes this an assertion for the actual numbers rather than a coordinate rescaling unknown to the rational table.

Here are the period and precision arguments. An ordinary formal multiplicative isomorphism for the fixed Néron model exists over the completed maximal unramified integers, as in the linked Katz comparison. The ratio of its Witt Frobenius conjugate to the original is an automorphism of $\widehat{\mathbf G}_m$ since the curve and differential descend to $\mathbf Z_p$. Such an automorphism has differential in $\mathbf Z_p^\times$: its action on the constant geometric Tate module of compatible multiplicative torsion points (as an abstract free $\mathbf Z_p$-module) is multiplication by a unit. The action determines the formal homomorphism, since an integral bounded power series vanishing on the entire system of $p$-power torsion is zero by finite Fourier inversion on its Amice measure. Equivalently the endomorphism with this action is $[u](T)=(1+T)^u-1$, $u\in\mathbf Z_p$. Consequently $\sigma(\Omega_p)/\Omega_p\in\mathbf Z_p^\times$ regardless of which of the two reciprocal conventions for the period is chosen. In the residue field $\bar\Omega_p^{p-1}\in\mathbf F_p^\times$. It follows that $c_i^{(p-1)^2}\in1+pW$ for $i=1,2$ by the explicit factors after (6), with $W$ the complete unramified integers. Therefore $c_i^h\in1+p^eW$. In addition $x^h,y^h\in1+p^e\mathbf Z_p$ on the full unit domain. This use of Frobenius concerns only the finite residue of the period; it asserts no algebraicity of $\Omega_p$.

For each integer $s\ge1$ put
$$
 U_s=c_0^{-1}\int (x^h/c_1^h)^s (y^h/c_2^h)\,d\mathcal B .
$$
By (6) this equals $J_{sh,h}$ times its two displayed Euler factors. Both factors are one modulo $p^h$, uniformly for $s\ge1$. Each $J_{sh,h}$ is integral. Thus $U_s\equiv J_{sh,h}\bmod p^h$. The forward difference of order $k$ on the complete integral multiplies its integrand by $(x^h/c_1^h-1)^k$, so it belongs to $p^{ke}W$ at each $s$. Apply this at $s=1$ and use $J_{h,h}=I_h$ to get (9), with the congruence descending to rational $p$-integers.

One may take the $k$ interpolation nodes to start at any integer $s_0\ge2$. More explicitly the polynomial in $s$ with values in $W/p^{ke}W$ given by
$\sum_{i=0}^{k-1}\binom{s-1}{i}(\Delta^i U)_1$ takes the values $U_s$ at every positive integer modulo $p^{ke}$, by finite Newton expansion there. Its value at $1$ is also $\sum_{i=0}^{k-1}\binom{1-s_0}{i}(\Delta^i U)_{s_0}$ modulo the same power. This follows by translating the binomial basis with the integral Vandermonde identities (or by first interpolating a polynomial with lifted integral Newton coefficients, then reducing). The latter reads only $U_{s_0},\ldots,U_{s_0+k-1}$, with integer coefficients. Replacing these $U$ values by (1) has the same $p^h$ cap. Thus the original diagonal is accessible through arbitrarily remote, absolutely convergent noncentral ideal sums. Their row factorials and CM periods in (1) are part of the congruence.

For a direct rank-two comparison take $h_j=(p-1)^2p^j$. All of the following limits exist in $\mathbf Q_p$, and the equality is an exact one:
$$
 \lim_{j\to\infty}\frac{I_{h_j}}{h_j^2}
   =3\lim_j\frac{J_{2h_j,h_j}}{h_j^2}
    -3\lim_j\frac{J_{3h_j,h_j}}{h_j^2}
      +\lim_j\frac{J_{4h_j,h_j}}{h_j^2}.                           \tag{10}
$$
In fact the group-ring series in (6) has no terms of total degree zero or one. On the ray $(a,b)=(sh,h)$ its value divided by $h^2$ tends to $\log_p(1+p)^2 Q_2(s,1)$, where $Q_2$ is its homogeneous quadratic term in the chosen principal-unit variables. The factors $c_i^{sh},c_i^h$ tend to one here by the period argument, and the Euler factors tend to one by their positive-weight estimates. The remaining factor is just $c_0^{-1}$. Equation (9) at $k=3$ also proves (10) directly, since $3e-2v_p(h_j)\to+\infty$. Each limit of rational numbers lies in $\mathbf Q_p$. By the proven nondegenerate anticyclotomic mixed height of the two original points and the [two-direction rational criterion](../notes/2026-12-09-the-two-ordinary-division-directions-of-the-original-katz-measure-and-a-common-rational-sequence-for-both-reduction-types.md), the common native limit in (10) is nonzero if and only if the entire usual primary group is finite. In that case at least one of the three noncentral limits is nonzero. If that primary group is infinite then (6) makes all three zero. The number of primes giving the nonzero alternative remains undetermined.

The full-rank complex assertion (4), the individual minor (7) and the local return (9) apply to the same fixed entries. At a fixed $p$ the fourth-order improvement applies where *both* exponents have trivial tame weight and corresponding principal weights approach zero. A large rectangular minor with arbitrary intervening weights does not inherit that improvement simply by containing one native cell. A further global valuation or rank estimate that keeps this restriction is needed to use (4) for infinitely many primes.


## 补证：Two critical coefficients of one original CM period polynomial

完整补证原稿见 [来源笔记](../notes/2026-12-09-fricke-symmetry-and-two-noncentral-values-of-one-period-polynomial-for-the-original-ordinary-quadratic-coefficient.md)。以下保留全部证明正文。

# The central critical coefficient from half as many values of one CM period polynomial

Let $K=\mathbf Q(\delta)$ with $\delta=i\sqrt3$, $M=90$, and let $\psi$ be the primitive arithmetic character of $E:y^2=x^3+225$ over $K$. The fixed complex Néron lattice is $\Omega\mathcal O_K$, and $u_0\in\mu_6$ makes $u_0\Omega$ purely imaginary. Write $D=3M^2=24300$ and $\tau=2\pi_{\mathbf R}/\sqrt3$. For $a,b\ge0$ divisible by six with $a+b=2n$, $6\mid n$, put
$$
 J_{a,b}=\frac{a!\,M^{a-b+1}\tau^b}{\delta(u_0\Omega)^{2n+1}}
          L^{(90)}(\bar\psi^{2n+1},a+1),\qquad I_n=J_{n,n}. \tag{1}
$$
The integral [two-index table](../notes/2026-12-09-linear-size-full-rank-minors-of-the-integral-two-index-table-of-critical-values-of-the-coefficient-225-curve.md) establishes (1) for $a\ge b$. We will use the same critical form on the two sides of its functional equation. In particular the negative subscripts on a *position relative to center* below always mean actual positive critical arguments.

Let $p=\pi\rho$ be a good split prime on the full ray used in [the original two-direction Katz measure](../notes/2026-12-09-the-two-ordinary-division-directions-of-the-original-katz-measure-and-a-common-rational-sequence-for-both-reduction-types.md), with $\pi,\rho=\bar\pi$ both one modulo $M^2$ and $\pi$ the connected place. For $a,b\ge0$ set
$$
 E(a,b)=(1-\pi^a/\rho^{b+1})(1-\pi^b/\rho^{a+1}).
$$
For integers $k\ge1$, $n\ge kh>0$ such that $p-1$ divides $n,h$, let $e=1+v_p(h)$ and $E_j=E(n+jh,n-jh)$. Then
$$
 \binom{2k}{k}E_0 I_n\equiv
    2\sum_{j=1}^k(-1)^{j-1}\binom{2k}{k+j}M^{-jh}
       E_jJ_{n+jh,n-jh}\pmod {p^{2ke}}.                         \tag{2}
$$
The congruence is at the marked place of $K$, with $v_p(p)=1$. It includes $b=0$. The binomial multiplier is a unit if $p>2k$; otherwise its valuation is retained. Each of the $k$ values on the right belongs to the same original CM form of weight $2n+2$ at level $24300$ and is strictly to the right of its center.

### The conductor, Fricke sign, and the actual period polynomial

Let $f_n(z)=\sum_{\mathfrak a}\bar\psi(\mathfrak a)^{2n+1}\exp(2\pi_{\mathbf R}iN\mathfrak a\,z)$ where the sum is over ideals prime to $90$. Its coefficient at one is one. Conjugating ideals gives real Hecke coefficients. The CM theta construction gives the primitive eigenform of weight $2n+2$; its central character is trivial since on rational positive ideals the finite character is the quadratic character of $K$ to an odd power. The finite character on units at every bad prime is unchanged when it is raised to $2n+1\equiv1\bmod 12$. Thus its primitive conductor over $K$ is still $(M)$, and induction gives the displayed level $D$. In particular the superscript in (1) already describes the full primitive $L$-function.

The global root number is the root number of $f_0$, namely $+1$. For the local check unitarize the characters. The ratio of the character at exponent $2n+1$ to the one at exponent one is unramified at finite places. In the quotient of local epsilon factors the Gauss sums on units cancel; the remaining finite product is the value of the unramified ratio on the product of the conductor and different, or its inverse for the reciprocal local convention. This ideal has generator $M\delta$. On a principal ideal the unramified ratio is the phase of its generator to power $2n$ or $-2n$, which is well-defined since $6\mid 2n$. The phase of $M\delta$ is $i$, so the finite ratio is one. The archimedean ratio is $i^{2n}=1$ as well. This uses the original conductor, including the full exponents at $2,3,5$; the sign of $f_0$ also follows from its known central order two. For the local epsilon formulas see [Watkins, §5.3](https://www.numdam.org/item/PMB_2011____119_0/).

For the normalized completion $(\sqrt D/(2\pi_{\mathbf R}))^s\Gamma(s)L(f_n,s)$, the two critical points $a+1,b+1$ are exchanged without a sign. Inserting their gamma factors in (1) gives
$$
 J_{b,a}=M^{b-a}J_{a,b}.                                           \tag{3}
$$
In particular the entire set of coefficients in (1) belongs to $\mathbf Z[1/30]$. The full power of $M$ in (3) matters when the Hodge indices are varied.

The ordinary period polynomial based at the cusps $0$ and $i\infty$ gives a direct independent meaning to this row. Define
$$
 R_n(X)=\int_{0}^{i\infty}f_n(z)(z-X)^{2n}\,dz,\qquad
 C_n=\frac{(2\pi_{\mathbf R}M)^{2n+1}i^{-2n-1}}{\delta(u_0\Omega)^{2n+1}}.
$$
Then for the $b$ in (1),
$$
 J_{2n-b,b}= C_n\left(\frac{\delta}{3M^2}\right)^b
                \frac{[X^b]R_n(X)}{\binom{2n}{b}}.                 \tag{4}
$$
Indeed the coefficient of $X^b$ is $(-1)^b\binom{2n}{b}i^{a+1}a!L(f_n,a+1)/(2\pi_{\mathbf R})^{a+1}$ by the Mellin integral. One may start the Mellin identity in the absolutely convergent half-plane and continue it using exponential decay at both cusps. Since $b$ is even and $a=2n-b$, (4) follows. Formula (4) divides out the archimedean binomial coefficient exactly; no claim that it is a $p$-unit is needed.

### The two sides in the same measure

Let $\mathcal M(a,b)=\int x^a y^b\,d\mathcal B$ for the genuine two-principal-unit measure in the preceding reference, with the same orientation and actual $648$ old marks. The separated unit scalings $c_1,c_2$ are each $\Omega_p$ times a unit in $\mathbf Z_p^\times$. For both exponents divisible by $p-1$ the physical interpolation is
$$
 \mathcal M(a,b)=c_0 c_1^a c_2^b E(a,b)J_{a,b}.                    \tag{5}
$$
We justify the reflected critical range in this formula. In [Bannai–Kobayashi](https://arxiv.org/pdf/math/0610163), Theorem 3.11 itself is stated only for type $(k,-l)$ with $k>l\ge0$. For the reflected exponents use their generating-function identity, Theorem 1.17, which holds for every first Taylor exponent $a\ge0$ and every second exponent $b\ge0$. Its derivative is $(-1)^{a+b}a! A_\Lambda^{-b}e^*_{b,a+1}(A,0)$ at the old point $A$, after removing the indicated Laurent pole. By Definition 1.5 this number uses the Eisenstein–Kronecker series of fixed index $a+b+1$ evaluated at $s=a+1$. Summing the full original marks identifies that series with the primitive $L$-series in (1). To see the identification on either side of center, sum $\overline{l+A}^{\,a+b+1}|l+A|^{-2s}$ first for $\Re(s)$ large, substitute $l+A=(\Omega/M)\psi(\mathfrak a)$, and then continue in $s$ at the fixed index. This also proves the claim for $a=0$ or $b=0$; the primitive Hecke character gives no pole. The pole independent of the old mark is removed in the original primitive normalization; it also cancels under the two actual unit restrictions.

More explicitly the four-term restriction identity is an identity of analytic theta germs before taking coefficients (their Proposition 3.5, or the displayed computation in the proof of their Theorem 3.7). At the original markings the two single averages scale the full derivative by $\pi^{a+b+1}/p^{b+1}$ and $\pi^{a+b+1}/p^{a+1}$ respectively; the double average scales it by their product. These are $\pi^a/\rho^{b+1}$ and $\pi^b/\rho^{a+1}$. They use genuine prime-power old marks and the same two coordinate scales for both orders of differentiation. All these operations are identities before Taylor expansion. Thus the derivative calculation leading to (5) extends to all the indicated exponents and to the endpoints, with exactly the constants already fixed on the right half. Only (3) uses the complex functional equation.

Put $\eta=c_2/(M c_1)\in\mathbf Z_p^\times$. By (3), (5) and the symmetry of $E$,
$$
 \mathcal M(b,a)=\eta^{a-b}\mathcal M(a,b).                         \tag{6}
$$
In fact the principal-unit measure translated by $\langle\eta\rangle$ in the first coordinate is fixed by interchanging its coordinates. Equality of its power moments follows from (6) for all nonnegative $a,b$ divisible by $p-1$: the full ray implies $p-1$ is divisible by $12$, hence $(a+b)/2$ is divisible by $6$. Such pairs are dense in the two integral $p$-adic weights. Two-variable Amice uniqueness proves equality of the measures, for example by applying one-variable power-series uniqueness twice, using moments at weights tending to zero. This is an identity after a specified translation. The quadratic homogeneous term in additive weight coordinates of the original principal measure is therefore a linear combination of $(a+b)^2$ and $(a-b)^2$. Indeed the known zero of order at least two makes multiplication by the analytic unit from translation preserve the initial quadratic. 

For the fixed form at $2n+2$ integrate against $x^ny^n\,d\mathcal B$, and put $T=(\eta x/y)^h$. This is in $1+p^e\mathbf Z_p$ everywhere on the unit support. Division by the common unit $c_0(c_1c_2)^n$ gives, at every integer $|j|\le k$, exactly
$$
 U_j=M^{-jh}E_jJ_{n+jh,n-jh}=U_{-j}.
$$
The integral of $T^{-k}(T-1)^{2k}$ is in $p^{2ke}$ after the same division. Expanding it and pairing opposite indices proves (2). Nothing is divided by $p$ in the central difference. More generally for each integer $l\ge2$ and $n\ge lh$,
$$
 (l^2-1) U_0\equiv l^2 U_1-U_l\pmod {p^{4e}}.                    \tag{7}
$$
The Laurent polynomial $T^l+T^{-l}-2-l^2(T+T^{-1}-2)$ is divisible by $(T-1)^4$ in $\mathbf Z[T,T^{-1}]$. This follows either by expanding at one or by the recurrence in $T+T^{-1}$. Integrating and pairing the two equal readings proves (7), since $2$ is a unit. This version permits two widely separated critical arguments of the same form.

For instance if $n=2h$ and $l=2$ then
$$
 3E(2h,2h)I_{2h}\equiv4M^{-h}E(3h,h)J_{3h,h}
                   -M^{-2h}E(4h,0)J_{4h,0}\pmod {p^{4e}}.          \tag{8}
$$
The pure holomorphic endpoint $J_{4h,0}$ is a derivative in the invariant elliptic parameter at the original finite orbit. Its residual Euler factor $1-\rho^{-(4h+1)}$ must be kept. It is a unit here: modulo $\pi$ one has $\rho^{4h}=1$ and $\rho\equiv a_p(E)$; if $a_p(E)\equiv1\bmod p$ the Hasse bound for the covered large $p$ forces $a_p(E)=1$, whereas the full ray gives $a_p(E)=\pi+\rho\equiv2\bmod M^2$.

### A rational two-value test and its complex generating function

With $n=3h$, $l=2$ there is no weight-zero endpoint. Since $h\ge4e$ on the stated ray, all three Euler products are one modulo $p^{4e}$. For all positive $6\mid h$ define the fixed rational $S$-integer
$$
 C(h)=4M^h J_{4h,2h}-J_{5h,h}.
$$
Both terms have absolutely convergent ideal series for the same character $\bar\psi^{6h+1}$. Equations (2) and (7) give, whenever $p-1\mid h$,
$$
                   C(h)\equiv3M^{2h} I_{3h}\pmod {p^{4e}}.         \tag{9}
$$
Thus $v_p C(h)<4e$ suffices for finiteness of the entire usual $p$-primary group of $E/\mathbf Q$. For a test equivalent to finiteness, fix this $p$, let $h_j=(p-1)^2p^j$, and use the actual quadratic comparison of the cited Katz measure. The limit
$$
 \lim_{j\to\infty} C(h_j)/h_j^2
        =27\lim_{j\to\infty} I_{3h_j}/(3h_j)^2                    \tag{10}
$$
is nonzero if and only if the entire usual $p$-primary group is finite. Indeed $M^{2h_j}\to1$ and $4e-2v_p(h_j)\to\infty$. The diagonal comparison from the two-direction measure applies also with the constant weight multiplier $3$, by Taylor expansion of the same analytic branch and the same unit-period convergence. The implication when the group is infinite uses its corank contribution to the actual Selmer Fitting ideal. Nonvanishing on the finite side uses the original nondegenerate anticyclotomic mixed height.

One can see precisely what this arithmetic test does on the complex side. Define nonzero fixed complex constants
$$
 d_0=\frac{M}{\delta u_0\Omega},\qquad
 d_1=\frac{M^4\tau}{(u_0\Omega)^6},\qquad t_0=\frac{\tau}{M}.
$$
For $h=6k>0$ let $\alpha=\psi(\mathfrak a)$ range over all original ideals prime to $90$. Direct substitution in (1) gives
$$
 \frac{C(h)}{d_0d_1^h(5h)!}
 =-\sum_\alpha \frac{1}{\alpha}\left(\frac{\bar\alpha}{\alpha^5}\right)^h
   +4\,\frac{(4h)!}{(5h)!}\,t_0^h
       \sum_\alpha\frac{1}{\alpha}\left(\frac{\bar\alpha^2}{\alpha^4}\right)^h .
                                                                    \tag{11}
$$
The two ideal sums include the unit ideal and tend to one. The factorial ratio in the second term decays faster than any geometric progression. In particular $C(h)$ is nonzero for every sufficiently large $6\mid h$.

More strongly, the fixed rational power series $\sum_{k\ge1} C(6k) Z^k/(30k)!$ is meromorphic on the whole complex plane. After replacing $Z$ by $Z/d_1^6$ and dividing by $d_0$, its poles are all the distinct simple poles of
$$
 -\sum_{\alpha}\frac1\alpha\,\frac{z_\alpha Z}{1-z_\alpha Z},
 \qquad z_\alpha=(\bar\alpha/\alpha^5)^6.                          \tag{12}
$$
Indeed $\sum_\alpha |\alpha|^{-1}|z_\alpha|<\infty$, giving locally uniform convergence off these poles. Equality of two $z_\alpha$ first forces equal norms; the ratio $\beta/\alpha$ then lies on the unit circle in $K$ and its $36$th power is one. Thus it is a unit of $K$ and represents the same ideal. The second term in (11) has an entire generating function by the factorial ratio and the uniform bound on the absolutely convergent ideal sums. Hence none of the poles cancels. This gives a fixed rational series of infinite Hankel rank by the elementary linear-recurrence criterion for rational generating functions. In particular (9) constrains the coefficients of an explicit nonrational series. The divisibilities in (9) concern $C(h)$ before its factorial is removed. The set of $p$ on which (10) is nonzero remains to be determined.


## 补证：Integral original Hankel matrices and their actual tame support

完整补证原稿见 [来源笔记](../notes/2026-12-09-integral-hankel-matrices-and-the-tame-support-of-the-two-critical-values-of-one-cm-form.md)。以下保留全部证明正文。

# Integral Hankel matrices and the tame support of the two critical values of one CM form

Let $E:y^2=x^3+225$, $M=90$, and define for $k\ge1$ the rational number
$$
        b_k=4M^{6k}J_{24k,12k}-J_{30k,6k}.
$$
The indices, the Néron differential and the primitive conductor in $J$ are those of [the two critical values on a single Fricke row](../notes/2026-12-09-fricke-symmetry-and-two-noncentral-values-of-one-period-polynomial-for-the-original-ordinary-quadratic-coefficient.md). In particular $b_k=C(6k)$ there. Both summands are in $\mathbf Z[1/30]$ and have the same total weight. We prove that Hankel minors of the original $b_k$, with no factorials divided from their entries, are nonzero on linear windows. This bounds the number of nonzero residue cells in a specified pushforward of the two-direction measure. The same matrices, sampled on one common principal stride, give an exact rank test for the usual primary group.

## Integral size and positivity

There exist a fixed integer $L\ge1$, a nonzero real number $b$, and a positive real number $r$, such that
$$
 L^{k+1} b_k\in\mathbf Z,\qquad
 b_k=b\,r^k(30k)!\left(1+O(e^{-\kappa k})\right)\quad(k\ge1)       \tag{1}
$$
for some $\kappa>0$. The asymptotic is the unit-ideal term in (11) of the Fricke comparison: the nonunit ideals have norm at least seven, their absolute sum in the farther critical value is $O(7^{-12k})$, and the other value carries $(24k)!/(30k)!$ times a fixed geometric factor. In the notation there one can take $b=-d_0$ and $r=d_1^6>0$.

Here a uniform bound on the possible old denominators is needed, beyond the fact that each individual entry is $S$-integral. In the [integral construction of the table](../notes/2026-12-09-linear-size-full-rank-minors-of-the-integral-two-index-table-of-critical-values-of-the-coefficient-225-curve.md), first apply the elliptic derivation to $x$ on the affine short Weierstrass fibre and then evaluate at each primitive torsion section. Apply the horizontal derivation on the marked enhanced base to the resulting function. These take place in fixed finite-type algebras in characteristic zero. To see this directly for the second stage, take the enhanced Weierstrass coordinate ring with discriminant inverted, adjoin the finite étale level coordinates, and use the unique extension of its derivation to that cover. The primitive marked sections avoid the zero section on this open and their affine coordinates are regular. The first-stage algebra is obtained by adjoining the affine fibre coordinates, on which the invariant derivation takes $x$ to $2y$ and $y$ to $3x^2+A$. Restriction to each marked section is an algebra map between these two algebras. Fixed number-field constants may be included as generators with zero derivative.

Choose generators of the second algebra scaled by rational integers so that all specialize to algebraic integers at the specified CM point. After clearing fixed rational polynomial coefficients a fixed integer times its derivation preserves the ring over $\mathbf Z$ generated by these scaled generators. Choose generators of the first algebra and scale them so all their images at the finitely many sections belong to that integral polynomial ring. A fixed integer times the first derivation preserves this first integral polynomial ring in the same way. The initial $x$ has only a fixed denominator. This argument scales the two derivations before iteration; it does not differentiate on the torsion scheme in the elliptic direction. After specialization, the normalization by $\delta$ has only a fixed denominator, the sixth-root factors are units, and all other fixed rational scalings introduce at most a fixed exponential denominator. The numbers of derivatives in the two stages are $O(k)$. Taking a common positive integer power large enough proves the first part of (1), since its values are rational. In particular one may use the single integral sequence $d_k=L^{k+1}b_k$.

For some integer $D_0>0$ and all $d\ge1$, the matrix
$$
                (b_{m+i+j}/b)_{0\le i,j<d},\qquad m=D_0d,           \tag{2}
$$
is positive definite. We give uniform lower and perturbation bounds because positivity of the entries would be insufficient. Remove the positive scalar $r^m(30m)!$ and the positive row and column factors $r^i(30m)^{30i}$. For the gamma main term, the resulting quadratic form on $P(X)=\sum_{i=0}^{d-1}p_iX^i$ is
$$
 \int_0^\infty \left|P\big((t/(30m))^{30}\big)\right|^2
                  \frac{e^{-t}t^{30m}}{(30m)!}\,dt.
$$
Normalize $\max_i|p_i|=1$. On the segment $s=t/(30m)\in[1,1+\epsilon]$ the new density in $ds$ is bounded below by a positive absolute constant times $\exp[-30m(\epsilon-\log(1+\epsilon))]$, by the elementary two-sided Stirling bound. For each fixed $\epsilon>0$,
$$
        \int_1^{1+\epsilon}|P(s^{30})|^2ds\ge \exp(-c_\epsilon d).
$$
For example make the change $X=s^{30}$; its density is bounded below on the fixed interval. The coefficients of each orthonormal shifted Legendre polynomial of degree $j$ there are bounded in absolute value by $C_\epsilon^{j+1}$. This follows from the Legendre three-term recurrence, since multiplication by the fixed affine coordinate has bounded norm on the sum of absolute monomial coefficients, and the orthonormalization adds only a square root of a linear factor. Expand $P$ in these polynomials and use Cauchy–Schwarz on any of its monomial coefficients of absolute value one. This proves the lower bound.

The absolute perturbation in the same quadratic form is at most
$$
       c\,d^2 e^{-\kappa m}(1+2d/m)^{60d}.
$$
In fact the gamma matrix entries after the displayed scalings are bounded by this last power without the other factors, by multiplying at most $60d$ consecutive factors each at most $30m+60d$ after normalization. First choose $\epsilon$ so $30(\epsilon-\log(1+\epsilon))<\kappa/3$. Then choose $D_0$ so the remaining $d$-dependent terms are absorbed by the other two thirds of $\kappa m$, enlarging it also for bounded $d$. The perturbation is strictly smaller than the gamma lower bound. This proves (2).

Let $H_d$ denote the determinant of the corresponding integral matrix $(d_{m+i+j})$. The extra factors are separate row and column factors, so $H_d\ne0$. By (1) and Hadamard's inequality,
$$
                         \log |H_d|\le C d^2\log(2d).                \tag{3}
$$
All constants, including the index ratio $D_0$, are fixed independently of a study prime.

## Identification of the finite-field matrix on the genuine ordinary grid

Take the same full split ray, connected marking $\pi$ and original bounded measure $\beta$ before the trivial tame pushforward, using (2) of [the two-division-direction comparison](../notes/2026-12-09-the-two-ordinary-division-directions-of-the-original-katz-measure-and-a-common-rational-sequence-for-both-reduction-types.md). Restrict to the two unit groups. For $a,b$ divisible by six the unit moments used below are
$$
      \int x^a y^b\,d\beta=c_0 c_1^a c_2^b E(a,b) J_{a,b} .         \tag{4}
$$
Here $E(a,b)=(1-\pi^a/\rho^{b+1})(1-\pi^b/\rho^{a+1})$, and $c_1,c_2$ are each the same $\Omega_p$ times a unit in $\mathbf Z_p^\times$, as in the preceding comparisons. We spell out why the tame components needed in (4) are present. Fix any two tame characters each trivial on $\mu_6$. In both variables multiply by arbitrary primitive wild characters of sufficiently large conductors. The full finite Fourier calculation (3) of the two-division-direction source is unchanged: the finite character at a global $\epsilon\in\mu_6$ is trivial in each slot; the character signs on $-1$ are also one. The first additive transform gives its actual Gauss sum times the inverse character on units; the two congruences for the scalar $c$ contribute exactly the same two fixed group arguments and the same cross-conductor factors as there. The finite pair therefore agrees with the Katz measure at every deep character of this tame component, with the same $c_0$ and the same two group elements, evaluated now on the complete finite characters. Successive bounded Fourier uniqueness in both variables identifies the full component with these scalings. This applies to the tame characters of $x^a,y^b$ used here. The unreplaced $M^2$ from the ideal period in the second variable is already included in $c_2$. Equivalently, after selecting these components one may use the four analytic theta germs in Bannai–Kobayashi Proposition 3.5. Our exponents in (4) have $a>b>0$, inside the right-hand interpolation range.

Put $\sigma=M c_1/c_2\in\mathbf Z_p^\times$ and define a signed integral measure on $\mathbf Z_p^{\times6}$,
$$
 \nu=4\big((\sigma x^4y^2)^6\big)_*\beta
                       -\big((x^5y)^6\big)_*\beta .                 \tag{5}
$$
Only the two unit slots are used in (5). The sixth powers ensure the measure depends only on the preceding allowed finite components. Write $D_p=(c_1^5c_2)^6$, an unramified unit, and push $\nu$ to $\mathbf F_p^{\times6}$ by reduction of its argument. Let $\bar\nu(z)$ denote the reduction of the resulting integral coefficient at $z$, and
$$
             s_p=\#\{z\in\mathbf F_p^{\times6}:\bar\nu(z)\ne0\}.
$$
The symbol $s_p$ in this note counts these cells only; the original signed coefficient at an inert prime is a different quantity. Formula (4) gives for every $k\ge1$
$$
 \int t^k\,d\nu(t)=c_0D_p^k\big[4M^{6k} E(24k,12k)J_{24k,12k}
                                  -E(30k,6k)J_{30k,6k}\big].
$$
Both discarded-factor differences $E-1$ are divisible by $p^{6k}$. Hence, in the residue field,
$$
                    \bar c_0\bar D_p^{\,k}\bar b_k
                      =\sum_z\bar\nu(z)z^k .                       \tag{6}
$$
In particular a consecutive matrix in (2) has rank at most $s_p$ after reduction. For a square block of side at least $s_p$, its rank is exactly $s_p$: after multiplying rows and columns by units it factors as a Vandermonde matrix times the diagonal matrix with nonzero entries $\bar\nu(z)z^m$ times the transpose of the same Vandermonde matrix. This applies over the full residue field and the rank of the original rational matrix is unchanged by extension. Exclude also the finitely many prime factors of $L$.

There is a simultaneous Frobenius action on the actual coefficients. At the first finite level both slots in the definition of $\beta$ run over $\mathbf F_p^\times$. Lift unramified arithmetic Frobenius to fix $\mu_p$, which is possible as the cyclotomic extension of degree $p-1$ is totally ramified. On the étale $E[\rho]$ slot its eigenvalue is $s=\pi\bmod\rho$, the reduction of $a_p(E)$ in $\mathbf F_p^\times$. By the Weil pairing its eigenvalue on $E[\pi]$ is $s^{-1}$. The old field is split, and the inverse connected Fourier transform uses an additive $p$th root fixed by this lift. Replacing its additive summation variable $a$ by $s^{-1}a$ gives
$$
     \mathrm{Fr}_p\big(\beta_{1,1}(x,y)\big)=\beta_{1,1}(sx,sy).
$$
The unit $\sigma$ is in $\mathbf Z_p$. Each map in (5) therefore rotates the output by $s^{36}$, so $\bar\nu(z)^p=\bar\nu(s^{36}z)$. In particular the support counted here is a union of entire orbits of this specified action.

From (2), (3), and (6) we obtain
$$
\begin{split}
 s_p&\gg \sqrt{\log p/\log\log p}\quad\text{for all sufficiently large covered }p,\\
 s_p&\gg_\epsilon p/(\log p)^{1+\epsilon}
      \quad\text{on a relative-density-one set of covered }p
            \quad(\epsilon>0).                                    \tag{7}
\end{split}
$$
For the first assertion choose an integer $d$ of size a sufficiently small multiple of the square root in (7). Then $0<|H_d|<p$, so its reduction has full rank $d$. For the second take $X<p\le 2X$ and $d=\lfloor X/(\log X)^{1+\epsilon}\rfloor$. Each $p$ in that interval with $s_p<d/2$ divides the same $H_d$ to order at least $d/2$. This follows by splitting off a maximal unit minor over $\mathbf Z_p$ or using Smith form. By (3) there are $O(d)$ such primes. The covered full ray with the specified old splitting is a fixed positive-density Chebotarev condition, giving $\asymp X/\log X$ primes on these intervals. Dyadic summation proves (7). For example at least one supported cell has multiplicative order $p^{1-o(1)}$ on this density-one set: in the cyclic group of order $(p-1)/6$ there are at most $U\,\tau((p-1)/6)$ elements of order at most $U$, and the divisor bound is $p^{o(1)}$.

## The principal-stride matrices

Keep any one of the covered primes. Put $h_j=(p-1)^2p^j$ and write
$$
       K_p=\lim_{j\to\infty} I_{h_j}/h_j^2 .
$$
The original diagonal comparison proves the existence of this limit and shows that $K_p\ne0$ exactly when the entire usual $p$-primary group is finite. For each fixed positive integer $u$ and $d\ge3$, consider the matrix on the same rational sequence
$$
               \left(h_j^{-2} C((u+i+l)h_j)\right)_{0\le i,l<d}.
$$
Its entrywise limit is $27K_p((u+i+l)^2)_{i,l}$. This is (9) of the Fricke comparison and Taylor expansion on the same branch at each of the finitely many fixed integer multiples of $h_j$. The rank of the limit is exactly three in the finite case and zero in the infinite case; taking first and second successive differences of rows and columns in its leading $3$-by-$3$ submatrix gives determinant $-8(27K_p)^3$. For example the unscaled determinant of those nine rational entries has valuation precisely $6v_p(h_j)+v_p(8(27K_p)^3)$ for all sufficiently large $j$ in the finite case. In the infinite case its valuation is at least $12(1+v_p(h_j))$ by the same fourth-order congruence.

The corresponding determinants in characteristic zero are nonzero for every sufficiently large positive $6\mid h$ at any fixed $u,d$. Indeed the product of the gamma main terms on the diagonal in the permutation formula grows faster than every other permutation product. For a pair of inverted columns, exchanging them to increasing order strictly increases $\sum_i (u+i+\sigma(i))\log(u+i+\sigma(i))$ by strict convexity. Stirling's formula at $(5h(u+i+\sigma(i)))!$ shows exponential dominance in $h$; all common powers and the terms linear in the sum of the indices cancel. The relative error in (1) tends to zero. This applies in particular to the stride $h_j$ in the preceding rank test.

The dense support in (7) concerns values before summing the tame residue cells. The sum of their principal logarithmic moments determines the rank in the last test. The estimates for the individual cells do not give a lower bound for that sum, and the number of study primes giving rank three is still open.

### Comparison with the cyclotomic criterion

Banwait's Theorem B and Proposition 5.2 also use critical values of a single Hecke character. For a good split prime outside the specified exceptional set, the arguments $1,p,2p-1$ of $L(\bar\psi^{2p-1},s)$ give a combination whose valuation is exactly two if and only if the normalized cyclotomic regulator is a unit and the entire usual $p$-primary group is trivial. His Proposition 5.2 identifies the Eisenstein–Kronecker class sums on both sides of the center by continuation. These are precedents for using one form and its reflected critical coefficients. Here the two right-half values in $C(6k)$ return to the anticyclotomic central sequence, via the fourth-order congruence of the Fricke comparison. The rank-three limit tests finiteness of the primary group, including a finite nontrivial group, using the mixed anticyclotomic height. The support estimate (7) concerns the entire tame residue array of this particular two-value combination. See [Barinder S. Banwait, §§5–6, Theorem B](https://arxiv.org/pdf/2609.08431).
