# Nearly the whole binary saturation divides each of the two Hecke factors on most of the nonsplit pole mass

Use the setup of [simultaneous reduction indices](R2119-simultaneous-reduction-indices-and-one-algebraic-test-point-for-the-mass-on-any-set-of-true-poles.md), including the quotient $A$, the points $X=B_1,W=B_2-B_3$, the canonical height $H=\widehat h(X)$, the positive integers $t,c$, the coefficient order $R\subset M$ and $g=[M:\mathbf Q]$. Take $O=\mathcal O_M$, $D_M=\operatorname{disc}(M)$ and fix a positive integer $e$ with $eO\subset R$. For a true pole $q$ write $b_q=-v_q(J)/(2p)$ and $\mu_q=b_q\log q$. Each prime is given an embedding in which the first binary label is multiplicative. Divide the primes into three sets according as the other two labels are split, unramified quadratic or ramified quadratic. Put
$$
   \alpha_q=q+1-a_q(f),\qquad \beta_q=q+1+a_q(f).
$$
Both are nonzero integral by Deligne. In the symbol $\gamma_q$ use $\alpha_q$ on the split set, $\beta_q$ on the unramified quadratic set, and $0$ on the ramified quadratic set.

Define an integral ideal $\mathfrak s$ by its inverse fractional ideal
$$
   \mathfrak s^{-1}=
     \{u\in M: euO X\ \subseteq\ A(L)/A(L)_{\rm tors}
                                \text{ inside }A(L)\otimes\mathbf Q\}.
                                                                    \tag{1}
$$
This is an $O$-module containing $O$, of finite index over $O$ by Mordell–Weil and independence. It has the same definition on every conjugate $B_i$. Write $N=\mathrm N\mathfrak s$, $n_\mathfrak l=v_\mathfrak l(\mathfrak s)$ and $Q_\mathfrak l=\mathrm N\mathfrak l$. In particular we may use (1) on $W$. We use the notation $(\mathfrak s,\xi_1,\ldots,\xi_r)$ for the sum of ideals.

**Theorem.** Put $K=72t^2 c^2 e^2D_M^{1/g}$. For each $\mathfrak l\mid\mathfrak s$ and $1\le k\le n_\mathfrak l$, each of the two choices $\xi_q=\alpha_q$ and $\xi_q=\gamma_q$ satisfies
$$
 \sum_{q:\ v_\mathfrak l(\xi_q)\le n_\mathfrak l-k}\mu_q
       \le K H Q_\mathfrak l^{-2k/g}+6C_A+k\log Q_\mathfrak l.      \tag{2}
$$
In particular, writing $v_\mathfrak l(0)=+\infty$, one has
$$
\begin{split}
  &\sum_{q}\mu_q
       \log\frac{N}{\mathrm N(\mathfrak s,\alpha_q,\gamma_q)}\\
  &\qquad\le
       2KH \sum_{\mathfrak l\mid\mathfrak s}
            \frac{\log Q_\mathfrak l}{Q_\mathfrak l^{2/g}-1}
            +12 C_A\log N+2(\log N)^2 .                            \tag{3}
\end{split}
$$
Here and throughout the sum over $q$ is on actual true poles only. The ramified quadratic set by itself also satisfies
$$
        \sum_{q\ {\rm ramified}}\mu_q
               \le K H N^{-2/g}+6C_A+\log N.                       \tag{4}
$$
The same saturation enters all three estimates. For a fixed modular quotient one has $\log N=O_A(\log(2+H))$. Consequently if a subset of poles carries mass at least $\epsilon H$ and $N$ is large, all but a fraction $o_{A,\epsilon}(1)$ of its mass satisfies
$$
              \mathrm N(\mathfrak s,\alpha_q,\gamma_q)
                                     =N^{1-o_{A,\epsilon}(1)} .    \tag{5}
$$
This is a quantitative estimate in the data of a given point. No infinite family on a fixed modular curve is required.

On unramified quadratic poles, the ideal in (5) divides both $(2(q+1))$ and $(2a_q(f))$. Thus except on the stated small mass, whenever $a_q(f)\ne0$,
$$
                            q\ \ge\ N^{(2-o(1))/g}/16 .             \tag{6}
$$
On the split set and also if $a_q(f)=0$, one still obtains $(\sqrt q+1)^{2g}\ge N^{1-o(1)}$. This retains the two simultaneous congruences in the unramified quadratic case, not just the order of one reduction group.

## 1. Obtaining the same small multiple over an entire bad set

For $V=X$ or $W$ and $u\in\mathfrak s^{-1}$ let $Z_V(u)$ denote $2tc$ times any representative of $euV$ in $A(L)$. It is well defined, additive and $R$-linear on the indicated domain. When $u\in O$, its formal depth at every selected pole is at least $b_q$ by the two cusp charts and $eu\in R$. For $V=X$ use $\xi_q=\alpha_q$. Whatever the denominator of $u\in\mathfrak s^{-1}$, the point $Z_X(u)$ is fixed by the group stabilizing the first label, since this holds modulo torsion before multiplying by $t$. Its reduction is fixed by Frobenius. Eichler–Shimura gives $T_q=\operatorname{Fr}_q+\operatorname{Ver}_q$ on $A$ in characteristic $q$, so $\alpha_q Z_X(u)$ reduces to zero.

For $V=W$ use $\xi_q=\gamma_q$. The same argument works on the split set. In the unramified quadratic case Frobenius negates $Z_W(u)$, so $\beta_q Z_W(u)$ reduces to zero. In the ramified quadratic case inertia negates the point already after multiplication by $tc$, hence $Z_W(u)$ itself reduces to zero. The Hecke actions used here are integral: the good Hecke correspondence preserves the connected kernel of the optimal quotient, and the Eichler–Shimura identity descends from the Jacobian on good reduction.

Consider the set on the left of (2). For every $q$ in it,
$$
          \mathfrak l^{-k}\ \subset\ O+\xi_q\mathfrak s^{-1}.
$$
This follows by comparing valuations at $\mathfrak l$ and using the summand $O$ elsewhere. Hence **every** $u\in\mathfrak l^{-k}$ gives a point $Z_V(u)$ which is formal at all primes of this set, by additivity and the preceding paragraph. The integer $Q_\mathfrak l^k$ takes $u$ back into $O$, giving depth at least $b_q$ after that multiplication. Thus the initial depth is at least $b_q-v_q(Q_\mathfrak l^k)$ by the formal logarithm isometry on extensions of degree at most six.

Choose a single nonzero $u\in\mathfrak l^{-k}$ with
$$
               \|u\|_\infty\le D_M^{1/(2g)}Q_\mathfrak l^{-k/g}
$$
by Minkowski on the real embeddings. Since $\widehat h(V)\le 3H$, self-adjointness gives $\widehat h(Z_V(u))\le 12t^2 c^2 e^2H D_M^{1/g}Q_\mathfrak l^{-2k/g}$. Applying the product formula to one nonzero affine origin coordinate of this same point, as in the reduction-index argument, proves (2). On the ramified set do this instead for $V=W$ using all of $\mathfrak s^{-1}$, with $N$ in place of $Q_\mathfrak l^k$. This proves (4). Using any nonzero $u$ in this last Minkowski box on $X$ and the degree-six lower bound $\mu_A$ for nontorsion heights gives
$$
                        N\le(e^2H D_M^{1/g}/\mu_A)^{g/2}            \tag{7}
$$
by taking a representative of $euX$.

## 2. Summing the failure of divisibility

At each $\mathfrak l$ the loss of exponent from $n_\mathfrak l$ to the valuation of the ideal $(\mathfrak s,\alpha_q,\gamma_q)$ is at most the sum of the two separate losses. For each choice count each lost unit of exponent by the corresponding indicator in (2), then weight by $\log Q_\mathfrak l$. Geometric summation gives the first term in (3). The sum of the $k\log^2 Q_\mathfrak l$ terms per choice is at most $(\log N)^2$ and the constant terms give $6C_A\log N$ per choice. This proves (3).

The finite sum in (3) is $o_M(\log N)$ as $N$ grows: remove all bounded norms first and use $\sum_{\mathfrak l\mid\mathfrak s}\log Q_\mathfrak l\le\log N$ on the remainder. By (7) the other terms are $o_A(H\log N)$. Markov's inequality gives (5), for instance using the square root of the bound for the normalized mean as threshold. Now $|\mathrm N(2a_q(f))|\le(4\sqrt q)^g$ when $a_q(f)\ne0$, and $\mathrm N(\alpha_q)\le(\sqrt q+1)^{2g}$ always. This gives the assertions on the size of the primes.

## 3. An explicit comparison with a fixed reference

Suppose $P_i$ is a nontorsion equivariant trace-zero triple and $sP_i=dB_i$ modulo torsion for $0\ne s\in R$ and a positive integer $d$. Then $(d/s)O\subset\mathfrak s^{-1}$, so $N\ge |\mathrm N s|/d^g$. There is also a direct lower bound
$$
       \sum_q\mu_q\ \le\
             18t^2\widehat h(P_1) \operatorname{disc}(R)^{1/g}
                         |\mathrm N s|^{2/g}/d^2+6C_A .            \tag{8}
$$
Indeed choose $0\ne u\in R$ with $\|us\|_\infty\le\operatorname{disc}(R)^{1/(2g)}|\mathrm N s|^{1/g}$ by Minkowski on $sR$. The point $tuW$ is formal to depth at least $b_q$ at every selected pole. Its height is at most $3t^2\widehat h(P_1)\|us\|_\infty^2/d^2$, yielding (8). In particular a large mass compared with the reference height forces large saturation even if the archimedean sizes of $s$ vary widely across the embeddings.

The estimates do not imply large saturation when the reference height is itself large. They also allow large support primes satisfying the simultaneous congruences.
