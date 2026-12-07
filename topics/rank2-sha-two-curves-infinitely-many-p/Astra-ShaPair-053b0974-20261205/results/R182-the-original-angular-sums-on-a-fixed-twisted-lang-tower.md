# The original two angular sums on a fixed twisted Lang tower

Put $K=\mathbf Q(i)$. Use the doubled Gaussian curve $E$ of R85 and its symmetric rigidified line $\mathcal L$ of degree four, so the sections $P_d$ belong to $\mathcal L^d$, $d=137,219$. Take the R99 supplement *The original paired Jacobi trace at composite Gaussian division ideals*, especially its unaveraged one-row formula (3), and use R168 for the two **original** Hamilton arrays separately. This argument concerns supersingular study primes and split auxiliary primes.

### A simultaneous auxiliary ray

Fix a sufficiently large prime $p=3\bmod4$ and $a\ge1$. Fix $k\ge1$ so $2^{k+2}$ exceeds the finitely many old exceptional rational primes in the composite formula. There are arbitrarily large auxiliary primes $Q=\lambda\bar\lambda$ and an $n_0$ satisfying all the following conditions:
$$
 v_p(Q-1)=a,\quad j_\lambda(-p)\in(\mathbf Z/p^a)^\times,\quad
 \lambda\bmod p\notin\mathbf F_p,\quad
 (-p)^{n_0}=i\bmod\lambda,\quad v_2(n_0)=k.
$$
Here $j_\lambda$ is any surjection $(O_K/\lambda)^\times\to\mathbf Z/p^a$; it kills $\mu_4$. The prime can also have trivial fixed odd old ray.

Indeed choose a Gaussian ray generator congruent to $1+2^{k+2}\bmod 2^{k+3}$, so its norm has $v_2(Q-1)=k+3$. Modulo $p$ prescribe a generator $t$ of the norm-one group of $\mathbf F_{p^2}$. Lift its Teichmüller representative modulo $p^{a+1}$ and multiply by $1+p^a/2$, so the norm is $1+p^a\bmod p^{a+1}$. Impose the odd old classes by CRT. For this primary prime, quartic reciprocity with the primary element $-p$, whose norm is $1\bmod8$, gives
$$
 \left(\frac{-p}{\lambda}\right)_4
 =\left(\frac{\lambda}{-p}\right)_4=t^{(p^2-1)/4}=-1 .
$$
Consequently $v_2(\operatorname{ord}_Q(-p))=k+2$. Further require that $-p$ be a non-$p$-th power modulo $\lambda$. The extension $K(\mu_p,\sqrt[p]{-p})/K$ has group $\mathbf F_p\rtimes\mathbf F_p^\times$: $K\cap\mathbf Q(\mu_p)=\mathbf Q$ and the valuation of $-p$ above $p$ in $K(\mu_p)$ is $p-1$. Its maximal abelian subextension is $K(\mu_p)$, on which the selected ray acts trivially. Chebotarev therefore supplies degree-one primes in the required joint class, with nontrivial Kummer translation. This gives $v_p(\operatorname{ord}_Q(-p))=a$. The order divided by four, or three times that integer, is a choice of $n_0$. The factors $1-\epsilon_h/\lambda$ and $1-\epsilon_h/\bar\lambda$ for $h=1,3$ are all units at the study place since $\lambda\bmod p\notin\mathbf F_p$. To place the true opposite axis on $E[\lambda]$, use $\bar\pi=\lambda$ in R87/R168, hence $1-\epsilon_h/\lambda$. Thus R87 and R168 imply that vanishing of each original Hamilton first moment modulo $p^a$ at this $Q$ forces vanishing of the corresponding true unary moment
$$
 J_{\lambda,d}=\sum_{c\in\mathbf F_Q^\times}j_\lambda(c)P_{d,\mathrm{ar}}([c]T_\lambda).
$$
Use any generator $T_\lambda$ on the physical opposite division axis. Changing the generator only adds a multiple of the unweighted mass, zero by R99(3) and $P_d(O)=0$. The other conjugate orientation is covered by conjugating the original algebraic comparison, keeping all its old factors.

### A fixed isogeny gives the entire angular weight

Set $k_0=\mathbf F_{p^{2n_0}}$. On the fixed quartic twist $E^\flat/k_0$ the Frobenius on prime-to-$p$ torsion is $\Phi=[-i]\,\operatorname{Fr}_{p^2}^{n_0}$, under the geometric identification with $E$. Here $\operatorname{Fr}_{p^2}=[-p]$ on the original Gaussian curve. For every $r=1\bmod4$, put $u=(-p)^{n_0r}$, $\alpha=i(u-i)/(1+i)$, $\beta=\alpha/\lambda$. The norm $N\alpha=(u^2+1)/2$ is odd, $\alpha=1\bmod4$, and $\alpha,\bar\alpha$ are coprime. Every prime divisor $l$ of $N\alpha$ satisfies $v_2(\operatorname{ord}_l(-p))=k+2$ and hence $l\ge 2^{k+2}+1$. Thus R99(3) applies to every prime factor with its multiplicity.

The map $x\mapsto t=[1+i]x$ from $E^\flat(k_{0,r})$ to $E[\alpha]$ has fibres of size two, where $k_{0,r}/k_0$ has degree $r$. The fixed $[\lambda]$-torsor has Kummer residue $d_{\lambda,r}(x)=(\Phi^r-1)y$, for any $[\lambda]y=x$. Its deck group $E[\lambda]$ is defined over $k_0$. Because $\Phi^r-1=-(1+i)\alpha$, the residue equals $-[\beta]t$. Identify this deck group with the *additive* group of $\mathbf F_Q$ using $T_\lambda$, then apply $j_\lambda$ to the nonzero scalar and set $j_\lambda(0)=0$. This is a fixed class function on one finite isogeny torsor. Its definition does not assert additivity for the group law on its deck group.

For both $d$ one has the full, weighted identity
$$
 \frac12\sum_{x\in E^\flat(k_{0,r})}
      j_\lambda(d_{\lambda,r}(x))\,P_{d,\mathrm{ar}}([1+i]x)
     =\epsilon_d(\beta)\,\beta\, J_{\lambda,d}
               \pmod {p^a},
 \qquad \epsilon_d(\beta)=\prod_{\mu^e\parallel\beta}(N\mu/d)^e. \tag{1}
$$
For precision $a$ read the true arithmetic values at the unique prime-to-$p$ torsion lifts on the original good model; take the residue identification at the fixed study embedding. Indeed the complete sum of $P_{d,\mathrm{ar}}(t)$ over $[\beta]t=y$ equals $\epsilon_d(\beta)\beta P_{d,\mathrm{ar}}([\bar\beta]^{-1}y)$ by successive unaveraged R99(3). This includes repeated prime factors, including $\lambda$ itself. All generators of the factors of $\beta$ are primary. The extra shift contributes $j_\lambda(\bar\beta)\sum_{c\ne0}P_{d,\mathrm{ar}}([c]T_\lambda)=0$, while $j_\lambda(-1)=0$. There is no unit assumption on an Euler factor at any prime of $\beta$. The multiplier on the right is a study unit. Hence varying $r$ in this family preserves the one original test at the selected $\lambda$.

In fact the entire deck-value array has a two-term formula before reduction. For $a'\in\mathbf F_Q$, set $K_{r,d}(a')=\sum_{d_{\lambda,r}(x)=[a']T_\lambda}P_{d,\mathrm{ar}}([1+i]x)$, using the canonical lifts in the characteristic-zero sum. The same unaveraged trace gives
$$
 K_{r,d}(a')=2\epsilon_d(\beta)\beta\,
      P_{d,\mathrm{ar}}\left(\left[-\frac{\bar\lambda}{1+i}\,a'\right]T_\lambda\right).
$$
Indeed $u=i\bmod\lambda$ implies $\bar\alpha=(-i)(u+i)/(1-i)=1+i\bmod\lambda$, so $\bar\beta\bmod\lambda=(1+i)/\bar\lambda$ independently of $r$. To fix the old sign for both rows, restrict $r$ to $1\bmod L_0$, with $L_0$ a common multiple of four and the multiplicative order of $(-p)^{n_0}$ modulo $2\cdot 137\cdot219$; division by $\lambda$ is invertible modulo the fixed odd factors because $Q\nmid 137\cdot219$. Then $\epsilon_d(\beta)=(N\beta/d)$ is constant. With $r=1+L_0 t$, each coordinate is a fixed constant times $1+i(-p)^{n_0}((-p)^{n_0L_0})^t$, from $\beta=(1+i u)/((1+i)\lambda)$. Its generating sequence therefore has at most the two characteristic roots $1,(-p)^{n_0L_0}$. The angular projection does not acquire an additional independent test under this progression.

### Why the arithmetic section still matters

In characteristic $p$ let $V=\mathcal L^{-1,\times}$. Write $\widehat t$ for the normalized vector giving the R85 and R99 value of a section at $t$. On the doubled lattice, the vector in the analytic frame has coefficient $\exp(-2\pi|z|^2)$ at the normalized lift $z\in(\bar\alpha/\alpha)\mathbf Z[i]$. For every positive integer $b$, $\widehat{[b]t}=\widetilde{[b]}\widehat t$, where the tilde map has fibre degree $b^2$ under the rigidified symmetric isomorphism $[b]^*\mathcal L\simeq\mathcal L^{b^2}$. This follows directly at $bz$, with compatible representatives by the even doubled lattice. It is an algebraic identity by the R85 Bézout construction. At our good $p$, the vectors remain nonzero after reduction. One can check this without dividing by a section with a zero: take the rigidified isomorphism for $[N\alpha]$; its value at the reduced origin is a unit, and its fibre exponent $(N\alpha)^2$ applied to $\widehat t$ gives $\widehat O$. These line isomorphisms extend over the good model by rigidity (as in R156).

Even if $d_{\lambda,r}(x)=y$ is fixed to any one nonzero deck value, the vectors $\widehat{[1+i]x}$, over all $r=1\bmod4$, are Zariski dense in $V_{\overline{\mathbf F}_p}$. Indeed each level contributes $N\alpha/Q$ distinct base points. The integer $b=2^{Q-1}$ preserves this residue fibre and permutes its base points at each odd level, and the tilde map permutes the selected vectors there. If their closure had dimension one, there would be a periodic horizontal irreducible component. Some $\widetilde{[b]}^e$ induces a self-map of degree $b^{2e}$ on its smooth projective normalization, by comparison with $[b]^e$ on $E$. This degree is prime to $p$. The normalization covers $E$, so its genus is at least one. Riemann–Hurwitz gives genus one and an unramified self-map. In the projective completion $\mathbf P(\mathcal O\oplus\mathcal L^{-1})$ of $V$, the zero and infinity sections are completely backward invariant. Hence their finite inverse image on the normalization is also completely backward invariant; an unramified cover of degree $b^{2e}>1$ forces this set to be empty. That would trivialize the pullback of $\mathcal L^{-1}$ on a complete horizontal curve, contrary to its nonzero degree.

Consequently no fixed finite cover of $E$ with an algebraic map to $V$ can select these actual normalized vectors. On each such single Kummer class the values of either nonconstant homogeneous $P_d$ are infinite, ruling out pointwise equality with a trace function of a fixed residual local system of finite monodromy. This leaves open a cohomological expression after summation or field trace. The fixed Kummer weight and the Lang identities in (1) alone do not establish nonvanishing of either original moment for a new study prime.

## Inputs and precise scope

The composite one-row trace is the already registered [R99 supplement](R99-supplement-the-original-paired-trace-at-composite-division-ideals.md), formula (3), blob `a42920bd4e28324ea789170c613ac8274aa945e6`. Its recursive split-bad condition in formula (6) is not used here. The physical opposite-axis comparison is [R168](../results.md), with both original rows and all old factors retained. The normalized algebraic vectors are those of [R85](R85-the-original-signed-fourier-cells-as-a-bounded-height-opposite-division-tower.md).

The auxiliary ray argument uses classical quartic reciprocity, in the primary-generator convention of F. Lemmermeyer, *Reciprocity Laws: From Euler to Eisenstein* (Springer, 2000), Chapter 6, pp. 185–207, [DOI](https://doi.org/10.1007/978-3-662-12893-0_6), together with the standard ray class and Chebotarev theorems. No new reciprocity assertion or unaccepted external argument is assumed. All statements about density above concern the actual normalized vectors in the line bundle and are pointwise; they give no nonvanishing conclusion for the specified weighted sums or for either usual Tate–Shafarevich group.
