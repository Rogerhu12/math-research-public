# R57.423. Both full ordinary Selmer groups in one absolutely irreducible nonvanishing rational Rankin tensor

Put $K=\mathbf Q(i)$, $F=\mathbf Q(\sqrt{-30003})$, $M=KF$, and let $\psi$ be the CM character of $E_1:y^2=x^3-x$, giving the arithmetic Frobenius Tate module convention. Write $\chi_t$ for the primitive quadratic character of the indicated discriminant and $\tau=\chi_{137}|_{G_F}$. The identity $\chi_F=\chi_{137}\chi_{-219}$ gives $\tau=\chi_{-219}|_{G_F}$. Here $-30003=(-3)\cdot73\cdot137$ is an odd fundamental discriminant. The genus character $\tau$ of $F$ is unramified at every finite prime. Indeed the genus extension $F(\sqrt{137})=F(\sqrt{-219})$ is unramified over $F$ by the biquadratic discriminant formula and the coprimality of $137,-219$.

There exist fixed positive integers $B,c$ with $4\mid B,\ c>1$ and a fixed rational family of two cuspidal CM eigenforms of weights $2Bct+2,2Bt+1$, tame levels $32,30003$, respectively. Their primitive Rankin central value is nonzero for every sufficiently large integer $t$. Moreover, given any finite set $S$ of sufficiently large primes and any positive integers $n_p$, the same rational rank-four tensor at each sufficiently large $t$ in the progression (3) below has a lattice at each $p\in S$ for which
$$
 S^0_{p^{n_p}}(E_{137}/\mathbf Q)\ \oplus\
 S^0_{p^{n_p}}(E_{219}/\mathbf Q)
 \ \lhook\joinrel\longrightarrow\
 \ker\!\left(H^1(\mathbf Q,W_{t,p}/T_{t,p})\to
             \prod_v H^1(\mathbf Q_v,W_{t,p}/T_{t,p})\right)[p^{n_p}]. \tag{1}
$$
Here $S^0_{p^n}$ is the kernel of localization at $p$ on the full usual $p^n$-Selmer group. The single target in (1) belongs to the single nonzero central value above. Its ambient representation has dimension four; there is no sum of two rank-four targets. Its tame level, slope $c$, and the two characters defining its family are fixed before specifying $S$.

## The CM forms and their critical chamber

Let $h$ be the ordinary ideal class number of $F$. For $\mathfrak a^h=(z)$, put $b_F(\mathfrak a)=z/\bar z$. The only units of $F$ are $\pm1$, so this defines a norm-one Hecke character of conductor one, of ideal infinity type $(h,-h)$, with values in $F$. Take the auxiliary prime $b=13$. It splits completely in $M$, since $13\equiv1\bmod4$ and $-30003\equiv1\bmod13$. Set $B=4h(b-1)$. For two nonnegative integers $x,y$, write $s=Bx,\ k=By$ and
$$
 a_s=(\psi/\bar\psi)^s,\qquad b_k=b_F^{k/h},\qquad
 f_s=\theta_K(\psi^{2s+1}),\quad
 g_k=\theta_F(N_F^k b_k\tau).
$$
At $y>0$ the latter is cuspidal; the distinct complex types of each character and its conjugate prove cuspidality. At $y=0$ its Galois induction is the sum $\chi_{137}\oplus\chi_{-219}$. On $K$, $\psi\bar\psi=N_K$ and $4\mid s$ kills all finite-unit phases of the varying character. Thus $\psi^{2s+1}$ has exactly the conductor of $\psi$, and $N_F^k b_k\tau$ has conductor one. The levels and nebentypes are respectively $32,1$ and $30003,\chi_F$. Both eigenforms have rational integral Fourier coefficients: their algebraic integral ideal values belong to their quadratic fields and commute with conjugation. The normalized $p$-adic tensor $W_{x,y,p}$ is the tensor of the inductions of $\psi_p a_{s,p}$ and $b_{k,p}\tau$. Multiplying back the norm powers gives the holomorphic forms. Its weight is one. At $x>y>0$ its four conjugate Hecke characters over $M$ have distinct ordered infinity types, so this is also an absolutely irreducible tensor in characteristic zero.

With $N_{M/K},N_{M/F}$ denoting ideal norms, define
$$
 \lambda_{x,y} =
   ((\psi a_s)\circ N_{M/K})\
    ((b_k\tau)\circ N_{M/F})\,N_M^{-1}.
$$
Tensor induction for the two distinct index-two subgroups gives the corresponding induction from $M$. The identity of complete finite $L$-functions, including the primitive local Euler factors by induction of Weil representations, is
$$
 L_M(0,\lambda_{x,y})=L(f_s\times g_k,s+k+1).                 \tag{2}
$$
There is no shared tame level between the holomorphic slots. On the boundary $k=0$, Artin formalism gives precisely the product $L_K(\psi^{2s+1}(\chi_{137}\circ N_K),s+1)L_K(\psi^{2s+1}(\chi_{-219}\circ N_K),s+1)$.

For $4\mid s$ all sufficiently large such $s$ give nonzero factors in this boundary product. This is also the boundary nonvanishing in R391–392 and R398 (it suffices here to use arbitrarily large common multiples of a single fixed ordinary period). Alternatively use the two-row bounded-conductor instance of Greenberg, *On the critical values of Hecke L-functions for imaginary quadratic fields*, Invent. Math. 79 (1985), Theorem 1, p. 79. The weight-normalized twist $a_s$ is unramified at finite places. In the total finite epsilon factor it is evaluated on the conjugation-invariant conductor times different; conjugate split factors cancel, inert generators are rational, and the dyadic generator $1+i$ contributes $i^s=1$. The archimedean factor changes by $i^{2s}=1$. Hence both individual signs remain the original positive signs. Their primitive conductors are bounded while their infinity types are distinct. This is also the exact pair in the project note *Greenberg's bounded-conductor theorem and the two actual Hamilton rows*. [Publisher](https://doi.org/10.1007/BF01388657).

## One fixed line of genuine nonzero central values

Use the CM type $\Sigma$ of $M$ consisting of the two embeddings extending the conjugate embedding of $K$, with the ideal convention $\psi((z))=\epsilon(z)z$. In Hida–Tilouine's **idele** infinity convention (0.3), the type of $\lambda_{x,y}$ is
$$
      \Sigma+d(1-c_M),\qquad \{d_\sigma:\sigma\in\Sigma\}=\{s+k,s-k\}.
$$
Indeed the four exponents on *principal ideals* in the two embeddings above the identity of $K$ are $s+k,s-k$ and in the other two are $-1-s+k,-1-s-k$. The infinity part of the idele character has their negatives. Thus $s\ge k\ge0$ is in the claimed interpolation chamber, including $k=0$. The prime 13 supplies an ordinary CM type. Take exactly the conductor of $\lambda_{0,0}$ prime to 13; the angular twists are unramified at all finite primes, hence all characters have this same primitive conductor. Every auxiliary local factor in the interpolation is nonzero. At an unramified prime $\mathfrak l$, the value of $\lambda$ has complex absolute value $N\mathfrak l^{-1/2}$, as does its shifted inverse in the auxiliary Euler factor. At a conductor prime the ramified Euler factor is absent. Epsilon factors and CM periods are nonzero and the two archimedean gamma arguments $1+s\pm k$ are positive. Apply Hida–Tilouine, *Anti-cyclotomic Katz p-adic L-functions and congruence modules*, Ann. Sci. ENS 26 (1993), hypotheses (0.1)–(0.3), Theorem II, pp. 192–193. [Hida–Tilouine](https://www.numdam.org/article/ASENS_1993_4_26_2_189_0.pdf).

Write $\alpha,\gamma$ for the 13-adic avatars of the two independent angular characters in $\lambda_{1,0}/\lambda_{0,0}$ and $\lambda_{0,1}/\lambda_{0,0}$. They take values in $1+13\mathbf Z_{13}$: their respective values before the last power lie in the integer unit group at the chosen split completion of $K$ or $F$, and both angular exponents clear $12$. Compactness of a continuous Galois character gives integrality for these $p$-adic avatars on the whole Galois group. If $\mu_\Sigma$ is the bounded Katz measure on the fixed ray Galois group, the function
$$
 {\cal H}(X,Y)=\int\widehat\lambda_{0,0}(u)
         \exp(X\log\alpha(u)+Y\log\gamma(u))\,d\mu_\Sigma(u)
$$
is a restricted power series on the closed unit bidisk. Its coefficients of bidegree $i,j$ have valuation at least $i+j-v_{13}(i!j!)+O(1)$. The measure's interpolation and the boundary nonvanishing give ${\cal H}(x,0)\ne0$ for all sufficiently large positive integers $x$, so ${\cal H}$ is nonzero. Its lowest nonzero homogeneous part $H_e(X,Y)$ is a nonzero polynomial. Except for finitely many integers $c>1$, $H_e(c,1)\ne0$. For any one of these fixed $c$, Strassmann's theorem applied to ${\cal H}(cT,T)$ shows that it vanishes at only finitely many positive integers $t$. The chamber and nonzero interpolation multipliers above prove (2) is nonzero for all remaining $t$. In particular this uses a nonzero boundary point to enter a genuinely interior family. The tensor at the boundary alone would be reducible.

## The direct sum on an integral lattice

For a prime $p$ away from the fixed bad set, use $T_p(E_1)$ as the lattice for the first induced representation, changing the $G_K$-action by multiplication by $a_{s,p}$ in $\mathcal O_K\otimes\mathbf Z_p$. Keep complex conjugation unchanged; conjugation takes $a_{s,p}$ to its inverse, so this gives the induced action on the full $G_\mathbf Q$-lattice. For the second use $\mathcal O_F\otimes\mathbf Z_p$, with $G_F$ acting by the norm-one character $b_{k,p}$, conjugation by field conjugation, then twist over $\mathbf Q$ by $\chi_{137}$. This is a rational two-dimensional model of the second normalized induction. Let $T_{t,p}$ be their integral tensor.

Put $\chi_K=\chi_{-4}$. For any prescribed good $p>11$, the norm-one units of either quadratic order modulo $p$ have exponent $p-\chi_K(p)$ or $p-\chi_F(p)$, including nonsplit $p$. After their reduction is killed, taking $p^{n_p-1}$-th powers kills the remaining image modulo $p^{n_p}$, since $p$ is unramified. Accordingly take
$$
  \operatorname{lcm}_{p\in S}
   \{ (p-\chi_K(p))p^{n_p-1},\ (p-\chi_F(p))p^{n_p-1}\}\mid t.  \tag{3}
$$
The CM norm-one property on the whole global Galois group also follows by density from Frobenii away from $p$. Formula (3) trivializes both angular deformations. The integral involution on $\mathcal O_F\otimes\mathbf Z_p$ now decomposes with idempotents $(1\pm c_F)/2$. Thus
$$
 T_{t,p}/p^{n_p} \simeq E_{137}[p^{n_p}]\oplus E_{219}[p^{n_p}]
$$
as $G_\mathbf Q$-modules. In the terms on the right the second quadratic twist can be denoted $E_{-219}$; its equation equals that of $E_{219}$. This decomposition is over $\mathbf Z/p^{n_p}$, with no change of coefficient place.

Set $A_{t,p}=W_{t,p}/T_{t,p}$. The map $z\mapsto p^{-n_p}z\bmod T_{t,p}$ identifies the last congruence with $A_{t,p}[p^{n_p}]$. Global $H^0(\mathbf Q,A_{t,p})=0$: otherwise there is $p$-torsion fixed, whereas both original elliptic curves have good reduction at 5 and $\#E_d(\mathbf F_5)\le10<p$. This proves injectivity upon passing from $H^1(A[p^{n_p}])$ to $H^1(A)$.

At $p$ the chosen original classes have zero localization by definition. At a finite set of old primes containing $2,3,73,137$, their Kummer groups $E_d(\mathbf Q_v)/p^{n_p}$ vanish for all sufficiently large $p$, uniformly in $t,n_p$: multiplication by $p$ is invertible on the pro-$v$ open subgroup, and all component and finite reduction orders here are fixed. At other $v\ne p$ they are unramified. The target $A_{t,p}$ is unramified there and its Frobenius eigenvalues in $W_{t,p}$ have complex absolute value $\sqrt v$. Hence Frobenius minus identity is invertible on $W$ and surjective on $A$, giving $H^1_{\rm ur}(\mathbf Q_v,A)=0$. Real localization vanishes for odd $p$. This proves (1). In particular the image lies in the kernel of all local maps, hence also in the discrete Bloch–Kato Selmer group.

## Exact identification of the full group at every sufficiently large ordinary study prime

Suppose now $p$ splits in $K$. Splitting of $p$ in $F$ is unnecessary. In (3) one has the stronger equality
$$
 \operatorname{Sel}_{p^n}(E_{137}/\mathbf Q)
 \oplus\operatorname{Sel}_{p^n}(E_{219}/\mathbf Q)
 \ \simeq\ \operatorname{Sel}_{\rm BK}(\mathbf Q,A_{t,p})[p^n],
 \qquad n=n_p.                                                    \tag{4}
$$
In particular this retains every elementary divisor through its specified depth, including those arising from finite Tate–Shafarevich groups. To check the assertion locally, over $\mathbf Q_p$ the splitting of $K$ splits the first tensor factor into its two CM lines. Tensoring with the whole second lattice gives direct summands $T^+,T^-$ of rank two. With cyclotomic degree $+1$, their labelled degrees are $1+s\pm k$ and $-s\pm k$, respectively. They are strictly positive and strictly negative since $s>k>0$. The representations are crystalline at these good primes. The reductions of $T^-$, and of $(T^+)^\vee(1)$, are the two original residual étale lines. Explicitly this follows from the two split projectors in the congruence, self-duality of the original $T_p(E_d)$, and the identification of the formal first slot before tensoring. Neither unit Frobenius eigenvalue is one modulo $p$. Indeed $a_p(E_d)$ is even by the rational 2-torsion and satisfies the Hasse bound, while the étale root reduces to $a_p$. The formal line has nontrivial residual inertia. Thus $H^0(A^-)=H^2(T^+)=0$, the latter by local Tate duality. Bloch–Kato's de Rham dimension formula and the local Euler characteristic show $H_f^1(V^+)=H^1(V^+)$ and $H_f^1(V^-)=0$. Passing from $V^+$ to $A^+$ is surjective on $H^1$ by $H^2(T^+)=0$. The inverse image of the discrete finite condition on $H^1(A[p^n])$ is consequently all of the plus summand and zero on the minus summand. The identical argument on the original ordinary curves has cyclotomic degrees $1,0$ and the same two étale roots. Their propagated Bloch–Kato conditions are the ordinary Kummer conditions. This proves the required agreement at $p$ on the actual integral congruence, including finite local conditions in the zero-degree case.

At $v\ne p$, the inertia of either characteristic-zero representation factors through groups of bounded prime-to-$p$ order. The varying angular characters are unramified there. Both $V^I$ and its dual twisted by one have Frobenius eigenvalues of complex absolute value $\sqrt v$, so $H_f^1(\mathbf Q_v,V)=0$, and its propagated condition on $T/p^n$ is precisely $H^1_{\rm ur}$. Indeed the connecting preimage arises from $A^{G_v}$; the inertia invariants $A^I$ are a divisible group by the prime-to-$p$ projector, so this preimage is unramified, and Frobenius minus identity surjects on $A^I$, giving the reverse inclusion. The original elliptic Kummer condition is the same by the identical prime-to-$p$ calculation. Global invariants vanish as in (1). The identification of all finite local conditions proves (4).



## A uniform subfamily and the common defect

The finite-exception assertion on each line can be made uniform on a congruence class of slopes. Choose any integer $c_0>1$ with $H_e(c_0,1)\ne0$. For some $u$, the valuation of $H_e(c,1)$ is constant on $c_0+13^u\mathbf Z_{13}$, by continuity. The remaining homogeneous parts evaluated at $(c,1)$ are bounded there by the Gauss norm on the bidisk. Thus for some fixed $v$ and **all** positive integers $t$ divisible by $13^v$ and integers $c>1$ in that congruence class, the term $t^e H_e(c,1)$ strictly dominates every higher term. There are no exceptions there.

Also (3) can be weakened by replacing $t$ on its right by $48t$, since $B/h=48$ and $48\mid B$: both base norm-one characters occur to powers divisible by $48t$. For $p$ splitting in both fields one only needs $(p-1)p^{n_p-1}\mid48t$. Consequently the uniform subfamily supports a *single* nonzero central value at a weight of size $O(p)$ on this set of primes at depth one: keep $c=c_0$ and take $t=13^v(p-1)$. More generally the same subfamily supports all prescribed primes and depths simultaneously as above.

## A finite grid which avoids the product of the two periods

In fact for **all** sufficiently large primes $p$ and **every** $n\ge1$, we have a nonzero center with (1), and also (4) at ordinary primes, at weights $O(p^n)$ even when the two splitting types differ. Use
$$
  X_0=(p-\chi_K(p))p^{n-1},\quad Y_0=(p-\chi_F(p))p^{n-1},\qquad
  x=13^w i X_0,\quad y=13^w j Y_0                                      \tag{5}
$$
with $w$ fixed and $(i,j)$ chosen from a fixed finite list, all $i>2j>0$. Here use the two-variable definitions before restricting to a line and the same lattice rule with $s=Bx,k=By$. The local argument only needs each exponent separately to clear its own period and depth.

Write $\mathcal H=\sum a_{uv}X^uY^v$ and take the minimal exponents $D_*$ of its nonempty support in the coordinatewise order. There are finitely many, since as their first coordinate increases their second strictly decreases. Choose $|D_*|$ pairs of positive integers $i>2j$ for which the matrix $(i^uj^v)_{(i,j),(u,v)\in D_*}$ is invertible: otherwise a nonzero polynomial supported there vanishes throughout this integer cone, impossible by first fixing $j$ and then varying it. Let $C$ be the maximum norm of an entry of the inverse. With $\xi=13^w X_0,\ \eta=13^w Y_0$, let $R=\max_{D_*}|a_{uv}\xi^u\eta^v|_{13}>0$. Some grid evaluation of the minimal terms has absolute value at least $R/C$ by matrix inversion. All other terms at every grid point have absolute value at most
$$
           R\cdot 13^{-w}\|\mathcal H\|/\min_{D_*}|a_{uv}|_{13},
$$
since each dominates a minimal exponent strictly in at least one coordinate. Take $w$ large enough to make this less than $R/C$. Thus a grid value is nonzero, and all points of (5) are interior since $X_0/Y_0>1/2$. This proves the claim.

Thus if G1 fails, for all sufficiently large ordinary $p$ at every matching point the **one** discrete group in (4) has at least eight independent cyclic factors through depth $n$: each original curve contributes two Mordell–Weil directions and at least two additional divisible directions by the parity result used in R398. In the supersingular case (1) still supplies at least six strict directions by R418 §5. These are consequences for torsion; nonvanishing of the complex center alone is not a bound on this torsion.