# R3987 — One primitive division shell at every weight approaching the origin and exact cancellation against the repeated first shell

**状态：已证明（本文明确陈述的中间结论）；主目标尚未完成。**

完整原稿见 [来源笔记](../notes/2026-12-14-one-primitive-division-shell-at-every-weight-approaching-the-origin-and-exact-cancellation-against-the-repeated-first-shell.md)。以下保留全部证明正文。

# One primitive division shell at every weight approaching the origin and exact cancellation against the repeated first shell

Let $G$ be the original untranslated six-invariant elliptic function on $E:y^2=x^3+225$. Write $r_U$ for its residue at the actual fixed old pole $U$, not the sign-reversed translation marking. Put $D=d/dz$, $V(z)=zDG(z)$, $S(z)=\sigma(z)/z$ in the original invariant uniformization, and let $\pi$ be the connected geometrically marked generator at a sufficiently large ordinary prime. Write $e=p-1$, $f_b=\sigma(\pi^b z)/\sigma(z)^{p^b}$ and $f_0=1$. These are the algebraically normalized division functions on the hexagonal lattice. Set $k=p^{b-1}$ and $m=ek$, the original positive weights tending $p$-adically to zero.

The [complete repeated first-layer convolution](../notes/2026-12-13-the-fixed-old-fermat-term-of-the-original-four-digit-formula-is-transcendental-and-the-complete-division-polynomial-convolution-has-a-simple-zero.md) has already been proved to have a simple zero, by the transcendence of a fixed old logarithmic expression. The squarefree primitive shell produces a different convolution at exactly the same weight. Comparing the two cancels the entire old expression, including its period normalization.

## The primitive-shell identity

Use the actual rational elliptic function
$$
        X_b=f_b/f_{b-1}=\pi\prod_{\substack{T\in E[\pi^b]/\{\pm1\}\\
                                                [\pi^{b-1}]T\ne O}}
                                            (x-x(T)).
$$
It has only the origin pole, of order $m$, and simple zeros precisely on the primitive connected layer. Set $U_*=(0,15)$. Then for every such ordinary $p$ and every $b$ one has
$$
 \begin{aligned}
  [z^m]V(z)S(z)^{-m}\frac{S(\pi^bz)}{S(\pi^{b-1}z)}
   &=\frac{X_b(U_*)}{\pi}
      \sum_U r_U\,\frac{\operatorname{Fr}^{\,b}(W_U)}
                        {\operatorname{Fr}^{\,b-1}(W_U)W_U^m}\,
                                  B_b(U),\\
 B_b(U)&=\pi^b E_1^*([\pi^b]U)
       -\pi^{b-1}E_1^*([\pi^{b-1}]U)-mE_1^*(U).
 \end{aligned}                                                         \tag{1}
$$
Here $W_U$ are the fixed old reduced-sigma ratios in the [phase-free division formula](../notes/2026-12-13-the-connected-division-polynomial-gives-a-four-digit-weight-descent-for-the-original-derivative-with-a-phase-free-fixed-old-fermat-term.md). The full-depth continuation $f_b(U)/f_b(U_*)=\operatorname{Fr}^b(W_U)/W_U^{p^b}$ follows from division composition and telescoping, as in the [exact old-pole interpolation](../notes/2026-12-14-exact-old-pole-interpolation-at-every-weight-approaching-the-native-center-and-a-single-generating-identity-for-all-moving-faber-jets.md). The ratio of two consecutive such equalities is the weight in (1).

Indeed $D\log f_b=\pi^b E_1^*([\pi^b]P)-p^b E_1^*(P)$ on the complement of its divisor, since the antiholomorphic terms cancel. This gives $D\log X_b(U)=B_b(U)$. The Laurent expansion at $O$ of $X_b/\pi$ is $z^{-m}S(z)^{-m}S(\pi^bz)/S(\pi^{b-1}z)$. Applying the residue theorem to $(X_b/\pi)dG$ proves (1), because a double pole of $dG$ at $U$ contributes $-r_U DX_b(U)/\pi$. No high derivative at a moving division point enters this formula.

## Comparing all partitions into actual shells

Suppose $[\pi]$ fixes the old points, including $U_*$. This holds on a fixed positive-density splitting progression. For any nonnegative integers $n_j$ of finite support with $\sum_{j\ge1}n_jp^{j-1}=k$, put
$$
 d=\sum_j n_j,\quad
 c_{\boldsymbol n}=(\pi-1)\sum_j n_j\pi^{j-1}-ek,\quad
 H(k)=\sum_U r_U E_1^*(U)\left(\frac{f_1(U)}{f_1(U_*)}\right)^k .
$$
The same residue argument gives the exact equality
$$
 [z^{ek}]V(z)S(z)^{-ek}
       \prod_j\left(\frac{S(\pi^jz)}{S(\pi^{j-1}z)}\right)^{n_j}
             =\pi^{-d} f_1(U_*)^k c_{\boldsymbol n} H(k).               \tag{2}
$$
In fact $X_j(U)=f_1(U)^{p^{j-1}}$ by the actual composition law at a fixed old point. Its logarithmic derivative there is $((\pi-1)\pi^{j-1}-ep^{j-1})E_1^*(U)$. The product $\prod X_j^{n_j}$ has leading pole $\pi^d z^{-ek}$, which accounts for the entire normalization. The scalar $c_{\boldsymbol n}$ never vanishes for a nonempty partition. In a complex embedding,
$$
         \frac{|(\pi-1)\sum n_j\pi^{j-1}|}{ek}
                     \le \frac{\sqrt p+1}{p-1}<1 .
$$
On the further fixed splitting progression for the old $W_U$, the ratios in $H(k)$ are $W_U^{-ek}$. The transcendental first derivative of the old sum, already established in the linked result, applies since its additional $d_{\pi,U}$ factor here is the same nonzero scalar times $E_1^*(U)$ for all $U$. Thus all the true shell partitions in (2) have nonzero readings at every sufficiently deep $k=p^h$ for a fixed such $p$.

In particular comparing $n_b=1$ with $n_1=k$ for $b\ge2$ gives a homogeneous identity involving only the original source and its physical sigma function:
$$
 [z^m]VS^{-m}\left\{\frac{S(\pi^bz)}{S(\pi^{b-1}z)}
         -\kappa_b\left(\frac{S(\pi z)}{S(z)}\right)^k\right\}=0,\qquad
 \kappa_b=\pi^{k-1}
       \frac{(\pi-1)/\bar\pi^{\,b-1}-(p-1)}{\pi-p}.                   \tag{3}
$$
This identity holds even at a zero of $H(k)$, since no division by that value was used. The leading coefficient on the original divided moment $[z^m]V$ is $1-\kappa_b$. The numerator of the displayed quotient following $\pi^{k-1}$ is integral at $\pi$ and $v_\pi(\pi-p)=1+v_\pi(1-\bar\pi)$, a finite number independent of $b$. Thus $v_\pi(\kappa_b)\to\infty$ and the leading coefficient is a unit for all sufficiently large $b$ at each fixed $p$. The relation expresses the full top divided weight in lower positive weights without an unknown old scalar.

The factorial scale remains significant. Multiplication by $(m-1)!$ is exactly what changes $[z^m]V$ into $D^mG(O)$. In particular $v_p((m-1)!)=k-b$ by Legendre's formula. Integral divisibility of an expression in divided weights is insufficient to compare its native Mellin slope without carrying these factors on all lower terms in (3). The nonzero partition readings in (2) do not isolate the original quadratic central coefficient.
