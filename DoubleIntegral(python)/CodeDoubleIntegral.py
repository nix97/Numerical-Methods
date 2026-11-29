import sys
import numpy as np
from PyQt6 import QtWidgets
from DoubleIntegral import Ui_MainWindow
from pymep.realParser import eval
from PyQt6.QtWidgets import QApplication, QMainWindow, QMessageBox
from matplotlib.figure import Figure
from matplotlib.backends.backend_qtagg import FigureCanvasQTAgg

class MyApp(QtWidgets.QMainWindow):
    def __init__(self):
        super().__init__()
        self.ui = Ui_MainWindow()  # Create UI instance
        self.ui.setupUi(self)  # Load UI

        #max win icon off
        self.ui.setupUi(self)
        self.setFixedSize(self.size())

        self.figure = Figure()
        self.canvas = FigureCanvasQTAgg(self.figure)
        self.ax = self.figure.add_subplot(111, projection="3d")

        layout = self.ui.widget.layout()
        if layout is None:
            layout = QtWidgets.QVBoxLayout(self.ui.widget)

        layout.setContentsMargins(0, 0, 0, 0)
        layout.addWidget(self.canvas)

        self.ui.widget.setLayout(layout)
        self.canvas.show()
        self.ui.widget.show()
        self.ui.widget.setMinimumSize(400, 300)
        self.ui.RunButton.clicked.connect(self.CountGraph)
        self.ui.AboutButton.clicked.connect(self.About)

    def CountGraph(self):

        try:
            Z = str(self.ui.lineEditZ.text())
            x1Val = float(self.ui.lineEditX1.text())
            x2Val = float(self.ui.lineEditX2.text())
            y1Val = float(self.ui.lineEditY1.text())
            y2Val = float(self.ui.lineEditY2.text())
            nVal = int(self.ui.lineEditN.text())

            X = np.zeros((2,nVal+1))
            Y = np.zeros((2, nVal+1))
            XX = np.zeros((nVal+1,nVal+1))
            YY = np.zeros((nVal+1,nVal+1))
            F = np.zeros((nVal+1, nVal+1))
            S = np.zeros((nVal+1, nVal+1))
            sum2 = np.zeros((nVal + 1, nVal + 1))
            parG = np.zeros(2)

            Hx = (x2Val - x1Val) / (nVal - 1)
            Hy = (y2Val - y1Val) / (nVal - 1)

            a2 = x1Val

            for i in range(1,nVal+1):  #means from index-1 to n
                X[1][i] = a2
                a2 = a2 + Hx

            c2 = y1Val
            for i in range(1,nVal+1):
                Y[1][i] = c2
                c2 = c2 + Hy

            for i in range(1,nVal+1):
                for j in range(1,nVal+1):
                    XX[i][j] = X[1][j]

            for i in range(1,nVal+1):
                for j in range(1,nVal+1):
                   YY[j][i] = Y[1][j]

            # f(x, y)
            for i in range(1,nVal+1):
                for j in range (1,nVal+1):
                    parG[0] = XX[i][j]
                    parG[1] = YY[i][j]
                    var = {"x": float(parG[0]), "y": float(parG[1])}
                    F[i][j] = float(eval(Z, var))

             # Matrix S(Simpsons) coefficient
            S[1][1] = 1
            S[1][nVal] = 1
            S[nVal][1] = 1
            S[nVal][nVal] = 1

            for i in range(2, nVal):
                if (i % 2 == 0):
                    S[1][i] = 4
                else:
                    S[1][i] = 2

            for i in range(2, nVal):
                if (i % 2 == 0):
                    S[nVal][i] = 4
                else:
                    S[nVal][i] = 2

            for i in range(2,nVal):
                if (i % 2 == 0):
                    S[i][1] = 4
                else:
                    S[i][1] = 2

            for i in range (2,nVal):
                if (i % 2 == 0):
                    S[i][nVal] = 4
                else:
                    S[i][nVal] = 2


            for i in range (2,nVal):
                for j in range (2,nVal) :
                    S[i][j] = S[i][1] * S[1][j]

            sum3 = 0
            for i in range (1,nVal+1):
                for j in range (1,nVal+1):
                    sum2[i][j] = S[i][j] * F[i][j]
                    sum3 = sum3 + sum2[i][j]

            Total = abs(Hx * Hy * sum3 / 9)

            self.ui.lineEditResult.setText(str(Total))

            self.figure.clear()
            self.ax = self.figure.add_subplot(111, projection="3d")

            XX, YY = np.meshgrid(
                np.linspace(x1Val, x2Val, nVal+1),
                np.linspace(y1Val, y2Val, nVal+1)
            )

            self.ax.clear()
            self.ax.set_xlabel("X")
            self.ax.set_ylabel("Y")
            self.ax.set_zlabel("Z")
            self.ax.set_title("Z = F(x,y) = " +r"$"+ Z+"$")

            self.ax.plot_surface(XX, YY, F, cmap="viridis")
            self.canvas.draw()

        except Exception as e:
            QMessageBox.warning(self, "Calculation Error", str(e))

    def About(self):
        QMessageBox.about(self,
            "About",
            """
           
            <h2>Double Integral</h2>
            <p>Version 1.0<br>
               build nov 29, 2026<br>
               Created by Lukas Setiawan<br>
               lukassetiawan@yahoo.com</p>
            <p>GitHub:
            <a href="https://github.com/nix97">github.com/nix97
            </a><br>       
            Facebook:
            <a href="https://web.facebook.com/profile.php?id=100069640586760#">Metode Numerik-Plus Programnya
            </a></p>
            <p>Accepting a donation to develop software.</p>     
            """
        )


app = QtWidgets.QApplication(sys.argv)
window = MyApp()
window.show()
sys.exit(app.exec())


""""
note: add this to DoubleIntegral py to make bold font RunButton
font = QtGui.QFont("Arial", 10)
font.setBold(True)
"""