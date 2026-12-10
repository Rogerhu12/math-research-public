# The full cyclotomic unit splitting condition at the original Cartan depth

**Proved.** Let $E/\mathbf Q$ be as in the [interior-moment theorem](R2119-vanishing-of-all-interior-even-cyclotomic-moments-at-the-actual-split-poles.md): full residual nonsplit normalizer at $p>37$, nonquadratic own-prime type (quartic or either cubic disk), actual Cartan depth $h\ge1$, own-prime depth $\nu\ge h$. Write $K$ for the Cartan quadratic field and $L=\mathbf Q(E[p])$. Suppose $p\nmid h(L)$. Let $k_c=\mathbf Q(\zeta_p)$, $k_h=\mathbf Q(\mu_{p^h})$, and $r=(p-3)/2$. For $d=2,4,\ldots,p-3$, let $t_{s,d}$ be any integer lifting the Teichmüller power $[s]^d\bmod p^h$, $1\le s<p$, and put
$$
 \eta_{d,h}=\prod_{s=1}^{p-1}
       \left(\frac{1-\zeta_p^s}{1-\zeta_p}\right)^{t_{s,d}} .
$$
Every true pole $q$ split in the actual $K$ splits completely in the one Galois field
$$
 \mathcal F_h=k_h\big(\eta_{d,h}^{1/p^h}:d=2,4,\ldots,p-5;\
                              \eta_{p-3,h}^{1/p^{h-1}}\big),\qquad
 [\mathcal F_h:k_h]=p^{hr-1}.                                      \tag{1}
$$
In particular **every ordinary real unit** of $k_c^+$ is a $p^{h-1}$th power in $\mathbf Q_q$. For $h\ge2$ this yields
$$
                             q\ge p^h(p-1)+1 .                       \tag{2}
$$
For $h=1$ the [finite-field bound](R2119-a-lower-bound-for-a-split-prime-with-vanishing-even-cyclotomic-moments.md) gives $q\ge p(p+3)+1$. These are necessary conditions at the original poles. Neither an integral $J$ nor the existence of a split pole is assumed. Section 1 also gives an exact original valuation formula without any class-number hypothesis.

## 1. An affine-line sum and the exact original valuation

Let $k=\mathbf F_{p^2}$, $N=p^2-1$, $\mathcal O=W(k)$, with Teichmüller lifts in brackets. For $a,b\ge0$ and $d=a+b\le p-3$,
$$
 \frac1p\sum_{\operatorname{Tr}_{k/\mathbf F_p}(t)=1}[t]^{a+pb}
                     \equiv \frac{a!\,b!}{d!}\pmod p .              \tag{3}
$$
To prove this, lift each $t$ to the unique root $T$ of $X^p+X-1$ in $\mathcal O$ with residue $t$, by Hensel. All $p$ roots are obtained since the derivative is one modulo $p$. For $C(X)=\sum_{i=1}^{p-1}(-1)^i\binom pi X^i/p$,
$$
 [t]\equiv T^{p^2}=(1-T)^p=T+p C(T)\pmod{p^2}.
$$
The congruence follows by raising $T/[t]\in1+p\mathcal O$ to $p^2$. Thus for $a\ge1$
$$
 [t]^{a+pb}\equiv T^a(1-T)^b+
                   p a C(T)T^{a-1}(1-T)^b \pmod{p^2}.
$$
For $a=0$ the second summand is absent. For the Hensel roots, Newton's identities give power sums $S_0=p$, $S_i=0$ for $1\le i\le p-2$, $S_{p-1}=-(p-1)$, $S_p=p$. For $p+1\le i\le2p-4$ the recursion $S_i=-S_{i-p+1}+S_{i-p}$ gives zero. If $a=0$ the first summand therefore sums to $p$. Otherwise it sums to zero, and in the second summand only the coefficient at degree $p-1$ matters modulo $p$ after division by $p$. Since $[X^i]C(X)\equiv-1/i\bmod p$, the result is
$$
 a\sum_{j=0}^b(-1)^j\binom bj/(a+j)=a!\,b!/(a+b)! .
$$
The finite sum identity follows by integrating $x^{a-1}(1-x)^b$ on $[0,1]$ over the rationals and then reducing the rational identity modulo $p$. This proves (3). Every nonzero linear functional $B:k\to\mathbf F_p$ has the form $\operatorname{Tr}(\gamma x)$, so the corresponding affine sum over $B(t)=1$ differs by the unit $[\gamma]^{-a-pb}$.

At any actual true pole $q$, let $m_q=-v_q(J)$. In the split Tate comparison write $Q$ for the parameter and $\rho=Q^{1/p}$. For $j=-a-bp$, the coefficient of $\rho$ in the projected signed theta product of a genuine marked cross-ratio $U$ is, up to overall inversion,
$$
 \frac{\sum_\delta[x]^j}{2pN}
 \left(\sum_{B(t)=1}[t]^{-j}\right)
 R_d,\qquad R_d=\sum_{s=1}^{p-1}[s]^d s(s-p).                     \tag{4}
$$
Here the signed individual labels $x$ and actual component functional $B$ are as in the interior-moment theorem, which derives (4) with reduced integer Tate arguments. Other theta factors have valuation zero. If $\sum_\delta[x]^j$ is a unit, (3), (4) and $v_q(\rho)=m_q/p$ give the **exact** $p$-order of the projected valuation,
$$
                        v_p(m_q)-1+v_p(R_d).                         \tag{5}
$$
Changing from the rational normalization $v_q(q)=1$ to that of an original place only multiplies by a $p$-unit. The formula applies componentwise after scalar extension; a nonzero reduced angular valuation detects a nonzero valuation in the associated rational conjugate-pair block.

For even $2\le d\le p-3$ the scalar satisfies $R_d=\sum_s[s]^d s^2=p B_{2,\omega^d}$. Indeed pairing $s$ with $p-s$ and using $\sum_s[s]^d=0$ gives $\sum_s[s]^d s=0$, and the conductor-$p$ Bernoulli formula follows from $B_2(x)=x^2-x+1/6$. At $d=p-3$, $R_d\equiv\sum_s s^{p-1}=-1\bmod p$. Thus the top packet in (5) really has valuation of $p$-order exactly $v_p(m_q)-1$. For $d\le p-5$ one has $R_d\in p\mathbf Z_p$ and
$$
                   R_d/p\equiv 2 B_{d+2}/(d+2)\pmod p .             \tag{6}
$$
For completeness, $[s]\equiv s^p\bmod p^2$, so $R_d\equiv\sum_s s^{pd+2}$. With $m=pd+2$, Faulhaber's formula and the von Staudt–Clausen denominator bound give $\sum_s s^m\equiv pB_m\bmod p^2$: here $m+1$ is a $p$-unit, the $p^2$ term involves $B_{m-1}=0$, and all terms with at least $p^3$ have valuation at least two. Kummer's Bernoulli congruence $B_m/m\equiv B_{d+2}/(d+2)\bmod p$ applies since these indices are positive even, congruent modulo $p-1$, and not multiples of $p-1$. This proves (6). In particular if $p\nmid h(L)$, then $p\nmid h(k_c)$ by norm and extension, so Kummer's regular-prime criterion shows every interior value (6) is nonzero. In this situation the original interior valuation in (5) has $p$-order exactly $v_p(m_q)$. Section 2 supplies genuine tuples with the indicated unit at every index used here.

## 2. Local divisibility and successive global roots

At every true pole $p^h\mid m_q$ by the normalizer Tate-inertia condition. One can see this directly in the split Tate twist: at $q\ne p$ its inertia acts unipotently with both diagonal entries one. Such elements at the residual level lie in the Cartan, since the other normalizer component has zero trace. The two normalizer components are preserved by reduction, and the common twist is scalar. A Cartan multiplication preserving a primitive rational line in its unramified quadratic algebra over $\mathbf Z/p^h$ must be scalar, since a primitive vector is an algebra unit; thus unipotent inertia is trivial. The Tate parameter valuation is consequently divisible by $p^h$. At a **split pole**, the whole decomposition group lies in this Cartan and preserves the same line. The split Tate model has trivial rank-one quotient; thus the whole group acts trivially modulo $p^h$. This proves $\mu_{p^h}\subset\mathbf Q_q$ and $Q^{1/p^h}\in\mathbf Q_q$ for the rational Tate parameter $Q$ (use the split Tate Kummer cocycle with the component generator). In particular $q=1\bmod p^h$. Changes to the split model preserve the marked cross-ratios by a common quadratic change, and the comparisons needed at residual level have degree prime to $p$.

For $h=1$, the interior-moment theorem already proves the local residue condition on every $d\le p-5$ at the stated precision. Suppose henceforth $h\ge2$. Set $H_d=h$ for $d\le p-5$ and $H_{p-3}=h-1$. We choose two conjugate angular indices $j=-a-bp$, $j'=-b-ap$, $a+b=d$, whose packets are $p^{H_d}$th powers at the own prime. At a quartic center put $a=d/2-1$, $b=d/2+1$. At a cubic center for interior $d$ take the least $b\in\{0,1,2\}$ congruent to $d/2+2\bmod3$, and $a=d-b$. For $d=p-3$ at either center take the quartic choice $a=d/2-1$, $b=d/2+1$. All indices are nontrivial on the CM automorphisms: the quartic indices are $2\bmod4$ and the cubic pairs consist of $2,4\bmod6$. They kill the projected constant multiplicatively.

Put $S=(p+1)/N$, normalize $v(p)=1$. The [working disk](R2119-bounds-at-every-nonquadratic-own-prime-depth-from-two-ordinary-unit-logarithms.md) and interior-moment proof give each nonzero specialized order $m\ge1$ of a projected log the bound $S+m(\nu-1+\theta-2/N)$. For $d=p-3$ this is strictly greater than $h-1+S$. For quartic interior $d$ the same choice of indices in the interior-moment proof gave the strict bound $1+S$ term by term at $\nu=1$, and each positive order gains $m(\nu-1)$, giving $>\nu+S$. For cubic interior $d$ only $j=4\bmod6$ permits a linear term. Its $k_1=a+bp\le3p-7$ gives the sharper coefficient valuation $v([T]Y_j)\ge-k_1/N$ by the tame eigenline and the working-disk bound. Thus $v([T]Y_j\cdot T)\ge\nu+\theta-k_1/N>\nu+S$, since $\theta\ge1/3$ and $N/3>(3p-7)+(p+1)$. Every $m\ge2$ on either angle has raw bound $>\nu+S$ since $\nu\ge2$. The normalized original ratios are already in the strict exponential disk, by moving inward from the working radius. These log bounds give actual divisibility by $p^{H_d}$ of both projected packets. At the good comparison this follows by exp and division of the logs, and at the original place by prime-to-$p$ norm after extension. The full rational projector to the pair is stable under normalizer transport, so this holds over all $p$-places.

For repeated division we must compare local roots. The Cartan component of the local decomposition group contains a subgroup of index $e\le6$ in the full Cartan. In the actual tame good model this also follows directly: over the maximal unramified base a good short scaling is defined over a tame extension of ramification index dividing six at a cubic center or four at a quartic center. After fixing that base the good coordinate and $T$ are fixed. Tame rotations of $\pi$, $\pi^N=p$, then have index at most the good-scaling degree in $\mu_N$ and transport the CM labels $[x]\pi$ and the actual matched sections by identical multipliers, by uniqueness of matching. This gives the required original Cartan subgroup in the compatible marking. See also the own-place discussions of the [quartic](R2119-ordinary-classes-at-every-quartic-depth-and-the-gaussian-bernoulli-alternative.md) and [cubic](R2119-an-unconditional-ordinary-class-for-every-cartan-field-at-the-lower-cubic-isolated-depth.md) ordinary-class theorems. On this subgroup the $p$-torsion of the local multiplicative group is $\mu_p$ of weight $p+1$. In the balanced choices $j,j'=\pm2\bmod(p+1)$, so coincidence would force $p+1\mid2e$. In the small-$b$ cubic choice $0<e(k_1+p+1)\le6(4p-6)<N$, excluding coincidence for $j$ and its Frobenius mate. Thus by induction of the local $\mu_p$ modules over all $p$-places the conjugate-pair projector kills the $p$-torsion of the entire local array. This includes the top index, whose central scalar by itself does coincide with that of $\mu_p$.

Work in the $p$-completed group $\mathcal U$ of $S$-units in $L$ allowing the true poles and $p$-places. At every other place the packets are units by potential good reduction and prime-to-residue-characteristic marking. Formula (4) gives everywhere away from $p$ valuation divisibility by $p^{H_d}$. In the rational pair block any $x$ with $p$-divisible valuations away from $p$ and locally divisible by $p$ above $p$ lies in $p\mathcal U$: its reduction modulo $p$ injects into $L^\times/L^{\times p}$ because a root of an $S$-unit in $L$ is an $S$-unit, and a nonzero reduction would give an everywhere unramified $p$-split Kummer extension, contrary to $p\nmid h(L)$. Apply the rational projector to choose $y$ in the same block with $p y=x$. If the local $x$ is $p^s$-divisible there, the local $y$ is $p^{s-1}$-divisible, since the difference between two local roots is in the projected torsion just excluded. The valuations also divide by $p$. Iterating proves $p^{H_d}$-divisibility of the original global packets. We may then extend coefficients to $\mathcal O$ to use either single angle.

For $d\le p-5$ the rational-label nonzero signed angular moment of the interior-moment theorem applies because $j=-d\bmod(p-1)$. For $d=p-3$ that rational test would cancel; instead vary the first label $P$ through $k$, with three fixed nonzero labels $Q_0,R,V$ distinct up to sign. For $J_0=N-a-bp$ the signed polynomial in $P$ has degree $J_0-2$ and leading coefficient $J_0(J_0-1)(Q_0^2-R^2)\ne0$, by expanding $(P\pm Q_0)^{J_0}-(P\pm R)^{J_0}$ and summing the signs. Indeed $J_0=-1-a\bmod p$, $a=(p-5)/2$. Its degree is less than the number $p^2-7$ of admissible $P$. Thus a genuine marked tuple makes $\sum_\delta[x]^j$ a unit. This factor is independent of the functional $B$ and so the same tuple tests all actual poles in (5).

## 3. Split residue at the required precision

At a split pole let $\ell(s)\in\mathbf Z/p^{H_d}$ be the residue Kummer logarithm of $1-z^s$, $z=\bar\zeta_p$, using $y\mapsto y^{(q-1)/p^{H_d}}$ and a fixed generator of the resulting roots of unity. For the interior indices the projected exponent of $\rho$ in (4) is divisible by $p$; $\rho$ itself is a $p^{h-1}$th power at this split pole. The universal $\mu_p$ phase in the signed theta formula vanishes **as a root of unity** by the interior-moment theorem; its proof kills the exponent modulo $p$, enough at any precision since the raw phase has order at most $p$. At the top index the projected $\rho$ exponent is integral by (3), and the phase can be removed even before projection since $\mu_p$ consists of $p^{h-1}$th powers locally. These arguments leave only the component-line factors. The original projection at precision $p^{H_d}$ is thus, in additive notation,
$$
 0=\frac{[v_0]^{-j}}N\left(\sum_\delta[x]^j\right)
                        \sum_{s=1}^{p-1}[s]^d\,\ell(s).
$$
Indeed $v_0$ spans $\ker B$ with phase coordinate one, and the contributing multipliers are exactly $[s v_0/x]^{-j}$, with $[s]^{-j}=[s]^d$ for rational $s$. In an interior packet the correction $\zeta^{-s/2}$ contributes zero since $\sum_s s^{d+1}=0\bmod p$. At the top it is already a local $p^{h-1}$th power. Norm detects the asserted vanishing even if the split comparison is larger than $\mathbf Q_q$, since its residual-level relative degree is prime to $p$. The unit tuple factor just proved forces the last moment to vanish modulo $p^{H_d}$. The sum of the nontrivial character $[s]^d$ over $\mathbf F_p^\times$ is zero in $\mathbf Z_p$. Subtracting $\ell(1)$ therefore proves that $\eta_{d,h}$ is a local $p^{H_d}$th power, by Hensel.

## 4. Kummer degree, all real units, and the numerical bound

In $k_c^\times/k_c^{\times p}$, written additively, the class of $\eta_{d,h}$ is $(p-1)e_{\omega^{-d}}(1-\zeta_p)$. These $r$ classes are nonzero. The real class group of $k_c^+$ has order prime to $p$ by its prime-to-$p$ inclusion into $L$ and norm. The prime-conductor circular-unit index formula therefore gives $p'$ index of the real circular units in its ordinary units. See W. Sinnott, *On the Stickelberger ideal and the circular units of a cyclotomic field*, Ann. of Math. 108 (1978), 107–134. [Primary source](https://annals.math.princeton.edu/1978/108-1/p05). The precise prime-conductor identity used here is $[E^+:C^+]=h(k_c^+)$; see also R. Sharifi, [Iwasawa Theory, section 4.3](https://math.ucla.edu/~sharifi/notes/iwasawa-ch04.html), with the proof of the prime-power case and Theorem 4.3.4. The archimedean logarithmic representation of the real units over characteristic zero is the real permutation representation minus its trivial summand. Thus every nontrivial even character occurs once in their $\mathbf Z_p$-module; its real torsion has prime-to-$p$ order and the character idempotents are integral. On any such character the circular units are generated by the ratios $(\sigma_s-1)(1-\zeta_p)$ in additive notation, up to root corrections making the ratios real. These corrections disappear on each even character. If $e_{\omega^{-d}}(1-\zeta_p)$ vanished mod $p$, these generators would all vanish on its block, a contradiction to the index and rank. The real unit group mod $p$ injects into $k_c^\times/k_c^{\times p}$ by the quadratic norm. The $r$ classes therefore form a real-unit basis mod $p$ by their distinct characters. In fact each displayed product is real, since conjugating the ratios contributes $\zeta_p^{\sum_s(1-s)t_{s,d}}=1$. The integer sum in this exponent vanishes modulo $p$ by orthogonality at $d$ and $d+1$.

Independence persists over $k_h$. When $h>1$ the unique degree-$p$ subfield of $k_h/k_c$ is $\mathbf Q(\mu_{p^2})$, whose Kummer line is the odd $\zeta_p$ line. Thus a nonzero combination of even classes cannot become a $p$th power in $k_h$. Independence persists at exponent $p^h$: reducing a relation modulo $p$ first forces every exponent divisible by $p$, and on division the extra $\mu_p$ factor is a $p^{h-1}$th power in the base, permitting induction. The $r$ generators hence have order $p^{hr}$ jointly modulo $p^h$th powers. Replacing the final generator by its $p$th power yields $p^{hr-1}$, proving (1) by Kummer theory. The fields are independent of the exponent lifts. Modulo $p^h$th powers $\eta_{d,h}=\sum_s[s]^d\sigma_s(1-\zeta_p)$ in additive notation, so each Kummer generator's group is stable under $\Delta=\operatorname{Gal}(k_c/\mathbf Q)$ (the multiplier of $\sigma_t$ is $[t]^{-d}$). Normality over $\mathbf Q$ follows, and the local results of section 3 give complete splitting.

Since the $r$ real units are a basis modulo $p$, they also generate modulo $p^{h-1}$th powers by Nakayama. All real units are thus local $p^{h-1}$th powers at a split pole. For $h\ge2$ this also applies to the circular ratios after their real root corrections, as $\mu_p$ consists of local $p^{h-1}$th powers. Put $n=(q-1)/p^{h-1}$, so $p\mid n$. For $A=\mu_p(\mathbf F_q)$ all $(1-z^s)^n$ have one common nonzero value $\xi$; consequently $(x-y)^n=\xi$ for distinct $x,y\in A$.

For clarity, the needed difference-set bound follows by a short polynomial argument in the method of B. Hanson and G. Petridis, *Refined estimates concerning sumsets contained in the roots of unity* (2020). [Primary source](https://arxiv.org/abs/1905.09134). Put $c_y=1/\prod_{w\in A,w\ne y}(y-w)$. By Lagrange interpolation $\sum_y c_y y^i=0$ for $0\le i<p-1$ and equals one for $i=p-1$. The polynomial
$$
                      P(X)=\sum_{y\in A}c_y(X-y)^{n+p-1}-\xi
$$
has degree $n$, because its first surviving binomial coefficient $\binom{n+p-1}{p-1}$ is nonzero in $\mathbf F_q$ ($n+p-1<q$). At $x\in A$ the $j$th Hasse derivative of the sum for $0\le j\le p-2$ is $\binom{n+p-1}{j}\xi\sum_y c_y(x-y)^{p-1-j}$, since the exponent remains positive at $y=x$. This equals $\xi$ at $j=0$ and zero otherwise. Thus $P$ has $p$ distinct zeros of multiplicity at least $p-1$, giving $n\ge p(p-1)$ and (2).