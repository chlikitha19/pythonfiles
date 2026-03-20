#pyQt5 introduction
import sys
from PyQt5.QtWidgets import QApplication,QMainWindow,QLabel
from PyQt5.QtGui import QFont
from PyQt5.QtGui import QIcon
class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()
        self.setWindowTitle("my cool first GUI")
        self.setGeometry(0,0,500,500)
        self.setWindowIcon(QIcon("WhatsApp Image 2025-09-07 at 16.52.02_d9284e67.jpg"))
        
        label = QLabel("Hello, how are you ??",self)
        
        label.setFont(QFont("Arial",16))
        label.setGeometry(0,0,500,100)
def main():
        app = QApplication(sys.argv)
        window = MainWindow()
        window.show()
        sys.exit(app.exec_())
        
if __name__ == "__main__":
    main()
    
    