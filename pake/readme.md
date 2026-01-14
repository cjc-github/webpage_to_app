# pake使用文档

官网：https://github.com/tw93/Pake

## 一、安装依赖

安装依赖

```bash
sudo apt update
sudo apt install libwebkit2gtk-4.1-dev \
  build-essential \
  curl \
  wget \
  file \
  libxdo-dev \
  libssl-dev \
  libayatana-appindicator3-dev \
  librsvg2-dev
```

除此之外，还需要安装Rust >= 1.85和Node >=22


### 1. 安装rust

安装rustup的nightly版本

```bash
sudo apt-get update

# 方法1：
snap install rustup --classic
# 方法2：使用链接（太慢了）
curl --proto '=https' --tlsv1.2 -sSf https://sh.rustup.rs | sh


# 方法3：优化链接（推荐）
# 针对rustup install下载过慢的问题
1、 换源
export RUSTUP_DIST_SERVER=https://mirrors.ustc.edu.cn/rust-static
export RUSTUP_UPDATE_ROOT=https://mirrors.ustc.edu.cn/rust-static/rustup

2、下载rustup初始脚本
wget https://cdn.jsdelivr.net/gh/rust-lang-nursery/rustup.rs/rustup-init.sh

3、执行初始脚本
sh rustup-init.sh
然后点击1，默认安装即可，此时会安装cargo、clippy、rust-docs、rust-std、rustc、rustfmt 

4、生效
source $HOME/.cargo/env

# 查看rustup工具链 (可选)
rustup show
rustup which rustc

# 验证
cargo --version
rustc --version
```

然后下载rustup的nightly模式

```bash
#rustc版本必须为nightly

# 先安装nightly模式
rustup install nightly
# 可以用的有cargo、rustc命令

# 再设置为nightly模式
rustup default nightly
```

![alt text](readme.assets/image.png)

![alt text](readme.assets/image-1.png)


更改后

![alt text](readme.assets/image-2.png)

rust离线安装

如果遇见没有网络的情况下，需要进行离线安装的话，那么需要：

```html
https://forge.rust-lang.org/infra/other-installation-methods.html#standalone-installers
```

然后选择对应的平台，例如x86_64-unkown-linux-gnu。第一列是稳定版，第二列是beta版，第三列是nightly版。

下载后，然后解压
sudo ./install.sh

此时，发现cargo,rustc等均安装成功了。

### 2. 安装node


下载Node.js

网址：<https://nodejs.org/zh-cn/download>

离线安装包：<https://nodejs.org/dist/v22.21.1/node-v22.21.1-linux-x64.tar.xz>


Node.js会自带 `node` 和 `npm` 命令。


![alt text](./readme.assets/image3.png) 

具体的命令行如下：

```bash
# 下载并安装 nvm：
curl -o- https://raw.githubusercontent.com/nvm-sh/nvm/v0.40.3/install.sh | bash

# 代替重启 shell
\. "$HOME/.nvm/nvm.sh"

# 下载并安装 Node.js：
nvm install 22

# 验证 Node.js 版本：
node -v # Should print "v22.21.1".

# 验证 npm 版本：
npm -v # Should print "10.9.4".
```



##  二、使用


```bash
# 安装pake cli工具
npm install -g pake-cli

# 打包百度为桌面应用
pake https://www.baidu.com --name weekly --hide-title-bar
```

打包完成后，会生成以下2个文件：baidu.deb和baidu.AppImage。



注意：如果显示异常，关闭vpn等影响网络的软件和设置。