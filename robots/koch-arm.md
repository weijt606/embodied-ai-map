# Koch v1.1: which models run on it?

[![EN](https://img.shields.io/badge/EN-English-2563eb?style=for-the-badge&labelColor=1d4ed8)](koch-arm.md)
[![ZH](https://img.shields.io/badge/ZH-%E4%B8%AD%E6%96%87-dc2626?style=for-the-badge&labelColor=991b1b)](../zh/robots/koch-arm.md)
[![HOME](https://img.shields.io/badge/HOME-README-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

**We found no usable public checkpoint in official sources. You can train on your own data; community weights may exist, but we have not checked them.**

"Checkpoint available" means weights trained on real or simulated data from this robot (or its series) are public and official docs or scripts name them and show how to run them. It does not mean they will work on your task.

Based on official code and documentation; we have not tested it. "Nothing found" means the linked source does not cover it, not that it cannot work. This list is not exhaustive.

## Models

| Name | Support | Details | Source |
| --- | --- | --- | --- |
| ACT | 🔵 Needs training or fine-tuning | The docs show how to run ACT on a Koch arm, but the example weights, lerobot/act_koch_real, are not publicly accessible. You train on your own data. | [Link](https://github.com/huggingface/lerobot/blob/bba596a450a12705ae1641bd7e42354af137d54f/docs/source/inference.mdx) |
| SmolVLA | ⚪ Nothing found | LeRobot's SmolVLA page does not mention the Koch arm. | [Link](https://github.com/huggingface/lerobot/blob/bba596a450a12705ae1641bd7e42354af137d54f/docs/source/smolvla.mdx) |
| GR00T N1.7 | ⚪ Nothing found | The official guide covers only SO-100 and SO-101. Its evaluation script imports the Koch driver, but there are no instructions for it. | [Link](https://github.com/NVIDIA/Isaac-GR00T/blob/83485ee431d67abd90f3d7032e917df368bef05f/examples/SO100/README.md) |
| openpi | ⚪ Nothing found | We found no mention of the Koch arm in the official repository. | [Link](https://github.com/Physical-Intelligence/openpi/blob/215abfb217dbac7d5f1273282331b9b1866c0479/README.md) |
| StarVLA | ⚪ Nothing found | We found no mention of the Koch arm in the official repository. | [Link](https://github.com/starVLA/starVLA/blob/14a6ef9b3042b50285867fab07300a51643b9ece/README.md) |
| OpenVLA | ⚪ Nothing found | We found no mention of the Koch arm in the official repository. | [Link](https://github.com/openvla/openvla/blob/c8f03f48af692657d3060c19588038c7220e9af9/README.md) |

## Simulation platforms

| Name | Support | Details | Source |
| --- | --- | --- | --- |
| MuJoCo | 🟣 Simulation | MuJoCo Menagerie has a Koch v1.1 model. | [Link](https://github.com/google-deepmind/mujoco_menagerie/tree/75baad4273c9baa79bbafd158a96098831a96b3a/low_cost_robot_arm) |
| ManiSkill 3 | 🟣 Simulation | Ships Koch v1.1. The docs say the values are realistic but have not been properly identified. | [Link](https://github.com/mani-skill/ManiSkill/blob/62ff3a5896b4d5b4cf0ac4c8d79afe600c9404a3/docs/source/robots/koch-v1.1/index.md) |

Robots can injure people and damage property. Simulate first, keep an emergency stop ready and follow the maker's safety instructions. See the [disclaimer](../DISCLAIMER.md).

Checked: 2027-01-01
