# The full doubled anticyclotomic field of an integral source

**Theorem (proved).** Let $p>37$ and fix the actual imaginary quadratic sign field $K$, inert at $p$. For non-CM $E/\mathbf Q$ with integral $j$ and nonsplit normalizer depth at least $h\ge1$ as in [the middle-depth theorem](R2119-the-ordinary-unit-line-through-the-entire-attained-cartan-depth.md), the **entire** degree $p^{2h-1}$ diagonal field over $K$ depends only on $K,p,h$. The character is unique once its local reciprocity character on norm-one principal units at $p$ is fixed. There is no class number restriction.

The point is to exclude the last $h-1$ layers of unramified ambiguity by descent of ideals. We will obtain surjectivity on a whole unit lattice from a single lifted radical by dividing a cyclotomic difference **before** taking an anticyclotomic norm.

## 1. The intermediate field and the restricted radical

Set $N=p^h$, $m=p^{h-1}$, $F=K(\mu_N)$, $F_1=K(\mu_p)$. Write $\eta:G_K\to\mathbf Z/(mN)$ for the normalized diagonal character and $M_i$ for its degree $p^i$ field, $M_0=K$. Put
$$
             L=F M_{h-1},\qquad B=\operatorname{Gal}(L/F),\qquad
             \Gamma=\operatorname{Gal}(F/F_1).
$$
Each of $B,\Gamma$ is cyclic of order $m$. The fields $F,M_{2h-1}$ are disjoint over $K$, and the two local directions at $p$ give full product inertia over $K$ by the norm and norm-one decomposition of the principal units, with the prime-to-$p$ cyclotomic part separately surjective. In particular $L$ has one prime at $p$. By the middle-depth theorem $L$ is the same for every source in question. Use $\gamma\in\Gamma$ with cyclotomic value $a=1+p\bmod N$ and lift it to $L$ by fixing $M_{h-1}$. Similarly regard the cyclotomic tame group $D=\mu_{p-1}$ as fixing $M_{h-1}$. Write $\omega$ for its Teichmüller character. For any of these fields containing $F_1$ put
$$
                 U(A)=(\mathcal O_A^\times\otimes\mathbf Z_p)^\omega ,
$$
where this projection uses **only** $D$. We write completed units additively.

There is a $p$-unit $x_0$ in $L$ whose $N$-Kummer character, with a chosen primitive $\zeta_N$, equals $\eta|_{G_L}/m$. Indeed $H=K(E[N])$ contains $L$ since $\eta\bmod m$ is read on the original Cartan modulo $N$. The degree $[H:L]$ is prime to $p$ by the order calculation in the middle-depth theorem. Take the norm to $L$ of its Miller $p$-unit over $H$, and raise to an inverse of this degree modulo $N$. Transfer gives the stated character. The $\omega$-projection $x$ of $x_0$ lies in $U(L)$ because $D$ fixes the unique $p$-prime. Its class modulo $N$ represents the same radical by the Kummer pairing. Indeed $G_K$ preserves the restricted character, so its action on the radical is cyclotomic. The injection from ordinary units modulo $N$th powers to the Kummer group follows by valuations. Consequently
$$
             (\gamma-a)x\in N U(L),\qquad
             \mathcal N x\bmod N\ \text{represents }\eta|_{G_F}\bmod N,
             \qquad \mathcal N=N_{L/F}.                         \tag{1}
$$
For the last assertion transfer sums $m$ translates of the undivided character before division by $m$.

## 2. The norm onto both parts of the unit group

Over $F$ the involution of $K$ fixing $\mu_N$ splits $U(F)$ into
$$
                U(F)=V\oplus\mu_N,\qquad
                V=(\mathcal O_F^\times\otimes\mathbf Z_p)^{\omega\epsilon_K}.
$$
Indeed the plus part is odd at complex conjugation, hence torsion by Dirichlet, and the roots of unity displayed give it all. The minus part is free of rank one over $R=\mathbf Z_p[\Gamma]$ by the middle-depth theorem. The image of $\mathcal N$ is stable under this involution since $L/\mathbf Q$ is Galois, and under $\Gamma$.

Let $z$ be the projection of $\mathcal N x$ to $V$. By (1) and disjointness, $z\bmod N$ has order $N$ and is killed by $\gamma-a$. The plus projection vanishes modulo $N$ by anticyclotomicity. In any free $R$-basis of $V$ we thus have
$$
             z\equiv c \sum_{i=0}^{m-1}a^{m-1-i}\gamma^i\pmod {NR},
                       \qquad c\in\mathbf Z_p^\times .           \tag{2}
$$
This follows by comparing the coefficients cyclically and using $a^m\equiv1\bmod N$. Its augmentation has exact valuation $h-1$ since $v_p((a^m-1)/(a-1))=h-1$. Choose $y\in U(L)$ with $Ny=(\gamma-a)x$ by (1). The projection of $\mathcal N y$ to $V$ is $(\gamma-a)z/N$ since $V$ is torsion free. Its augmentation has valuation
$$
                         1+(h-1)-h=0.
$$
It generates $V$ over $R$, because $R$ is local with maximal ideal $(p,\gamma-1)$. This proves surjectivity on $V$.

For the torsion part take $Y^N=x_0$. Then $L(Y)=F M_{2h-1}$ and the extension over $F$ is cyclic of degree $mN$. Let $\tau$ be a generator over $F$. The ratio $t=\tau(Y)/Y$ lies in $L$ since $\tau$ commutes with $\operatorname{Gal}(L(Y)/L)$ and fixes $\mu_N$. It is an ordinary unit: $Y$ is a $p$-unit and the one prime over $p$ is fixed. Further,
$$
                    N_{L/F}t=\tau^m(Y)/Y
$$
is a primitive $N$th root of unity. Applying the $\omega$-projector preserves this norm. We have proved
$$
                            \mathcal N U(L)=U(F).                \tag{3}
$$

## 3. No capitulation

As a rational $B$-module $U(L)\otimes\mathbf Q_p$ is a sum of regular modules. Indeed on the complex places the subgroup $D\times B$ acts freely, because complex conjugation and all its conjugates act nontrivially on $K$. The missing trivial representation in the unit theorem is killed by the nontrivial $\omega$-projection. Thus the cyclic Herbrand quotient of $U(L)$ is one: it is commensurable up to finite torsion with a sum of $\mathbf Z_p[B]$, whose Tate cohomology vanishes, and finite modules have quotient one by the kernel and image formulas for the norm and generator difference. Invariants are $U(F)$ by flatness. Equation (3) kills Tate degree zero and hence
$$
                              H^1(B,U(L))=0.                      \tag{4}
$$
It follows that extension of ideals from $F$ to $L$ is injective on the $\omega$-part of the $p$-class group. In fact an ideal becoming $(\alpha)$ gives the unit cocycle $g\alpha/\alpha$; if the cocycle is a coboundary the generator can be chosen downstairs, and extension on fractional ideals is injective. Taking $p$-parts and the $D$-projector in this injection gives (4) as the target, since cohomology for a finite group commutes with flat extension to $\mathbf Z_p$.

Likewise extension from $F_1$ to $F$ is injective on the $\omega\epsilon_K$-part: the cohomology target is $H^1(\Gamma,V)=0$ by freeness. Therefore
$$
          \operatorname{Cl}(F_1)[p]^{\omega\epsilon_K}
                          \longrightarrow\operatorname{Cl}(L)[p]
                 \quad\text{is injective}.                       \tag{5}
$$

## 4. Removing every higher ambiguity

Suppose two normalized actual characters differ. They agree modulo $p^h$ by the middle-depth theorem and local normalization. Write their difference as $p^i\lambda$ with $h\le i<2h-1$ and $\lambda\bmod p$ nonzero. The latter is anticyclotomic and unramified everywhere since the local characters agree on inertia at $p$ and both are unramified elsewhere. Over $F_1$ it gives a nonzero Kummer class $[s]$ of weight $\omega\epsilon_K$, with $(s)=\mathfrak a^p$ by unramifiedness.

On $G_L$ the two divided characters have unit representatives as in §1, and their difference is $p^{i-h+1}\lambda$ modulo $p^h$. Put $j=i-h+1<h$. Reducing to order $p^{j+1}$, this shows that $[s^{p^j}]$ over $L$ is represented by a $p$-unit modulo $p^{j+1}$st powers, using compatible roots of unity. Thus $\mathfrak a\mathcal O_L$ is principal away from $p$ by taking valuations. In fact its class vanishes: the sole $p$-prime contributes only a trivial $D$-character, and the class lies in the nontrivial $\omega$-part. Equivalently one may first project the unit representatives as in (1).

By (5) the ideal $\mathfrak a$ was already principal. Then $[s]$ lies on the ordinary unit line of [the first wild field theorem](R2119-the-first-wild-field-of-an-integral-source-is-the-reflected-unit-line.md). That line is ramified at $p$, contradicting the choice of $\lambda$. This proves the theorem, including the case of arbitrary $p$-class rank. The conclusion concerns the field of an integral source, and does not assert the existence of a source or exclude an isolated one.
