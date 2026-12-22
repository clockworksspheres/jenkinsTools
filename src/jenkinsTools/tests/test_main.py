import unittest
from unittest.mock import patch, MagicMock
from pathlib import Path

from PySide6.QtCore import Qt
from PySide6.QtTest import QTest
from unittest.mock import patch
from unittest.mock import MagicMock

import sys

# Set mock stdout so the application can still run in the test runner
sys.stdout = sys.stderr = MagicMock()

# Get the parent directory of the current file and add it to sys.path
parent_dir = Path(__file__).resolve().parent.parent
sys.path.append(str(parent_dir))

from ux.main import JenkinsToolsUi


class TestJenkinsToolsUi(unittest.TestCase):
    def setUp(self):
        from PySide6.QtWidgets import QApplication
        if not QApplication.instance():
            self.app = QApplication(sys.argv)
        else:
            self.app = QApplication.instance()
        self.ui = JenkinsToolsUi()

    def tearDown(self):
        self.ui.close()

    def test_init(self):
        self.assertEqual(self.ui.windowTitle(), "Jenkins Tools")
        # Action is enabled by default in the UI definition
        self.assertTrue(self.ui.ui.actionSSH_creds_wrangling.isEnabled())

    def test_openSshCredsDialog(self):
        with patch.object(self.ui, "openSshCredsDialog") as mocked_slot:
            QTest.mouseClick(self.ui.ui.sshCredsPushButton, Qt.LeftButton)
            self.assertTrue(mocked_slot.called)

    def test_openNodesDialog(self):
        with patch.object(self.ui, "openNodesDialog") as mocked_slot:
            QTest.mouseClick(self.ui.ui.nodesPushButton, Qt.LeftButton)
            self.assertTrue(mocked_slot.called)

    def test_openPipelinesDialog(self):
        with patch.object(self.ui, "openPipelinesDialog") as mocked_slot:
            QTest.mouseClick(self.ui.ui.pipelinesPushButton, Qt.LeftButton)
            self.assertTrue(mocked_slot.called)

    def test_onDebugPushButtonClicked(self):
        # We use a real stream so we can emit a real signal to the mocked dialog
        # But we mock the expected emit call on the signal
        with patch.object(self.ui.stream, "text_emitted") as mocked_signal:
            # Simulate a text emission that would happen during a debug run
            mocked_signal.emit("This is stdout content")
            QTest.mouseClick(self.ui.ui.debugPushButton, Qt.LeftButton)

    def test_closeEventLinux(self):
        # Force the platform check to pass regardless of your actual OS
        with patch("sys.platform", "linux"), \
             patch("ux.main.QApplication.closeAllWindows") as mocked_method:
            self.ui.close()
            self.assertTrue(mocked_method.called)


    def test_cloeEventWin(self):
        # Force the platform check to pass regardless of your actual OS
        with patch("sys.platform", "win32"), \
             patch("ux.main.QApplication.closeAllWindows") as mocked_method:
            self.ui.close()
            self.assertTrue(mocked_method.called)



