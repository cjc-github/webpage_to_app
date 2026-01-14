import sys
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout
from PyQt5.QtWebEngineWidgets import QWebEngineView
from PyQt5.QtCore import QUrl, Qt  # 导入 QUrl
from PyQt5.QtCore import *
from PyQt5.QtGui import *
from PyQt5.QtWidgets import *


# export QT_QPA_PLATFORM=wayland

target_url = "https://www.baidu.com"

class WebViewWidget(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()

    def initUI(self):
        # 设置窗口标题
        self.setWindowTitle('XFuzz模糊测试平台')

        # 创建布局
        layout = QVBoxLayout()

        # 创建 QWebEngineView
        self.browser = QWebEngineView()
        layout.addWidget(self.browser)

        # 创建按钮来加载 URL
        # button = QPushButton('Open Baidu', self)
        # button.clicked.connect(self.load_url)  # 连接按钮点击事件
        # layout.addWidget(button)

        # 设置布局
        self.setLayout(layout)
        
        # 固定窗口大小, 禁止拉伸窗口大小
        self.setFixedSize(800, 600)  # 设置固定宽度和高度

        # 禁用最大化按钮
        # self.setWindowFlags(self.windowFlags()) # type: ignore
        self.setWindowFlags(Qt.Window | Qt.WindowMinimizeButtonHint)  # type: ignore


        # 默认加载 URL
        self.browser.setUrl(QUrl(target_url))  # 使用 QUrl 对象
        
        self.setWindowIcon(QIcon.fromTheme("applications-development"))

    def load_url(self):
        # 修改要加载的 URL
        self.browser.setUrl(QUrl(target_url))  # 使用 QUrl 对象
        
def main():
    app = QApplication(sys.argv)
    ex = WebViewWidget()
    # ex.resize(800, 600)
    ex.show()
    sys.exit(app.exec_())

if __name__ == '__main__':
    main()
