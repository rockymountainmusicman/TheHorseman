; Inno Setup script, built by the CI workflow (see .github/workflows/build.yml)
[Setup]
AppId={{1BA98777-AEB0-49C0-B8AE-CD1319EA8178}
AppName=The Horseman
AppVersion=0.1.0
AppPublisher=TheHorseman Audio
DefaultDirName={autopf}\The Horseman
DisableProgramGroupPage=yes
SourceDir=..
OutputDir=installer\Output
OutputBaseFilename=TheHorseman-Setup
Compression=lzma2
SolidCompression=yes
ArchitecturesAllowed=x64
ArchitecturesInstallIn64BitMode=x64
PrivilegesRequired=admin

[Types]
Name: "full"; Description: "Full installation"
Name: "custom"; Description: "Custom installation"; Flags: iscustom

[Components]
Name: "vst3"; Description: "VST3 plugin"; Types: full custom; Flags: fixed
Name: "standalone"; Description: "Standalone application"; Types: full

[Files]
Source: "dist\VST3\The Horseman.vst3\*"; DestDir: "{commoncf64}\VST3\The Horseman.vst3"; Flags: recursesubdirs createallsubdirs ignoreversion; Components: vst3
Source: "dist\Standalone\The Horseman.exe"; DestDir: "{app}"; Flags: ignoreversion skipifsourcedoesntexist; Components: standalone

[Icons]
Name: "{autoprograms}\The Horseman"; Filename: "{app}\The Horseman.exe"; Components: standalone
