激活 Python 虚拟环境的步骤因操作系统和虚拟环境创建方式略有不同，以下是最常用的方法（基于 `venv` 模块，Python 3.3+ 内置，无需额外安装）：

### 一、前提：已创建虚拟环境
若尚未创建虚拟环境，先执行以下命令（以创建名为 `venv` 的虚拟环境为例）：
```bash
# 切换到项目目录（可选，建议在项目内创建）
cd 你的项目路径

# 创建虚拟环境（venv 是虚拟环境文件夹名称，可自定义）
python -m venv venv  # Windows/Linux/Mac 通用
```
执行后，项目目录下会生成 `venv` 文件夹（包含独立的 Python 解释器和依赖库）。

### 二、激活虚拟环境
#### 1. Windows 系统
根据终端类型（CMD/PowerShell）选择命令：
- **CMD 终端**：
  ```cmd
  # 进入虚拟环境的 Scripts 目录
  venv\Scripts\activate.bat
  ```
- **PowerShell 终端**：
  ```powershell
  # 若提示权限不足，先执行（仅需一次）：
  Set-ExecutionPolicy RemoteSigned -Scope CurrentUser
  # 激活虚拟环境
  .\venv\Scripts\Activate.ps1
  ```

#### 2. Mac/Linux 系统
终端直接执行（bash/zsh 通用）：
```bash
# 激活虚拟环境（venv 是虚拟环境文件夹名称）
source venv/bin/activate
```

### 三、验证是否激活成功
激活后，终端提示符前会显示虚拟环境名称（如 `(venv)`），表示已进入虚拟环境：
```bash
(venv) C:\你的项目路径>  # Windows
(venv) user@xxx:~/你的项目路径$  # Mac/Linux
```
此时执行 `python --version` 或 `pip list`，会显示虚拟环境内的 Python 版本和依赖（与系统全局环境隔离）。

### 四、退出虚拟环境
无需使用时，执行以下命令退出：
```bash
deactivate  # 所有系统通用
```

### 补充：使用 `virtualenv` 工具创建的虚拟环境
若虚拟环境是通过 `pip install virtualenv` 安装的工具创建的，激活命令与上述一致（仅创建命令不同）：
```bash
# 创建（需先安装 virtualenv）
virtualenv venv
# 激活（同上述步骤二）
```

### 常见问题
- Windows 激活时提示“脚本无法运行”：PowerShell 执行 `Set-ExecutionPolicy RemoteSigned` 授权（按提示输入 `Y` 确认）。
- 找不到 `activate` 脚本：检查虚拟环境文件夹名称是否正确（如是否误写为 `env` 而非 `venv`），或重新创建虚拟环境。

### 下载requirements.txt 依赖文件
- pip install -r requirements.txt -i https://mirrors.aliyun.com/pypi/simple/
- 