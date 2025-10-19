from PyQt5.QtWidgets import QApplication, QLabel, QWidget, QPushButton, QListWidget, QHBoxLayout, QVBoxLayout, QFileDialog
from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import QFileDialog
from PyQt5.QtGui import QPixmap
import os
from PIL import Image
from PIL import ImageFilter
from PIL.ImageFilter import (
   BLUR, CONTOUR, DETAIL, EDGE_ENHANCE, EDGE_ENHANCE_MORE,
   EMBOSS, FIND_EDGES, SMOOTH, SMOOTH_MORE, SHARPEN,
   GaussianBlur, UnsharpMask)


app = QApplication([])


window = QWidget()
window.setWindowTitle("IDK")
window.resize(900, 600)

wiget = QListWidget()
picture = QLabel("Картинка")
list_file = QListWidget()
folder = QPushButton("Папка")
left = QPushButton("вліво")
right = QPushButton("вправо")
mirr= QPushButton("дзеркало")
sharpness = QPushButton("ріскість")
Chb = QPushButton("Ч/б")

row = QHBoxLayout()
col1 = QVBoxLayout()
col2 = QVBoxLayout()
col1.addWidget(folder)
col1.addWidget(wiget)
col2.addWidget(picture, 95)
row_tools = QHBoxLayout()
row_tools.addWidget(left)
row_tools.addWidget(right)
row_tools.addWidget(mirr)
row_tools.addWidget(sharpness)
row_tools.addWidget(Chb)
col2.addLayout(row_tools)

row.addLayout(col1, 20)
row.addLayout(col2, 80)
window.setLayout(row)





workdir = ''

def chooseWorking():
    global workdir
    workdir = QFileDialog.getExistingDirectory()

def filter(files, extensions):
    result = []
    for file in files:
        for exten in extensions:
            if file.endswith(exten):
                result.append(file)
    return result



def showFilenamesList():
    extensions1 = ['.png', '.jpg','.jpeg','.gif','.bmp' ]
    chooseWorking()
    files = os.listdir(workdir)
    Pic_file = filter(files, extensions1)
    wiget.addItems(Pic_file)
folder.clicked.connect(showFilenamesList)
    
class ImageProcessor():
    def __init__(self):
        self.picture = None
        self.namefile = None
        self.dir ='namefolder'
        self.save_dir= "Modified/"

    def loadImage(self, files):
        self.files = files
        image_path = os.path.join(workdir,files)
        self.image = Image.open(image_path)

    
    def showImage(self, path):
        picture.hide()
        pixmapimage = QPixmap(path)
        w, h = picture.width(), picture.height()
        pixmapimage = pixmapimage.scaled(w, h, Qt.KeepAspectRatio)
        picture.setPixmap(pixmapimage)
        picture.show()
    def saveImage(self):
        path = os.path.join(workdir, self.save_dir)
        if not(os.path.exists(path)) or os.path.isdir(path):
            os.mkdir(path)
        image_path = os.path.join(path,self.files)
        self.image.save(image_path)
    def do_bw(self):
        self.image = self.image.convert("L")
        self.saveImage()
        image_path = os.path.join(workdir, self.save_dir, self.files )
        self.showImage(image_path)
    def do_flip(self):
        self.image = self.image.transpose(Image.FLIP_LEFT_RIGHT)
        self.saveImage()
        image_path = os.path.join(
            workdir, self.save_dir, self.files
        )
        self.showImage(image_path)
    def do_right():
        if workimage.image:
            workimage.image = workimage.image.transpose(Image.ROTATE_270)
            workimage.saveImage()
            image_path = os.path.join(workimage.save_dir, workimage.files)
            workimage.showImage(image_path)

    def do_left():
        if workimage.image:
            workimage.image = workimage.image.transpose(Image.ROTATE_90)
            workimage.saveImage()
            image_path = os.path.join(workimage.save_dir, workimage.files)
            workimage.showImage(image_path)
    def do_sharpen(self) :
        self.image = self.image.filter(SHARPEN)
        self.saveImage()
        image_path = os.path.join(workdir, self.save_dir, self.filename) 
        self.showImage(image_path)
def showChosenImage():
    if wiget.currentRow() >= 0:
        files = wiget.currentItem().text()
        workimage.loadImage(files)
        workimage.showImage(os.path.join(workdir, workimage.files))

#enhancer

workimage = ImageProcessor()
wiget.currentRowChanged.connect(showChosenImage)

Chb.clicked.connect(workimage.do_bw)
left.clicked.connect(workimage.do_left)
right.clicked.connect(workimage.do_right)
sharpness.clicked.connect(workimage.do_sharpen)
mirr.clicked.connect(workimage.do_flip)






#.clicked.connect(showFilenamesList)
window.show()
app.exec_()