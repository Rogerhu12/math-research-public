# R2119 supplement. The original discriminant curve in a cubic field determined by the prime

**Status: proved.** Let $E/\mathbf Q$ be non-CM with nonintegral $J=j(E)$ and an original exceptional $p>37$, with actual Cartan quadratic field $K$. Use exactly the two rational target curves and the table in [the all-Cartan-field rational rank theorem](R2119-two-rational-Mordell-twists-for-every-original-Cartan-field.md). In particular put
$$
 {\cal L}(p)=\frac{p(p-1)}2\log\!\frac{p(p+1)}{p-1}.
$$
If $\log\operatorname{den}J>{\cal L}(p)$, both those specific rational ranks are positive. The result below identifies the same targets with twists of the original discriminant and puts their non-torsion points in one real cubic field determined by $p$. It also identifies the precise obstruction to using a general simultaneous-zero-Selmer theorem as an automatic converse.

For clarity the two values of $s$ in the cited table are $p,p^2$ for $p\equiv1,8\bmod9$, $4p,2p^2$ for $p\equiv2,7\bmod9$, and $4p^2,2p$ for $p\equiv4,5\bmod9$. The first member has width $3p$ exactly in the last two pairs (where $v_2(s)=2$); all other members have width $6p$.

## Rank growth over one pure cubic field determined by the prime

Let $B_a$ denote $Y^2=X^3+a$ for $a\in\mathbf Q^\times$. Let $\Delta,c_4,c_6$ be the discriminant and invariants of any rational Weierstrass equation for the original $E$. Put $\epsilon=1$ for $p\equiv1\bmod3$ and $\epsilon=-1$ for $p\equiv2\bmod3$. Take $t=1$ in the first case and a rational representative of $d_K$ in the second. Put $a=\Delta^\epsilon$. Before multiplying the Mordell coefficient by $s^2$, the two types of tests have these rational forms:
$$
 d=6:\ B_{t^3a},\qquad d=3:\ B_{t^3a^2}.                         \tag{4}
$$
Indeed $J=c_4^3/\Delta$ and $J-1728=c_6^2/\Delta$ represents $d_2$. With $d=6$ the exponent in the table is $e=\epsilon$. The ratio of the coefficient $(J-1728)^3J^{2e}$ to $\Delta^\epsilon$ is a rational sixth power: for $\epsilon=1$ it is $(c_4c_6/\Delta)^6$, and for $\epsilon=-1$ it is $(c_6/c_4)^6$. With $d=3$ use $e=-\epsilon$; $J^{-2\epsilon}/\Delta^{2\epsilon}=c_4^{-6\epsilon}$. Twisting by $d_K$ supplies $t^3$. Changes of Weierstrass model or of squareclass representatives only scale the resulting equations by rational sixth powers.

Let $F_p=\mathbf Q(\sqrt[3]{s})\subset\mathbf R$ for either entry of the table, taking the real cube root. Both entries determine the same field. The pair is $p,p^2$ for $p\equiv1,8\bmod9$, and the product of the entries is $(2p)^3$ in the other rows. For any $u\in\mathbf Q^\times$ there is an exact rank identity
$$
  \operatorname{rk} B_u(F_p)=
  \operatorname{rk} B_u(\mathbf Q)+
  \operatorname{rk}B_{us^2}(\mathbf Q)+
  \operatorname{rk}B_{us^4}(\mathbf Q).                           \tag{5}
$$
To verify it, write $\gamma=\sqrt[3]{s}$, $M=\mathbf Q(\omega)$, $\omega$ a primitive cube root of unity, and $L=MF_p$. On $B_u(L)\otimes_{\mathbf Z}\mathbf Q$ the endomorphism $[\omega]:(X,Y)\mapsto(\omega X,Y)$ gives an $M$-vector space. A generator $\sigma$ with $\sigma\gamma=\omega\gamma$ acts $M$-linearly, and its three eigenspaces form a direct sum. Complex conjugation preserves each eigenspace by semilinearity and $c\sigma c=\sigma^{-1}$. For $j=0,1,2$ the isomorphism from $B_{us^{2j}}$ to $B_u$ over $F_p$ sends $(X,Y)$ to $(X/\gamma^{2j},Y/s^j)$. Applied to rational points, it gives exactly the $c$-fixed rational space in the $\omega^j$-eigenspace: the inverse map cancels the $\sigma$ action and is fixed by $c$. Finite-group invariants commute with rationalization, giving (5).

Assume $\log D_J>{\cal L}(p)$. For $p\equiv1,8\bmod9$, the two rank tests, (4) and (5) give a rank increase of at least two on $B_{t^3a}$ from $\mathbf Q$ to $F_p=\mathbf Q(\sqrt[3]{p})$. At the other four residues, each curve in (4) has rank increase at least one over the same $F_p$. The field is independent of $E,J,K$, and of all primes supporting $\Delta$.

For all $p\equiv1\bmod3$, $B_\Delta(\mathbf Q)$ already has a point of infinite order. The curve $Y^2=X^3-1728\Delta$ has the rational point $(c_4,c_6)$ and is rationally isogenous to $B_\Delta$: the usual rational three-isogeny on a Mordell curve gives $B_{-27\Delta}$ as target, followed by the change of scale $2$. At any actual pole $q$ we have $q\ge2p-1$. After extending $\mathbf Q_q$ and changing coordinates to the good model $Y^2=X^3+1$, the abscissa of the marked point has valuation $v_qJ/3<0$. It lies in the kernel of reduction. Every rational torsion order is prime to $q$ by Mazur's torsion theorem, and this kernel has no nonzero torsion of such an order. The marked point is therefore nontorsion. In particular the rank of $B_\Delta(F_p)$ is at least three for $p\equiv1\bmod9$ above the threshold and at least two for $p\equiv4,7\bmod9$ above it.

In the $p\equiv1\bmod9$ row the root numbers of $B_\Delta,B_{p^2\Delta},B_{p^4\Delta}$ coincide, including when $p\mid\Delta$ in an integral model. The three are isomorphic locally at $2$ and $3$ since $p$ is a cube in both local fields. For a prime $q\ge5$ the sign for $B_u$ equals $1$ for $v_q u\equiv0\bmod6$, $(\tfrac{-1}{q})$ for odd valuation, and $(\tfrac{-3}{q})$ for valuations $2,4\bmod6$. Away from $p$ the valuations agree. At $p$ the shifts by two and four preserve parity and $(\tfrac{-3}{p})=1$. The real local signs are equal as well. See [Desjardins, *Root number of the twists of an elliptic curve*, Proposition 3.1 and the sextic-twist calculation](https://numdam.org/item/10.5802/jtnb.1112.pdf).

Thus when the original discriminant curve has sign $-1$ in this row, both central values vanish by their functional equations. Further, the nontorsion point rules out the initial condition $\operatorname{Sel}_3(B_\Delta/M)=0$ in [Ray–Shingavekar, *Rank distribution in cubic twist families of elliptic curves*, Theorem A](https://doi.org/10.4064/aa240824-28-11). Formula (5) gives the rank increase on the indicated original curve and prescribed extension. The converse exclusion at this stage still requires an arithmetic upper bound on that increase or a rank-zero input for one of the two specific twists.


## Scope of the converse

The marked rational point on the discriminant curve is not a new exceptional Galois representation. Its proof uses only the original nonintegral invariant and the pole bound. The new necessity is the additional rank in the particular real cubic field $F_p$, with the original discriminant curve unchanged. For the positive-sign row the argument gives no universal arithmetic rank upper bound; for the negative-sign row both tested central values are forced to vanish.

More precisely Ray–Shingavekar's Theorem A assumes $\operatorname{Sel}_3(B_a/M)=0$ at the base curve, in addition to conditions on the twisting primes. The original non-torsion point already contradicts that base assumption for $a=\Delta$. The theorem also restricts its prime set to $\ell\equiv1\bmod18$, cubes at the prime divisors of $a$, with no rational three-torsion on the reduced curve. Those are not automatic consequences for the designated original prime. The reference is Anwesh Ray and Pratiksha Shingavekar, *Rank distribution in cubic twist families of elliptic curves*, Acta Arith. 219 (2025), 249–273, Theorem A ([author preprint](https://arxiv.org/pdf/2403.18034)). The sign calculation uses Julie Desjardins, *Root number of twists of an elliptic curve*, J. Théor. Nombres Bordeaux 32 (2020), 73–101, Lemma 2.3 and Proposition 3.1. These hypotheses and the sextic valuation table were read in the primary papers.

Complete source: commit e3ecb732d56faf754f3b77a6a6d5ae6a3a753f0d, blob 1ac04820a0eee27c5d5676660b3c210b0fbcb381, last section, read in full. The entire new proof is included above. The earlier two-rank theorem is used with its unchanged original hypotheses.
