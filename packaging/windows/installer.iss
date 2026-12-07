; Inno Setup 6 script for the ICS Merger Windows installer.
; Built by packaging/build.py, which passes AppVersion, SourceDir, OutputDir and IconFile.

#ifndef AppVersion
  #define AppVersion "0.0.0"
#endif

[Setup]
AppId={{6F1C7E2A-4B8D-4C1E-9A57-2D3E8B0F1C64}
AppName=ICS Merger
AppVersion={#AppVersion}
AppVerName=ICS Merger {#AppVersion}
AppPublisher=Denali Cornwell
AppPublisherURL=https://github.com/dcwell/Python-ics-Merger
AppSupportURL=https://github.com/dcwell/Python-ics-Merger/issues
DefaultDirName={autopf}\ICS Merger
DefaultGroupName=ICS Merger
DisableProgramGroupPage=yes
; Installs for the current user by default, so no administrator password is needed.
PrivilegesRequired=lowest
PrivilegesRequiredOverridesAllowed=dialog
OutputDir={#OutputDir}
OutputBaseFilename=ICS-Merger-Windows-Setup
SetupIconFile={#IconFile}
UninstallDisplayIcon={app}\ICS Merger.exe
UninstallDisplayName=ICS Merger
Compression=lzma2
SolidCompression=yes
WizardStyle=modern
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible

[Languages]
Name: "english"; MessagesFile: "compiler:Default.isl"

[Tasks]
Name: "desktopicon"; Description: "{cm:CreateDesktopIcon}"; GroupDescription: "{cm:AdditionalIcons}"

[Files]
Source: "{#SourceDir}\*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs createallsubdirs

[Icons]
Name: "{autoprograms}\ICS Merger"; Filename: "{app}\ICS Merger.exe"
Name: "{autodesktop}\ICS Merger"; Filename: "{app}\ICS Merger.exe"; Tasks: desktopicon

[Run]
Filename: "{app}\ICS Merger.exe"; Description: "{cm:LaunchProgram,ICS Merger}"; Flags: nowait postinstall skipifsilent
