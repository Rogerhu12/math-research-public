# Both original integral Cardano sides have positive rational rank

**Proved.** There is an absolute $B$ with the following property. Suppose $E/\mathbf Q$ is non-CM with $J=j(E)\in\mathbf Z$, $p>B$ is an actual exceptional prime, and its rotation field and binary sign field both equal $M=\mathbf Q(\sqrt{-3})$. Write $J=27UV$, $U+V=16$, and let $b$ be the **oriented original** cubic comparison with $A_1$, using the convention of [the three-pair theorem](R2119-three-fixed-pairs-for-a-rank-zero-cardano-side-of-the-original-integral-invariant.md). With $A_t:y^2=x^3+t^2$ one has
$$
          \operatorname{rank}A_{b/U}(\mathbf Q)>0,\qquad
          \operatorname{rank}A_{b/V}(\mathbf Q)>0.                  \tag{1}
$$
In particular **the last pair $([V],[b/U])=([2],[9])$ is impossible**, in either order. There is no restriction on dormant prime factors, the number of primes in $p+1$, or either of the dyadic disks. This is an exclusion of the actual rank-zero side, not an exclusion of all exceptional primes with these two fields.

We give a stronger conductor statement. For each of the four pairs
$$
          (x,k)=(U,1),(V,1),(U/b,-1),(V/b,-1)
$$
put $R_x=\prod_{q\ge5,\ q\ne p,\ 3\nmid v_q x}q$, $e_x=v_3 N(A_x)$, where $N$ denotes the rational conductor. Define
$$
             w(x,k)=(-1)^{1+e_x}
                       W_2(A_{4^k x})W_3(A_x)
                                  \left(\frac{-3}{R_x}\right).      \tag{2}
$$
For every $\delta>0$,
$$
              w(x,k)=+1\quad\Longrightarrow\quad
                        p\ll_\delta(1+R_x)^{1+\delta}.             \tag{3}
$$
The implied constant does not depend on the other three products. The convention is that an empty product is one.

## 1. The actual sign and conductor

For **each** $\theta$ of order $n=p+1$ on $(O_M/p)^\times/\mathbf F_p^\times$ taking $\zeta_3$ to $\zeta_3^{-1}$ consider
$$
                     \Phi_\theta=\psi_{A_x}\Xi_\theta^k ,
                       \qquad \Xi_\theta=\theta(\psi_0\bmod p),
$$
where $\psi_0=\psi_{A_1}$ in the same CM type. These are precisely the four rows of [the archimedean CM theorem, (2)–(3)](R2119-four-actual-cm-character-spaces-from-one-archimedean-cusp.md). For every row and every indicated $\theta$, the $\left(\Phi_\theta/\psi_0\right)^{-1}$ character space in the point module of $A_1$ in that CM type is nonzero.

We compute the root sign of the induction of $\Phi_\theta$. At 2 the finite character $\Xi_\theta$ is $\kappa_4^{-1}$: the reference $A_1$ becomes good after the cubic change to $A_4$, and its unramified projective part over $M_2$ is trivial. More explicitly the good CM reduction of $A_4$ has scalar Frobenius $-2$ over $\mathbf F_4$. Thus the full character at two is that of $A_{4^k x}$. At 3 the character $\Xi_\theta$ is unramified over $M_3$ and takes $\sqrt{-3}$ to $-1$. Indeed at $p$ the trace-zero class of $\sqrt{-3}$ has order two and $\theta$ is faithful. At two the finite cubic takes this element to one since its square is rational; elsewhere off $3p$ there is no further contribution. Apply reciprocity to $\sqrt{-3}$. Hence the rational sign at 3 is $W_3(A_x)(-1)^{e_x}$ by unramified twisting; the extension $M_3/\mathbf Q_3$ is ramified of residue degree one.

At $p$ the actual inertia character on units has order at least $(p+1)/3$, since the character from $A_x$ contributes at worst a cubic on units. It has conductor one over $M_p$ and takes the trace-zero unit to $-1$. The inert sign formula therefore gives $+1$. The other primes $q\ge5$ contribute exactly $\left(\frac{-3}{R_x}\right)$: at a prime of $R_x$ there is still tame cubic inertia, giving $+1$ at a split prime and $-1$ at an inert prime; all other primes under consideration are good. These are the local computations of [the faithful orientation theorem, §3, (5)–(6)](R2119-faithful-cubic-orientations-at-every-actual-eisenstein-prime-including-a-bad-coefficient.md) with the **reference** rotation of $A_1$. Infinity contributes $-1$, proving (2). The conductor is $p^2 C_x^2$ with $C_x\asymp R_x$; the local factors at 2 and 3 are bounded because the rational cube-class groups there are finite. Here $C_x$ may denote a positive real square root.

## 2. The primitive orbit contradiction

Assume (2) is positive. We detail why the analytic proof of [the primitive central-value theorem, §§1–3](R2119-primitive-central-values-without-a-prime-factor-count-on-the-actual-rotation-order.md) applies even though $\Xi_\theta$ itself has a dyadic part. Choose a primitive anchor $\theta_*$ in the required cubic class. The exponents relative to this anchor are $1+6j$, $j\bmod n/6$, with the one forbidden residue $1+6j=0\bmod\ell$ for every prime $\ell\mid n$ greater than three. The ratio character $\Theta=\Xi_{\theta_*}^{6k}$ is unramified outside $p$, since its dyadic part has order three and its triadic part has order two. On the projective residue torus of principal ideals it has kernel of size six: the reference generator differs from a chosen ideal generator by a unit in $\mu_6$, removed by the sixth power.

Thus these are precisely the averaging conditions (4)–(5) there, with $a=6$. On ideals $(t)$ generated by positive integers prime to the conductor the coefficient is $t\chi_{-3}(t)$, and all characters have the same conductor, including its dyadic factor. In particular the shortest-vector estimate (7), its noncentral error bound and the positive real-axis main term of §3 apply with this $C_x$. If $p>c_\delta(1+C_x)^{1+\delta}$ some genuine member of the orbit has nonzero central value.

For clarity the rank input here is the weight-two modular rank-zero theorem, as applied in the same §3. The cuspidal theta newform of $\Phi_\theta$ has trivial nebentype and is its own twist by $\chi_M$. A nonzero central value gives rank zero of its modular abelian factor over $\mathbf Q$ (and simultaneously on coefficient conjugates); the self-twist gives rank zero over $M$ as well. In the chosen CM embedding the character in the point module is exactly the inverse of $\Phi_\theta/\psi_0$: this can also be seen by restricting scalars from the field cut out over $M$ by the finite character $\nu=\Phi_\theta/\psi_0$. The $\nu^{-1}$ point space is the invariant space after tensoring by $\nu$; on the corresponding Tate line the resulting character is $\psi_0\nu=\Phi_\theta$. Its conjugates and dual CM type occur in the modular factor just considered, by CM induction and the isogeny theorem. Therefore this point space must vanish, contrary to §1 on that same member. This proves (3).

## 3. The remaining rank-zero pair

By [the fixed-frequency second moment and the one-pair theorem, (2)](R2119-a-fixed-frequency-second-moment-on-the-original-rotation-and-the-remaining-integral-cardano-pair.md), if $A_{b/U}$ has rank zero then $[V]=[2]$ and $[b/U]=[9]$. Consequently $x=U/b$ has cubic class $1/9$, equivalently $3$, and $k=-1$. Thus $R_x=1$. At two $4^k x$ has the class of $3/4$, whose square has valuation $-4\equiv2\bmod6$. At three $x^2$ has the class of $9$ modulo sixth powers. Hence
$$
                       W_2(A_{3/4})=-1,\qquad W_3(A_3)=-1
$$
by A. Várilly-Alvarado, [*Density of rational points on isotrivial rational elliptic surfaces*, 2011, Lemma 4.1](https://msp.org/ant/2011/5-5/ant-v5-n5-p04-s.pdf#page=11).

Finally $e_x=5$. In $L=M_3(\sqrt[3]3)$ the element $\pi_L=(1-\zeta_3)/\sqrt[3]3$ is a uniformizer, with normalized valuation $3-2=1$. A nonidentity cubic conjugate changes it by an element of valuation four, giving lower break three and character conductor four. Twisting the reference conductor-one character over $M_3$ by this wild character leaves conductor four; induction adds one for the quadratic different. Formula (2) now gives $w(3,-1)=+1$. With $R_x=1$, (3) bounds $p$ absolutely. This excludes the pair for sufficiently large $p$. Interchange $U,V$ to prove (1) on both sides.

In particular the earlier signed Frobenius and linear-divisibility conditions on the two disks of this pair are no longer needed as further hypotheses. The two-positive-rank case, the other sign fields and the uniformity problem itself remain open.
