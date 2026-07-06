import platform
import os
from wsl import from_windows_to_wsl_path
from utils import replace_in_file
from pathlib import Path
import shutil

oldInstancePath = input("Enter the path to the old GTNH instance: ")
newInstancePath = input("Enter the path to the new GTNH instance: ")

isWSL = "wsl" in platform.uname().release.lower()
if isWSL:
  oldInstancePath = from_windows_to_wsl_path(oldInstancePath)
  newInstancePath = from_windows_to_wsl_path(newInstancePath)

def copyFiles():
  filesToCopy = [
    ".minecraft/backups",
    ".minecraft/config/shaders.properties",
    ".minecraft/config/vendingmachine/favourites",
    ".minecraft/journeymap",
    ".minecraft/resourcepacks",
    ".minecraft/saves",
    ".minecraft/schematics",
    ".minecraft/screenshots",
    ".minecraft/shaderpacks",
    ".minecraft/TCNodeTracker",
    ".minecraft/visualprospecting",
    ".minecraft/BotaniaVars.dat",
    ".minecraft/localconfig.cfg",
    ".minecraft/options.txt",
    ".minecraft/optionsnf.txt",
    ".minecraft/servers.dat",
  ]

  for file in filesToCopy:
    inputPath = Path(oldInstancePath) / file
    outputPath = Path(newInstancePath) / file
    if not os.path.exists(inputPath):
      print(f"Skipiing not existing file: {file}")
      continue

    outputPath.parent.mkdir(parents=True, exist_ok=True)
    if inputPath.is_dir():
        shutil.copytree(inputPath, outputPath, dirs_exist_ok=True)
    else:
        shutil.copy2(inputPath, outputPath)
    print(f"Copied {file}")

def updateConfigs():
  replace_in_file(
    os.path.join(newInstancePath, ".minecraft/config/GregTech/Pollution.cfg"),
    [
      ('"Activate Pollution"=true', '"Activate Pollution"=false')
    ]
  )
  replace_in_file(
    os.path.join(newInstancePath, ".minecraft/serverutilities/serverutilities.cfg"),
    [
      ('backup_timer=0.5', 'backup_timer=0.25'),
      ("backups_to_keep=12", "backups_to_keep=24"),
      ("back=false", "back=true"),
      ("home=false", "home=true"),
      ("tpa=false", "tpa=true"),
      ("warp=false", "warp=true"),
      (
        """# Enables Ranks. [default: true]
    B:enabled=false""", 
        """# Enables Ranks. [default: true]
    B:enabled=true"""),
      ("chunk_claiming=false", "chunk_claiming=true"),
      ("enable_pvp=TRUE", "enable_pvp=FALSE")
    ]
  )

  replace_in_file(
    os.path.join(newInstancePath, ".minecraft/serverutilities/server/ranks.txt"),
    [
      ("claims.max_chunks: 100", "claims.max_chunks: 10000"),
      ("chunkloader.max_chunks: 50", "chunkloader.max_chunks: 5000"),
      ("homes.max: 1", "homes.max: 100"),
      ("homes.cross_dim: false", "homes.cross_dim: true"),
    ]
  )

  replace_in_file(
    os.path.join(newInstancePath, ".minecraft/config/AppliedEnergistics2/AppliedEnergistics2.cfg"),
    [
      ("UsageMultiplier=10.0", "UsageMultiplier=1.0")
    ]
  )

  replace_in_file(
    os.path.join(newInstancePath, ".minecraft/config/adventurebackpack.cfg"),
    [
      ('"Enable Tools Cycling"=true', '"Enable Tools Cycling"=false')
    ]
  )

  replace_in_file(
    os.path.join(newInstancePath, ".minecraft/config/StorageDrawers.cfg"),
    [
      ("maxDrawers=50", "maxDrawers=500"),
      ("range=4", "range=12")
    ]
  )

copyFiles()
updateConfigs()