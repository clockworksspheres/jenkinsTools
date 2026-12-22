import sys
import unittest
from pathlib import Path
from PySide6 import QtWidgets, QtTest, QtCore

# Get the parent directory of the current file and add it to sys.path
parent_dir = Path(__file__).resolve().parent.parent
sys.path.append(str(parent_dir))

from ux.nodesMain import nodesDialog


class TestnodesDialog(unittest.TestCase):
    @classmethod
    def setUpClass(cls):
        # We no longer try to destroy a global singleton, which is fragile.
        pass

    def setUp(self):
        # FIX: Use the already running application instance instead of creating a new one.
        app = QtWidgets.QApplication.instance()
        if app:
            self.app = app
        else:
            # Fallback for standalone runs where no instance exists yet.
            self.app = QtWidgets.QApplication(sys.argv)

        self.dialog = nodesDialog()

    def tearDown(self):
        # Safely delete the dialog created for this test.
        if hasattr(self, 'dialog'):
            self.dialog.deleteLater()
            del self.dialog

    def test_dialog_Initialization(self):
        self.assertIsNotNone(self.dialog.ui)

    def test_run_Action(self):
        # Simulate user selections and input
        self.dialog.ui.ActionComboBox.setCurrentIndex(0)  # Select "Add"
        self.dialog.ui.MethodComboBox.setCurrentIndex(0)  # Select "ssh"
        self.dialog.ui.VmNameLineEdit.setText("test_node")
        self.dialog.ui.HostnameOrIpLineEdit.setText("test_host")

        # Simulate clicking the Run button
        QtTest.QTest.mouseClick(self.dialog.ui.RunPushButton, QtCore.Qt.LeftButton)

        # Add assertions here for the expected behavior of clicking "Run"


if __name__ == "__main__":
    unittest.main()

