# 更新日志

本项目遵循 [Keep a Changelog](https://keepachangelog.com/zh-CN/1.1.0/) 格式,
版本号遵循 [语义化版本](https://semver.org/lang/zh-CN/)。

## [1.0.0] - 2026-11-28

### 新增
- 五种命名风格互转:snake / camel / Pascal / kebab / UPPER_SNAKE
- 智能切分:`-` `_` 空白分隔、驼峰边界(小写→大写)、缩写词边界
  (HTTPServer → http / server)、数字粘连保留(user2)
- `--style` 单风格输出;缺省一次列出全部五种;`--json`
- 非字母数字字符自动剔除;空输入明确报错
- 27 个单元测试(含往返一致性);GitHub Actions 三系统 × 三 Python 版本 CI
