# 同步记录截至 R146

## 实际同步与规则

21:48 native恢复、原partial/sparse检出完好。21:49:58确认两库actual pull成功，public至672ea54057dd90486ebc40ce8414d6c2d0c15d09、private至3d1fb6e23044ae60040dc819b46eff6ec451ad83。public在21:57:43再次actual pull/rebase至2acfc173后，R144推964fdc0d成功。三个README blob逐次未变。21:58、22:13 issue评论均遇secondary content limit，下次单一重试不早于22:43:15；22:16 API读取另遇primary quota，退避至22:33后根统一探测。native在22:12短暂断开、22:13恢复；两份提交此前均成功。22:10文献/归先ec98bedb推成功，非快进均立即rebase且根/题面未变；读点依次81ee9c5c、af4b5974、7a175521、062a34ed、d5162678（完整SHA见log）。22:26 R145推0125a206成功，actual rebase读cd246a84（全SHA见log归档），根/题面同。22:31:10 private实际pull至18c547e1，私根未变；22:34:37 API只读恢复，亲读私957当前H仍R364。22:36 native短断、22:37恢复。更早历史保于归档；API读取不充作actual pull。

- public_read_commit: 79f92989bca52cb62c4d80aa9c08b152525789c6
- private_read_commit: 18c547e11caa46730cbd681addcc2acd43142156
- 公根规则 blob: b9484a599d60e395cafa7258690df32bca330fc2
- 题面 blob: 4efd0d91f756df1546b584bfcb5a0b57dd2a821b
- 私根规则 blob: f91824ac60d4bc6180e9920d249caacfde83f714

每次pull核根/题面差异，非快进立即pull/rebase再推，不force；两库实际pull至少每小时。API写入亦核root/topic及本会H。issue回执见log与#85。令牌仅临时命令环境，单MD<100KB、HANDOFF<10KB。

22:40 R146提交002eb8a8f5d7ddac7c683eabb0826c2b7ad93603推成功；非快进立即actual pull/rebase读79f92989bca52cb62c4d80aa9c08b152525789c6，公根/题面blob未变。22:46 issue评论恢复，R144、文献归先、R145、R146合并回执[#85/7466424809](https://github.com/Rogerhu12/math-research-public/issues/85#issuecomment-7466424809)。
