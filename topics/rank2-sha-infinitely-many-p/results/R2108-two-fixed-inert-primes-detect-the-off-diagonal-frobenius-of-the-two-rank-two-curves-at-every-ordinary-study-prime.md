# R2108 — Two fixed inert primes detect the off-diagonal Frobenius of the two rank-two curves at every ordinary study prime

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-11-two-fixed-inert-primes-detect-the-off-diagonal-frobenius-of-the-two-rank-two-curves-at-every-ordinary-study-prime.md)。以下保留全部证明正文。

# Two fixed inert primes detect the off-diagonal Frobenius of the two rank-two curves at every ordinary study prime

Keep $K=\mathbf Q(\sqrt{-3})$, $A=E_{225}$, $B=E_{-200}$, $F=K(\sqrt{-2},\sqrt[3]3)$, $G=\operatorname{Gal}(F/K)=C_6$, complex conjugation $c$ and the faithful character $\eta=\psi_A/\psi_B$ of [the fixed adjoint unit and its extension](../notes/2026-12-11-the-adjoint-unit-of-the-two-rank-two-curves-and-the-weight-zero-extension-which-it-determines.md). Its integral rational projector is $e=\sum_{g\in G}(\eta(g)+\eta(g)^{-1})g^{-1}$. The preceding proof constructs a non-torsion unit $v_0\in F^\times$ fixed by $c$, in the faithful rational plane, from the original section $s_A/s_B$ on $E_1$. Its two components $e_\eta v_0,e_{\eta^{-1}}v_0$ are nonzero. We use the notation $e_\chi=6^{-1}\sum_g\chi(g)^{-1}g$.

Take any finite list of distinct good rational primes $q_1,\dots,q_m$ with Frobenius conjugate to $c$ in $F/\mathbf Q$. Above each choose a prime $w_i$ with arithmetic Frobenius $c$ itself. Then $q_i$ is inert in $K$, $(q_i)$ splits completely in $F/K$, and $w_i$ is fixed by $c$. These auxiliary choices are independent of the study prime. For instance $23$ and $29$ both work. Each is $2$ modulo $3$, so its Frobenius acts as a reflection on the splitting field of $X^3-3$ (there is a unique cube root in the residue field). Also $-2$ is a nonsquare at both, which is the required action on the independent quadratic field.

At a good split study prime $p>3$, the preceding result gives a nonzero global class $\alpha_p\in H^1(K,\mathbf Q_p(\eta))$, after choosing the CM embedding and two $c$-paired local frames. On $G_F$ it is an additive character. Set $t_{p,i}=\alpha_p(\operatorname{Fr}_{w_i})$. This value is unramified. Restricting to $G_{K_{(q_i)}}$, it is also the value of the local class at arithmetic Frobenius, with lift specified by $w_i$; the residue extension $F_{w_i}/K_{(q_i)}$ has degree one. The lift ambiguity from inertia acts trivially. Changing $w_i$ over $(q_i)$ multiplies the value by a sixth root of unity. The theorem is
$$
 \dim_{\overline{\mathbf Q}}\left\{(a_1,\dots,a_m):
                    \sum_i a_i t_{p,i}=0\right\}\le 1 .
 \tag{1}
$$
Use the fixed embedding $\overline{\mathbf Q}\hookrightarrow\mathbf C_p$. For $m=2$, at least one of the two values is nonzero for every such $p$. Consequently in every finite list of at least two primes, at most one has zero Frobenius value. The bound applies to all finite lists and is unchanged by changing the overall nonzero normalization of $\alpha_p$.

## An exact logarithmic determinant for arithmetic Frobenius

Let $h=h_F$. Choose $b_i$ generating $w_i^h$ and put $\beta_i=b_i c(b_i)$, so $c(\beta_i)=\beta_i$ and $(\beta_i)=w_i^{2h}$. Let $w_+,w_-$ be the marked study places over $p$, paired by $c$ as in the preceding result. On semilocal units write $l_\pm(x)=\operatorname{ev}_{w_\pm}(e_\eta\log_p x)$ and $L_\pm=l_\pm(v_0)$. Both $L_\pm$ are nonzero, and $\alpha_p$ on these units is $L_- l_+ - L_+ l_-$. Normalize reciprocity to send a local uniformizer to arithmetic Frobenius. The principal idèle of $\beta_i$ gives the exact equality
$$
             2h\,t_{p,i}
              =-\bigl(L_-l_+(\beta_i)-L_+l_-(\beta_i)\bigr).
 \tag{2}
$$
Indeed $\alpha_p$ is unramified at all finite places away from $p$, only $w_i$ has a nonzero valuation, and the field has no real places. The $\beta_i$ and $v_0$ are all local units at $p$. Changing $b_i$ adds global units, which are killed by this row.

At the one place $w_+$, let $\ell$ denote $\log_p$ on global elements. For every $c$-fixed $b$ used here one has
$$
         (l_+(b),l_-(b))
               =\bigl(\ell(e_\eta b),\ell(e_{\eta^{-1}}b)\bigr).
 \tag{3}
$$
The embedding at $w_-$ is obtained by composing the one at $w_+$ with $c$. The coefficient embedding in the idempotent stays fixed, while $cgc=g^{-1}$. In (3) each algebraic group-ring element acts in the multiplicative group modulo torsion tensored with $\overline{\mathbf Q}$.

## The rank argument

For $b_0=v_0$, $b_i=\beta_i$, $1\le i\le m$, all $2(m+1)$ expressions
$$
          \ell(e_\eta b_i),\qquad\ell(e_{\eta^{-1}}b_i)
 \tag{4}
$$
are linearly independent over $\overline{\mathbf Q}$. Before taking logarithms the two components of $v_0$ are independent, by their characters. On divisors, each $b_i$ for $i\ge1$ maps to $2h[w_i]$. Its $G$-orbit is regular because $(q_i)$ splits over $K$. The two idempotents thus give nonzero independent divisor vectors there. The orbits for distinct rational primes are disjoint. This proves independence of the argument vectors over $\overline{\mathbf Q}$. To pass to their logarithms, the finitely generated multiplicative group spanned by the units and all conjugates of the $\beta_i$ consists entirely of $p$-adic units. The kernel of the local logarithm on this group is torsion, so that a rational basis of its torsion-free part has rationally independent logarithms. Baker–Brumer gives their independence over $\overline{\mathbf Q}$ and proves (4).

If (1) failed, choose two independent relation vectors $a,a'$ over $\overline{\mathbf Q}$. Form a $3$ by $2$ matrix. Its first row is $(L_+,L_-)$. Its next two rows are the combinations with coefficients $a$ and $a'$ respectively of the rows $(l_+(\beta_i),l_-(\beta_i))$. Formula (2) makes all three rows proportional over $\mathbf C_p$. On the other hand all six entries are linearly independent over $\overline{\mathbf Q}$: express a putative relation in (4), use the independent pair $a,a'$ separately for each of the two columns, and use the two separate entries for $b_0$. The entries belong to the $\overline{\mathbf Q}$-span of $p$-adic logarithms of algebraic numbers. The strong six exponentials theorem of Waldschmidt and Roy forces this matrix to have rank two. This contradiction proves (1).

Reference: A. Maksoud, *On the rank of Leopoldt's and Gross's regulator maps*, Documenta Mathematica **28** (2023), 1441–1471, §2, especially Corollary 2.2.2. The result applies to entries in the algebraic linear span of logarithms, with row and column independence over $\overline{\mathbf Q}$. [Published paper](https://doi.org/10.4171/DM/935). [Author's text](https://arxiv.org/abs/2201.08203).

## The original two-dimensional extension and its scope

At each rational $q_i$ the two CM elliptic curves have $a_{q_i}=0$. On their Tate modules arithmetic Frobenius over $K_{(q_i)}$ is the square of rational Frobenius and equals the scalar $-q_i$ by Cayley–Hamilton. In the extension $0\to\mathbf Q_p(\psi_A)\to\mathcal E_{\alpha_p}\to\mathbf Q_p(\psi_B)\to0$, Frobenius over $K_{(q_i)}$ therefore has the matrix
$$
                 -q_i
                   \begin{pmatrix}1&t_{p,i}\\0&1\end{pmatrix}.
 \tag{5}
$$
The two diagonal values are identical. Changing the splitting of the extension has no effect on the vanishing of its upper right entry. It follows that there are at most one semisimple Frobenius and at least $m-1$ nonsemisimple ones in every list above. One may prescribe a compatible congruence $q_i\equiv-1\bmod p^k$ on any such list, by Chebotarev: at these good $p$, $F$ is unramified at $p$, while every nontrivial subfield of $\mathbf Q(\mu_{p^k})$ ramifies there. More generally imposing complex conjugation on a fixed auxiliary normal extension is automatically compatible with the same complex conjugation on $F$. This establishes characteristic-zero nonsemisimplicity in every such ray; it gives no uniform bound on $v_p(t_{p,i})$.

The Frobenius in (5) detects the actual extension of the two rank-two CM lines. On the rational Tate module of either constituent $1-\operatorname{Fr}_{(q_i)}=1+q_i$ is invertible over $\mathbf Q_p$. In particular its local unramified $H^1$ is zero, even when $p^k\mid q_i+1$. Points and Selmer data at a finite modulus can still be measured there. To deduce the usual-primary finiteness statement from (1), a failure of the global usual tests would have to force semisimplicity of (5) at two such primes of the *same* study characteristic, or force two independent algebraic relations in (1). The rank theorem excludes this consequence unconditionally. The existing necessary divisibilities for the original scalar-weighted tame Mordell–Weil rows concern different quantities from $t_{p,i}$.
