# 更新日志

本项目遵循 [Keep a Changelog](https://keepachangelog.com/zh-CN/1.1.0/) 格式,
版本号遵循 [语义化版本](https://semver.org/lang/zh-CN/)。

## [1.0.1] - 2026-11-30

### 修复
- CLI 标准流统一为 UTF-8，非 UTF-8 终端下帮助与错误信息不再抛出编码异常
- 文档明确 src 布局需先安装或通过 `PYTHONPATH=src` 运行

### 改进
- CI 改为先构建 wheel/sdist，再在仓库外离线安装真实 wheel 运行三系统 × Python 3.9/3.11/3.13 测试
- sdist 包含更新日志、完整测试与已安装冒烟脚本
- 新增 2 项非 UTF-8 终端回归测试，共 29 项测试

## [1.0.0] - 2026-11-28

### 新增
- 五种命名风格互转:snake / camel / Pascal / kebab / UPPER_SNAKE
- 智能切分:`-` `_` 空白分隔、驼峰边界(小写→大写)、缩写词边界
  (HTTPServer → http / server)、数字粘连保留(user2)
- `--style` 单风格输出;缺省一次列出全部五种;`--json`
- 非字母数字字符自动剔除;空输入明确报错
- 27 个单元测试(含往返一致性);GitHub Actions 三系统 × 三 Python 版本 CI
