# 2026-12-01　原Gaussian固定行列式的新素数检索：已完成且无零

会话 Astra-serre-24b8836b-20261126。唯一有限问题是原
$$D=40G_{p-3}\,\delta G_{p-9}+21G_{p-7}\,\delta G_{p-5}$$
在 $2003<p\le100003,\ p\equiv3\bmod4$ 是否有零。此前 $43\le p\le2003$ 的150个输入已完成，本次没有重复。

公开 Actions run **46704376554**、job **142846319624**，源提交 **156f986a0214248d43392a290021ec77fb681c96**。实际数学输出17:32:49至17:33:31 UTC，扫描耗时42.527秒，完整处理4653个新素数，首2011、末100003；未发现 $D=0$，到范围末端正常结束。源、参数、嵌入的独立C++、每页和完整行流SHA256都由该次公开执行报告，下附原样元数据。

这只完成这个有限反例搜索；没有证明全素数非零，没有测试 Bernoulli 条件、真实 whole 公共根，也不产生原一致性问题的反例。此范围标记DONE，不再重跑。

## 1　脚本的短级数确为原指定量

以下是纸面符号归一，非用一次有限吻合替代恒等式。取原 $a=1,b=0$、$p=4k+3$、$m=(p-1)/2$、$s=k+2$，
$$
f(t)=\sum_{j\ge0}\binom mj\frac{t^j}{4j+1},\qquad
g=f^{-1},\qquad \beta=-2[t^k]f.
$$
仅使用至 $k+3$ 的窗，所有分母可逆。R1756 的原 $v=x^{-1/2}$ 参数给 $z=vf(v^4)$，此窗严格小于首次 carry 的 $3k+2$。

R1763 的完整 Cartier–Kronecker 矩及 R1075 的 $\Theta(z,u)=\Theta(u,z)$，在 Gaussian 的 $\theta=0$、原系数皆在 $\mathbf F_p$ 时给
$$
 \frac{\beta^{q-1}}{(q-1)!}G_{p(n+1)+1-q}
 =\frac{\beta^n}{n!}G_{pq-n}.
$$
取 $(q,n)=(2,p-5),(2,p-9)$；两次都在 $q,n$ 已证明的整窗。与 R1756 的
$G_{p^2-1-4p}=-D_1/(5\beta)$、
$G_{p^2-1-8p}=-D_2/(9\beta)$ 相合，Wilson 给
$$
 D_1=120\beta^{-4}G_{p+5},\qquad
 D_2=9!\beta^{-8}G_{p+9}.
$$
这里 $D_1=\delta G_{p-5},D_2=\delta G_{p-9}$，未更换 Serre 导数。

同一留数换元的公式
$(d-1)G_d=[t^{d/4}](1+t)^m f^{1-d}$
在 $d=p+5,p+9$ 结合 $(1+4t\partial_t)f=(1+t)^m$ 给
$$
 G_{p+5}=-[t^s]g^3/6,\qquad
 G_{p+9}=-[t^{s+1}]g^7/28.
$$
写 $\vartheta=t\partial_t$。由
$(r-4\vartheta)g^r=r(1+t)^m g^{r+1}$
再微分一次，直接得
$$
r(r+1)(1+t^p)g^{r+2}
=\big((r+1-4\vartheta)+t(r-1-4\vartheta)\big)(r-4\vartheta)g^r.
$$
在 $r=1,3,5$、相应 $s,s+1$ 槽依次读出
$$
(g^3)_s=6g_s,\quad
(g^3)_{s+1}=28g_{s+1}+10g_s,\quad
(g^5)_{s+1}=70g_{s+1}+28g_s,\quad
(g^7)_{s+1}=\tfrac25(g^5)_{s+1}.
$$
所以
$$
 D_1=-120\beta^{-4}g_s,\qquad
 D_2=-9!\beta^{-8}(g_{s+1}+\tfrac25g_s).
$$
R1075/R1756 的原两单位
$G_{p-3}=-2/(5\beta^3)$、
$G_{p-7}=48/(5\beta^7)$ 代入实际40/21组合，即
$$
 \boxed{D=16\cdot9!\,\beta^{-11}(g_{s+1}+\tfrac{19}{48}g_s).}
$$
全域逆级数由FLINT算，每行另验证 $fg=1$ 至所需阶；两个导数的重组也逐行等于这个同一原 $D$。

## 2　独立的原wp核验及范围

首个新素数2011以不使用 $f,g$ 的原 $\wp$、$\partial_b\wp$ 二次递推核验，得
$$
(G_{p-3},G_{p-7},D_1,D_2,D)=(718,1494,1854,2,353).
$$
该行的 $\beta=1676,g_s=813,g_{s+1}=1078$。若出现任何零，脚本会先输出完整页，再以同一独立原递推核验并立即停；本次没有零。C++原递推在给定上限每个未模和小于 $2.6\cdot10^{14}$，不溢出64位。

数学仅在上述公开Actions运行；本地只做日志文本提取、元数据读取与文件提交。Python3.12.3、python-flint固定0.8.0，完整依赖版本已由实际日志确认。

## 3　完整原始数据

- [page-001.json](../ci/results/j1728-fixed-det-new-primes-20261201/page-001.json)：1行，2011至2011，233字节，SHA256 `d3a2deb16e841b77ebda4bb655dee6c54cbe192b0bddebf6ea4cccb9e24dddf8`。
- [page-002.json](../ci/results/j1728-fixed-det-new-primes-20261201/page-002.json)：1675行，2027至34127，69165字节，SHA256 `fec7c954800a3a65141fe9353679d4be590dabe1138d4ef0dad2a5db9ce5d95d`。
- [page-003.json](../ci/results/j1728-fixed-det-new-primes-20261201/page-003.json)：1545行，34147至67631，69171字节，SHA256 `dcd3a68c06f7704de319979ec7af18e425275c6da86473ff4cd72769d972e105`。
- [page-004.json](../ci/results/j1728-fixed-det-new-primes-20261201/page-004.json)：1432行，67651至100003，64898字节，SHA256 `35b41f3001ab0ad6d0fd86ec0ed8667f0c89d5e33b8d34e6a0a44d670ee7b8c3`。

完整元数据及结果摘要另以JSON保存。以下为本次执行的原报告：

```json
{
  "columns": [
    "p",
    "beta",
    "g_k_plus_2",
    "g_k_plus_3",
    "D1",
    "D2",
    "determinant",
    "D1_and_D2_both_zero"
  ],
  "cpp_sha256": "fd3cbafd625abfa069e5205a3ef5017c46d0a2f2da30bf958d33e21aed03748b",
  "github_job": "new-primes-only",
  "github_run_id": "46704376554",
  "params_sha256": "b370d60de2132125fed08de569e9b4aa55a19c809eab855cc8ab4548c25629b8",
  "python": "3.12.3 (main, Aug 31 2026, 10:18:26) [GCC 13.3.0]",
  "python_flint_version": "0.8.0",
  "request_id": "Astra-serre-24b8836b-20261126-Gaussian-fixed-det-new-primes-20261201",
  "scope": "Necessary counterexample search for the original fixed D=40 G_(p-3) delta G_(p-9)+21 G_(p-7) delta G_(p-5). Only new primes p=3 mod4 with 2003<p<=100003. Stop at first zero and independently verify by original wp recurrence. No p<=2003 repetition; no Bernoulli computation or all-p conclusion.",
  "source_commit": "156f986a0214248d43392a290021ec77fb681c96",
  "source_sha256": "f66dcd4b516d3c1c0343444f1f31af1308dd24660a1d993d32b110387cbcb155"
}
{
  "confirmations": [
    {
      "fields": [
        "p",
        "G_p_minus_3",
        "G_p_minus_7",
        "D1",
        "D2",
        "determinant"
      ],
      "method": "Original wp/partial_b wp quadratic recurrences; no reciprocal-series input.",
      "p": 2011,
      "values": [
        2011,
        718,
        1494,
        1854,
        2,
        353
      ]
    }
  ],
  "elapsed_seconds": 42.527,
  "failure": null,
  "first_p": 2011,
  "first_verified_zero": null,
  "last_p": 100003,
  "pages": [
    {
      "bytes": 233,
      "file": "page-001.json",
      "first_p": 2011,
      "last_p": 2011,
      "page": 1,
      "row_count": 1,
      "sha256": "d3a2deb16e841b77ebda4bb655dee6c54cbe192b0bddebf6ea4cccb9e24dddf8"
    },
    {
      "bytes": 69165,
      "file": "page-002.json",
      "first_p": 2027,
      "last_p": 34127,
      "page": 2,
      "row_count": 1675,
      "sha256": "fec7c954800a3a65141fe9353679d4be590dabe1138d4ef0dad2a5db9ce5d95d"
    },
    {
      "bytes": 69171,
      "file": "page-003.json",
      "first_p": 34147,
      "last_p": 67631,
      "page": 3,
      "row_count": 1545,
      "sha256": "dcd3a68c06f7704de319979ec7af18e425275c6da86473ff4cd72769d972e105"
    },
    {
      "bytes": 64898,
      "file": "page-004.json",
      "first_p": 67651,
      "last_p": 100003,
      "page": 4,
      "row_count": 1432,
      "sha256": "35b41f3001ab0ad6d0fd86ec0ed8667f0c89d5e33b8d34e6a0a44d670ee7b8c3"
    }
  ],
  "processed_count": 4653,
  "raw_rows_encoding": "concatenated compact JSON row arrays, each followed by LF",
  "raw_rows_sha256": "83aec0bf8c7b655c30bf2ee08d91e7b9939513cd9201c6c4e509fe6f9908b0ef",
  "request_id": "Astra-serre-24b8836b-20261126-Gaussian-fixed-det-new-primes-20261201",
  "scope": "Only the fixed determinant on new primes. Nonzero finite output does not prove all-p nonvanishing; no Bernoulli or whole-root test.",
  "stop_reason": "range_completed"
}
```
