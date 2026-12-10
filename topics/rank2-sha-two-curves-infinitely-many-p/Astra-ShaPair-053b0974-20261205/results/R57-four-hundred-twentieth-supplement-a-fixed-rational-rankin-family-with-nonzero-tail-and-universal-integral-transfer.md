# R57.420. A fixed rational family with nonzero centers throughout its tail and simultaneous integral transfer at all large primes

We fix once and for all a negative fundamental discriminant $D$, $F=\mathbf Q(\sqrt D)$, its genus characters $\tau$, an integer $A>0$ and a conductor-one Hecke character $\beta$ of $F$ with values in $F$. Write
$$
       g_{m,\tau}=\theta_{\mathrm N_F^{Am}\beta^m\tau},\qquad
       \mathcal L_{m,\tau}=
       \frac{L(f_1\times g_{m,\tau},Am+1)}
       {(2\pi i)^{2Am+1}G(\chi_D)i^{-2Am}\langle g_{m,\tau},g_{m,\tau}\rangle}.
$$
Here $f_1$ is the form of $E_1$. **For every sufficiently large integer $m$** these are primitive rational forms of fixed level $|D|$ and weight $2Am+1$, with $\mathcal L_{m,\tau}\in\mathbf Q^\times$ simultaneously for all genus labels. Between the two original labels of R418,
$$
                    \mathcal L_{m,137}/\mathcal L_{m,219}\in30003\,\mathbf Q^{\times2}.
$$
For any sufficiently large prime $p$, split or inert in either quadratic field, put
$$
          t_p=p-\chi_D(p),\qquad
          n_p(m)=
          \begin{cases}1+v_p(m),&t_p\mid m,\\0,&t_p\nmid m.\end{cases}     \tag{1}
$$

At each $m$ and each $p$ with $n=n_p(m)>0$, the original usual $p^n$-Selmer subgroup with zero localization at $p$ injects into
$$
   \ker\big(H^1(\mathbf Q,A_{m,d,p})\longrightarrow
               \prod_v H^1(\mathbf Q_v,A_{m,d,p})\big)[p^n],
$$
where $A_{m,d,p}$ is a discrete quotient of $V_pE_1\otimes V_{g_{m,\tau_d}}(-Am)$ specified below. One may therefore prescribe any number of primes at any depths by taking sufficiently large multiples of one least common multiple. The field, tame levels, $\beta$, lattices by the same integral rule, and the threshold for nonvanishing are independent of that prescription.

## 1. An initial nonzero multiple

Use R418–419 with any one permitted initial set, imposing also $D\equiv1\bmod5$ in R418 §1. This is an independent nonzero residue condition on the last prime since $5\nmid D_0$. Take
$$
                         A=4H_o,\qquad \beta=\rho^A.
$$
In §4 of R418 choose the auxiliary prime $b\equiv3\bmod4$ as well. To justify this, replace $HP$ there and in the Kummer base $C_0$ by $4HP$. The last prime still divides $D$ but not this modulus, the inverting automorphism and the entire kernel proof are unchanged, and $[C_0F_0:C_0]=H_o$ still holds. Thus one can use inversion on all these roots of unity while fixing $F_0$.

The resulting common continuity modulus $J=(b-1)b^e$ has $(A,J)=2$. Solve $Am_0\equiv2\bmod J$ with $m_0>0$. R418 §4 and R419 give simultaneous nonzero complex centers at this weight. Rationality of the forms and normalized values at all $m\ge1$ follows as in R418 §4 since $\rho^{H_o}$ already takes values in $F$; the ratio follows from R419 whenever the centers are nonzero.

## 2. Analyticity on one whole disk

Now use only the auxiliary prime 5. We spell out why more than continuity holds. Fix the embedding into $\mathbf C_5$ and the ordinary CM base triple with canonical differential of M. Bertolini, H. Darmon and K. Prasanna, [*Generalized Heegner cycles and p-adic Rankin L-series*](https://www.math.mcgill.ca/~darmon/pub/Articles/Research/51.BDP1/duke-publishedversion.pdf), Duke Math. J. 162 (2013), §5.2. Represent the classes by ideals prime to 10. Put
$$
 u_{\mathfrak a}=(\mathrm N\mathfrak a)^A\beta(\mathfrak a),\qquad
 B_{\mathfrak a}(m)=
   u_{\mathfrak a}^{-m}(\theta^{Am-1}f_1^{\,b})(\mathfrak a*(A_0,t,\omega_{\rm can})),
$$
where the superscript $b$ means **5-depletion** and $\theta$ on modular forms is the Katz differential operator. The unit $u_{\mathfrak a}\in1+5\mathbf Z_5$ is a fourth power of a $5$-unit in $F\hookrightarrow\mathbf Q_5$, by the choice of $A$.

Let $\Delta$ be forward difference in $m$. At $m=1$ the $r$-th difference defining $B_{\mathfrak a}$ is the evaluation of the $5$-adic modular form
$$
 u_{\mathfrak a}^{-1}\theta^{A-1}
              (u_{\mathfrak a}^{-1}\theta^A-1)^r f_1^{\,b}.
$$
Its coefficients are divisible by $5^r$: on the surviving exponents $s$ the last factor contributes $(s^A/u_{\mathfrak a}-1)^r$. By the integral $q$-expansion principle for ordinary modular forms evaluated with canonical differential (as in the proof of BDP Proposition 5.10), the same divisibility holds on evaluation. The isogenies here are prime to 5, and transport the trivialization of the connected formal group. Equivalently, apply the bounded Serre–Tate measure of M. Brakočević, [*Anticyclotomic p-adic L-function of central critical Rankin–Selberg L-value*](https://arxiv.org/pdf/1007.5124) (2010 version), §8.2, Proposition 8.1 and Corollary 8.4, to the function $u_{\mathfrak a}^{-1}x^{A-1}(x^A/u_{\mathfrak a}-1)^r$ supported for the integration on $x\in\mathbf Z_5^\times$.

It follows that
$$
     \sum_{r\ge0}\binom{X-1}{r}\Delta^rB_{\mathfrak a}(1)
                         \quad\text{belongs to }\mathbf C_5\langle X\rangle:
$$
the coefficient valuations of term $r$ are at least $r-v_5(r!)\to\infty$. At positive integers this equals $B_{\mathfrak a}(m)$ by the finite binomial inversion identity. Denote it by $B_{\mathfrak a}(X)$.

For each label, $S_\tau(X)=\sum_{[\mathfrak a]}\tau(\mathfrak a)B_{\mathfrak a}(X)$ is therefore a restricted power series. At positive integers its square is exactly the BDP value for $\chi=\mathrm N_F\beta^m\tau$, by Theorem 5.9 with $j=Am-1$. Its vanishing is equivalent to complex central vanishing by the interpolation formula of §5.2: the character value at the conjugate prime above 5 has complex modulus 5, distinct from the moduli $\sqrt5$ of the roots of the good Hecke polynomial. All other comparison factors are nonzero as in R418. Section 1 gives $S_\tau(m_0)\ne0$. Strassmann's theorem now leaves only finitely many integer zeros, even after union over all labels. This proves the assertion throughout the tail.

## 3. The natural integral quotient at good primes

Take $p$ above the fixed ramified and exceptional primes. Write $O_p=\mathcal O_F\otimes\mathbf Z_p$. The $p$-adic avatar of $\beta$ takes values in the norm-one units of $O_p$, by density of Frobenius and the formula on ideals. In fact it takes values in their fourth powers: use $\rho^{H_o}$, also $F$-valued of norm one. Reduction of the norm-one subgroup has order $p-\chi_D(p)$, by the split and quadratic finite field cases. Thus if $t_p\mid m$, the avatar of $\beta^m$ is 1 modulo $p^{1+v_p(m)}O_p$ by the binomial theorem. The same holds with $t_p\mid m$ replaced by $t_p\mid 4m$.

Use the lattice $T_pE_1\otimes_{\mathbf Z_p} O_p$, with the second factor carrying multiplication by this avatar over $G_F$ and complex conjugation acting by conjugation on $O_p$; twist that factor by $\chi_{D_d}$. This realizes the stated rational representation by induction (in the split case the two embeddings give the two components). Its rational span modulo the lattice defines $A_{m,d,p}$. Since $p\nmid 2D$, the basis $1,\sqrt D$ gives the integral splitting modulo $p^n$
$$
             A_{m,d,p}[p^n]\simeq E_d[p^n]\oplus E_d^{(D)}[p^n].
$$

Apply R418 §5: the same test at 5 excludes global invariants, and the local argument applies verbatim since the inducing characters have finite conductor one. This proves the inclusion. Indeed the analogous strict subgroup for the other, now fixed, curve $E_d^{(D)}$ injects in direct sum as well: enlarge the constant threshold to exclude the finitely many primes from its fixed bad local groups.

For example the single choice
$$
             m=\operatorname{lcm}_{p\in S}\big(p^{n_p-1}(p-\chi_D(p))\big)
$$
works for any prescribed exponents $n_p\ge1$ once $\max S$ is large enough, since $m\ge\max S-1$. Under failure of G1, the original rows alone force subgroups $(\mathbf Z/p^{n_p})^3$ in both corresponding discrete targets for every such $p$, as in R418. The levels no longer grow, but the weights grow and the nonzero values are not bounds for these integral subgroups by the present argument.