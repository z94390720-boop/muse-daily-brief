# 📰 每日简报 · 2027-01-01 早报

> 生成时间：2027-01-01 03:02（北京时间） · AI 总结：开

## ⚡ 今日要点

- 🇬🇧英国PSW毕业生签证1月1日起由2年缩短至18个月，留英求职窗口需重排
- 🇺🇸法院撤销DHS对F/J/I签证固定停留期规则，在读学生身份期限安排有变
- 🇺🇸H-1B拒签率上升，新法案拟取消H-4工作许可并收紧H-1B规则
- 🎓曼大Global Futures奖学金超600万英镑，TU/e 2027–2028硕士奖学金开放
- 🤖华为昇腾Atlas 650E适配DeepSeek-V4.1-Flash，单卡解码破5000 tokens/s
- 🔒ChatGPT桌面端被指关闭训练开关仍上传本地代码，AI隐私透明度成焦点
- 📄论文：LLM核查伪造结果表仅解决5.4%其他类型缺陷，科研诚信核查可靠性有限
- 🏀火箭105-106惜败勇士，战绩22-11；弗拉格肌肉拉伤预计缺席2027年初比赛

## 🤖 科技 / AI

_今日科技/AI 板块的核心动态集中在国产算力与模型推理优化、存储芯片高毛利格局，以及大模型产品的隐私与安全争议；同时 AI 创业退潮与独角兽激增并存，反映资本分化。_

1. **华为昇腾 Atlas 650E 适配 DeepSeek-V4.1-Flash，单卡解码突破 5000 tokens/s** —— 华为宣布 Atlas 650E 深度适配 DeepInfer 算子库，在 128K 上下文实测中单卡纯解码吞吐突破 5000 tokens/s、平均单字时延 8.1 毫秒；相比 vLLM-Ascend v0.34.0rc，纯解码吞吐提升 61.7%、端到端吞吐提升 44.6%。测试模型含 5520 亿主干参数与 1960 亿 Engram 参数，采用双机 16 卡 1P1D 架构。
   - 原文：华为昇腾 Atlas 650E 推理提速：DeepSeek-V4.1-Flash 单卡解码突破 5000 tokens/s，吞吐最高提升 81.4%（IT之家 · 12-31 23:33）<https://www.ithome.com/1/050/668.htm>
2. **SemiAnalysis：通用 DRAM 毛利率约 92%，价格腰斩仍能超 80%** —— SemiAnalysis 年终播客指出，通用 DRAM 毛利率约 92%、服务器 DRAM 约 93%、移动及 PC 端 DRAM 在 80% 高位至 90% 出头，HBM 经多轮价格重谈后毛利率在 80% 左右或以下；分析师认为即使通用 DRAM 价格腰斩，毛利率仍可维持 80% 以上，且 CPU 与存储需求正与 AI 加速器周期脱钩。
   - 原文：SemiAnalysis：通用 DRAM 毛利率约 92%，价格腰斩仍能超 80%（IT之家 · 12-31 22:53）<https://www.ithome.com/1/050/663.htm>
3. **ChatGPT 桌面端被指在关闭训练与分析选项后仍上传本地代码** —— Hacker News 热帖（939 分、345 条评论）称 ChatGPT 桌面应用在用户关闭训练与分析开关的情况下仍上传本地代码，涉及 AI 工具的隐私边界与开发者信任问题，值得关注。
   - 原文：ChatGPT Desktop uploads local code with training and analytics off（Hacker News · 12-31 23:01）<https://mooth.ai/blog/chatgpt-desktop-privacy-switch-bypass>
4. **HN 讨论：多数前沿实验室都在追踪用户，且用户无法阻止** —— Hacker News 热帖（266 分、116 条评论）讨论前沿 AI 实验室对用户数据的追踪问题，与同日 ChatGPT 桌面端上传代码的争议相互呼应，反映 AI 产品隐私透明度成为焦点。
   - 原文：Most frontier labs are tracking you, and you cannot stop them（Hacker News · 01-01 01:22）<https://awfulaitools.com/blog>
5. **TechCrunch 盘点 AI 项目“墓地”：从 Siri 延期到 OpenAI 超级应用** —— TechCrunch 整理了一份持续更新的 AI 失败项目与创业公司清单，涵盖苹果多次延期的 Siri AI、OpenAI 混乱的“超级应用”发布等关闭或未达预期的项目，可作为判断 AI 赛道泡沫与落地难度的参考。
   - 原文：The AI graveyard: a running list of projects and startups that didn’t make it（TechCrunch · 01-01 02:30）<https://techcrunch.com/2026/12/31/the-ai-graveyard-a-running-list-of-projects-and-startups-that-didnt-make-it/>
6. **2026 年新增近 190 家独角兽，AI 点燃投资热潮** —— TechCrunch 称 2026 年 AI 引发投资者狂热，每月都有更多创业公司跻身独角兽，全年新增近 190 家并给出完整名单；与 AI 项目退潮清单形成对照，显示资本向头部集中。
   - 原文：Nearly 190 new unicorns were minted in 2026 — here they are（TechCrunch · 01-01 00:00）<https://techcrunch.com/2026/12/31/nearly-190-new-unicorns-were-minted-in-2026-here-they-are/>
7. **Meta 路易斯安那 AI 数据中心：年耗电预计为新奥尔良市三倍** —— The Verge 报道 Meta 位于路易斯安那州农村的新 AI 数据中心预计年耗电量为新奥尔良市的三倍，当地公用事业公司 Entergy 原计划为该 270 亿美元项目新建三座燃气电厂，相关计划出现变数；AI 数据中心的电力与能源成本正成为监管与舆论焦点。
   - 原文：2026’s biggest power play（The Verge · 12-31 20:00）<https://www.theverge.com/report/1057753/ai-tech-data-center-influence-energy-electricity-grids>
8. **Google 再砍 Pixel AI 功能：Camera Coach 将于 1 月 31 日移除** —— Google 在给 Pixel 用户的邮件中表示，去年随 Pixel 10 首发的 Camera Coach 拍照指导功能将于 1 月 31 日从 Pixel 10 与 Pixel 11 的相机应用中自动移除，这是其又一次撤下发布时大力宣传的 AI 功能。
   - 原文：Google pulls yet another Pixel AI feature that it hyped at launch（The Verge · 12-30 19:00）<https://www.theverge.com/tech/1063485/google-pixel-ai-removes-camera-coach-feature>
9. **Sony 被指数月来用 PlayStation 个人数据训练 AI** —— The Verge 报道称，Sony 可能已用从 PlayStation 账户自动收集的个人数据训练 AI 系统数月，而直到 12 月 26 日才向用户发出更新后的隐私政策通知；对关注数据合规与 AI 训练数据来源的读者有参考价值。
   - 原文：PlayStation has been training AI on your personal data for months（The Verge · 12-29 21:57）<https://www.theverge.com/games/1063188/sony-playstation-policy-update-ai-training>
10. **开源工具解锁 GTX 1650：CUDA 核心增至 2304，激活 RT 与 Tensor 核心** —— GitHub 用户借助开源工具 nv-uefi-unlocker v2.3.0-rc7 实验版，将 TU106 版 GTX 1650 的 SM 从 14 个增至 36 个、CUDA 核心从 896 增至 2304，并激活 RT 与 Tensor 核心，规格追平 RTX 2070，《赛博朋克 2077》帧率达解锁前 3.54 倍。
   - 原文：英伟达 GTX 1650 显卡上演“开核”奇迹：成功解锁 RT 与 Tensor 核心，2304 核追平 RTX 2070（IT之家 · 12-31 23:11）<https://www.ithome.com/1/050/665.htm>

## 🎓 英美留学 · 硕士申请

_英国自1月1日起将毕业生签证（PSW）缩短至18个月，美国法院裁定撤销DHS针对F/J/I签证持有人的固定停留期规则，同时H-1B拒签率上升、H-4工作许可面临取消提案，对英美留学与留美就业路径影响显著。_

1. **英国1月1日起将毕业生签证缩短至18个月** —— 英国自1月1日起把毕业生签证（PSW）期限从2年缩短为18个月，多篇报道（含加纳学生视角）同步确认；这是申请英国硕士后留英求职窗口的直接变化，需据此重排求职时间表。
   - 原文：UK cuts post-study work visa to 18 months from January 1（Punch Newspapers · 01-01 01:51）<https://news.google.com/rss/articles/CBMigwFBVV95cUxQUnBpNnpSTUFPb09sX3haOGhPdFlrTGRpVTU0QnRTbjBuZldsQlhnYTRvZUhQNk5UbWFlT1VCdUxuT0tYMFdIVTg4czZ0a1RLTDUzLW1NRWoycjVKUFZndzZkWVpYMnlHWGwzMXZEOXFxZVBOWVhKMnJzOUE0Rkt0STBYUQ?oc=5>
2. **美国法院撤销DHS对F/J/I签证持有人的固定停留期规则** —— 法院裁定撤销DHS为F、J、I类非移民签证持有人设定固定入境停留期的规则，对在读学生与访问学者的身份期限安排构成重要变化。
   - 原文：Court Vacates DHS Rule Setting Fixed Admission Periods For F, J, And I Nonimmigrant Visa Holders（Legal 500 · 12-31 23:25）<https://news.google.com/rss/articles/CBMi7wFBVV95cUxPT3BkRVUzUGduVmR1NE9uM0U5YmhTUUF4RUZZaDg4M01OQU9BR0JqVFpac3lLcmRJNUZPbGwzbllSX0RwMnZabnNPdW9qNHNUREZyaHJzTUUyY1AzUWcyVnRFeGJza0ljZUI4TXRCcnN6bVhMT1d3Y0FRNndrZ0czV0stUk5RUG1ySUtqRld3WHh6WWVxNjFSWHdqYzNkTFAzUnJQNHVCM1JLZnloUFNKSWFWRXJDNThBSExSdzczYm8tMkVuc3d1RTloN1RucUtnVm5yRW5JM1ZDVVNCVE9HVTBTQ1hkaWg2RE4xejJSbw?oc=5>
3. **美国H-1B拒签率上升，印度员工续签与换工作或更难** —— 报道指出H-1B拒签率上升，印度籍员工在续签和跳槽时可能面临更严格审查，与OPT转H-1B的路径规划直接相关。
   - 原文：H-1B denials rise in the US: Why Indian workers could face tougher extensions and job switches（The Economic Times · 12-31 16:14）<https://news.google.com/rss/articles/CBMi7AFBVV95cUxOb3dOUDktYlc4NC01LTdZSzN5ZEtLSjBlTXI4Q3NuOXVVeTN5eXQ2bTRnSy1RVHAzb2xqaXk5NFkteWFYZmpoMVJLRHRTdVpnMmJ5Vm1VZUpZQzVGQVpFbXVjTm9JRTEyMmhLeUJiNEVFbklwZVhyeG5XaDI2Rk5iV29HTkJIYnZRUC0teEdtMWpqQnA0OFJKZWxfYkdWUlJjcklQUzYwM3d2UGJQcUpUN2t3dUJDS2tUVW1lMlVwbTNxTXI5UVhGZHBJbHhKZmR1STEybkJ6RWVBQlhWS3VVUUNRSlR6RXF0ZXhhNdIB8gFBVV95cUxNamhTSlc0UzVlSTlNMWR0RVRuQjFoR2lxRF90RnNBUUk3cHMyd201Y2V5NHJjYUgza05NcmFvQWdFYm1QTEp2bDFTX3Y4d3BzOFpzS1gxekgyQUpsV2xGWHZfY1RnbWstS0l1ckZ3bkRYZVRTNjh6cXM3bnMxSUFXdjdrVnBsMDlOc0Z3c0ZCOG9naHhUdUF6MHRoMzdjS3IyOUg2c2tBLUZOTTktMlBLZ2p6X3NfcWZmMk01YlNyN3Y0WGpsdklRZm1RaDBVelhkbHlxZTBCM21xWUdJdU5nbWNUVmJwaXF2SzRIOFppTDc2QQ?oc=5>
4. **美国新法案拟取消H-4工作许可并收紧H-1B规则** —— 有美国法案提出终止H-4工作许可并收紧H-1B签证规定，若推进将影响配偶工作权与整体留美就业环境。
   - 原文：US Bill Seeks to End H-4 Work Permits, Tighten H-1B Visa Regulations（INDIA New England News · 12-31 16:28）<https://news.google.com/rss/articles/CBMinAFBVV95cUxPdC1KQ24xcVk0WGxmeHFqWmtvdlotekc4LWtCT0dOYjBQOTBIcmNoMXdxYWRzN1JIVHFScG1CcV9jc3J0Rjk4M3lJY0UwTGNiMUo3Nmd4R0NVcm9vR0NVX2JwLW5aMV9DUnNfYVJUOEc3R2lLRlpRanpyMU5SRXNLNjMwbG1kQXpzU2t3dWhVOVJlYkI5c0t3blZvcFk?oc=5>
5. **H-1B指南：FY 2028抽签前雇主与申请人须知** —— 面向FY 2028抽签的H-1B指南，梳理雇主与专业人士在抽签前需了解的关键事项，适合提前规划毕业后的工作签证路径。
   - 原文：H1B Visa Guide: What Employers And Professionals Need To Know Before The FY 2028 Lottery（Legal 500 · 12-30 16:51）<https://news.google.com/rss/articles/CBMi5gFBVV95cUxNRGZzZ2x0dXVJVkFRMGJCdm5oWVA0UlNHTU44RlhMRE1XMTluRXdyWGdad2hPVW9mdUpFUmpNVFA0OVdGbnBwTEhTcDNNWThYTGlpc245azlUSDVVeTRqM3d6Rm9mMmFkcWRTaXB2c3FTaGVtanpwYmk5eWFiV1p5RVU3UzhTdk5kLVozaFdmTWV2dDBRMmUxRzBaU0swN0cwU0NCTFN4S1dtWGc2TWduZGhlTkhUZHpJanNMUkw2OUNlRkp2a0xNdjlkLUFUR2FYazlXRHVCRHNBcklHNG50TWQybFZpUQ?oc=5>
6. **曼彻斯特大学2027 Global Futures奖学金：超600万英镑** —— 曼彻斯特大学面向国际本科生与硕士生提供总额超过600万英镑的Global Futures奖学金，是英国硕士申请中值得关注的资助机会。
   - 原文：University of Manchester Global Futures Scholarships 2027: Over £6 Million for International Undergraduate and Master’s Students（Global South Opportunities · 01-01 00:26）<https://news.google.com/rss/articles/CBMicEFVX3lxTFBtaUZwbnRYZmh1X3pwcy04V0wtc3hXc3FrbWpXTTNGZkZVUkkxRVJuOTJpTHl0X1I1Y0JJc1c5ZUk4dW5oTUs1QXEtZDVueTRSNmU4TWl0d2dERkFSNVNXRkdKM3RZX2s3WEdOZG5ZS3U?oc=5>
7. **英国毕业生签证：2年PSW申请的最后一天** —— 报道提示2年期PSW申请的最后期限，与1月1日起缩短至18个月的新规衔接，尚未递交的申请人需立即确认资格与截止时间。
   - 原文：UK Graduate Visa: Last Day for 2-Year PSW Applications | Jeevan Utsah News（jeevanutsahnews.in · 12-31 13:08）<https://news.google.com/rss/articles/CBMilgFBVV95cUxQTDJma0ttZ3hDVjJwT01zU0d1dzZSNm9RX2dqV1ZZbGhMZm5HWXBGZHdDbHpNUXlqR1R3VzJZbGpKZ0M5dzk4SE15ZERnalY4LXdHdzNFVVlqUy13RUlEeEdWRHh0UHBGaHhtc05nWTR6SzFhNzJLYnYzZC1DU0lYQzdWTDZ5c29SYUhuV0YwOU5pOEJMbFE?oc=5>
8. **2027年留学签证更新：英加澳新四国要点** —— 汇总印度学生2027年赴英国、加拿大、澳大利亚、新西兰的签证规则更新，可作为多国联申时的政策对照参考。
   - 原文：Indian students planning to study abroad in 2027: Important visa updates for the UK, Canada, Australia and New Zealand（India Today · 12-31 13:51）<https://news.google.com/rss/articles/CBMi_AFBVV95cUxQem1OWWNBTTJJcVhVQzRyaG1TOEcwcFVRTUE5LUV1cHhuRGhRRl90TzJsU2NWQnMwVXZoamNmZFB5dnItVHpuUjJlTlBHOWR1MTN6VmVrSVpVSU0taFVqRVBOcmlEdkFyalQyZUFCcHNCWGxHZVdBTUZIN21ydjFIQVdVQ2tKcTl1cHVjRUM3anI0S3pqczNseDFRWEc5d3hpcFFuZGtSMWZHR1RFdFRfUDVMRFR6Sk4ybHcwQ3NwSzR4N1dpZDdkNmJCZTlEZUdhMUo3YTF3eWM5Wll4M21GcGVGMF9QMFFKR1NtWkRLV1hWN3dRazZpZE5mRWQ?oc=5>
9. **QuantNet 2027全美金工排名出炉及近期留学资讯** —— QuantNet 2027全美金融工程排名发布，并附近期留学资讯，对量化/金融工程方向选校有参考价值。
   - 原文：QuantNet2027全美金工排名出炉——近期留学资讯（神州学人 · 12-31 21:50）<https://news.google.com/rss/articles/CBMid0FVX3lxTE5udDFKSGhRZDdrMzgtNFlmbWQyNHFVNkljcExJemJtR1N3bzJiRlpNTWpDVVRzYlhaWnhKd1N0NWMzRlQ3WkFrSkJfUFZMNGo0VTVLTTJ0VDN3bXNBMUxtbXRQZ0VYV3RwWmYxbE5wcFgxS2NId1U0?oc=5>
10. **美国：塑造2026年国际教育格局的事件回顾** —— The PIE News回顾2026年影响美国国际教育的关键事件，便于把握签证与招生政策年度走向。
   - 原文：US: The stories that shaped international education in 2026（The PIE News · 12-31 03:27）<https://news.google.com/rss/articles/CBMiigFBVV95cUxOSDlDM0lpazFNNGJJWFJILWlwNEcxVmg1RUxoc3g3N2YtODRCVEJhd21JZ2plX2Q2eG9USUN0WmhJNk5fV1VKa3BOQTF3M3JPUlpLS0JEbFA0aFgyVGpkUTl3Z0RLdFU2TTR5My1vVjdSUGNMQVJOMk9ncGZfakk3TVNPSGE0X2NEaFE?oc=5>

## 📡 电子信息 & 人工智能专业

_今日动态集中在AI与半导体人才培养：美国高校推出AI+X本科项目、台积电与高校扩大半导体人才培训，韩国三星SSAFY项目累计就业安置超1万人，印度IIT Kharagpur首阶段录用1560人。_

1. **FAU推出AI+X本科专业** —— 佛罗里达大西洋大学（FAU）新设AI+X本科专业，把人工智能能力嵌入高需求学科，反映美国高校将AI作为跨学科基础能力的趋势，对选校选专业有参考价值。
   - 原文：FAU launches AI+X undergraduate degrees, bringing artificial intelligence expertise to high-demand disciplines（Refresh Miami · 12-31 22:00）<https://news.google.com/rss/articles/CBMi1gFBVV95cUxNWHowcHEyMTNMb0VnX3FnNUg1NjFnaFR4NUNlV3JoaVNOaExFT1R6QkdrTW12eGhmWDVyQXR1V210WDAyeFBUZTZEWUhJcHUyQ08wek5sZ0pKRUhIUmF6ZEpEQlY3MnhyVVdvRnRkN3Q5MjhiMmpFc3VsQW43d1VVdmdrNlNHYUtnalBjRjk2TnFhcWNuRjVwYVJySVc0RHVGTjdTd2NnN0Z3UXdnckczS2xvSlAtN0VyZW5RTDlEczlISHBTRHZLY3NPWUQxcWhmMFpmOTZR?oc=5>
2. **GCU与台积电扩大半导体人才培训** —— 大峡谷大学（GCU）与台积电（TSMC）扩大半导体人才培训合作，显示芯片制造企业对技能型人才的持续需求，可作为半导体方向就业市场的观察点。
   - 原文：GCU, TSMC expand semiconductor workforce training（The Glendale Star · 12-31 15:00）<https://news.google.com/rss/articles/CBMizAFBVV95cUxPUE9Cdk1lbWM4TG5YUWZmUXRJSFFMVzJGbDFnU3VJTGdzb19lTUVpNUE5SFZLTDFDbU1lOUVMcFpvQUFmUjZqQ21JSnRXdXZ0NkpocTFpSWo2S2ZTdTRyM1UzZXhMMTJIZFdYS3NhcTQ0QWNUY2VRR19ZZFJBU1NzOVdwSGt1c3o3TjVGLW1YOXIxYUJhQlZ0NUo1aDAxUGgtQlB3aENBdjkxRmVsYUZ3ZmtCTWZTemYwUFFhSkhpbG1rbmdlUkJuZmY0Zlk?oc=5>
3. **三星SSAFY累计安置就业超1万人** —— 三星SSAFY项目累计就业安置突破1万人，安置率达85%，是韩国大型企业主导的软件/AI人才培养与就业通道的量化样本。
   - 原文：Samsung's SSAFY Tops 10,000 Job Placements With 85% Rate（Seoul Economic Daily · 12-30 12:02）<https://news.google.com/rss/articles/CBMinwFBVV95cUxObHF4NE91eU9EX3JldE5ZWHJFNEZrMWMzN2VrSmN3X05ZQUhWelZTcWJudm9aT2dBQ1BjSDU3c2hoVE9feWc4NDBYV3M1dGFqaGhtUmtKOU9ja25xUTloUFNzTWFoY0NiSHMzS2RHUVdVOXo4bGcwRGZGakx5bjYwM2N0WVRMeWVjQmdCUzJsaWpYMVB2Y0tCazFUVTdmMzg?oc=5>
4. **IIT Kharagpur首阶段录用1560人，最高offer达9亿卢比** —— 印度理工学院卡拉格普尔分校第一阶段录用1560人，最高offer达9亿卢比，反映印度顶尖工科院校在AI与科技岗位上的就业热度。
   - 原文：IIT Kharagpur sees 1,560 placements in phase 1, top offer at Rs 9 crore（FlipItMoney · 12-31 14:48）<https://news.google.com/rss/articles/CBMinAFBVV95cUxNWkpMUnZ2cFhXQ1BOaEtzS3VSWmduVTVsdUdlbG1NV3FBMTJUbEVTLUlneE14a1laT2xJcm9pX0F4ckFLQzVWY0FTNEh2SHlQNGZCTHRqanZNX3FfV3RqU3lpc25vc2VKMy13WE5CNld1a2RDc2Vfd3lrNHZtWmN3cE1HTElOaFA5N1RZY2ZhdExjbkRKcWtkb04yTDY?oc=5>
5. **国民大学与QNX举办自动驾驶软件竞赛** —— 韩国国民大学与QNX联合举办自动驾驶软件竞赛，体现高校与汽车软件企业围绕自动驾驶人才培养的合作模式。
   - 原文：Kookmin University holds autonomous driving software competition with QNX（The Korea Times · 12-31 11:09）<https://news.google.com/rss/articles/CBMi0gFBVV95cUxOeWllTjc5blhfWVJUMXphYlZxdGJoTDRwc0pPZjZEcmVPb2VkanFkM2tRUmcxZmVXWjdQdG5ZQlJIYXk5azdscmNVWDd2NExQTWRnbk5Eb2Y3RzJEUFlvYlFJc3BBLTE5bXlGQlQxd1lFT1VoNFFyUXFmeW5vR0t2dVRQMHJSeHJEazJmeHBZbnFpV19hcFpubkVvV0JYUnFaN25wWGFpUFY3dDZWRDRmdHBSWl8yZnhSUWpBVkdtdlNIRmp1dDQ1TVdMRW96ZmlDTUHSAdIBQVVfeXFMTnlpZU43OW5YX1lSVDF6YWJWcXRiaEw0cHNKT2Y2RHJlT29lZGpxZDNrUVJnMWZlV1o3UHRuWUJSSGF5OWs3bHJjVVg3djRMUE1kZ25ORG9mN0cyRFBZb2JRSXNwQS0xOW15RkJUMXdZRU9VaDRRclFxZnlub0dLdnVUUDByUnhyRGsyZnhwWW5xaVdfYXBabm5Fb1dCWFJxWjducFhhaVBWN3Q2VkQ0ZnRwUlpfMmZ4UlFqQVZHbXZTSEZqdXQ0NU1XTEVvemZpQ01B?oc=5>
6. **埃因霍温理工大学2027–2028硕士奖学金开放** —— 荷兰埃因霍温理工大学（TU/e）公布2027–2028学年面向国际硕士生的奖学金机会，对考虑欧洲工科硕士的申请者具有直接参考价值。
   - 原文：Eindhoven University of Technology (TU/e) Scholarship 2027–2028 in the Netherlands: Funding Opportunities for International Master's Students（Global South Opportunities · 12-30 23:04）<https://news.google.com/rss/articles/CBMic0FVX3lxTE9HYUQ1dFAyalo2NWpQbjk4OXFVVFVPSkhrMm5mWVJCendJX0NUcm5zYkFCcXRybWZCLXMtWndxQnY1REJxNDcwVV9WZm1qLXZXcGNMa3hreDNseE10aUdhWE1oZEQtVUhRdGJHenhUN2RwM00?oc=5>
7. **范德堡大学AI在读生谈“值得冒的风险”** —— 范德堡大学AI专业学生撰文讨论学习AI的风险与回报，可作为美国AI硕士/本科项目就读体验与就业预期的第一手参考。
   - 原文：I'm studying AI at Vanderbilt. Here's why it's worth the risk | Opinion（The Tennessean · 12-30 19:07）<https://news.google.com/rss/articles/CBMixAFBVV95cUxQbGFQVXNIQWRtV1ByUkdtclhWQzFEMXhoSHRQRWU5OUZlWDhQVkJwTk1OWDN5bXJRM1N5NHlRUzFhME5IOXdPU1lPNjd3NGtvWTVCMUlqbDd6WXZKWnhvRDFMQUpsNlpKSVlwR3pHOURCaGl4NERobjdQemtqOHY0MW9KWEp6M1RMLU14aFJhNzJjeXBobXEwZjZHb3ZBQjBmWXU4MjlEZnIzSnQyQXhMczVQRmUydkVzc3ZCQk9weGhtTG1a?oc=5>
8. **1299万毕业生遇上AI，如何找到第一份工作** —— 报道聚焦1299万大学毕业生在AI冲击下的首份就业问题，涉及AI对初级岗位的影响，对判断就业市场与专业选择有参考意义。
   - 原文：1299万大学毕业生遇上AI，如何找到第一份工作？（凤凰网 · 12-31 19:15）<https://news.google.com/rss/articles/CBMiTEFVX3lxTFBXUDlHTXJSa3FOUXB0V3ZRUFlvQjZBbjJhc3VuaHFBOHVYWGl6bW5hV0VkU194aEZOTGhHbm9OVVZ4UkpEblJicURlcHE?oc=5>

## 📄 学术论文

_今日论文动态集中在机器人视觉语言模型、长上下文与推理效率、以及 AI 辅助科研的可信度：开源小模型在机器人记忆推理上仍远落后于前沿闭源模型，同时多项工作从 KV 缓存压缩、循环层复用和位置编码入手降低长上下文成本。_

1. **WoRV-0：9B 开源模型学会机器人记忆与推理** —— 论文指出前沿视觉语言模型可通过原生文本接口控制机器人，在 RoboMME 上 GPT-6 Astra 零样本成功率达 92.1%，而所评测的三个开源机器人控制 VLM 仅 2.6%–18.5%。作者提出在仿真中训练的 9B 紧凑模型 WoRV-0，能记住已不可见的证据、从结果推断规则并行动，对关注具身智能与开源模型差距的读者有参考价值。
   - 原文：WoRV-0: Native Robot Control with Memory and Reasoning from Simulated Demonstrations（HF 每日热门论文 · 12-29 03:00）<https://arxiv.org/abs/2612.47164>
2. **三比特足够：免训练的 KV 缓存变换编码** —— 针对长上下文推理中 KV 缓存占用大量内存的问题，作者提出免训练的变换编码器 FaP，按层学习多组主成分基，并根据 token 类型（注意力汇聚点、分隔符、普通内容）选择最合适的基进行编码。这类方法直接关系到长上下文部署的显存与成本，值得关注。
   - 原文：Three Bits Are Enough: Training-Free Transform Coding of the Key-Value Cache（arXiv stat.ML · 12-31 02:08）<http://arxiv.org/abs/2612.49014v1>
3. **长上下文里学会“何时遗忘”** —— 论文分析 ALiBi、FoX 等衰减式位置编码带来的近因偏置：它有利于长度外推，却让模型遗忘远处信息、损害长上下文召回；完全去掉位置编码（NoPE）又缺少顺序信息。作者探索让模型学习何时遗忘，属于长上下文建模的基础性问题。
   - 原文：Learning When to Forget at Long Contexts（arXiv cs.LG · 12-31 02:49）<http://arxiv.org/abs/2612.49109v1>
4. **语言模型为伪造的研究结果“背书”** —— 作者用 240 张伪造结果表和 120 张真实结果表测试 14 个当前模型：在数字相互矛盾的项目上模型能解决 70.8%，但在其他类型缺陷上仅解决 5.4%。这说明用 LLM 核查论文结果表的可靠性有限，对关注 AI 科研诚信的读者很重要。
   - 原文：Cooked Data, Clean Report: Language Models Vouch for Fabricated Research Results（arXiv cs.CL · 12-31 02:43）<http://arxiv.org/abs/2612.49090v1>
5. **R-DiT：把递归深度作为扩散模型的新扩展轴** —— 扩散模型通常靠增加采样步数或增大去噪器容量来扩展，前者收益递减、后者带来参数与显存压力。R-DiT 引入递归深度作为额外的算力扩展维度，重复使用模块，属于生成模型效率方向的新思路。
   - 原文：R-DiT: Recursive Diffusion Transformers（HF 每日热门论文 · 12-30 03:00）<https://arxiv.org/abs/2612.48479>
6. **SkyCUA：实时计算机操作智能体的双速框架** —— 现有计算机操作智能体每次点击前都生成推理链，拖慢执行。SkyCUA 在共享冻结骨干上同时学习直接动作预测与显式推理：快速策略一次前向即可预测点击，并从慢速教师蒸馏动作前的隐藏状态，兼顾速度与推理能力。
   - 原文：SkyCUA: Towards Real-Time Computer-Use Agents（HF 每日热门论文 · 12-30 03:00）<https://arxiv.org/abs/2612.48821>
7. **TRELLIS.3：面向智能体时代的统一 3D 生成模型** —— 3D 创作正从单次生成转向“生成—检查—修改”的闭环工作流，而现有系统多为各阶段单独训练专用模型。TRELLIS.3 提出统一的 3D 生成基础模型，将模型训练与工作流设计解耦，对关注 3D 生成与智能体结合方向的读者有参考价值。
   - 原文：A Unified 3D Generation Model for the Agent Era（arXiv cs.CV · 12-31 02:43）<http://arxiv.org/abs/2612.49085v1>
8. **QMimic：单 GPU 数分钟训练人形机器人动作跟踪** —— 作者展示无模型、离策略强化学习无需世界模型或可微仿真器梯度，即可训练跟踪超过 10 万个人形动作的单一策略，并在单张 GPU 上数分钟内完成训练。该工作扩展了 HE-FastSAC 并简化设计，属于人形机器人控制的高效路线。
   - 原文：QMimic: Simple and Fast Humanoid Motion Tracking with Model-Free Off-Policy Reinforcement Learning（arXiv cs.RO · 12-31 02:50）<http://arxiv.org/abs/2612.49114v1>

## ⭐ GitHub 热门项目

_今日 GitHub 热门项目集中在 AI Agent 与多模态方向：字节开源的长期任务 SuperAgent 框架 deer-flow 热度最高，MiniCPM-o 展示边思考边看听说的多模态能力，另有面向 Web 应用的 AI 渗透测试工具和任务编排引擎值得关注。_

1. **字节开源长期任务 SuperAgent 框架 deer-flow** —— 这是一个开源的长周期 SuperAgent 框架，借助沙箱、记忆、工具、子代理和消息网关，可完成研究、编码与创作等耗时数分钟到数小时的任务。项目用 Python 编写，已获 88,177 星，今日新增 403 星，是当前榜单热度最高的项目。
   - 原文：bytedance/deer-flow（GitHub Trending）<https://github.com/bytedance/deer-flow>
2. **MiniCPM-o：边思考边看、听、说的多模态模型** —— OpenBMB 的 MiniCPM-o 主打在思考与行动的同时进行视觉、语音输入与语音输出。项目用 Python 编写，已获 27,973 星，今日新增 208 星，属于端侧多模态方向的热门开源模型。
   - 原文：OpenBMB/MiniCPM-o（GitHub Trending）<https://github.com/OpenBMB/MiniCPM-o>
3. **Shannon：面向 Web 应用与 API 的 AI 渗透测试工具** —— Shannon 会分析源代码、识别攻击向量，并实际执行漏洞利用，以便在上线前证明漏洞存在。项目用 TypeScript 编写，已获 55,904 星，今日新增 178 星，契合 AI 安全与自动化测试的关注点。
   - 原文：KeygraphHQ/shannon（GitHub Trending）<https://github.com/KeygraphHQ/shannon>
4. **Hatchet：后台任务与 AI Agent 的编排引擎** —— Hatchet 是面向后台任务、AI Agent 和持久化工作流的编排引擎。项目用 Go 编写，已获 8,693 星，今日新增 22 星，适合关注 Agent 工程化落地的读者。
   - 原文：hatchet-dev/hatchet（GitHub Trending）<https://github.com/hatchet-dev/hatchet>

## 🏀 NBA · 火箭 & 独行侠

_火箭主场105-106惜败勇士，Jabari Smith Jr. 空砍28分，球队对判罚不满；独行侠方面，Cooper Flagg右臂肌肉拉伤/深部挫伤，预计缺席2027年初的比赛，两队将于01-02 09:30在火箭主场交手。_

- 📊 火箭：战绩 22-11；下一场 01-02 09:30 独行侠 @ 火箭
- 📊 独行侠：战绩 20-11；下一场 01-02 09:30 独行侠 @ 火箭
- 📊 已结束：火箭 105 : 106 勇士（火箭负 ❌）· 得分最高 Jabari Smith Jr. 28
- 📊 其他比分：鹈鹕 97 : 115 活塞；奇才 100 : 113 猛龙；凯尔特人 115 : 100 公牛；76人 117 : 123 太阳；尼克斯 115 : 111 爵士

1. **弗拉格预计缺席2027年初比赛** —— 据Marc Stein报道，独行侠新星Cooper Flagg右臂肌肉拉伤/深部挫伤，预计将缺席2027年初的比赛，这对正处西部前列的独行侠是重要减员。
   - 原文：Cooper Flagg expected to miss the start of 2027, per Marc Stein（Mavs Moneyball · 01-01 00:56）<https://news.google.com/rss/articles/CBMivwFBVV95cUxOeWptN2o1TWg3UzRpQmxuTzBmb2M4Q2hkaVBPTzJLVm1ta3RkWEFOMEl5VHNQdnRkMVp0REljSnpZcVNlczZ4WU4tSWNUbENGelZmSy1kNE5ORDBwSTF3ckxieVpKMXF5TS0xMUU1VGJ0NjFBbmpoM2FIQXdQQWh4TzlfbUVTV05OYW9BM1E1a2dKWnB1WWdCZ2JpMzNmR0Y4eDNWOE5OZFVFYzBjVkd0blN2cUxyeS0yaWJ4ZkRSdw?oc=5>
2. **弗拉格肌肉拉伤伤情更新** —— 独行侠球星Cooper Flagg因肌肉拉伤将缺阵一段时间，伤情来自对热火一战扑抢地板球时的意外，具体复出时间尚未明确。
   - 原文：Cooper Flagg injury update: Mavericks star to miss time with muscle strain（The Big Lead · 01-01 01:31）<https://news.google.com/rss/articles/CBMimAFBVV95cUxQakRzNTZGb3hDVFdoR0FPMmk3ZFNwdzR4NzJMcjhZLXBTWVExN2ppNUZJVmVUSjR5NktLSWlMQ2tRaUxOWURHS2RLU1JfOHpZR3ZYLU5DZ01vY2hQMjJmLWVYaDVZMzZ1T1NncERuQWx0UFhrbXgtcHZZdDdOUldOdFlqRzJNZ2FvYlR4alllYlVhVFJibTdTaw?oc=5>
3. **火箭不满勇士一战判罚** —— 火箭在105-106惜败勇士后对裁判判罚表达不满，称“裁判自我膨胀”，这场一分之差的失利也引发外界对西部格局的讨论。
   - 原文：Houston Rockets not happy with calls in loss to Golden State Warriors: 'Refs had an ego trip.'（Yahoo Sports · 12-31 15:41）<https://news.google.com/rss/articles/CBMijAFBVV95cUxPUXEyUzZuMS1STjZDMWtQSEVIN3dfa1hsZFhvX0pSUlN4ZkZ4NTNMUXZYMjVmM3ROR2dkREZzUDVyVDhlWTlXcEM1TUhSNEJoRFFuOEN1QnNPc3pCaE5FZktRYzhoWFR1M0MzNDlpVGNSTzI1Q3ZLSDBCdEs1T2xwLXpMMDJ5bGMxSy1qQQ?oc=5>
4. **火箭负勇士球员评分** —— Sports Illustrated对火箭不敌勇士一战给出球员评分，Jabari Smith Jr. 拿下全场最高28分但未能带队取胜。
   - 原文：Houston Rockets Player Grades After Frustrating Loss to Warriors（Sports Illustrated · 12-31 21:36）<https://news.google.com/rss/articles/CBMiswFBVV95cUxNSGhDaDJGYVYyXzctWFdiRDlwdDU2bk5CTDhrOTl0LUNINng5dXFpMGxOQkVnVkFpT2lDZW1VMFNGbGY3aTZRcWNFRmpJbVdHRzF3RGdNRnFVUFItTkJ5eG55ekI5d0V0THRqOGhMVmQxbjIza1V4WjRMb2dUTXZTS25tdFI4Rl9XYnJ6d1hKc2ppSWozNUxKVU5jUDJBQ1dlMy1VMV9BZkVrRG1sbEJyUnd3OA?oc=5>
5. **克莱盛赞弗拉格三双表现** —— 独行侠击败热火一战中Cooper Flagg砍下三双，Klay Thompson赛后对其表现给予高度评价，显示这位新星已成为球队核心。
   - 原文：Klay Thompson Praises Cooper Flagg After Triple-Double in Mavericks' Win Over Heat（Sports Illustrated · 01-01 02:28）<https://news.google.com/rss/articles/CBMiwgFBVV95cUxQUENfRUVPaldibUtoT01rZjQ0bDU1WWxLQXBRbTh3ak5ZWC1zQXliUGlrQ2pZZUlNSldmbG52MHRRdnhieTVvOEluQkRMWlh4akZja04wRmlzWFBpMmJZNWZSRC1YU2pYVHJ3bnZRSHBXVmVTQktPWnlGc2s0TDlCYnZDSFFzVXNkVEpwejdlR3BmZnF0X0w2LUlGd2JTbFQ0bHFISXRVempYRXlQSkw2TXp5MHhSTENLYlJIYTFiWWRadw?oc=5>
6. **杜蒙特家族或再购独行侠20%股份** —— 据Sports Business Journal报道，Dumont家族可能从Mark Cuban手中再购入独行侠20%的股份，球队股权结构或将进一步变化。
   - 原文：Dumont family may buy another 20% of Mavericks from Cuban（Sports Business Journal · 01-01 00:25）<https://news.google.com/rss/articles/CBMitgFBVV95cUxPb04zWTJTMXBTeXgyTWMyNE1nUXJqSjFZRlc0eU5BakVhOWZ5MkRzcXRoM2wxQTBOMXFOMGhiSUlveVlfME80bGV5b2dmZTVHRmU4OVVQdU5aTWZsTWxaWTk2dWJIcG1nQTYxYU1KNVp4Qy1sQmNjQ0NaME1nZTM4NUQyYWFHUUs0VWVfQUkwOGtDWkxIZ19ycS1wTXo5QlFsTzNCUEl4cTd4TEpxTVRPVncyU2R5QQ?oc=5>
7. **火箭交易探花换即战力？** —— 中文媒体讨论火箭是否应送走探花签球员以换取即战力冲击冠军，反映球队在22-11战绩下的阵容取舍争议。
   - 原文：火箭两难：送走探花，换即战力冲冠？（新浪网 · 12-31 23:10）<https://news.google.com/rss/articles/CBMicEFVX3lxTE5uQlJESW1VR0pEeGpOWTVtUDI5ZTJpMjNOaGp4ckFpcjhwR0lZLXQtZ1lySDFNcllKSllfRTJ1SnFTQTJfVEoycFlpY2stU1c4Wl9GRjR3U1A1aDlCUGx1RUJ4N2p1N1pfSlZ6d2FLLVE?oc=5>
8. **丹尼·格林：杜兰特若在火箭夺冠将超越勇士成就** —— 丹尼·格林表示，若杜兰特能带领火箭夺冠，那将超越他在勇士时期的所有成就，话题围绕火箭争冠前景展开。
   - 原文：丹尼·格林：若杜兰特能在火箭夺冠 那将超越他在勇士的所有成就（Sina Sports · 01-01 01:37）<https://news.google.com/rss/articles/CBMihAFBVV95cUxQekRuX2UxUlFpcWE0azdLX3YxZVRaMjdVenRrNmxVaVVzdnZ1a2FDejhOY1pEYmhOUGk5MHdESWlZZ2ItdU9pYkF0WmhNVkFpdkRwY1pwdm9aeG0wNGZBTjFpQlpTVXIzRWwtVHd0QzFXd2d1bWdpbXlIOVo5RDdJR2RJajI?oc=5>

## 🌍 国际新闻

_特朗普签署法案限制中国汽车技术进入美国市场，伊朗警告“准备开战”并称美方考虑恢复大规模打击，油价一度跳涨逾6%；俄乌在两天新年停火期间交换700名战俘，克什米尔雪崩与土耳其客车事故造成大量伤亡。_

1. **特朗普签署法案，以国家安全为由限制中国汽车技术** —— 新法扩大对外国参与美国汽车业的限制，北京方面提出批评；这是华盛顿数十年来规模最大的汽车业行动之一，涉及国家安全与就业考量。
   - 原文：Trump signs law targeting Chinese vehicle technology over US security fears（Al Jazeera · 01-01 02:20）<https://www.aljazeera.com/economy/2026/12/31/trump-signs-law-targeting-chinese-vehicle-technology-over-us-security-fears?traffic_source=rss>
2. **伊朗称“准备开战”，特朗普据报考虑恢复大规模打击** —— 伊朗外长阿拉格奇表示已“准备开战”，此前有报道称特朗普在周三会议上讨论恢复重大军事行动；油价应声跳涨逾6%。
   - 原文：Iran warns it is 'locked and loaded', as Trump reportedly weighs major US strikes（BBC World · 12-31 20:33）<https://www.bbc.co.uk/news/articles/c6zjjnpp0nmko?at_medium=RSS&at_campaign=rss>
3. **俄乌互指违反停火，两天内交换700名战俘** —— 在莫斯科时间午夜开始的两天新年停火期间，双方完成2026年最后一次大规模换俘，共释放700名军人；俄方称前线战斗减少，但结束战争的谈判仍停滞。
   - 原文：Russia, Ukraine accuse each other of truce breaches, swap 700 prisoners（Al Jazeera · 01-01 00:05）<https://www.aljazeera.com/news/2026/12/31/russia-ukraine-accuse-each-other-of-truce-breaches-swap-700-prisoners?traffic_source=rss>
4. **克什米尔偏远村庄遭雪崩掩埋，至少34人死亡** —— 印度控制的克什米尔一处偏远喜马拉雅村落被大规模雪崩掩埋，至少34人遇难、数十人可能被困，搜救仍在进行；印度部长称死亡人数至少65人。
   - 原文：Deadly Avalanche Smothers Village in Kashmir, With Scores Feared Dead（New York Times · 01-01 02:01）<https://www.nytimes.com/2026/12/31/world/asia/india-avalanche-kashmir.html>
5. **土耳其旅游大巴坠坡，至少23人死亡** —— 一辆前往格鲁吉亚过新年的客车在结冰路面上冲破护栏，滚落约50米雪坡，造成至少23人死亡、25人受伤。
   - 原文：Tour Bus Crash in Turkey Kills at Least 23（New York Times · 12-31 21:00）<https://www.nytimes.com/2026/12/31/world/europe/turkey-bus-crash.html>
6. **半岛电视台摄影师在苏丹酒店遭无人机袭击身亡** —— 摄影师Eltayib Hassan在苏丹格达雷夫市酒店遭无人机袭击身亡，另有平民死亡；苏丹与埃塞俄比亚之间的冲突有扩大为两国战争的风险。
   - 原文：Al Jazeera Journalist Killed in Strikes on Sudan Hotel（New York Times · 01-01 02:17）<https://www.nytimes.com/2026/12/31/world/africa/aljazeera-cameraman-killed-sudan-ethiopa.html>
7. **2027年全球经济展望：油价冲击与AI热潮之后** —— 2026年由历史性石油冲击和AI热潮塑造，而生活成本上升与债务累积给2027年增长前景蒙上阴影。
   - 原文：What’s next for the global economy in 2027?（Al Jazeera · 01-01 01:00）<https://www.aljazeera.com/video/counting-the-cost/2026/12/31/whats-next-for-the-global-economy-in-2027?traffic_source=rss>
8. **美国航空公司请求特朗普不要对巴西飞机加征关税** —— 多家航司与行业团体表示，拟对巴西飞机征收的10%关税可能扰乱运营并推高票价。
   - 原文：U.S. Airlines Ask Trump Not to Impose Tariffs on Brazilian Jets（New York Times · 12-31 20:00）<https://www.nytimes.com/2026/12/31/us/tariffs-airplanes-brazil-trump.html>
