# R4148 — A single rational product with fixed bounded integer exponents reads the original Fermat derivative at every precision

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-a-single-rational-product-with-fixed-bounded-integer-exponents-reads-the-original-fermat-derivative-at-every-precision.md)。以下保留全部证明正文。

# A single rational product with fixed bounded integer exponents reads the original Fermat derivative at every precision

Use the finite tables $\phi_n$ in [the common unit logarithm](../notes/2026-12-14-one-common-unit-logarithm-against-two-fixed-finite-quaternionic-functions-gives-the-original-fermat-derivatives.md), for $n=19,37$. Fix $\omega^2+\omega+1=0$ so $\sqrt{-3}=\omega-\omega^2$. For each table entry let $e_n(x)$ be the number of lines with weight $\omega$ minus the number with weight $\omega^2$, counting only the subset prescribed by $x\bmod3$. These are rational integers with $|e_{19}|\le9$, $|e_{37}|\le20$. For $s\ge2$ form the positive rational number
$$
     P_{n,p^s}=\prod_{\substack{1\le z<p^s\\p\nmid z}}
                      z^{e_n(t_{(z:1)})},                                \tag{1}
$$
where the line and its quaternion generator have exactly level $s$. Each exponent uses only the fixed finite table at $3n$. Then
$$
 \frac{\log_p P_{n,p^s}}{\log_p(1+p)}
 \equiv
 \frac{4\,\xi_n(3)}{3\sqrt{-3}}\,
       \frac{\alpha+1}{\alpha-1}\,\alpha^s\,\widetilde L_n'(0)
                     \pmod {p^{s-1}}.                                   \tag{2}
$$
All factors multiplying the raw derivative on the right are units at the retained primes. In particular, for any specified $s$ the single congruence
$$
                       P_{n,p^s}^{\,p-1}\not\equiv1\pmod{p^s}            \tag{3}
$$
proves finiteness of the entire usual primary of the corresponding fixed rank-two curve. The vanishing of the raw derivative is equivalent to failure of (3) at every depth. More precisely the truncated valuations of the two sides of (2) agree at every depth.

## The two horizontal rays have zero mass

We first check $\phi_n(1)=0$ by the actual old subsets. For $19$ the main old subset consists of the two axes, each of weight zero. For $37$ its twenty lines contain two axes. The six lines contributed by the coordinate norms $1,36$ have weight one: their slopes are $6^{\pm1}$ up to Eisenstein units and $6^2=-1\bmod37$. The other twelve come from the coordinate norms $9,28$. In the orientation where the norms are $28,9$, the slopes are $2(3+\omega)/3$ and $2(3+\bar\omega)/3$ up to units. Since their product is $28/9=-1\bmod37$, their weights are inverse. Interchanging coordinates and conjugating on the left preserves the row, so there are six lines of each weight. In the embedding $\omega=10\bmod37$ the first ratio is $21$, with $21^2=-3$ and $21^{12}=26\ne1\bmod37$. Thus the pair of weights is $\omega,\omega^2$, and the nonaxis contribution is $6+6\omega+6\omega^2=0$. The other embedding gives the conjugate computation.

For any $\pi\in\mathbf Z[\omega]$ of norm $p$, right multiplication by $\pi$ preserves the condition $r_Jx\bmod3\in U$ and scales the slope at $n$ by $\pi_+/\pi_-$. Hence
$$
            \phi_n(x\pi)=\xi_n(\pi_+/\pi_-)\,\phi_n(x).                 \tag{4}
$$
The corresponding assertion holds for $\bar\pi$. The generators of the two axis lines at any depth are the pure powers of these two elements, so the bare vertex values on both rays vanish. The sphere sum of $\phi_n$ over the root neighbors is $a_p(f)\phi_n(1)=0$ by the tree eigenfunction property. Removing the axes leaves zero. The relation $\sum_{\text{children}}\phi=a_p(f)\phi-\phi_{\rm parent}$ then proves inductively that at every depth the sum of the bare $\phi_n(t_L)$ over all unit lines is zero. At the first extension from the unit neighbors each parent is the root, whose value is zero.

There is also an exact annular consequence. Choose the study embedding with $v_p(\pi)=1$, and put $r=\pi/\bar\pi$ there. Multiplication of the integral row lattice for $(z:1)$, $z\in\mathbf Z_p^\times$, by $M_p(\pi)^j$ gives the row lattice for $(r^jz:1)$ at depth $s+j$, for $j\ge0$. Indeed it sends its congruence $x-zy\in p^s\mathbf Z_p$ exactly to $x'-r^jzy'\in p^{s+j}\mathbf Z_p$. The associated generator is $t_{(z:1)}\pi^j$. The same holds on the opposite chart using $\bar\pi^j$. The edge measure transported from the unit annulus is therefore scaled by $(\xi_n(\pi_+/\pi_-)/\alpha)^j$ or its opposite analogue with $\bar\pi$. Writing $\log_p p=0$, the shift $\ell_p(r^j z)=\ell_p(z)+j\ell_p(r)$ contributes no constant term to the first moment since the unit-annulus mass is zero. This is valid on each complete annulus before making any infinite sum over annuli.

## Removing the parent and the cubic weights

Write $\ell_p(z)=\log_p(z)/\log_p(1+p)$ and define
$$
            S_s=\sum_{z\in(\mathbf Z/p^s)^\times}
                         \phi_n(t_{(z:1)})\,\ell_p(z)
                         \pmod {p^{s-1}} .
$$
The zero sphere sum permits using $z$ in place of $z/3$ at every level. Right multiplication by $j$ gives $z\mapsto-1/z$ and $\phi_n(xj)=\overline{\phi_n(x)}$, because it preserves the old subset and sends a cubic weight to its inverse. This conjugation refers only to the weights. Pairing the two residue sums yields
$$
                    2S_s=\sqrt{-3}\,\ell_p(P_{n,p^s})
                         \pmod{p^{s-1}}.                                \tag{5}
$$
The logarithm of a different unit lift of $z$ agrees to the indicated precision.

Let $c_n=(3/2)\xi_n(3)^{-1}(\alpha-1)/((\alpha+1)(\alpha-\beta))$ as in the finite regulator formula. For $z_0$ a unit modulo $p^{s-1}$, the normalized logarithms of its $p$ lifts are all the lifts of $\ell_p(z_0)\bmod p^{s-2}$, so their sum is $p\ell_p(z_0)\bmod p^{s-1}$. This holds for $s=2$ as well. Applying the first moment to the entire regulator gives
$$
     \alpha S_s-pS_{s-1}
          \equiv c_n^{-1}\alpha^s\,\widetilde L_n'(0)\pmod {p^{s-1}}.
$$
The unknown value at level one disappears after iteration, as its multiplier is divisible by $p^{s-1}$. The geometric sum in $p/\alpha^2$ may be extended to infinity at the same precision. Using $\alpha\beta=p$ gives
$$
     S_s\equiv\frac{2\,\xi_n(3)}3
          \frac{\alpha+1}{\alpha-1}\alpha^s\widetilde L_n'(0)
                                                    \pmod{p^{s-1}}.
$$
Now (5) proves (2). For any rational $p$-unit $P$, $v_p(P^{p-1}-1)=v_p(\ell_p(P))+1$, with infinite valuations allowed. This proves the finite-depth test. At $s=2$ it concerns a product of the actual unit representatives below $p^2$ with bounded signed exponents. No lower bound on the number of distinct study primes satisfying this congruence has been used.
