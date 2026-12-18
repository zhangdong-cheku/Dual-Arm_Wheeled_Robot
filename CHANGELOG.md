# Changelog / 更新日志

本项目遵循 [Keep a Changelog](https://keepachangelog.com/zh-CN/1.0.0/) 风格记录重要变更。

## [v1.2.0] - 2026-12-18

### 深度代码优化、参数化设计与全套工程方案 / Code, Design & Turnkey Solution Upgrade
- **代码优化**：新增双臂与移动升降协同任务参考 SDK [`software/bimanual_coordinator.py`](./software/bimanual_coordinator.py)：实现升降行程约束（`0~700 mm`）、躯干防碰撞安全面（`x ≥ 60 mm`）、双腕最小防碰球距离校验（`≥ 90 mm`）及对称双臂搬运规划器。
- **代码优化**：新增 2 项 `pytest` 单元测试（[`tests/test_bimanual_coordinator.py`](./tests/test_bimanual_coordinator.py)）验证协同规划与防碰拦截逻辑。
- **设计优化**：新增兼容 `AISCAD` 的参数化模型 `cad/parametric/torso_dual_arm_frame.scad` 与工程设计优化报告 `docs/DESIGN_OPTIMIZATION.md`。
- **中英文系统说明与全套方案**：新增 `docs/SYSTEM_SPEC_ZH.md`、`docs/SYSTEM_SPEC_EN.md`、`docs/FULL_SOLUTION_ZH.md`、`docs/FULL_SOLUTION_EN.md` 及机读 `bom/BOM.csv`。

## [v1.1.0] - 2026-12-18

### 整理与升级 / Repository Upgrade & Standardization
- 重构中英文双语文档（`README.md` / `README_EN.md`），新增系统集成架构图、MOOC2.AI 已开源子模块映射关系与分阶段发布路线图。
- 新增 `CONTRIBUTING.md`、`CHANGELOG.md`、`.gitignore`、`.gitattributes` 与 `.github/ISSUE_TEMPLATE/`。

## [v1.0.0] - 2025-12 / 2026-01

### 首次开源发布 / Initial Open-Source Release
- 完成 **双臂轮式机器人 (Dual-Arm Wheeled Robot)** 初始版本开源归档与基础文档发布。
