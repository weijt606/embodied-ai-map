# Unitree G1 能运行哪些模型？

[![ZH](https://img.shields.io/badge/ZH-%E4%B8%AD%E6%96%87-dc2626?style=for-the-badge&labelColor=991b1b)](unitree-g1.md)
[![EN](https://img.shields.io/badge/EN-English-2563eb?style=for-the-badge&labelColor=1d4ed8)](../../robots/unitree-g1.md)
[![主页](https://img.shields.io/badge/%E4%B8%BB%E9%A1%B5-README-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

**本表中有现成权重的：**SONIC (GEAR-SONIC)、SONIC walk (sonic_walk)、UnifoLM-VLA-0、UnifoLM-WMA-0。

“有现成权重”指已公开用这款机器人（或同系列）的真实或仿真数据训练的权重，官方文档或脚本也点名了这份权重并写明怎么运行；不保证在你的任务上有效。

以下依据官方代码和文档，我们没有实测。“未找到资料”只表示在所列来源里没看到，不等于不能用。本表没有列出所有模型。

## 模型

| 名称 | 支持程度 | 说明 | 依据 |
| --- | --- | --- | --- |
| SONIC (GEAR-SONIC) | 🟢 有现成权重 | NVIDIA 发布了 3 个 G1 权重。这是全身控制器，负责动作跟踪和遥操作，本身不会按语言指令做任务。 | [原文](https://github.com/NVlabs/GR00T-WholeBodyControl/blob/1e1ec4f5f27e6c3e03048f693bd7c60cce04afda/README.md) |
| SONIC walk (sonic_walk) | 🟢 有现成权重 | 由 π0.5 微调而来，只做行走，由个人账号发布。LeRobot 文档给出仿真和实机步骤，只支持 29 自由度版。模型页标 Apache 2.0，但底座模型标的是 Gemma。 | [原文](https://github.com/huggingface/lerobot/blob/bba596a450a12705ae1641bd7e42354af137d54f/docs/source/unitree_g1.mdx) |
| UnifoLM-VLA-0 | 🟢 有现成权重 | VLA-Base 权重用宇树 G1 数据训练，官方实机推理脚本直接加载它。换成自己的任务仍要微调。权重仅限非商用。 | [原文](https://github.com/unitreerobotics/unifolm-vla/blob/ff6c39aeb0454cfb95418c66aef40ca777f935c1/scripts/eval_scripts/run_real_eval_server.sh) |
| UnifoLM-WMA-0 | 🟢 有现成权重 | Dual 权重的训练数据含一个 G1 任务（装相机），文档给出该任务的实机命令。其他任务要自己训练。代码仅限非商用，权重许可自相矛盾。 | [原文](https://github.com/unitreerobotics/unifolm-world-model-action/blob/3e198de68de55f93f24b3ad623dd499390aaee45/README.md) |
| GR00T N1.7 + SONIC | 🔵 要先训练或微调 | NVIDIA 的 SONIC 流程覆盖采集、微调和部署，需要先微调。NVIDIA 另外公开了单一任务（抓放苹果）的 G1 权重，但我们没找到对应的实机运行步骤。 | [原文](https://github.com/NVIDIA/Isaac-GR00T/blob/83485ee431d67abd90f3d7032e917df368bef05f/README.md) |
| π0.5 (LeRobot) | 🔵 要先训练或微调 | LeRobot 的 G1 文档以 π0.5 为训练示例，要用自己的数据训练。 | [原文](https://github.com/huggingface/lerobot/blob/bba596a450a12705ae1641bd7e42354af137d54f/docs/source/unitree_g1.mdx) |
| StarVLA | 🔵 要先训练或微调 | 官方示例覆盖数据转换、训练和部署，并说明这是流程框架；遥操作和全身控制要用外部项目。 | [原文](https://github.com/starVLA/starVLA/blob/14a6ef9b3042b50285867fab07300a51643b9ece/examples/realRobots/UnitreeG1_WholeBody/README.md) |
| openpi | ⚪ 未找到资料 | 官方仓库的 README 和示例目录里没有 G1。 | [原文](https://github.com/Physical-Intelligence/openpi/blob/215abfb217dbac7d5f1273282331b9b1866c0479/README.md) |
| SmolVLA | ⚪ 未找到资料 | LeRobot 的 SmolVLA 文档里没有提到 G1。 | [原文](https://github.com/huggingface/lerobot/blob/bba596a450a12705ae1641bd7e42354af137d54f/docs/source/smolvla.mdx) |
| OpenVLA | ⚪ 未找到资料 | 官方 README 里没有提到。 | [原文](https://github.com/openvla/openvla/blob/c8f03f48af692657d3060c19588038c7220e9af9/README.md) |

## 仿真平台

| 名称 | 支持程度 | 说明 | 依据 |
| --- | --- | --- | --- |
| Isaac Lab | 🟣 仿真 | 自带多种 G1 配置；强化学习可配合 Unitree RL Lab。 | [原文](https://github.com/isaac-sim/IsaacLab/blob/1861999b2eb4625636eb1dc6a79cc680f6683f30/source/isaaclab_assets/isaaclab_assets/robots/unitree.py) |
| MuJoCo | 🟣 仿真 | MuJoCo Menagerie 有 G1 模型；LeRobot 的 MuJoCo 仿真只支持 29 自由度版。 | [原文](https://github.com/google-deepmind/mujoco_menagerie/tree/75baad4273c9baa79bbafd158a96098831a96b3a/unitree_g1) |
| ManiSkill 3 | 🟣 仿真 | 自带 G1。 | [原文](https://github.com/mani-skill/ManiSkill/tree/62ff3a5896b4d5b4cf0ac4c8d79afe600c9404a3/mani_skill/agents/robots/unitree_g1) |
| Isaac Lab-Arena | 🟣 仿真 | 官方教程在仿真里评测 GR00T N1.6 的 G1 搬箱任务，并提供该任务的权重。项目 README 标注为 Alpha 版，并说明接口会变。 | [原文](https://github.com/isaac-sim/IsaacLab-Arena/blob/8c8778f7f858e005425e601149ff913e43392a5a/docs/pages/example_workflows/locomanipulation/step_5_evaluation.rst) |
| Newton | 🟣 仿真 | 官方示例可以在 G1（23 和 29 自由度）上运行预训练的控制策略，用键盘操控。这是运动控制，不会按语言指令做任务。 | [原文](https://github.com/newton-physics/newton/blob/7b18fb9d2736d6e356b7e657f4fc270021285543/newton/examples/robot/example_robot_policy.py) |

机器人可能伤人或损坏物品。实机运行前先仿真，准备好急停，并遵守厂商的安全要求。见[免责声明](../DISCLAIMER.md)。

核实日期：2027-01-01
