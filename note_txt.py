from PyQt5.QtCore import Qt
from PyQt5.QtWidgets import (
    QApplication, QWidget, QPushButton, 
    QLabel, QListWidget, QLineEdit, QTextEdit,
    QVBoxLayout, QHBoxLayout, QInputDialog,
)

app = QApplication([])

#Membuat Aplikasi
layar = QWidget()
layar.setWindowTitle('Catatan Pintar')
layar.resize(600, 400)

#Membuat widget
#Kolom 1
kotak_catatan = QTextEdit()

#Kolom 2
label_list = QLabel("List Catatan")
kotak_cari = QLineEdit()
btn_cari = QPushButton("Cari")
list_catatan = QListWidget()

create_btn = QPushButton("Buat Catatan")
del_btn = QPushButton("Hapus Catatan")
save_btn = QPushButton("Simpan Catatan")

#Membuat Layout
#Kolom 1
col1 = QVBoxLayout()
col1.addWidget(kotak_catatan)

#Kolom 2
col2 = QVBoxLayout()
col2.addWidget(label_list)
col2.addWidget(kotak_cari)
col2.addWidget(btn_cari)
col2.addWidget(list_catatan)

h1 = QHBoxLayout()
h1.addWidget(create_btn)
h1.addWidget(del_btn)

col2.addLayout(h1)
col2.addWidget(save_btn)

#Gabungkan Layout
h_main = QHBoxLayout()
h_main.addLayout(col1, 80)
h_main.addLayout(col2, 20)

layar.setLayout(h_main)

#fungsi apk
import os
data_catatan = os.listdir('./cctn')

layar.show()
app.exec_()


