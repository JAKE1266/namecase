> **已并入 [pykit](https://github.com/JAKE1266/pykit)，请使用 pykit namecase** — 本仓库保留为历史参考。

# namecase

> 零依赖的命名风格转换器:任意标识符,五种风格一次到位。
> snake / camel / Pascal / kebab / UPPER_SNAKE,连 `HTTPServer` 这种缩写词都拆得开。

![Python](https://img.shields.io/badge/python-3.9%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)
![Dependencies](https://img.shields.io/badge/dependencies-0-brightgreen)
![Tests](https://img.shields.io/badge/tests-29%20passing-success)

## ✨ 特性

- 🔀 **五种风格互转**:snake_case / camelCase / PascalCase / kebab-case / UPPER_SNAKE
- 🧠 **智能切分**:分隔符(`-` `_` 空白)、驼峰边界(小写→大写)、缩写词边界
  (`HTTPServer` → http / server);数字粘连保留(`user2`)
- 🧹 **自动清洗**:标点等非字母数字字符剔除
- 📤 **`--json`** 结构化输出;`--style` 单风格输出
- 🧪 **29 个单元测试**(含往返一致性);GitHub Actions 真实 wheel 三系统 × 三 Python 版本 CI
- 🛡 **零依赖**,纯函数核心
- 🧾 **UTF-8 输出**,在非 UTF-8 终端中帮助与错误信息也不再崩溃

## 📦 安装

```bash
git clone https://github.com/JAKE1266/namecase.git
cd namecase
python -m pip install .             # 安装为命令(获得 namecase 命令)
namecase --help

PYTHONPATH=src python -m namecase --help  # 或不安装,直接从源码运行
```

## 🚀 快速上手

```bash
namecase user_profile_id             # 一次列出全部五种
namecase HTTPServer --style snake    # http_server
namecase "user name" --style pascal  # UserName
namecase userID --json               # 给脚本用
```

### 效果预览

```
$ namecase HTTPServer
snake   http_server
camel   httpServer
pascal  HttpServer
kebab   http-server
upper   HTTP_SERVER

$ namecase "user name" --style kebab
user-name
```

## ❓ 常见问题

**Q: 数字怎么处理?**
数字跟随前面的词:`user2_name` → user2 / name2。驼峰数字后接大写同样切分
(`field2Value` → field2 / value)。

**Q: 全大写缩写怎么拆?**
连续大写后接「大写+小写」时切分:`XMLParser` → xml / parser;
`HTTPServer` → http / server。

**Q: 中文或空输入呢?**
中文不含可提取的英文字母数字时会报「无法切分」;空输入同理,退出码 1。

**Q: 想发布到 PyPI?**
`namecase` 是占位名,发布前请在 `pyproject.toml` 换一个未被占用的名字。

## 📁 项目结构

```
namecase/
├── .github/workflows/ci.yml   # CI:真实 wheel 三系统 × Python 3.9-3.13
├── src/namecase/
│   ├── core/convert.py        # 切分 + 五风格转换(纯函数)
│   └── cli.py                 # 命令行入口
├── tests/                     # 29 个单元测试 + 已安装冒烟
├── MANIFEST.in                # sdist 清单
└── pyproject.toml
```

## 🧪 开发与测试

```bash
PYTHONPATH=src python -m unittest discover -s tests -v
```

## 🗺 路线图

- [ ] `--keep Acronym` 指定缩写词保持原样
- [ ] 支持点分风格 `user.profile`
- [ ] 批量模式(每行一个标识符)

## 📄 许可证

[MIT](LICENSE) —— 可自由使用、修改与分发。

---

*同系列项目:[PyToolBox](https://github.com/JAKE1266/py-toolbox) 多功能工具箱 · [CashBook](https://github.com/JAKE1266/cashbook) 命令行记账本 · [gitdash](https://github.com/JAKE1266/gitdash) Git 终端仪表盘 · [DevBox](https://github.com/JAKE1266/devbox) 前端开发工具箱 · [csvq](https://github.com/JAKE1266/csvq) SQL 查 CSV · [cjktable](https://github.com/JAKE1266/cjktable) CJK 排版微库 · [duviz](https://github.com/JAKE1266/duviz) 磁盘占用可视化 · [httpoke](https://github.com/JAKE1266/httpoke) HTTP 调试工具 · [mdown](https://github.com/JAKE1266/mdown) Markdown→HTML · [msite](https://github.com/JAKE1266/msite) 静态文档站 · [crony](https://github.com/JAKE1266/crony) cron 表达式解析 · [pomo](https://github.com/JAKE1266/pomo) 番茄钟 · [termplot](https://github.com/JAKE1266/termplot) 终端数据图表 · [filewatch](https://github.com/JAKE1266/filewatch) 目录变更监控 · [packpeek](https://github.com/JAKE1266/packpeek) 压缩包检查与安全解压 · [statline](https://github.com/JAKE1266/statline) 统计摘要 · [difftool](https://github.com/JAKE1266/difftool) 文本差异 · [wordfreq](https://github.com/JAKE1266/wordfreq) 词频统计 · [hexview](https://github.com/JAKE1266/hexview) 十六进制查看器 · [quicktodo](https://github.com/JAKE1266/quicktodo) 待办清单 · [envcheck](https://github.com/JAKE1266/envcheck) .env 校验 · [ipcalc](https://github.com/JAKE1266/ipcalc) 子网计算器 · [quickjournal](https://github.com/JAKE1266/quickjournal) 速记日志 · [csv2md](https://github.com/JAKE1266/csv2md) CSV→Markdown · [dirsinc](https://github.com/JAKE1266/dirsinc) 目录增量同步 · [stopwatch](https://github.com/JAKE1266/stopwatch) 正计时秒表 · [wordwrap](https://github.com/JAKE1266/wordwrap) 按显示宽度换行 · [mdtoc](https://github.com/JAKE1266/mdtoc) Markdown 目录生成 · [checksum](https://github.com/JAKE1266/checksum) 批量校验和 · [gitignore-gen](https://github.com/JAKE1266/gitignore-gen) .gitignore 模板 · [filefind](https://github.com/JAKE1266/filefind) 文件搜索 · [filedupe](https://github.com/JAKE1266/filedupe) 重复文件查找 · [passgen](https://github.com/JAKE1266/passgen) 密码/口令生成 · [logparse](https://github.com/JAKE1266/logparse) 访问日志分析 · [batchrename](https://github.com/JAKE1266/batchrename) 批量重命名 · [srttool](https://github.com/JAKE1266/srttool) SRT 字幕工具 · [unitconv](https://github.com/JAKE1266/unitconv) 单位换算 · [csvlint](https://github.com/JAKE1266/csvlint) CSV 数据校验 · [datecalc](https://github.com/JAKE1266/datecalc) 日期计算 · [jsonfmt](https://github.com/JAKE1266/jsonfmt) JSON 格式化 · [colortool](https://github.com/JAKE1266/colortool) 颜色换算与对比度 · [codec](https://github.com/JAKE1266/codec) 编解码工具 · [emoji](https://github.com/JAKE1266/emoji) emoji 处理*
