try:
    from PySide6 import QtCore, QtGui, QtWidgets
    from shiboken6 import wrapInstance
except:
    from PySide2 import QtCore, QtGui, QtWidgets
    from shiboken2 import wrapInstance

import maya.OpenMayaUI as omui
import maya.cmds as cmds

import os

IMAGE_DIR = "C:/Users/User/OneDrive/Documents/maya/scripts/styleTool/icon"

class styleToolDialog(QtWidgets.QDialog):
    def __init__(self, parent=None):
        super().__init__(parent)

        self.setWindowTitle('Style Tool')
        self.resize(300, 350)

        self.mainLayout = QtWidgets.QVBoxLayout()
        self.setLayout(self.mainLayout)
        self.setStyleSheet(
            '''
                font-family: Tahoma;
                background-color: #8CC0FF;
            
            '''
        )

        self.imageLabel= QtWidgets.QLabel()
        self.imagePixmap=QtGui.QPixmap(f"{IMAGE_DIR}/Monet.jpg")
        scaledPixmap=self.imagePixmap.scaled(
            QtCore.QSize(64,64),
            QtCore.Qt.KeepAspectRatio,
            QtCore.Qt.SmoothTransformation
        )

        self.imageLabel.setPixmap(scaledPixmap)
        self.imageLabel.setAlignment(QtCore.Qt.AlignCenter)
        self.mainLayout.addWidget(self.imageLabel)

        self.nameLayout = QtWidgets.QHBoxLayout()
        self.mainLayout.addLayout(self.nameLayout)
        self.nameLabel = QtWidgets.QLabel('Name:')
        self.nameLabel.setStyleSheet(
            '''
            QLabel {
                color: #0F3F91;
                font-weight: bold;
            }
            '''
        )

        self.nameLineEdit = QtWidgets.QLineEdit()
        self.nameLineEdit.setStyleSheet(
            '''
            QLineEdit {
                background-color: #F7F6EB;
                color: black;
                border-radius: 10px;
                font-size: 16px;
                font-family: Tahoma;
                font-weight: bold;
            }
            '''
        )

        self.nameLayout.addWidget(self.nameLabel)
        self.nameLayout.addWidget(self.nameLineEdit)

        self.buttonLayout = QtWidgets.QHBoxLayout()
        self.mainLayout.addLayout(self.buttonLayout)

        self.selectButton = QtWidgets.QPushButton('Select')
        self.selectButton.setStyleSheet(
            '''
            QPushButton {
                background-color: #ADD9FF;
                border-radius: 10px;
                font-size: 16px;
                font-family: Tahoma;
                font-weight: bold;
                color: #0F3F91;
                padding: 4px;
            }
            QPushButton:hover {
                background-color: qlineargradient(x1:0, y1:0, x2:0, y2:1, stop:0 #F7F6EB, stop:1 #2068E3);
            }
            QPushButton:pressed {
                background-color: black;
                color: white;
            }
            '''
        )

        self.cancelButton = QtWidgets.QPushButton('😎 Cancel')

        self.buttonLayout.addWidget(self.selectButton)
        self.buttonLayout.addWidget(self.cancelButton)

        self.mainLayout.addStretch()


def run():
    global ui
    try:
        ui.close()
    except:
        pass
    ptr = wrapInstance(int(omui.MQtUtil.mainWindow()), QtWidgets.QWidget)
    ui = styleToolDialog(parent=ptr)
    ui.show()
