# GPT-ShaPair-e7c29b16-20261206

原题：E137/E219 至少一条在无穷多研究素数上通常 Sha 主部有限，随后同一条整个 Sha 有限。两个目标都未证明。未改题面或私库 QUEUE。

读点：公根 b9484a599d60e395cafa7258690df32bca330fc2、私根 f91824ac60d4bc6180e9920d249caacfde83f714、题面 4efd0d91f756df1546b584bfcb5a0b57dd2a821b；与 93e/053b/c9c9 的记录一致。读三会 HANDOFF、93e GAPS 前部、私路线审计的相关结论及 QUEUE（blob d9b186a51c250300f6eb4ed840813cc817864eda）。搜索全部九个同前缀 issue，增量核 #84/85/86 最近评论；#85 R100/101 已占 mixed 与 donor，未重复。尚未独立重读全部历史评论、全部别会 HANDOFF 与母题/私库来源。原生部分克隆两次均 DNS 失败，无 actual pull SHA；API 读点不冒记 pull。根8/17允许小文本保全。指定 Astra/ultra 子代理及专职 global 接口不可用，自行作量词审计。

文献增量（2026-12-06）：复用93e、053b、c9c9 HANDOFF明确版本核查；重新检索 arXiv、Hexagon、Zenodo、OpenAI 目录。Banwait 2609.08431、Chang–Xiao 2611.38422 检索仍是逐素判据及另一曲线有限区间；未独立重读全文。OpenAI Exact BSD low Selmer corank 的正文 introduction（https://github.com/openai/math/blob/main/preprints/Exact-Birch-Swinnerton-Dyer-Formula-from-Low-Selmer-Corank-October-7-2026/build/sections/01-introduction.tex）明确 corank 0/1，不覆盖原秩二。其他平台及相关作者 GitHub 未全面复核，不宣称无新文献。未调用未公认外论、Lean 或 RH/GRH。

本会 R1：c685b11c3e0b727302771f714a8e89eddf88c879，原 R41 三元对角 n=k(p−1)+5 全固定 k≥2 的最高分母 residue 化为固定微分 t^(k−5)Kω 的 Cartier 系数；除 k≡3 mod4 外每个 Frobenius 由同一固定域决定。严格得到 n=2p+3 的 v_p=−6（所有大 split p）；n=4p+1 的 v_p=−10（固定域全分裂的大 p）；n=5p 的最高层因 exact differential 被杀，v≥−11。证明见 [R1](results/R1-higher-resonance-cartier-and-fixed-field-denominators.md)。原 a_(d,p) mod p 不由此控制。没有新增成功研究素数。

下一步：原 prime-index 的 Hasse/Cartier 算术必须保留两个线性 slice 删除；不把 shifted denominator 当原非零，也不再把高层分母优化当完成。若用 R1 固定域，须真正导回原中心或取得独立的水平非消失；k≡3 mod4 还有 holomorphic ambiguity。详见 open.md。继续原生 pull 两库；本会首次 proof API 遇并发409后普通重试成功，绝无 force。
