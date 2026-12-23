; Windows installer for arteria. It needs no administrator rights.
; Build with: iscc /DMyAppVersion=0.1.0 tools\windows\arteria.iss

#ifndef MyAppVersion
  #define MyAppVersion "0.1.0"
#endif

#define MyAppName "arteria"
#define MyAppURL "https://github.com/regueiroangel/arteria"

[Setup]
AppId={{1d206074-d03c-4b3d-89e0-fbe7d2950084}
AppName={#MyAppName}
AppVersion={#MyAppVersion}
AppVerName={#MyAppName} {#MyAppVersion}
AppPublisher=regueiroangel
AppPublisherURL={#MyAppURL}
AppSupportURL={#MyAppURL}/issues
AppUpdatesURL={#MyAppURL}/releases
DefaultDirName={localappdata}\Programs\{#MyAppName}
DefaultGroupName={#MyAppName}
DisableProgramGroupPage=yes
PrivilegesRequired=lowest
ArchitecturesAllowed=x64compatible
ArchitecturesInstallIn64BitMode=x64compatible
OutputDir=..\..\dist
OutputBaseFilename=arteria-windows-x86_64-setup
UninstallDisplayName={#MyAppName}
Compression=lzma2
SolidCompression=yes
WizardStyle=modern
ChangesEnvironment=yes
LicenseFile=..\..\LICENSE

[Languages]
Name: "english"; MessagesFile: "compiler:Default.isl"
Name: "spanish"; MessagesFile: "compiler:Languages\Spanish.isl"

[Files]
Source: "..\..\package\*"; DestDir: "{app}"; Flags: ignoreversion recursesubdirs

[Icons]
Name: "{group}\arteria help"; Filename: "{cmd}"; Parameters: "/K ""{app}\arteria.exe"" --help"; WorkingDir: "{app}"

[Run]
Filename: "winget"; Parameters: "install --id Gyan.FFmpeg -e"; Description: "Install ffmpeg (needed to make videos)"; Flags: postinstall skipifsilent shellexec waituntilterminated

[Registry]
Root: HKCU; Subkey: "Environment"; ValueType: expandsz; ValueName: "Path"; ValueData: "{olddata};{app}"; Check: NeedsAddPath(ExpandConstant('{app}'))

[Code]
function NeedsAddPath(Dir: string): Boolean;
var
  Current: string;
begin
  if not RegQueryStringValue(HKCU, 'Environment', 'Path', Current) then
  begin
    Result := True;
    exit;
  end;
  Result := Pos(';' + Uppercase(Dir) + ';', ';' + Uppercase(Current) + ';') = 0;
end;

procedure RemoveFromPath(Dir: string);
var
  Current, Rest, Item, Updated: string;
  Found: Boolean;
begin
  if not RegQueryStringValue(HKCU, 'Environment', 'Path', Current) then
    exit;
  Updated := '';
  Found := False;
  Rest := Current;
  while Rest <> '' do
  begin
    if Pos(';', Rest) > 0 then
    begin
      Item := Copy(Rest, 1, Pos(';', Rest) - 1);
      Delete(Rest, 1, Pos(';', Rest));
    end
    else
    begin
      Item := Rest;
      Rest := '';
    end;
    if (Item <> '') and (Uppercase(Item) = Uppercase(Dir)) then
      Found := True
    else if Item <> '' then
    begin
      if Updated <> '' then
        Updated := Updated + ';';
      Updated := Updated + Item;
    end;
  end;
  if Found then
  begin
    if Updated = '' then
      RegDeleteValue(HKCU, 'Environment', 'Path')
    else
      RegWriteExpandStringValue(HKCU, 'Environment', 'Path', Updated);
  end;
end;

procedure CurUninstallStepChanged(CurUninstallStep: TUninstallStep);
begin
  if CurUninstallStep = usPostUninstall then
    RemoveFromPath(ExpandConstant('{app}'));
end;
