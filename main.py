try:
	from PySide6 import QtCore, QtGui, QtWidgets
	from shiboken6 import wrapInstance
except:
	from PySide2 import QtCore, QtGui, QtWidgets
	from shiboken2 import wrapInstance

import maya.OpenMayaUI as omui

ROOT_RESOURCE_DIR = 'D:/MAYA1-68/Code/2026/scripts'

class MyStyleTooDialog(QtWidgets.QDialog):
	def __init__(self, parent=None):
		super().__init__(parent)

		self.setWindowTitle('My Tool')
		self.resize(300, 300)

		self.main_layout = QtWidgets.QVBoxLayout()
		self.setLayout(self.main_layout)
		self.setStyleSheet('background-color: qLineargradient(x1:0 ,y1:0, x2:1, y2:1, stop:0 red, stop:1 blue);')

		self.imageLabel = QtWidgets.QLabel()
		self.imagePixmap = QtGui.QPixmap(f"{ROOT_RESOURCE_DIR}/myStyleTool/images/kabuto.jpg")
		scaled_pixmap = self.imagePixmap.scaled(
			QtCore.QSize(300,300),
			QtCore.Qt.KeepAspectRatio,
			QtCore.Qt.SmoothTransformation
		    ) 
		self.imageLabel.setPixmap(scaled_pixmap)
		self.imageLabel.setAlignment(QtCore.Qt.AlignCenter)

		self.main_layout.addWidget(self.imageLabel)

		self.name_layout = QtWidgets.QHBoxLayout()
		self.main_layout.addLayout(self.name_layout)
		self.name_label = QtWidgets.QLabel('Name:')
		self.name_lineEdit = QtWidgets.QLineEdit()
		self.name_layout.addWidget(self.name_label)
		self.name_layout.addWidget(self.name_lineEdit)

		self.button_layout = QtWidgets.QHBoxLayout()
		self.main_layout.addLayout(self.button_layout)
		self.create_button = QtWidgets.QPushButton('Create')
		self.create_button.setStyleSheet(
			'''
				QPushButton {
					border-radius: 10px;
					background-color: #D95138;
					color: white;
					font-size: 16px;
					padding: 8px;
					font-family: Ariel;
					font-weight: bold;
				}
				QPushButton:hover {
					background-color: qLineargradient(x1:0 ,y1:0, x2:1, y2:1, stop:0 red, stop:1 blue);
				}
				QPushButton:pressed {
					background-color: navy;
				}
			'''
		)
		self.cancel_button = QtWidgets.QPushButton('Cancel')
		self.button_layout.addWidget(self.create_button)
		self.button_layout.addWidget(self.cancel_button)

		self.button_layout.addStretch()

def run():
	global ui
	try:
		ui.close()
	except:
		pass

	ptr = wrapInstance(int(omui.MQtUtil.mainWindow()), QtWidgets.QWidget)
	ui = MyStyleTooDialog(parent=ptr)
	ui.show()