# Berkeley Humanoid Lite 能运行哪些模型？

[![ZH](https://img.shields.io/badge/ZH-%E4%B8%AD%E6%96%87-dc2626?style=for-the-badge&labelColor=991b1b)](berkeley-humanoid-lite.md)
[![EN](https://img.shields.io/badge/EN-English-2563eb?style=for-the-badge&labelColor=1d4ed8)](../../robots/berkeley-humanoid-lite.md)
[![主页](https://img.shields.io/badge/%E4%B8%BB%E9%A1%B5-README-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

**本表中有现成权重的：**Berkeley Humanoid Lite RL policies。

“有现成权重”指已公开用这款机器人（或同系列）的真实或仿真数据训练的权重，官方文档或脚本也点名了这份权重并写明怎么运行；不保证在你的任务上有效。

以下依据官方代码和文档，我们没有实测。“未找到资料”只表示在所列来源里没看到，不等于不能用。本表没有列出所有模型。

## 模型

| 名称 | 支持程度 | 说明 | 依据 |
| --- | --- | --- | --- |
| Berkeley Humanoid Lite RL policies | 🟢 有现成权重 | 仓库带有训练好的策略和对应的配置，文档给出在 MuJoCo 里运行的命令，运行时选用一个自带的配置，例如 policy_humanoid.yaml。文档里的训练在 Isaac Lab 仿真中进行，也有实机步骤。按手柄的速度指令行走，不会按语言指令做任务。 | [原文](https://github.com/HybridRobotics/Berkeley-Humanoid-Lite/tree/984741a3623c93b0583ccfdc479f1f8b1c4d900e/configs) |
| ACT (LeRobot) | ⚪ 未找到资料 | 官方文档的 LeRobot 页面只写了“即将推出”。 | [原文](https://berkeley-humanoid-lite.gitbook.io/docs/lerobot-integration) |
| GR00T N1.7 | ⚪ 未找到资料 | 官方仓库里没有找到 Berkeley Humanoid Lite。 | [原文](https://github.com/NVIDIA/Isaac-GR00T/blob/83485ee431d67abd90f3d7032e917df368bef05f/README.md) |
| openpi | ⚪ 未找到资料 | 官方仓库里没有找到 Berkeley Humanoid Lite。 | [原文](https://github.com/Physical-Intelligence/openpi/blob/215abfb217dbac7d5f1273282331b9b1866c0479/README.md) |
| StarVLA | ⚪ 未找到资料 | 官方仓库里没有找到 Berkeley Humanoid Lite。 | [原文](https://github.com/starVLA/starVLA/blob/14a6ef9b3042b50285867fab07300a51643b9ece/README.md) |
| OpenVLA | ⚪ 未找到资料 | 官方仓库里没有找到 Berkeley Humanoid Lite。 | [原文](https://github.com/openvla/openvla/blob/c8f03f48af692657d3060c19588038c7220e9af9/README.md) |

## 仿真平台

| 名称 | 支持程度 | 说明 | 依据 |
| --- | --- | --- | --- |
| Isaac Lab | 🟣 仿真 | 官方项目提供 Isaac Lab 训练环境，要另外安装，不是 Isaac Lab 自带的。 | [原文](https://berkeley-humanoid-lite.gitbook.io/docs/getting-started-with-software/training-environment) |
| MuJoCo | 🟣 仿真 | 官方脚本在这里运行训练好的策略。MuJoCo Menagerie 里的 Berkeley Humanoid 是另一款机器人。 | [原文](https://berkeley-humanoid-lite.gitbook.io/docs/getting-started-with-software/sim2sim-validation) |

机器人可能伤人或损坏物品。实机运行前先仿真，准备好急停，并遵守厂商的安全要求。见[免责声明](../DISCLAIMER.md)。

核实日期：2027-01-01
