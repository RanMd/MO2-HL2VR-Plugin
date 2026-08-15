# -*- encoding: utf-8 -*-

import mobase
import struct

from typing import List

from PyQt6.QtCore import QFileInfo
from PyQt6.QtGui import QImage

from ..basic_game import BasicGame
from ..basic_features.basic_save_game_info import BasicGameSaveGame
from ..basic_features import BasicGameSaveGameInfo

class HL2Game(BasicGame):
    Name = "Half-Life 2 VR Support Plugin"
    Author = "Hedy"
    Version = "0.1.5"
    Description = "This plugin provides support for Half-Life 2 VR"

    GameName = "Half-Life 2 VR"
    GameShortName = "halflife2"
    GameNexusName = "halflife2"
    GameNexusId = 354
    GameSteamId = [658920]
    GameBinary = "hl2vr.exe"
    GameDataPath = "hlvr/"
    GameSaveExtension = "sav"
    GameDocumentsDirectory = "%GAME_PATH%/hlvr"
    GameSavesDirectory = "%GAME_DOCUMENTS%/save"

    def executables(self):
        return [
            mobase.ExecutableInfo(
                "Half-Life 2 VR", QFileInfo(self.gameDirectory(), "hl2vr.exe")
            ),
            mobase.ExecutableInfo(
                "Hammer Editor", QFileInfo(self.gameDirectory(), "bin/Hammer.exe")
            ),
            mobase.ExecutableInfo(
                "Half-Life Face Poser", QFileInfo(self.gameDirectory(), "bin/hlfaceposer.exe")
            ),
            mobase.ExecutableInfo(
                "Half-Life Model Viewer", QFileInfo(self.gameDirectory(), "bin/hlmv.exe")
            ),
            mobase.ExecutableInfo(
                "QC Eyes", QFileInfo(self.gameDirectory(), "bin/qc_eyes.exe")
            ),
        ]

    def mappings(self) -> List[mobase.Mapping]:
        self.gameDirectory().mkdir("appdata")

        m = mobase.Mapping()
        m.createTarget = True
        m.isDirectory = True
        m.source = self.gameDirectory().filePath("appdata")
        m.destination = self.gameDirectory().filePath("appdata")
        return [m]
