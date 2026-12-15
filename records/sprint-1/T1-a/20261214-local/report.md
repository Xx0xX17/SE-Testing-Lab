# 同学4 Sprint 1 功能测试阶段报告

关联 [Issue #9](https://github.com/k0mondor/SE-Testing-Lab/issues/9)，本次对应 T1-a 可独立交付部分和 T1-b 用例设计。日期：2026-12-14（Asia/Shanghai）。基线提交：`6571b22df72030b6defaa6fe4d2ed2ed72510346`。测试、说明和数值检查器是本工作分支新增内容，脚本指纹见SHA256SUMS.txt；不是已发布最终版本。

## 结论

原版及开发副本的离线静态检查通过；真实业务、协议和仿真集成尚未验收。原版五模块范围、BASE/SIM用例和FINAL引用清单已建立。仍存在详细场景拆分、G0确认、环境及四角色记录缺口，不建议据此宣布Sprint 1或最终完整回归通过。

## 已完成与实际验证

|层级|执行对象|结果|证据|
|---|---|---|---|
|静态API契约|meterials/code 原版|10/10通过|evidence/baseline-api.*|
|静态上游差异|meterials/code 原版|7/7通过|evidence/baseline-parity.*|
|静态UI连线|meterials/code 原版|6/6通过|evidence/baseline-ui.*|
|相同三套静态检查|app 开发副本|23/23通过，单列不冒充原版或新增唯一用例|evidence/app-{api,parity,ui}.*|
|静态工程检查|app|naming/scripts/service-types/endpoints/widgets全部退出0|evidence/check-*|
|Vue类型检查|app，Docker Node22/pnpm11.16|退出0；4GB Node堆|evidence/vue-tsc.*|
|独立数值复核|PR #11已提交JSON|节点电压差0；线路负载率差1.9539925233402755e-12个百分点|evidence/numeric-reference.*|
|数值检查器测试|新增独立核对器|3项通过；含单位错误/NaN/Infinity/布尔/重复与缺失对象/不收敛的拒绝|evidence/numeric-check-tests.*|
|证据入口复验|新增run_offline.py|三套静态检查通过；不新增唯一用例数|../20261214-runner-check/results.json|

每条初始命令的元数据、stdout与stderr见 evidence；源目录与提交区分明确。上述23是上游静态断言数，对应3个BASE用例ID，不能与51个域级用例混作同一分母。模拟浏览器、Java模块、真实API与协议测试未计入通过。

## 交付索引

- [BASE范围](../../../../tests/baseline/scope.md)：五模块及94条上游能力库存；库存包含汇总/明细重叠，不能按94条计算用例通过率。
- [BASE用例](../../../../tests/baseline/cases.md)：27项，含前置、角色、输入、步骤、预期、入口及清理。
- [SIM用例](../../../../tests/e2e/cases.md)：24项草案；权限、数值、参数、错误、历史及隔离；G0待确认参数保持显式未定。
- [FINAL清单](../../../../tests/final/manifest.json)：引用51个唯一ID；未冻结候选提交，不是最终执行报告。
- [数据与参考](../../../../tests/fixtures/README.md)：双租户/用户准备、清理边界、固定算例来源与独立方法。
- [逐用例状态](results.json)、[缺陷与复测登记](defects.md)、[任务与流程说明](task.md)。

按51个唯一ID，当前设计登记为通过3、失败0、阻塞28、未执行20。没有业务失败不代表不存在缺陷。BASE-EXTENDED等聚合域仍需细化；任何子步骤未完成都不记整项通过。

## 依赖、差距及交接

主分支G0仍占位；#6模拟页面、#10客户端、#11独立算例尚未形成真实集成。#11的导出结果独立核对通过，候选容差可供组长评审；未替组长核准范围，未冒充本机运行pandapower。需要S1/B1/U1/E1-c之后执行SIM真实链路。原版productservices预留适配器不适用的依据为其overview.md；新增仿真和core内AI/IoT Hub仍保留。

本次已安装DSH和构建工具并启动本地DSH；教师模型配置待用户完成，真实四角色会话未产生。没有补造主/子会话、角色交接或TDD红绿记录。基线调查不适用功能红灯，runner的强制红绿门槛未被绕过。

后续第二轮应完成倍率/历史/分页与隔离；第三轮固定候选、执行全部适用范围与修复后复测。未来版本尚未提交，未生成虚假各轮通过报告。请组长确认原版详细覆盖缺口与G0；同学5可引用本目录和SHA256SUMS；同学3汇报时须标注静态、导出结果复核和未完成范围。
