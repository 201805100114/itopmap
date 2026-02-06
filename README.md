# itopmap-vue3-vuetify3-system-server

这个项目使用 Flask 作为后端框架。在开始使用之前，您需要首先在您的计算机上安装基础的 Python 环境。

## 安装指南

### 克隆本仓库

```bash
git clone https://git.itopmap.com:300/iTopmap/itopmap-order-system-vue3-vuetify3-server.git
```

### 进入目录

```bash
cd itopmap-order-system-vue3-vuetify3-server
```

首先，您需要在您的计算机上安装 Python。如果您还没有安装 Python，可以在 [Python 官方网站](https://www.python.org/) 下载并安装。安装完成后，您可以使用以下命令确认 Python 已经成功安装：

```bash
python --version
```

安装完 Python 之后，需要安装这个项目所需的其余 Python 包。可以通过以下命令安装：

```bash
pip install -r requirements.txt
```

在成功安装所有必要的 Python 包后，您可以运行以下命令启动后端：

```bash
flask run --host 0.0.0.0
```

如果没有出现错误信息，后端已经成功启动！

# 虚拟环境安装
```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
```
