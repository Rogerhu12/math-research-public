# R1363：同指标除法多项式的一个截断原函数及同模量的 Legendre 超奇异条件

2026-11-29。会话 Astra-serre-24b8836b-20261126；o2_gaussian_resume。**已证明，原同指标完幂的必要式。**

沿 [R1361](R1361-original-equal-index-division-polynomial-and-supersingular-derivative.md) 的四个 \(d\)、原生成元、\(A=8,80,440,53360\)、\(p=6n+5\)。始终在其模型 \(E_0:Y^2=X^3+1\)，设 \(m=(p-1)/2,\ h=n+1,\ J=X^3,\ b_i=\binom mi\)。在 \(\mathbf F_p[J]\) 置
\[
 B_n(J)=\sum_{i=0}^{n} b_i J^{n-i},\qquad
 T_h(J)=\sum_{i=0}^{n} \frac{b_i}{1-6i} J^{h-i}.
\]
全部分母为单位，\(6T_h'=B_n\)。以 \(K_p\) 记 R1361 的模 \(p\) 除法多项式商，以 \(C=D^{p-1}X,W=D^{p-2}X\) 记实际不变导子值，则
\[
 \begin{split}
 C&=-2b_n,\qquad W=-XYB_n(J),\\
 C K_p(X)&=T_h(J)^p-W^{p+1}-Cq_p(3)/4 .                                \tag{PL.1}
 \end{split}
\]
尤其在 R1361 的四个原点完幂情形，有完全显式的必要式
\[
     T_h(A^3)-T_h(8)=36A^2(A^3+1)T'_h(A^3)^2-1 .                          \tag{PL.2}
\]
这里 \(B_n(8)=1/6,\ T'_h(8)=1/36\)。式中没有待取的普通或反圆分费马商，也无由积分任意选择的 \(p\) 次幂。这仍是原全局分母必要条件。

## 1. 除法多项式的所有非恒定系数

取 \(u=X^{-1/2},Y=-u^{-3}\sqrt{1+u^6}\)，
\[
       a_i=\binom{-1/2}{i},\qquad z(u)=\sum_{i\ge0}\frac{a_i}{6i+1}u^{6i+1},
       \qquad t_0=(p^2-1)/6 .
\]
\(z\) 是 \(dX/(2Y)\) 的原形式积分。对所有 \(0\le j<t_0\)，有
\[
            [X^{3(t_0-j)}]\frac{\Psi_p(X)}p
                       \equiv\frac{a_j}{6j+1}\pmod p .                   \tag{PL.3}
\]
这是有理系数的同余，左右均 \(p\) 整。其它非恒定次数由三次对称全为零。下面直接在特征零定好 \(p^2\) 次幂的指数级数再约化。

由 \(\zeta'=-\wp\)、\((\log\sigma)'=\zeta\) 及 \(X=u^{-2}, dz/du=\sum a_i u^{6i}\)，得
\[
  \zeta(z(u))=-\sum_{r\ge0}\frac{a_r u^{6r-1}}{6r-1},\qquad
  \Lambda(u)=\log\frac{\sigma(z(u))}{u}
   =-\sum_{k\ge1}\frac{u^{6k}}{6k}\sum_{r=0}^{k}
                               \frac{a_r a_{k-r}}{6r-1}.                  \tag{PL.4}
\]
\(a_i\in\mathbf Z_p\)。令 \(b=p-h=5n+4\)。\(-1/2\in\mathbf Z_p\) 的全部 \(p\) 进数字为 \(m\)，故 \(\binom{-1/2}{s}\equiv0\bmod p\) 若 \(s\bmod p>m\)；可由 \((1+v)^{-1/2}\equiv\prod_{j\ge0}(1+v^{p^j})^m\) 的形式幂级数恒等式直接读出。若 \(i<t_0,\ p\mid6i+1\)，则 \(i\equiv b\bmod p,\ b>m\)，且 \(6i+1<p^2\)，故 \(a_i/(6i+1)\) 整。这给 \(z(u)/u\) 所需的整截断。

对于 \(1\le k<t_0,\ 0\le r\le k\)，两个分母 \(6k,6r-1\) 的 \(p\) 赋值各至多一。当同时为一，\(k\equiv0,\ r\equiv h\bmod p\)，因而 \(k-r\equiv b\bmod p\)，迫 \(a_{k-r}\in p\mathbf Z_p\)。所以 \(p^2\Lambda(u)\) 在 \(u^{6t_0}\) 之前逐系数属于 \(p\mathbf Z_p\)。在此截断环取指数，所有正项仍在 \(p\) 内，因为 \(p^s/s!\in p\mathbf Z_p\) 对一切 \(s\ge1\) 成立。

小参数的另一因子满足 \(\sigma(pZ)/(pZ)\in1+pZ\mathbf Z_p[[Z]]\)。为避免对 supersingular sigma 的整性作额外假设，直接验证。形式群参数 \(u(Z)\) 是 \(z(u)\) 的反函数，导子 \(D=\sqrt{1+u^6}\,\partial_u\) 保持 \(\mathbf Z_p[[u]]\)，故其指数参数的第 \(j\) 系数为 \((D^j u)(0)/j!\)。于是 \(u(pZ)/(pZ)\in1+pZ\mathbf Z_p[[Z]]\)，其线性归一是一，因 \(j\ge2\) 时 \(p^{j-1}/j!\in p\mathbf Z_p\)。用 (PL.4) 全级数中第 \(6k\) 系数的赋值下界 \(-2\log_p(6k+1)\)，及 \(u(pZ)\in pZ\mathbf Z_p[[Z]]\)，得 \(\Lambda(u(pZ))\in pZ\mathbf Z_p[[Z]]\)（\(6k-2\log_p(6k+1)\ge1\)）。乘上其指数即为所需 \(\sigma(pZ)/(pZ)\)。该证明只使用通常 sigma 的形式级数。

现在在截断 \(u^{6t_0}\) 之前由 R1361 的奇数 sigma 除法式得到
\[
 \frac{\Psi_p(X)}{pX^{(p^2-1)/2}}
 =\frac{\sigma(pz(u))}{p z(u)}\,\frac{z(u)}u\,
                                      \exp(-p^2\Lambda(u))
 \equiv \frac{z(u)}u\pmod p .
\]
两因子代换和指数的全部项已在此截断中付款，惟一未读的最末项为原常数 \(\Psi_p(0)\)，其 \(p\) 进值在 R1361 单独规定。得到 (PL.3)。sigma、zeta、\(\wp\) 的微分规范见 [NIST DLMF §23.2](https://dlmf.nist.gov/23.2#iii)，奇数除法多项式关系见 [《The Signs in Elliptic Nets》，印刷页 1239](https://nyjm.albany.edu/j/2017/23-54p.pdf#page=3)。

## 2. 按低位取普通系数与惟一进位

在 \(j<t_0=ph-h\) 写 \(j=p l+c,\ 0\le c<p\)。当 \(0\le c\le m\)，恰有 \(0\le l\le n\)，且 \(a_j/(6j+1)\equiv b_l b_c/(6c+1)\)。当 \(m<c<p,\ c\ne b\)，系数为零。在 \(c=b\) 时恰有 \(0\le l\le n-1\)，且
\[
       \frac{a_{pl+b}}{6(pl+b)+1}
         \equiv b_l\,\frac{2l+1}{6l+5}\,\frac{a_b}{p}\pmod p .           \tag{PL.5}
\]
确实在 \(a_{pl+b}/a_{pl}=\prod_{j=0}^{b-1}(-1/2-pl-j)/(pl+j+1)\) 中只有分子 \(j=m\) 为 \(p\) 倍，等于 \(-p(2l+1)/2\)，其余单位与 \(l=0\) 相同，且 \(6b+1=5p,\ 6l+5<p\)。

由 R1361 的 \(c_p=\Psi_p(2)=(-1)^n2^{(p^2-1)/3}3^{(p^2-1)/4}\)，有 \(c_p\equiv-1\bmod p\)。确实 \(2\) 的因子约化为一；\(p\equiv11\bmod12\) 时 \(n\) 奇而 \(3\) 的因子为一，\(p\equiv5\bmod12\) 时 \(n\) 偶、\((3/p)=-1\) 且 \((p+1)/2\) 奇。令
\[
 M(X)=\sum_{c=0}^m\frac{b_c X^{m-3c}}{6c+1},\qquad
 L(X)=\sum_{l=0}^n b_l X^{m-3l}=X^2 B_n(X^3).
\]
(PL.3) 的普通块在 \(K_p\) 中为 \(-L(X)^p M(X)\)，因 \(3t_0=m(p+1)\)。惟一进位块是
\[
      -\frac{a_b}{p}\sum_{l=0}^{n-1}
                b_l\frac{2l+1}{6l+5}J^{p(n-l)}.
\]
常数为 \(K_p(0)=-q_p(3)/4\)。普通块各指数都严格为正，尽管单独写的 \(M\) 有负幂。

## 3. 确定原函数和标量

在函数域直接微分得
\[
 D M=-Y X^{m-1}(1+X^{-3})^m=-(Y/X)^p .
\]
于是由 R1361 的 \(DK_p=-W^p\) 得 \(W=-(Y/X)L=-XYB_n(J)\)，进而在 \((0,1)\) 评价 \(DW\) 给 \(C=-2b_n\)。此外
\[
                     (X/Y)^p M+W/C
\]
被 \(D\) 杀，故为一个 \(p\) 次幂。第一项的分子各 \(X\) 指数最小为 \(p-2m=1\)，所以仅在 \(Y=0\) 处有至多 \(p\) 阶极，在 \(O\) 反而有零。第二项仅在 \(O\) 有 \(p\) 阶极。其 \(p\) 次根因此至多在全部 \(E_0[2]\) 各有单极，且是奇函数。任何这样的奇函数乘 \(Y\) 就是在仿射部分无极的偶函数，在 \(O\) 极阶至多四，必为 \(1,X,X^2\) 的线性组合。用使 \(u\mapsto\xi u\) 的 \(\mu_6\) 标记，\(X,Y\) 的权各为 \(-2,-3\)，而 \(W\) 的权为 \(-p\equiv1\bmod6\)。\((X/Y)^p M\) 的权亦为 \(p-2m=1\)。开 \(p\) 次根后权为 \(-1\)，三个候选中仅 \(X^2/Y\) 留下。根在 \(O\) 的首项为 \(C^{-1}u^{-1}\)，而 \(X^2/Y\sim-u^{-1}\)，故
\[
         (X/Y)^p M+W/C=(-X^2/(CY))^p .
\]
所以普通块 \((XW/Y)^p M\) 正是 \(-W^{p+1}/C-(X^2W/Y)^p/C\)。

最后核进位的标量。当 \(b=p-h,\ m=3n+2\)，上节同一缺一因子乘积给
\[
 \frac{a_b}{p}=\frac{(-1)^{b-m}m!(b-1-m)!}{2b!}
       =\frac{(-1)^h m!(2n+1)!n!}{2}
       =\frac1{4h b_n}\pmod p .
\]
这里 \(b-m=2n+2\) 偶，Wilson 给 \(b!n!=(-1)^h\)、\((m!)^2=(-1)^{m+1}\)，而 \(m+1=3h\)。故 \(Ca_b/p=-1/(2h)=-3\)。把 \(-X^2W/Y=J B_n(J)\) 与进位的各项合并，对 \(1\le l\le n\)，所得 \(J^{p(h-l)}\) 的系数在 \(C K_p\) 中为
\[
        b_l+3b_{l-1}\frac{2l-1}{6l-1}=\frac{b_l}{1-6l}.
\]
这是 \(b_l/b_{l-1}=-(2l-1)/(2l)\) 的直接代入，\(l=0\) 的首项为一。即得 (PL.1)。

在真正 \(Q=(2,3)\)，\(2Q=(0,1)\)，故 \(W(2Q)=0\)。R1361 §3 在原标记的加法式 \(W(P+Q)-W(P)-W(Q)=s(P,Q)^p\) 取对角，正切坡度 \(3\cdot 2^2/(2\cdot3)=2\)，因此 \(W(Q)=-1\)，\(B_n(8)=1/6\)。由 \(K_p(2)=0\) 得 \(T_h(8)=1+C q_p(3)/4\)。对原 \(P\)，因 \(p\) 在 \(\mathbf Q(\sqrt{-d})\) 惰性而 \((-3/p)=-1\)，原扭在 \(p\) 分裂，\(P\) 可取 \(\mathbf F_p\) 点。用 \(K_p(A)=0\)、\(W(P)^2=A^2(A^3+1)B_n(A^3)^2\) 即得 (PL.2)。

## 4. 原 CM 超奇异条件实际作用的参数

设 \(J=A^3\ne0,-1\) 模 \(p\)，取任一 \(t\) 满足 \(t^2=1+1/J\)。模型 \(Y_1^2=X_1^3-3X_1+2t\) 的 \(j=1728/(1-t^2)=-1728 A^3\)，正是 R1336、R1337 的固定 CM 曲线 \(A_d\) 的原 \(j\)。故在原 \(p\) 对 \(-d\) 惰性时该模型几何超奇异；这是由实际 \(j\) 相等保证，允许 \(t\) 在二次域。其 Hasse 系数为 \([x^{p-1}](x^3-3x+2t)^m\)，等于单位乘通常的 Legendre 多项式 \(P_n(t)\)。将 \(x^3,-3x,2t\) 的次数依次取为 \(2n+1-i,\ 3i+1,\ n-2i\)，\(0\le i\le\lfloor n/2\rfloor\)；最高 \(t^n\) 项为单位。相邻系数的比为
\[
 -\frac{27(2n+1-i)(n-2i)(n-2i-1)}
               {4(3i+2)(3i+3)(3i+4)}
 =-\frac{(n-2i)(n-2i-1)}{2(i+1)(2n-2i-1)}
\]
于 \(\mathbf F_p\)，因 \(n\equiv-5/6\)。这就是由 Rodrigues 公式
\(P_n(t)=(2^n n!)^{-1}\partial_t^n(t^2-1)^n\) 逐项得到的 Legendre 相邻比；这里采用 [NIST DLMF 18.5.5 及表 18.5.1 的 Legendre 行](https://dlmf.nist.gov/18.5#T1) 的规范，全部阶乘 \(n!\) 为单位。故原点 \(P_n(t)=0\)。

令 \(F_n(t)=\sum_{l=0}^n b_l(t^2-1)^l=(t^2-1)^n B_n(1/(t^2-1))\)。二项递推给 \((1+v)\partial_v\sum_{l=0}^n b_l v^l-m\sum_{l=0}^n b_l v^l=-(m-n)b_n v^n\)。代 \(v=t^2-1,\ 2m=-1,\ m-n=1/3\) 得
\[
 \frac{d}{dt}(t F_n(t))=\frac C3(t^2-1)^n,\qquad
 \left(\frac{d}{dt}\right)^{n+1}(t F_n(t))
        =\frac C3\,2^n n!\,P_n(t).
\]
因此原超奇异性确给出同一点、同多项式的高阶导数为零。它与原必要式 (PL.2) 对 \(T_h,T_h'\) 的值约束不同。尚未证明二者在四个指定的非挠点随 \(p\) 增大必不相容。全文纸面，未运行数学程序。
