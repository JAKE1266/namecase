# namecase

> 零依赖的命名风格转换器:任意标识符,五种风格一次到位。
> snake / camel / Pascal / kebab / UPPER_SNAKE,连 `HTTPServer` 这种缩写词都拆得开。

![Python](https://img.shields.io/badge/python-3.9%2B-blue)
![License](https://img.shields.io/badge/license-MIT-green)
![Dependencies](https://img.shields.io/badge/dependencies-0-brightgreen)
![Tests](https://img.shields.io/badge/tests-27%20passing-success)

## ✨ 特性

- 🔀 **五种风格互转**:snake_case / camelCase / PascalCase / kebab-case / UPPER_SNAKE
- 🧠 **智能切分**:分隔符(`-` `_` 空白)、驼峰边界(小写→大写)、缩写词边界
  (`HTTPServer` → http / server);数字粘连保留(`user2`)
- 🧹 **自动清洗**:标点等非字母数字字符剔除
- 📤 **`--json`** 结构化输出;`--style` 单风格输出
- 🧪 **27 个单元测试**(含往返一致性);GitHub Actions 三系统 × 三 Python 版本 CI
- 🛡 **零依赖**,纯函数核心

## 📦 安装

```bash
git clone https://github.com/JAKE1266/namecase.git
cd namecase
python -m namecase --help     # 克隆即用

pip install .                 # 或安装为命令(获得 namecase 命令)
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
├── .github/workflows/ci.yml   # CI:三系统 × Python 3.9-3.13(三种输入冒烟)
├── src/namecase/
│   ├── core/convert.py        # 切分 + 五风格转换(纯函数)
│   └── cli.py                 # 命令行入口
├── tests/                     # 27 个单元测试(含往返一致性)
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

*同系列项目:[PyToolBox](https://github.com/JAKE1266/py-toolbox) · [CashBook](https://github.com/JAKE1266/cashbook) · [gitdash](https://github.com/JAKE1266/gitdash) · [DevBox](https://github.com/JAKE1266/devbox) · [csvq](https://github.com/JAKE1266/csvq) · [cjktable](https://github.com/JAKE1266/cjktable) · [duviz](https://github.com/JAKE1266/duviz) · [httpoke](https://github.com/JAKE1266/httpoke) · [mdown](https://github.com/JAKE1266/mdown) · [msite](https://github.com/JAKE1266/msite) · [crony](https://github.com/JAKE1266/crony) · [pomo](https://github.com/JAKE1266/pomo) · [termplot](https://github.com/JAKE1266/termplot) · [filewatch](https://github.com/JAKE1266/filewatch) · [packpeek](https://github.com/JAKE1266/packpeek) · [statline](https://github.com/JAKE1266/statline) · [difftool](https://github.com/JAKE1266/difftool) · [wordfreq](https://github.com/JAKE1266/wordfreq) · [hexview](https://github.com/JAKE1266/hexview) · [quicktodo](https://github.com/JAKE1266/quicktodo) · [envcheck](https://github.com/JAKE1266/envcheck) · [ipcalc](https://github.com/JAKE1266/ipcalc) · [quickjournal](https://github.com/JAKE1266/quickjournal) · [csv2md](https://github.com/JAKE1266/csv2md)*
