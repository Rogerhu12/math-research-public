# The exact dyadic test for quadratically many even-sign Rankin zeros in a single actual neighbour field

**Proved.** Retain $E,p,n=p+1,L,K,T,\delta,F,B_e,D_e$ from [the simultaneous principal and rotation theorem](R2119-a-quadratic-rank-in-one-original-neighbour-field-from-simultaneous-principal-and-rotation-labels.md). For each character $\nu$ of $T$ of order $>2$ write $\chi=\nu\cdot(\delta^e|_{G_K})$, viewed by class field theory as a character trivial on the rational ideles. Write $\chi_2$ for its component at two. For **every** complex newform $f$ of $B_e$ the sign of $L(f_K,\chi,s)$ is negative when $e=0$. For $e=1$ it is positive exactly in the following two disjoint cases.

* Two is inert in $K$ and $\chi_2$ has conductor exponent one.
* Two ramifies in $K$ and $\chi_2$ is unramified.

This includes arbitrary ramification of $\delta,\nu$ at $p$, and no hypothesis about the sign at infinity of the original discriminant. Let $m_+$ be the number of characters of $T$ of order $>2$ passing this test for $e=1$, counting inverses separately. On the product indexed by these inverse pairs and all the complex newforms of $B_1$ the central order is at least
$$
                       \frac{(p-3)m_+}{2}-O(1).                     \tag{1}
$$
For $D_1$ over the one original neighbour field $F$ the total order is at least
$$
             \frac{(p-3)(p-1+m_+)}4-O(1).                          \tag{2}
$$
Only the positive-sign portion of this bound is intended as a gain over the functional equation for its factors.

The count either vanishes or is of order $p$ for all large $p$. More precisely let $I$ be the image of inertia at two in the projective group, and let $I_{K,2}$ denote absolute inertia at the dyadic place of $K$ in the nonsplit cases.

* In the inert case $m_+>0$ requires $|I|=3$ and $\delta$ unramified at two. Under those hypotheses $m_+=2n/3$, including all $\varphi(n)$ primitive characters.
* In the ramified case write $K=\mathbf Q(\sqrt{-d_0})$ with $d_0>0$ square-free. The exact answer is
$$
    m_+=
        \begin{cases}
           n/2-2,&d_0\text{ odd and }v_2(j(E)-1728)\text{ even},\\
           0,&\text{otherwise}.
        \end{cases}                                               \tag{3a}
$$
In the nonempty ramified case the positive characters are **all** those factoring through the half rotation group $T/T[2]$ with order $>2$. No character of order $n$ passes.

In the nonempty inert case the product of the factors of order $n$ has central order at least $(p-3)\varphi(n)/2$ for sufficiently large $p$. In the nonempty ramified case the analogous bound is $(p-3)\varphi(n/2)/2$ for order $n/2$ in the unique degree-$n/2$ subfield of $F$ fixed by $T[2]$. These are the actual fields of the point.

## 1. Reduction to one local constant

Use unitary Weil parameters and write $W$ for the central root number. Let $\tau=\operatorname{Ind}_{K}^{\mathbf Q}\chi$ and $\epsilon$ be the character of $K$. The representation $\tau$ is self-dual with determinant $\epsilon$, since $\chi$ is anticyclotomic and trivial on rational ideles. The local sign at infinity is $+1$: tensoring the weight-two parameter by $1\oplus\operatorname{sgn}$ gives two copies of the same parameter of root number $-1$.

At all finite places $v$ except possibly two for $e=1$, the parameter of $f$ is $\mu\oplus\mu^{-1}$ with zero monodromy, including at $p$. The duality identity gives
$$
 W_v(f\otimes\tau)=\det(\mu\otimes\tau_v)(-1)=\epsilon_v(-1).
$$
Thus the baseline global sign is $-1$ by the product formula for $\epsilon(-1)$, since $K$ is imaginary. If two splits, $\tau_2$ is itself a sum of inverse characters and the duality identity gives $+1$ there. In the remaining cases let $k=K_2$, $F_0=\mathbf Q_2$, and let $\rho$ be the parameter of the sign type. Induction of degree-zero virtual representations gives
$$
     W_2(f\otimes\tau)=\epsilon_2(-1)\,
                   W_k(\rho|_{W_k}\otimes\chi_2).                     \tag{3}
$$
Indeed the squared induction constant is $W_{F_0}(1\oplus\epsilon_2)^2=\epsilon_2(-1)$. All additive characters used downstairs and upstairs are obtained by trace from an additive character of conductor zero on $F_0$.

We use the standard duality, induction and unramified twist identities of P. Deligne, [*Les constantes des équations fonctionnelles des fonctions L* (1973)](https://publications.ias.edu/node/365), and A. Fröhlich and J. Queyrut, *On the functional equation of the Artin L-function for characters of real representations* (1973), Theorem 3, also stated in [Prasad–Ramakrishnan, Theorem 1.3](https://www.math.iitb.ac.in/~dprasad/lift.pdf#page=4). In particular a character of a quadratic extension trivial on the base has root number its value at a nonzero trace-zero element for the trace additive character. Twisting a character of conductor exponent $a$ by the unramified quadratic multiplies the root number by $(-1)^{a+d}$ where $d$ is the different exponent over $F_0$.

Let $H=F_0(\sqrt{-3})$ be unramified quadratic, $\eta$ a nontrivial cubic character of its residue field inflated with $\eta(2)=1$, and $\beta$ the unramified quadratic of $H$. Then
$$
                   \rho=\operatorname{Ind}_{H}^{F_0}(\beta\eta).
$$
Indeed the sign type is depth-zero cuspidal with the two conjugate primitive cubic inertia characters, and determinant one forces the inducing character to take 2 to $-1$.

## 2. The two dyadic fields

For $k=H$ the last root number in (3) is the product for $\beta\eta\chi_2$ and $\beta\eta^{-1}\chi_2$. Before the two unramified quadratic twists their product is $\chi_2(\sqrt{-3})^2=1$ by Fröhlich–Queyrut. Thus the answer is
$$
          (-1)^{a(\eta\chi_2)+a(\eta^{-1}\chi_2)}.
$$
For conductor greater than one the two exponents are equal, and for unramified $\chi_2$ they are both one. At conductor one exactly one exponent is zero and the other is one because $\mathbf F_4^\times$ has order three. This proves the inert assertion.

For ramified $k/F_0$ put $R=kH$, unramified quadratic over $k$. Let $d$ be the different exponent of $k/F_0$ (also that of $R/F_0$). Mackey restriction gives
$$
 \rho|_{W_k}\otimes\chi_2=\operatorname{Ind}_{R}^{k}
                 \bigl(\beta_R\,\eta_R\,\chi_R\bigr)
$$
where the first two characters are pulled back by norm to $H$ and the last by norm to $k$. Since $R/H$ is totally ramified of degree two, $\beta_R$ is unramified quadratic and $\eta_R$ is still tame cubic, with squaring on residues. Let $k'$ be the **third** quadratic subfield of $R/F_0$, distinct from $k$ and $H$. Both $\eta_R$ and $\chi_R$ are trivial on $(k')^\times$, since either norm on this subfield is its norm to $F_0$. The trace from $R$ to $k'$ of $\sqrt{-3}$ vanishes. Fröhlich–Queyrut for $R/k'$ gives
$$
      W_R(\eta_R\chi_R)=\eta(-3)\chi_2(3)=1.
$$
The induction constant of $R/k$ is $(-1)^d$, the root number of the unramified quadratic of $k$. It cancels the different term in the unramified twist by $\beta_R$, leaving $(-1)^{a(\eta_R\chi_R)}$. The exponent is one for unramified $\chi_2$. For ramified $\chi_2$ its conductor is even and at least two. Indeed the residue group $\mathbf F_2^\times$ is trivial and for $j\ge1$ the image of $1+2^j\mathbf Z_2$ surjects onto $U_k^{2j}/U_k^{2j+1}$, so a character trivial on $F_0^\times$ cannot have conductor $2j+1$. Pullback through the unramified norm preserves this conductor by surjectivity on unit filtrations. A tame twist cannot change it. This proves the ramified assertion, including wildly ramified twists.

## 3. Counting on the actual inertia image

At two a true pole is impossible by the Tate congruence. For inert two, $I\subset T$ is cyclic and sits in the reduced automorphism group of the good geometric special fibre modulo signs. Its order is therefore $1,2$ or $3$ (the largest possible projective group in characteristic two is $A_4$). A nontrivial tame character of the local field with four residues must have order three on inertia. Thus the test requires $|I|=3$, and then $\nu$ contributes no wild inertia, so $\delta$ must be unramified. In this case exactly those $\nu$ nontrivial on $I$ pass. Their number is $2n/3$ and they include all primitive characters.

Now use [R2097 §§1–3, the actual dyadic classification](R2097-the-ramified-dyadic-cartan-field-and-the-original-trace-zero-frobenius.md) for ramified two. If $d_0$ is even the linear inertia is cyclic of order four. Hence its projective image has order two and maps isomorphically onto the quadratic quotient. The character $\nu$ is then trivial on $I_{K,2}$. But $\delta$ is ramified and has inertia character different from the character of $K$ by R2097 (5). Thus $\delta$ is nontrivial on $I_{K,2}$ and the test fails.

If $d_0$ is odd, then $d_0\equiv1\bmod4$, $4\mid n$, $I$ is a four-group and $I\cap T=T[2]$. R2097 §2 gives a Frobenius lift $g\in G_{K_2}$ whose projective image has order four in $T$. Take inertia $s$ outside $T$. The commutator $[g,s]$ is in $I_{K,2}$ and maps to the nonidentity element of $T[2]$, since $s$ inverts rotations. On this commutator $\delta$ is automatically trivial. Thus cancellation in $\chi_2$ requires $\nu$ to kill $T[2]$. After this, it is equivalent to $\delta$ being trivial on $I_{K,2}$. On rational inertia the latter condition means the character is trivial or equal to the inertia character of $K$. The four corresponding rational squareclasses are the unramified pair $1,5$ and their products by $-d_0$. These are exactly all four unit squareclasses. This proves the valuation criterion in (3a). Among $n/2$ characters killing $T[2]$, both self-inverse characters must be discarded since $4\mid n$.

## 4. Analytic orders

Each positive inverse pair of characters and each regular principal inverse pair subject to (1) of the simultaneous theorem has at least one vanishing factor. Its central order is even by the self-dual functional equation. There are $(p-3)/2$ principal inverse pairs, $m_+/2$ positive inverse pairs, and only $O(1)$ excluded combinations. Two orders per combination give (1). Retaining the single-order estimate of that theorem on the remaining combinations gives (2). The same calculation with a single indicated order $n$ or $n/2$ has no excluded combination for sufficiently large $p$. In the latter case these are the primitive rotations on $T/T[2]$ and hence occur in the permutation representation for $L^{\langle c,T[2]\rangle}$, with $c$ complex conjugation as in the simultaneous theorem. This proves the assertions about the subfield. Neither positivity nor central vanishing for these selected factors supplies a matching upper bound.
