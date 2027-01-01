# LeKiwi: which models run on it?

[![EN](https://img.shields.io/badge/EN-English-2563eb?style=for-the-badge&labelColor=1d4ed8)](lekiwi.md)
[![ZH](https://img.shields.io/badge/ZH-%E4%B8%AD%E6%96%87-dc2626?style=for-the-badge&labelColor=991b1b)](../zh/robots/lekiwi.md)
[![HOME](https://img.shields.io/badge/HOME-README-0d9488?style=for-the-badge&labelColor=0f766e)](../README.md)

**We found no usable public checkpoint in official sources. You can train on your own data; community weights may exist, but we have not checked them.**

"Checkpoint available" means weights trained on real or simulated data from this robot (or its series) are public and official docs or scripts name them and show how to run them. It does not mean they will work on your task.

Based on official code and documentation; we have not tested it. "Nothing found" means the linked source does not cover it, not that it cannot work. This list is not exhaustive.

## Models

| Name | Support | Details | Source |
| --- | --- | --- | --- |
| ACT | 🔵 Needs training or fine-tuning | The docs cover recording and evaluation, and the example script loads ACT. They name no ready weights; you train on your own data. | [Link](https://github.com/huggingface/lerobot/blob/bba596a450a12705ae1641bd7e42354af137d54f/docs/source/lekiwi.mdx) |
| SmolVLA | ⚪ Nothing found | LeRobot's SmolVLA page does not mention LeKiwi. | [Link](https://github.com/huggingface/lerobot/blob/bba596a450a12705ae1641bd7e42354af137d54f/docs/source/smolvla.mdx) |
| GR00T N1.7 | ⚪ Nothing found | We found no mention of LeKiwi in the official repository. | [Link](https://github.com/NVIDIA/Isaac-GR00T/blob/83485ee431d67abd90f3d7032e917df368bef05f/README.md) |
| openpi | ⚪ Nothing found | We found no mention of LeKiwi in the official repository. | [Link](https://github.com/Physical-Intelligence/openpi/blob/215abfb217dbac7d5f1273282331b9b1866c0479/README.md) |
| StarVLA | ⚪ Nothing found | We found no mention of LeKiwi in the official repository. | [Link](https://github.com/starVLA/starVLA/blob/14a6ef9b3042b50285867fab07300a51643b9ece/README.md) |
| OpenVLA | ⚪ Nothing found | We found no mention of LeKiwi in the official repository. | [Link](https://github.com/openvla/openvla/blob/c8f03f48af692657d3060c19588038c7220e9af9/README.md) |

## Simulation platforms

| Name | Support | Details | Source |
| --- | --- | --- | --- |
| LeIsaac | 🟣 Simulation | Has one LeKiwi task, picking up litter, built on Isaac Lab, with teleoperation. The LeIsaac guide in the LeRobot docs is marked as deprecated. | [Link](https://github.com/LightwheelAI/leisaac/blob/24d3bcd3f1e4585740fc79921782c41617237812/docs/docs/resources/available_env.md) |

Robots can injure people and damage property. Simulate first, keep an emergency stop ready and follow the maker's safety instructions. See the [disclaimer](../DISCLAIMER.md).

Checked: 2027-01-01
