# LeKiwi 能运行哪些模型？

[![ZH](https://img.shields.io/badge/ZH-%E4%B8%AD%E6%96%87-dc2626?style=for-the-badge&labelColor=991b1b)](lekiwi.md)
[![EN](https://img.shields.io/badge/EN-English-2563eb?style=for-the-badge&labelColor=1d4ed8)](../../robots/lekiwi.md)
[![主页](https://img.shields.io/badge/%E4%B8%BB%E9%A1%B5-README-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

**官方资料里没有找到可用的公开权重。可以用自己的数据训练；社区可能有人公开权重，我们没有核实。**

“有现成权重”指已公开用这款机器人（或同系列）的真实或仿真数据训练的权重，官方文档或脚本也点名了这份权重并写明怎么运行；不保证在你的任务上有效。

以下依据官方代码和文档，我们没有实测。“未找到资料”只表示在所列来源里没看到，不等于不能用。本表没有列出所有模型。

## 模型

| 名称 | 支持程度 | 说明 | 依据 |
| --- | --- | --- | --- |
| ACT | 🔵 要先训练或微调 | 文档包含录制数据和评估，示例脚本加载 ACT。文档没有给出现成权重，要用自己的数据训练。 | [原文](https://github.com/huggingface/lerobot/blob/bba596a450a12705ae1641bd7e42354af137d54f/docs/source/lekiwi.mdx) |
| SmolVLA | ⚪ 未找到资料 | LeRobot 的 SmolVLA 文档里没有提到 LeKiwi。 | [原文](https://github.com/huggingface/lerobot/blob/bba596a450a12705ae1641bd7e42354af137d54f/docs/source/smolvla.mdx) |
| GR00T N1.7 | ⚪ 未找到资料 | 官方仓库里没有找到 LeKiwi。 | [原文](https://github.com/NVIDIA/Isaac-GR00T/blob/83485ee431d67abd90f3d7032e917df368bef05f/README.md) |
| openpi | ⚪ 未找到资料 | 官方仓库里没有找到 LeKiwi。 | [原文](https://github.com/Physical-Intelligence/openpi/blob/215abfb217dbac7d5f1273282331b9b1866c0479/README.md) |
| StarVLA | ⚪ 未找到资料 | 官方仓库里没有找到 LeKiwi。 | [原文](https://github.com/starVLA/starVLA/blob/14a6ef9b3042b50285867fab07300a51643b9ece/README.md) |
| OpenVLA | ⚪ 未找到资料 | 官方仓库里没有找到 LeKiwi。 | [原文](https://github.com/openvla/openvla/blob/c8f03f48af692657d3060c19588038c7220e9af9/README.md) |

## 仿真平台

| 名称 | 支持程度 | 说明 | 依据 |
| --- | --- | --- | --- |
| LeIsaac | 🟣 仿真 | 有一个 LeKiwi 捡垃圾任务，基于 Isaac Lab，支持遥操作。LeRobot 文档里的 LeIsaac 教程已标为过时。 | [原文](https://github.com/LightwheelAI/leisaac/blob/24d3bcd3f1e4585740fc79921782c41617237812/docs/docs/resources/available_env.md) |

机器人可能伤人或损坏物品。实机运行前先仿真，准备好急停，并遵守厂商的安全要求。见[免责声明](../DISCLAIMER.md)。

核实日期：2027-01-01
