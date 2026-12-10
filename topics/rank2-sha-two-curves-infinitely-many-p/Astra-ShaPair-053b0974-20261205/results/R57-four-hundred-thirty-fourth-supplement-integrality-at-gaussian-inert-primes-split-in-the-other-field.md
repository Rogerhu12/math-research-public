# R57.434. Complete integrality at the inert Gaussian primes split in the other quadratic field

Keep R431–433, and take $p$ sufficiently large with
$$
             p\equiv3\bmod4,\qquad (-30003/p)=1.
$$
For **each** label, at **every** positive $80\mid j$ we have
$$
 v_p(C_e(j/2))\ \ge\ 2v_p(j!)
                      -2\left\lfloor\frac{j-1}{p^2-1}\right\rfloor.  \tag{1}
$$
Consequently $H_e(W)\in\mathbf Z_p[[W]]$, and
$$
       H_e(W)\equiv\sum_{0\le j<p,\ 80\mid j}
              \frac{C_e(j/2)}{j!}\mathcal L(W)^j\pmod p .            \tag{2}
$$
In particular the reduced denominators of all R433 determinants for fixed rational labels exclude this entire set of density $1/4$, apart from a fixed finite set independent of their indices and sizes.

## 1. Orthogonality at this splitting type

Use R431 (5) term by term. Choose the auxiliary prime $l$ there also coprime to the orders of all the first marks, which were fixed before choosing $l$. Each second mark has order $l$. Thus the two marks and their sum are all nonzero. After scaling all lattices back to $\Gamma=\Omega\mathbf Z[i]$ and removing $\delta_{\mathfrak a}$ from the $X$-slot temporarily, the individual product is
$$
       \prod_{i=1}^2 \Theta_{P_i,Q_i}(x_i X,y_i Y),\qquad
 x_i=(A^{-1})_{i1}/\gamma_i,\quad
 y_i=\overline{A_{1i}}\,\overline{\gamma_i}.
$$
Here $I_i=\gamma_i\mathbf Z[i]$ and we use the rescaled marks. The omitted overall constants are from a fixed finite list. The scalars $x_i,y_i$ belong to $M$, and are units at every place under consideration after fixed exclusions. The completion of $M$ here is $K_p=\mathbf Q_{p^2}$. Let $\iota$ act on it as the nontrivial Gaussian automorphism. On $M$ this conjugates $K$ and fixes $F$, thus acting on $A$ by interchanging its rows followed by complex conjugation. Therefore
$$
           \sum_i\iota(x_i)y_i
             =\overline{\sum_i (A^{-1})_{i2} A_{1i}}=0.              \tag{3}
$$
The corresponding sum for primes inert in both fields is 1. The distinction matters for the integrality proof.

Write $(y_1,y_2)=t(-\iota(x_2),\iota(x_1))$. Approximate $x_1,x_2,t$ by Gaussian integers $a_1,a_2,d$ in $K_p$, all nonzero, and put $(b_1,b_2)=d(-\bar a_2,\bar a_1)$. This gives simultaneous approximation with the exact **global** identity $\sum\bar a_i b_i=0$.

## 2. Integral expansion on a fixed cover

Consider
$$
                 D(X,Y)=\prod_i\Theta_{P_i,Q_i}(a_i X,b_i Y).
$$
It is elliptic in both variables on a fixed cover. Indeed for the area constant $\mathcal A=\Omega^2/\pi$, translating the first argument of a single translated factor by $\omega\in\Gamma$ gives the multiplier
$$
       \exp((\bar\omega Q_i-\omega\bar Q_i)/\mathcal A)
            \exp(\bar\omega\, b_i Y/\mathcal A)
$$
by the reduced theta translation law (Bannai–Kobayashi, [§1](https://arxiv.org/pdf/math/0610163)). The analogous formula holds in the second slot. The constant roots of unity disappear on $m\Gamma$ for a common multiple $m$ of the mark orders. The variable factors cancel by orthogonality and its conjugate.

Thus $D(mX,mY)$ descends to a meromorphic function on $E_1^2$. Its divisor is the sum over $i$ of the pullbacks of the origin by the maps
$$
    (U,V)\longmapsto [ma_i]U+[mb_i]V+P_i+Q_i
$$
minus those by $[ma_i]U+P_i$ and $[mb_i]V+Q_i$. Here $U,V$ denote points. These maps and divisors are algebraic over a fixed number field. The value at the origin is the same fixed nonzero algebraic number $\prod_i\Theta_{P_i,Q_i}(0,0)$ for every approximation, by the algebraicity of translated coefficients in Bannai–Kobayashi §2. It follows that the function is rational over that field enlarged by this value. Indeed projectivity makes it rational over $\mathbf C$, and the divisor and value determine it uniquely, giving descent by invariance.

Take good smooth models over a DVR there above $p$ and exclude the fixed primes at which the value is not a unit or the orders of the marks are not units. All the listed maps extend since the Gaussian action does. The closures of all indicated horizontal divisors miss the special origin since their defining maps take the origin to nonzero prime-to-$p$ torsion. The only possible vertical divisor is a multiple of the irreducible special fiber. Its multiplicity is zero by evaluating on the zero section, since the fixed value is a unit. Equivalently in the regular local ring at the special origin the function is a power of a uniformizer times a unit, and restriction reads that power. This proves integrality of the formal expansion in both elliptic variables, **uniformly** in all approximations. Removing the multiplication by $m$ preserves it since this formal multiplication has invertible linear coefficient.

The coefficients in the elliptic parameters of R432 depend polynomially in each fixed degree on the complex slopes $a_i,b_i$ over an algebraic number field by the translated expansion. Taking coefficientwise $p$-adic limits proves
$$
         \prod_i\Theta_{P_i,Q_i}(x_i\lambda(U),y_i\lambda(V))
                            \ \in\mathcal O[[U,V]],                  \tag{4}
$$
now using parameter variables and the local integer ring in a common finite extension. No ordinary theta integrality at a supersingular prime was assumed.

## 3. Cost of recovering the two analytic variables

For $\lambda(W)=\sum c_n W^n/n$, the carry proof in R432 §1 gives
$$
 v_p(c_n/n)\ge-\lfloor v_p(n)/2\rfloor\ge-(n-1)/(p^2-1).
$$
For the last inequality, $p^a\ge1+\lfloor a/2\rfloor(p^2-1)$. This slope bound persists under inversion for composition. Indeed for $\varpi^{p^2-1}=p$ the series $\lambda(\varpi W)/\varpi$ is integral with linear coefficient one and so is its inverse. Hence for $1\le r\le j$
$$
         v_p([X^j](\lambda^{-1}(X))^r)
                         \ge-\left\lfloor\frac{j-r}{p^2-1}\right\rfloor,
$$
using rationality of the coefficients to round the bound.

Substitute the inverse in (4) independently in both slots. Reinserting $\delta_{\mathfrak a}$ multiplies the degree $j$ coefficient in the first slot by a unit. Thus the $(j,j)$ coefficient of R431 has valuation at least $-2\lfloor(j-1)/(p^2-1)\rfloor$. This proves (1), including the two factorials. The constant term is integral by the same fixed-mark construction.

For $j\ge p$, writing $d=\lfloor(j-1)/(p^2-1)\rfloor$, one has $v_p(j!)\ge 2d+1$. This is immediate for $d=0$, and otherwise $\lfloor j/p\rfloor\ge d(p-1)$. Thus after removing one factorial all coefficients are integral and those with $j\ge p$ vanish modulo $p$. Finally $\mathcal L$ is itself integral at the inert primes by R432, proving (2). The density statement follows by the two independent quadratic characters. This controls a full additional set of primes without giving any ordinary upper bound for the Selmer lengths.
