# Installing Windows Subsystem for Linux (WSL)

## Prerequisit
1. Windows 11 (recommended) or Windows 10 version 2004 and higher (Build 19041 and higher)
2. PowerShell

## Installing WSL
[Official Install Guide](https://learn.microsoft.com/en-us/windows/wsl/install)
1. Open PowerShell
2. Run the following command
```ps
wsl
```
3. After installation is completed, restart the Laptop/PC
4. Open PowerShell and run the following
```ps
wsl --list --online
```
5. Choose the Distro of Choice (Ubuntu-24.04 recommended and all future steps assume you use Ubuntu)
6. Install the Distro of Chioce
```ps
wsl --install Ubuntu-24.04
```
If you want to install WSL in location of your choice (eg here D:/wsl), then run the following command with the location of you choice instead of the above
```ps
wsl --install Ubuntu-24.04 --location "D:/wsl"
```
7. Once the installation in completed, restart PowerShell

## Setting up
1. Open PowerShell and run the following command to start WSL
```ps
wsl
```
2. Choose a username when prompted
3. Enter a password when prompted
4. Retype the password when prompted
5. Now you should be inside WSL (the terminal will change and display the distro information). To check if you are in Linux, run the following command
```bash
uname
```
It should say "Linux"
6. Update and upgrade all packages with the following command (type the password if prompted)
```bash
sudo apt update && sudo apt upgrade -y
```

> [!NOTE]
> The recommended method to run WSL hereafter will be to open PowerShell and enter the following command
> ```ps
> wsl
> ```

> [!NOTE]
> To properly exit WSL, run the following command
> ```bash
> exit
> ```

## Visual Studio Code
To setup Visual Studio Code to run in WSL
1. Open Visual Studio Code
2. Go to Extenstions
3. Install WSL extension
4. You might be asked to restart the extensions or Visual Studio Code, do it

To Open WSL instance in Visual Studio Code
1. Open Visual Studio Code
2. Select "Open a Remote Window" located in the bottom left corner
3. Select "Connect to WSL"

To Open WSL instance in Visual Studio Code from WSL itself
1. Open WSL instance
2. Navigate to the folder where you want Visual Studio Code to run (using "cd")
3. Run the following command
```bash
code .
```
