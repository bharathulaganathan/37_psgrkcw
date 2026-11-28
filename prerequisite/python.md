# Installing Python

To check if Python is already installed, run the following command in PowerShell
```ps
python --version
```
If Python is installed, you would see the installed version (3.11 or above recommended).
If Python is not installed, you would see an error something like "Python was not found"

## Use any one for the following methods:
1. [Windows](#windows)
2. [Windows Subsystem for Linux (WSL)](#windows-subsystem-for-linux)

## Windows

> [!IMPORTANT]
> Make sure to enable “Add Python to PATH” if there is an option or if prompted

### 1. Winget

1. Open PowerShell
2. Search for and get the "id" of the latest version of Python (currently Python 3.15)
```ps
winget search python
```
3. Install the latest version with the id (currectly Python.Python.3.15)
```ps
winget install Python.Python.3.15
```
4. Restart PowerShell

### 2. Offical Website

1. Visit [Python's official webiste](https://www.python.org/downloads/)
2. Download the latest version (either Python install manager or Python 3.xx.x)
3. Open the file and follow the installation prompt.

### 3. Microsoft Store

1. Open Microsoft Store
2. Search for and open "Python Install Manager" (Click on "View in Store" in this [link](https://apps.microsoft.com/detail/9NQ7512CXL7T?hl=en-us&gl=IN&ocid=pdpshare))
3. Click on "Get" or "Install"

### Check after installation

1. Open PowerShell
2. Run the following command
```ps
python --version
```
3. You should see the installed version of Python displayed. If not, restart PowerShell and try again or reinstall Python using a different method from above
4. Run the following command (if prompted for “Add Python to PATH”, type "Y")
```ps
python
```
5. Now you should be in running python, test a basic python program or try the following
```ps
print("Hello, World")
```
> [!NOTE]
> If all works well, Python is installed and you can stop here.
> Following is instructions for Python installation in WSL

## Windows Subsystem for Linux

1. [Install WSL in Windows](prerequisite/wsl.md)
2. Open PowerShell
3. Start a WSL instance
```ps
wsl
```
4. Install Python for the Distro of choice. FOLLOWING EXAMPLE IS ONLY FOR UBUNTU
```bash
sudo apt install python3 python-is-python3
```

### Check after installation

1. Run the following command
```bash
python --version
```
2. You should see the installed version of Python displayed. If not, restart WSL and try again or reinstall Python from above
3. Run the following command
```bash
python
```
4. Now you should be in running python, test a basic python program or try the following
```bash
print("Hello, World")
```
