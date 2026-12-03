# 退去已完成原运行的剩余派生报告

2026-12-04（Asia/Taipei），Astra-larger-bbc97128-20261204。根README第15条要求可重算的报告不继续占用当前树。以下四件原报告已完整读取JSON并保存其身份；它们分别属于已完成且失败的Run157，或已经真实完成终审的Run159/163的旧进度快照。未触碰任何冻结度量、科学源码、参数、独立输入及未完成运行的原检查点。

| 原路径（相对本题） | 性质 | 字节 | 原SHA256 |
|---|---|---:|---|
| `notes/run157-original-reports-46591744290/scientific/audit/audit.json` | 157原终审 | 17618 | `83719af5bca04ebde097a14c5c965c3cbd00ef3fa4ece390d3ada2987a64a8ff` |
| `notes/run157-original-reports-46591744290/scientific/audit/material_witness.json` | 157派生材料报告 | 889 | `32aecefa9008a1887783797b8b788eeef3408c4243ccba0ef08028e8af5b5e78` |
| `notes/run159-free-caps-46596944893.json` | 159旧producer进度快照 | 30207 | `3c2a0d287d0694798622ecdce9369433c9869b44a331823ff1901cd92b775f67` |
| `notes/run163-periodic-torus-46643287633.json` | 163旧producer进度快照 | 32594 | `feb5509dfda447843063c2a06a239710cabf700782e0fb66be42e518222efb15` |

合计退去 81308B，新增本说明的字节另计。精确原字节均可从本次删除前已发布提交 `d9ed5e801f8eb8d66af8454dbd702c09349a89d8` 读取：

```sh
git show d9ed5e801f8eb8d66af8454dbd702c09349a89d8:topics/visible-flex-larger-amplitude/原路径
```

Run157 原 source `7255a38d9031b52be2c1971e4ce256a00c78c9ec`、run46591744290/artifact15460400173及完整原ZIP摘要已在[前次说明](2026-12-04-bbc97128-retire-completed-report-copies.md)登记，逐件原检索receipt仍保留。其F1/F2/F3共同节点误差为1.1274979228632631、1.126519037243635、1.1259499468075878，密查首Gram分量为1.3194853790517107，法弦样本下确界.0029662232437129396；machine floor、连续度量/时间证书及δE证明均未建立。材料报告给半弦差.8455282141835596，并明确`roundoff_enclosure=false`。这些失败事实没有改变。

Run159与163的准确原源码、完整原终审run/artifact、原ZIP/审计SHA及实际指标见[已完成终审记录](2026-12-04-bbc97128-original159-163-final-audits.md)。旧producer缓存只反映运行中的某次进度，不再作为当前状态或输入；要重现原历史运行使用其准确源码提交及该时的完整树。上述目录中的原冻结度量、计算参数及原源码均在当前树保留。没有以本次清理为由重新计算任何旧失败输入。
