"""Copyright 2026 Jameson Sisk

   Licensed under the Apache License, Version 2.0 (the "License");
   you may not use this file except in compliance with the License.
   You may obtain a copy of the License at

       http://www.apache.org/licenses/LICENSE-2.0

   Unless required by applicable law or agreed to in writing, software
   distributed under the License is distributed on an "AS IS" BASIS,
   WITHOUT WARRANTIES OR CONDITIONS OF ANY KIND, either express or implied.
   See the License for the specific language governing permissions and
   limitations under the License."""

"""This program uses PySide6 which is licensed under the LGPLv3 License. 
    
   For more information, see https://www.qt.io/terms-conditions/"""

import PySide6.QtWidgets as pyq
from PySide6.QtCore import Qt
from check_file import check_file
from data_gatherer import parse_file
from scan_builder import build_scans, output_scans

class MainWindow(pyq.QMainWindow):
    def __init__(self: pyq.QMainWindow) -> None:
        super().__init__()
        self.setWindowTitle("Nmap Scan Builder")
        self.resize(300,100)
        layout: pyq.QVBoxLayout = pyq.QVBoxLayout()

        layout2: pyq.QHBoxLayout = pyq.QHBoxLayout()

        self.line_enter: pyq.QLineEdit = pyq.QLineEdit("Enter filename here", parent=self)

        run_button: pyq.QPushButton = pyq.QPushButton("Run")
        run_button.setCheckable(True)
        run_button.clicked.connect(self.read)

        layout2.addWidget(run_button)

        layout2.addWidget(self.line_enter)

        layout.addLayout(layout2)

        exit_button: pyq.QPushButton = pyq.QPushButton("Exit")
        exit_button.setCheckable(True)
        exit_button.clicked.connect(self.close)

        layout.addWidget(exit_button)

        widget: pyq.QWidget = pyq.QWidget()
        widget.setLayout(layout)
        self.setCentralWidget(widget)


    def read(self: pyq.QMainWindow) -> None:

        """Checks and parses the file, builds and runs the scans, and then sends the output to a new instance of OutputWindow

        Args:
            self (QMainWindow): The window itself
        Returns:
            None
        """

        filename: str = self.line_enter.text()
        if check_file(filename):
            parse_file(filename)
            build_scans()
            self.out_text: str = output_scans(1)
        self.open_window(self.out_text)


    def open_window(self: pyq.QMainWindow, text: str) -> None:

        """Creates a new OutputWindow instance and displays the nmap scan results to the user

        Args:
            self (QMainWindow): The window itself
            text (str): The text output of the nmap scans
        Returns:
            None
        """

        self.second_window: OutputWindow = OutputWindow()
        self.second_window.add_text(text)

        self.second_window.show()


class OutputWindow(pyq.QMainWindow):
    def __init__(self: pyq.QMainWindow):
        super().__init__()
        self.resize(500,400)
        scroll: pyq.QScrollArea = pyq.QScrollArea()
        self.widget: pyq.QWidget = pyq.QWidget()
        layoutOut: pyq.QVBoxLayout = pyq.QVBoxLayout()
        self.label: pyq.QLabel = pyq.QLabel()

        layoutOut.addWidget(self.label)

        self.label.setWordWrap(True)

        exit_button: pyq.QPushButton = pyq.QPushButton("Exit")
        exit_button.setCheckable(True)
        exit_button.clicked.connect(self.close)

        layoutOut.addWidget(exit_button)

        scroll.setVerticalScrollBarPolicy(Qt.ScrollBarAlwaysOn)
        scroll.setHorizontalScrollBarPolicy(Qt.ScrollBarAlwaysOff)
        scroll.setWidgetResizable(True)
        scroll.setWidget(self.widget)

        self.setCentralWidget(scroll)

        self.widget.setLayout(layoutOut)


    def add_text(self: pyq.QMainWindow, new_text: str) -> None:

        """Sets the text in the output window to the scan results

        Args:
            self (QMainWindow): The window itself
            new_text (str): The output of the nmap scan
        Returns:
            None
        """

        try:
            self.label.setText(new_text)
        except:
            self.label.setText("Please input valid scan data")


def run_gui() -> None:

    """Starts the graphical user interface for the program

    Args:
        None
    Returns:
        None
    """

    app: pyq.QApplication = pyq.QApplication([])
    window: MainWindow = MainWindow()
    window.show()
    app.exec()